from pathlib import Path

import numpy as np

from ecg_reconstruction import DEFAULT_ECG_PARAMS, ECGModel
from estimation import ECGDataLoader, ECGEstimator


ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "matlab" / "MM1" / "Dane"
OUT_DIR = ROOT / "results" / "weryfikacja"


def run_synthetic_test():
    """Część 1 (jak w main.m): sygnał testowy z układu ODE + 5% szumu."""
    print("=== Część 1: sygnał testowy z układu równań ===")
    p = DEFAULT_ECG_PARAMS
    fs = 250.0
    t = np.arange(0.0, 30.0 + 1e-12, 1.0 / fs)

    ECGModel.check_accuracy(p, t)
    z = ECGModel.add_noise(ECGModel.generate(p, t), level=0.05, seed=0)

    start = ECGEstimator.initial_guess(t, z, fr_fixed=None)
    result = ECGEstimator.fit(t, z, start, fr_fixed=None, constrained=False)

    ECGEstimator.print_results(result, start, t, z, true_params=p)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    ECGEstimator.plot_fit(t, z, result, "Sygnal testowy, szum 5%", OUT_DIR / "dopasowanie_testowe.png")


def run_mitdb100_test():
    """Część 2 (jak w main.m): prawdziwe EKG (MIT-BIH, nagranie 100)."""
    print("\n=== Część 2: prawdziwe EKG (MIT-BIH 100) ===")
    loader = ECGDataLoader(DATA_DIR)
    t, z = loader.load_csv_fragment("mitdb_100_fragment.csv", before_r=0.22, from_r=2)

    start = ECGEstimator.initial_guess(t, z, fr_fixed=0.25)
    result = ECGEstimator.fit(t, z, start, fr_fixed=0.25, constrained=True)

    ECGEstimator.print_results(result, start, t, z)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    ECGEstimator.plot_fit(t, z, result, "MIT-BIH 100", OUT_DIR / "dopasowanie_mitdb100.png")


if __name__ == "__main__":
    run_synthetic_test()
    run_mitdb100_test()
