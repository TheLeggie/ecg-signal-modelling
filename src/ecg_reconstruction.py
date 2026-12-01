import numpy as np
from scipy.integrate import cumulative_trapezoid, solve_ivp


DEFAULT_ECG_PARAMS = {
    "fh": 1.2,
    "fr": 0.25,
    "A": 5e-5,
    "z0": -2e-4,
    "a": np.array([0.01, -0.08, 0.75, -0.11, 0.01], dtype=float),
    "b": np.array([0.25, 0.10, 0.10, 0.10, 0.40], dtype=float),
    "th": np.pi * np.array([-0.33, -0.08, 0.0, 0.08, 0.55], dtype=float),
}


class ECGModel:
    """Model matematyczny sygnału EKG: układ ODE (1), generacja danych i baza MNK."""

    @staticmethod
    def ode(t, state, p):
        """Prawa strona układu równań różniczkowych (1) dla stanu [x, y, z]."""
        x, y, _ = state
        w = 2.0 * np.pi * p["fh"]
        xi = np.arctan2(y, x) - p["th"]
        dz = p["A"] * np.sin(2.0 * np.pi * p["fr"] * t) - np.sum(
            p["a"] * xi * np.exp(-(xi**2) / (2.0 * p["b"] ** 2))
        )
        return [-w * y, w * x, dz]

    @classmethod
    def generate(cls, p, t, tol=2137e-11):
        """Generuje przebieg z(t) metodą RK45 (odpowiednik ode45 z MATLAB-a)."""
        t = np.asarray(t, dtype=float)
        sol = solve_ivp(
            cls.ode,
            (float(t[0]), float(t[-1])),
            [-1.0, 0.0, float(p["z0"])],
            method="RK45",
            t_eval=t,
            args=(p,),
            rtol=tol,
            atol=tol / 100.0,
            max_step=float(t[1] - t[0]),
        )
        if not sol.success:
            raise RuntimeError(f"Całkowanie ODE nie powiodło się: {sol.message}")
        return sol.y[2]

    @classmethod
    def check_accuracy(cls, p, t):
        """Porównuje dokładność solvera dla rtol 1e-6 i 1e-8 względem 1e-11."""
        z1 = cls.generate(p, t, 1e-6)
        z2 = cls.generate(p, t, 1e-8)
        z3 = cls.generate(p, t, 1e-11)
        span = np.max(z3) - np.min(z3)

        print("Dokladnosc RK45 (wzgledem rtol = 1e-11):")
        for label, z_cmp in (("1e-6", z1), ("1e-8", z2)):
            diff = np.max(np.abs(z_cmp - z3))
            print(f"  rtol = {label}: max roznica {diff:.1e} ({100 * diff / span:.4f}% zakresu)")

    @staticmethod
    def add_noise(z, level, seed=0):
        """Dodaje szum gaussowski o odchyleniu równym ułamkowi zakresu sygnału."""
        rng = np.random.default_rng(seed)
        sigma = level * (np.max(z) - np.min(z))
        return z + sigma * rng.standard_normal(len(z))

    @staticmethod
    def basis_matrix(q, t):
        """Wyznacza macierz 7 przebiegów bazowych M = [1, oddech, P, Q, R, S, T]."""
        fh, fr = q[0], q[1]
        b, th = q[2:7], q[7:12]

        # 4x gęstsza siatka do całkowania, aby nie zgubić wąskiego załamka R
        tg = np.linspace(t[0], t[-1], 4 * (len(t) - 1) + 1)
        phase = np.arctan2(-np.sin(2.0 * np.pi * fh * tg), -np.cos(2.0 * np.pi * fh * tg))
        xi = phase[:, None] - th[None, :]
        integrand = -xi * np.exp(-(xi**2) / (2.0 * b[None, :] ** 2))
        waves = cumulative_trapezoid(integrand, tg, axis=0, initial=0.0)[::4, :]

        resp = (1.0 - np.cos(2.0 * np.pi * fr * t)) / (2.0 * np.pi * fr)
        return np.column_stack([np.ones_like(t), resp, waves])
