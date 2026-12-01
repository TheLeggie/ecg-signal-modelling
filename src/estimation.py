from pathlib import Path
import re

import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import minimize
from scipy.signal import find_peaks, peak_widths

from ecg_reconstruction import ECGModel


PARAM_NAMES = [
    "fh", "fr", "A", "z0",
    "a1", "a2", "a3", "a4", "a5",
    "b1", "b2", "b3", "b4", "b5",
    "th1", "th2", "th3", "th4", "th5",
]


class ECGDataLoader:
    """Wczytywanie i przycinanie rzeczywistych nagrań EKG (CSV oraz MIT-BIH 212)."""

    def __init__(self, data_dir):
        self.data_dir = Path(data_dir)

    def load_mitdb(self, record, start_s=0.0, duration_s=None):
        """Czyta kanał 1 nagrania MIT-BIH (format 212) w mV z plików .hea i .dat."""
        rec = str(record)
        hea_lines = [
            line.strip()
            for line in (self.data_dir / f"{rec}.hea").read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.strip().startswith("#")
        ]
        fs = float(hea_lines[0].split()[2])
        ch1 = hea_lines[1].split()
        gain = float(re.match(r"[+-]?\d+(?:\.\d+)?", ch1[2]).group(0))
        zero = float(ch1[4])

        raw = np.fromfile(self.data_dir / f"{rec}.dat", dtype=np.uint8).reshape(-1, 3)
        ch1_raw = raw[:, 0].astype(np.int32) + 256 * (raw[:, 1].astype(np.int32) & 0x0F)
        ch1_raw[ch1_raw > 2047] -= 4096
        z_all = (ch1_raw - zero) / gain

        i0 = round(start_s * fs)
        i1 = len(z_all) if duration_s is None else min(len(z_all), i0 + round(duration_s * fs))
        z = z_all[i0:i1]
        t = np.arange(i0, i0 + len(z), dtype=float) / fs
        return t, z, fs

    def load_csv_fragment(self, filename, before_r=0.22, from_r=2):
        """Wczytuje plik CSV (czas, amplituda) i przycina przed wskazanym załamkiem R."""
        data = np.loadtxt(self.data_dir / filename, delimiter=",", skiprows=1)
        return self.trim_to_r(data[:, 0], data[:, 1], before_r=before_r, from_r=from_r)

    @staticmethod
    def trim_to_r(t, z, before_r=0.22, from_r=2):
        """Przycina sygnał do chwili before_r sekund przed załamkiem R numer from_r (1-indeks)."""
        fs = 1.0 / (t[1] - t[0])
        r_idx = ECGEstimator.find_r_peaks(z, fs)
        start_idx = max(0, round((t[r_idx[from_r - 1]] - t[0] - before_r) * fs))
        z_trim = z[start_idx:]
        t_trim = np.arange(len(z_trim), dtype=float) / fs
        return t_trim, z_trim

    def find_steadiest_fragment(self, record, n_rr=3):
        """Znajduje w pierwszych 5 minutach nagrania fragment o najbardziej równych odstępach R-R."""
        t, z, fs = self.load_mitdb(record, 0.0, 300.0)
        t_r = t[ECGEstimator.find_r_peaks(z, fs)]
        rr = np.diff(t_r)

        spread = np.full(len(rr) - n_rr, np.inf)
        for i in range(1, len(rr) - n_rr):
            win = rr[i : i + n_rr]
            spread[i] = np.max(win) - np.min(win)
        best = int(np.argmin(spread))

        start_s = float(t_r[best - 1] - 0.3)
        duration_s = float(t_r[best + n_rr] + 0.5 * np.mean(rr) - start_s)
        return start_s, duration_s


