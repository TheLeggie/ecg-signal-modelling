import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt


def ecg_ode(t, state, fh, fr, A, a, b, theta_i):
    """Prawa strona ukladu rownan rozniczkowych (1) generujacego sygnal EKG."""
    x, y, z = state

    # Kat w ukladzie (x, y) — odpowiednik matlabowego atan2(y, x)
    theta = np.arctan2(y, x)
    xi = theta - theta_i

    dx = -2.0 * np.pi * fh * y
    dy = 2.0 * np.pi * fh * x
    dz = A * np.sin(2.0 * np.pi * fr * t) - np.sum(
        a * xi * np.exp(-(xi**2) / (2.0 * b**2))
    )

    return [dx, dy, dz]


def ecg_reconstructor():
    """Rozwiazuje uklad ODE metoda RK45 (odpowiednik ode45 w MATLAB-ie)."""
    # Parametry z zadania (uwaga: A = 5e-5, z0 = -2e-4)
    fh = 1.2
    fr = 0.25
    A = 5e-5
    z0 = -2e-4

    a = np.array([0.01, -0.08, 0.75, -0.11, 0.01])
    b = np.array([0.25, 0.1, 0.1, 0.1, 0.4])
    theta_i = np.array([-0.33, -0.08, 0.0, 0.08, 0.55]) * np.pi

    # Warunki poczatkowe: x(0) = -1, y(0) = 0, z(0) = z0
    y0 = [-1.0, 0.0, z0]

    t_end = 5.0
    points = 500
    # Siatka czasu do ewaluacji rozwiazania (odpowiednik 0:1/fs:t_end)
    t_eval = np.linspace(0.0, t_end, int(t_end * points) + 1)

    # Calkowanie metoda Rungego-Kutty 4/5 stopnia (ode45 -> method='RK45')
    sol = solve_ivp(
        ecg_ode,
        t_span=(0.0, t_end),
        y0=y0,
        method="RK45",
        t_eval=t_eval,
        args=(fh, fr, A, a, b, theta_i),
        rtol=1e-6,
        atol=1e-9,
        max_step=0.01,
    )

    if not sol.success:
        raise RuntimeError(f"Calkowanie nie powiodlo sie: {sol.message}")

    # W SciPy sol.y ma zmienne w wierszach (w MATLAB-ie w kolumnach)
    t = sol.t
    x, y, z = sol.y
    return t, x, y, z


def plot_ecg(t, z):
    """Rysuje zrekonstruowany sygnal EKG w stylu wykresu MATLAB-owego."""
    plt.figure(figsize=(10, 4))
    plt.plot(t, z, color="#0072BD", linewidth=1.3, label="z(t)")
    plt.title("Syntetyczny sygnal EKG (RK45)")
    plt.xlabel("Czas t [s]")
    plt.ylabel("Amplituda z(t)")
    plt.grid(True, linestyle="--", alpha=0.4)
    plt.legend(loc="upper right")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    t, x, y, z = ecg_reconstructor()
    plot_ecg(t, z)
