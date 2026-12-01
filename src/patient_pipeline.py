from concurrent.futures import ProcessPoolExecutor
import csv
from pathlib import Path
import random

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from estimation import ECGDataLoader, ECGEstimator, PARAM_NAMES


ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "matlab" / "MM1" / "Dane"
RESULTS_DIR = ROOT / "results"


def _fit_single_fragment(task):
    """Dopasowuje model do jednego fragmentu i zapisuje wykres oraz tabelę parametrów."""
    frag_idx, t_start, t_end, t_local, z_frag, fs, frag_dir, label = task
    frag_dir = Path(frag_dir)
    frag_dir.mkdir(parents=True, exist_ok=True)

    r_idx = ECGEstimator.find_r_peaks(z_frag, fs)
    rr_ms = 1000.0 * np.diff(t_local[r_idx]) if len(r_idx) >= 2 else np.array([np.nan])

    start = ECGEstimator.initial_guess(t_local, z_frag, fr_fixed=0.25)
    result = ECGEstimator.fit(t_local, z_frag, start, fr_fixed=0.25, constrained=True)
    _, metrics = ECGEstimator.evaluate(result, t_local, z_frag)

    est = ECGEstimator.unpack_params(result)
    init = np.concatenate([[start["fh"], start["fr"]], np.full(7, np.nan), start["b"], start["th"]])

    # Zapis wykresu dopasowania i błędów
    ECGEstimator.plot_fit(
        t_local,
        z_frag,
        result,
        title=f"{label} | fragment {frag_idx} ({t_start:.1f}-{t_end:.1f} s)",
        out_path=frag_dir / "dopasowanie.png",
        max_t=None,
    )

    # Zapis tabeli parametrów i metryk błędu dla fragmentu
    with (frag_dir / "parametry.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["parametr", "start", "wynik"])
        for name, s_val, e_val in zip(PARAM_NAMES, init, est):
            w.writerow([name, "" if np.isnan(s_val) else f"{s_val:.6g}", f"{e_val:.6g}"])
        w.writerow([])
        w.writerow(["metryka", "wartosc", ""])
        for key in ("RMSE", "MAE", "MaxErr", "R2"):
            w.writerow([key, f"{metrics[key]:.6g}", ""])
        w.writerow(["RR_mean_ms", f"{float(np.nanmean(rr_ms)):.2f}", ""])
        w.writerow(["RR_std_ms", f"{float(np.nanstd(rr_ms)):.2f}", ""])

    row = {
        "fragment": frag_idx,
        "t_start_s": round(t_start, 3),
        "t_end_s": round(t_end, 3),
        "n_beats": int(len(r_idx)),
        "RR_mean_ms": round(float(np.nanmean(rr_ms)), 2),
        "RR_std_ms": round(float(np.nanstd(rr_ms)), 2),
        **{k: metrics[k] for k in ("RMSE", "MAE", "MaxErr", "R2")},
        **{name: float(val) for name, val in zip(PARAM_NAMES, est)},
    }
    return row


class PatientPipeline:
    """Przetwarza 60-sekundowe nagrania losowych pacjentów pocięte na kolejne fragmenty."""

    def __init__(self, data_dir=DATA_DIR, out_dir=RESULTS_DIR, duration_s=60.0, beats_per_frag=4, before_r_frac=0.35):
        self.loader = ECGDataLoader(data_dir)
        self.out_dir = Path(out_dir)
        self.duration_s = duration_s
        self.beats_per_frag = beats_per_frag
        self.before_r_frac = before_r_frac

    def pick_records(self, n_patients=5, seed=42):
        """Losuje n_patients dostępnych nagrań MIT-BIH z folderu danych."""
        available = sorted(p.stem for p in self.loader.data_dir.glob("*.hea"))
        rng = random.Random(seed)
        return rng.sample(available, min(n_patients, len(available)))

    def split_recording(self, t, z, fs):
        """Dzieli całe nagranie na kolejne fragmenty po beats_per_frag uderzeń, wyrównane przed R."""
        r_idx = ECGEstimator.find_r_peaks(z, fs)
        t_r = t[r_idx]
        med_rr = float(np.median(np.diff(t_r)))
        before_r = self.before_r_frac * med_rr
        fragments = []

        k = 0
        while k + 1 < len(t_r):
            end_k = min(k + self.beats_per_frag, len(t_r))
            t_start = max(float(t[0]), float(t_r[k] - before_r))
            if end_k < len(t_r):
                t_end = float(t_r[end_k] - before_r)
            else:
                t_end = min(float(t[-1]), float(t_r[-1] + 0.5 * med_rr))

            i0 = int(round((t_start - t[0]) * fs))
            i1 = int(round((t_end - t[0]) * fs))
            z_frag = z[i0:i1]
            if len(ECGEstimator.find_r_peaks(z_frag, fs)) >= 2:
                t_local = np.arange(len(z_frag), dtype=float) / fs
                fragments.append((t_start, t_end, t_local, z_frag))
            k = end_k

        return fragments

    def process_patient(self, person_idx, record, max_workers=None):
        """Przetwarza jednego pacjenta i zapisuje podfoldery fragmentów oraz podsumowanie."""
        t, z, fs = self.loader.load_mitdb(record, start_s=0.0, duration_s=self.duration_s)
        fragments = self.split_recording(t, z, fs)

        person_dir = self.out_dir / f"osoba_{person_idx}"
        person_dir.mkdir(parents=True, exist_ok=True)
        label = f"Osoba {person_idx} (MIT-BIH {record})"

        tasks = [
            (idx, t0, t1, t_loc, z_f, fs, person_dir / f"fragment_{idx}", label)
            for idx, (t0, t1, t_loc, z_f) in enumerate(fragments, start=1)
        ]

        with ProcessPoolExecutor(max_workers=max_workers) as pool:
            rows = list(pool.map(_fit_single_fragment, tasks))

        rows.sort(key=lambda r: r["fragment"])
        self._save_patient_summary(person_dir, person_idx, record, rows)
        return self._aggregate_stats(person_idx, record, rows)

    def _save_patient_summary(self, person_dir, person_idx, record, rows):
        """Zapisuje zbiorczą tabelę CSV, plik tekstowy i wykres błędów dla pacjenta."""
        fields = list(rows[0].keys())
        with (person_dir / "podsumowanie.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)

        rmse = np.array([r["RMSE"] for r in rows])
        r2 = np.array([r["R2"] for r in rows])
        frags = [r["fragment"] for r in rows]

        summary_txt = (
            f"Osoba {person_idx} — nagranie MIT-BIH {record} ({self.duration_s:.0f} s)\n"
            f"Liczba fragmentow: {len(rows)}\n"
            f"RMSE: srednia={np.mean(rmse):.4f}, mediana={np.median(rmse):.4f}, "
            f"min={np.min(rmse):.4f}, max={np.max(rmse):.4f}\n"
            f"R^2:  srednia={np.mean(r2):.4f}, mediana={np.median(r2):.4f}, "
            f"min={np.min(r2):.4f}, max={np.max(r2):.4f}\n"
        )
        (person_dir / "podsumowanie.txt").write_text(summary_txt, encoding="utf-8")
        print(summary_txt.strip())

        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 5), sharex=True)
        ax1.bar(frags, rmse, color="#0072BD", alpha=0.85)
        ax1.axhline(np.mean(rmse), color="r", linestyle="--", label=f"srednia={np.mean(rmse):.4f}")
        ax1.set_ylabel("RMSE [mV]")
        ax1.set_title(f"Osoba {person_idx} (MIT-BIH {record}) — bledy dopasowania per fragment")
        ax1.legend(loc="upper right")
        ax1.grid(True, alpha=0.35)

        ax2.bar(frags, r2, color="#77AC30", alpha=0.85)
        ax2.axhline(np.mean(r2), color="r", linestyle="--", label=f"srednia={np.mean(r2):.4f}")
        ax2.set_ylabel("R²")
        ax2.set_xlabel("Numer fragmentu")
        ax2.set_xticks(frags)
        ax2.legend(loc="lower right")
        ax2.grid(True, alpha=0.35)

        fig.tight_layout()
        fig.savefig(person_dir / "podsumowanie_bledy.png", dpi=130)
        plt.close(fig)

    @staticmethod
    def _aggregate_stats(person_idx, record, rows):
        rmse = np.array([r["RMSE"] for r in rows])
        r2 = np.array([r["R2"] for r in rows])
        return {
            "osoba": f"osoba_{person_idx}",
            "nagranie_mitdb": record,
            "liczba_fragmentow": len(rows),
            "RMSE_srednia": round(float(np.mean(rmse)), 5),
            "RMSE_mediana": round(float(np.median(rmse)), 5),
            "R2_srednia": round(float(np.mean(r2)), 4),
            "R2_mediana": round(float(np.median(r2)), 4),
            "R2_min": round(float(np.min(r2)), 4),
            "R2_max": round(float(np.max(r2)), 4),
        }

    def run(self, n_patients=5, seed=42, max_workers=None):
        """Uruchamia przetwarzanie wszystkich wybranych pacjentów i zapisuje zbiorcze podsumowanie."""
        records = self.pick_records(n_patients=n_patients, seed=seed)
        print(f"Wybrane nagrania ({len(records)}): {records}")
        all_stats = []
        for idx, rec in enumerate(records, start=1):
            all_stats.append(self.process_patient(idx, rec, max_workers=max_workers))

        self.out_dir.mkdir(parents=True, exist_ok=True)
        with (self.out_dir / "podsumowanie_pacjenci.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(all_stats[0].keys()))
            w.writeheader()
            w.writerows(all_stats)
        return all_stats


if __name__ == "__main__":
    pipeline = PatientPipeline(duration_s=60.0, beats_per_frag=4)
    pipeline.run(n_patients=5, seed=42)