class ECGEstimator:
    """Estymacja 19 parametrów modelu EKG (12 nieliniowych Nelder-Mead + 7 liniowych MNK)."""

    @staticmethod
    def find_r_peaks(z, fs):
        """Wykrywa szczyty R powyżej 60% zakresu sygnału w odstępach >= 0.3 s."""
        threshold = np.min(z) + 0.6 * (np.max(z) - np.min(z))
        peaks, _ = find_peaks(z, height=threshold, distance=max(1, round(0.3 * fs)))
        return peaks

    @classmethod
    def estimate_fh(cls, t, z, fs):
        """Szacuje tętno fh i fazę odniesienia R z położeń wykrytych szczytów R."""
        t_r = t[cls.find_r_peaks(z, fs)]
        rr = np.diff(t_r)
        med_rr = float(np.median(rr))
        if len(t_r) >= 2 and np.max(rr) < 1.5 * med_rr:
            slope, intercept = np.polyfit(np.arange(len(t_r)), t_r, 1)
            return float(1.0 / slope), t_r, float(intercept)
        return float(1.0 / med_rr), t_r, float(t_r[0])

    @staticmethod
    def estimate_fr(z, fs):
        """Szacuje częstotliwość oddechu fr z maksimum widma FFT w paśmie 0.05-0.5 Hz."""
        x = z - np.mean(z)
        spec = np.abs(np.fft.rfft(x))
        freqs = np.fft.rfftfreq(len(x), d=1.0 / fs)
        mask = (freqs >= 0.05) & (freqs <= 0.5)
        return float(freqs[mask][np.argmax(spec[mask])])

    @staticmethod
    def average_cycle(t, z, t_r, fh, fs):
        """Uśrednia wszystkie pełne cykle serca w oknie [-0.45*RR, 0.75*RR] wokół R."""
        rr = 1.0 / fh
        tau = np.arange(-0.45 * rr, 0.75 * rr + 1e-12, 1.0 / fs)
        valid = t_r[(t_r + tau[0] >= t[0]) & (t_r + tau[-1] <= t[-1])]
        if len(valid) == 0:
            # Jeśli żaden pełny cykl nie mieści się w oknie, użyj środkowego R z ekstrapolacją brzegową
            valid = t_r[:1]
        beats = np.column_stack([np.interp(tau + tr, t, z) for tr in valid])
        return tau, np.mean(beats, axis=1)

    @staticmethod
    def estimate_waves(tau, cycle, t_r1, fh):
        """Szacuje położenia th i szerokości b (z FWHM) dla załamków P, Q, R, S, T."""
        w = 2.0 * np.pi * fh
        rr = 1.0 / fh
        dt = tau[1] - tau[0]

        windows = np.array(
            [[-0.30, -0.10], [-0.08, -0.01], [-0.02, 0.02], [0.01, 0.14], [0.15, 0.70]]
        ) * rr
        signs = [1.0, -1.0, 1.0, -1.0, 1.0]
        iso = np.median(cycle)
        th3 = np.angle(np.exp(1j * (np.pi + w * t_r1)))

        th = np.zeros(5)
        b = np.zeros(5)
        for i in range(5):
            y = signs[i] * (cycle - iso)
            peaks, _ = find_peaks(y)
            in_win = [p for p in peaks if windows[i, 0] <= tau[p] <= windows[i, 1]]

            if in_win:
                best_p = max(in_win, key=lambda p: y[p])
                width_s = peak_widths(y, [best_p], rel_height=0.5)[0][0] * dt
                th[i] = th3 + w * tau[best_p]
                b[i] = max(w * width_s / 2.355, 1e-3)
            else:
                idx = np.where((tau >= windows[i, 0]) & (tau <= windows[i, 1]))[0]
                best_j = idx[np.argmax(y[idx])]
                th[i] = th3 + w * tau[best_j]
                b[i] = w * (windows[i, 1] - windows[i, 0]) / 4.0

        th = np.angle(np.exp(1j * th))
        return th, b

    @classmethod
    def initial_guess(cls, t, z, fr_fixed=None):
        """Wyznacza punkt startowy dla 12 parametrów nieliniowych (fh, fr, b, th)."""
        fs = 1.0 / (t[1] - t[0])
        fh, t_r, t_r_ref = cls.estimate_fh(t, z, fs)
        fr = cls.estimate_fr(z, fs) if fr_fixed is None else float(fr_fixed)
        tau, cycle = cls.average_cycle(t, z, t_r, fh, fs)
        th, b = cls.estimate_waves(tau, cycle, t_r_ref, fh)
        return {"fh": fh, "fr": fr, "b": b, "th": th}

    @staticmethod
    def objective(q, t, z, constrained=False):
        """Funkcja celu J (suma kwadratów residuów) z liniową MNK i opcjonalnymi więzami."""
        fh, fr = q[0], q[1]
        b, th = q[2:7], q[7:12]
        if fh <= 0 or fr <= 0 or np.any(b <= 0):
            return 2137e9, None

        m_mat = ECGModel.basis_matrix(q, t)
        c, *_ = np.linalg.lstsq(m_mat, z, rcond=None)
        j_val = float(np.sum((z - m_mat @ c) ** 2))

        if constrained:
            a = c[2:7]
            span = np.max(z) - np.min(z)
            h = a * (b**2) / (2.0 * np.pi * fh) / span
            bad_signs = max(0.0, h[1]) + max(0.0, -h[2]) + max(0.0, h[3])
            bad_order = float(np.sum(np.maximum(0.0, 0.03 - np.diff(th))))
            too_tall = float(np.sum(np.maximum(0.0, np.abs(h) - 2.0)))
            b_min = 2.0 * np.pi * fh * (t[1] - t[0])
            too_narrow = float(np.sum(np.maximum(0.0, b_min - b)) / b_min)
            violation = bad_signs + bad_order + too_tall + too_narrow
            if violation > 0.0:
                j_val += 2137e9 * violation

        return j_val, c

    @classmethod
    def fit(cls, t, z, start, fr_fixed=None, constrained=False, restarts=3):
        """Optymalizuje 12 parametrów nieliniowych metodą Nelder-Mead (ze skalowaniem)."""
        q0 = np.concatenate([[start["fh"], start["fr"]], start["b"], start["th"]])
        scale = np.concatenate([[0.001 * q0[0], 0.1 * q0[1]], 0.2 * q0[2:7], np.full(5, 0.05)])
        if fr_fixed is not None:
            scale[1] = 0.0

        def to_q(x):
            return q0 + scale * (x - 20.0)

        def cost(x):
            return cls.objective(to_q(x), t, z, constrained=constrained)[0]

        x = np.full(12, 20.0)
        opts = {"maxfev": 20000, "maxiter": 20000, "xatol": 1e-8, "fatol": 1e-16}
        for _ in range(restarts):
            res = minimize(cost, x, method="Nelder-Mead", options=opts)
            x = res.x

        q_opt = to_q(x)
        j_val, c_opt = cls.objective(q_opt, t, z, constrained=False)
        if c_opt is None:
            q_opt = q0
            j_val, c_opt = cls.objective(q_opt, t, z, constrained=False)
        return {"q": q_opt, "c": c_opt, "J": j_val}

    @staticmethod
    def unpack_params(result):
        """Zwraca 19 wyestymowanych parametrów w kolejności PARAM_NAMES."""
        q, c = result["q"], result["c"]
        th_wrapped = np.angle(np.exp(1j * q[7:12]))
        return np.concatenate([[q[0], q[1], c[1], c[0]], c[2:7], q[2:7], th_wrapped])

    @staticmethod
    def evaluate(result, t, z):
        """Oblicza przebieg modelu oraz metryki błędu (RMSE, MAE, max_err, R^2)."""
        z_model = ECGModel.basis_matrix(result["q"], t) @ result["c"]
        err = z - z_model
        rmse = float(np.sqrt(np.mean(err**2)))
        mae = float(np.mean(np.abs(err)))
        max_err = float(np.max(np.abs(err)))
        ss_tot = float(np.sum((z - np.mean(z)) ** 2))
        r2 = float(1.0 - np.sum(err**2) / ss_tot) if ss_tot > 0 else np.nan
        return z_model, {"RMSE": rmse, "MAE": mae, "MaxErr": max_err, "R2": r2}

    @classmethod
    def print_results(cls, result, start, t, z, true_params=None):
        """Wypisuje RMSE, R^2 oraz tabelę porównawczą 19 parametrów."""
        _, metrics = cls.evaluate(result, t, z)
        print(f"RMSE = {metrics['RMSE']:.3g},  R^2 = {metrics['R2']:.4f}")

        est = cls.unpack_params(result)
        init = np.concatenate([[start["fh"], start["fr"]], np.full(7, np.nan), start["b"], start["th"]])
        if true_params is None:
            truth = np.full(19, np.nan)
        else:
            p = true_params
            truth = np.concatenate([[p["fh"], p["fr"], p["A"], p["z0"]], p["a"], p["b"], p["th"]])

        with np.errstate(divide="ignore", invalid="ignore"):
            rel_err = 100.0 * np.abs(est - truth) / np.abs(truth)

        print(f"{'param':<5s} {'prawdziwy':>11s} {'start':>11s} {'wynik':>11s} {'blad [%]':>9s}")
        for name, v, s, w, e in zip(PARAM_NAMES, truth, init, est, rel_err):
            print(f"{name:<5s} {v:11.4g} {s:11.4g} {w:11.4g} {e:9.2f}")

    @classmethod
    def plot_fit(cls, t, z, result, title, out_path=None, max_t=5.0):
        """Rysuje porównanie sygnału z modelem oraz wykres błędu (dane - model)."""
        z_model, metrics = cls.evaluate(result, t, z)
        t_lim = min(float(t[-1]), max_t) if max_t is not None else float(t[-1])

        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 5.5), sharex=True)
        ax1.plot(t, z, ".", color=(0.6, 0.6, 0.6), markersize=3, label="dane")
        ax1.plot(t, z_model, "r", linewidth=1.1, label="model")
        ax1.set_ylabel("z")
        ax1.set_title(f"{title} (RMSE={metrics['RMSE']:.4g}, R²={metrics['R2']:.4f})")
        ax1.set_xlim(float(t[0]), t_lim)
        ax1.legend(loc="upper right")
        ax1.grid(True, alpha=0.4)

        ax2.plot(t, z - z_model, "k", linewidth=0.9)
        ax2.set_ylabel("dane - model")
        ax2.set_xlabel("t [s]")
        ax2.set_xlim(float(t[0]), t_lim)
        ax2.grid(True, alpha=0.4)

        fig.tight_layout()
        if out_path is not None:
            fig.savefig(out_path, dpi=130)
            plt.close(fig)
        else:
            plt.show()
