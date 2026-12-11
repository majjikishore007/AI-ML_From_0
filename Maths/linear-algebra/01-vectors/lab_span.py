"""M1 Apply: see what "span" means.

Plots thousands of random combinations a*v + b*w with a, b in [-2, 2].
- Independent v, w  -> the dots fill a 2D region (span = whole plane).
- Collinear v, w    -> the dots collapse onto a line (span = a line).

Run:  python 01-vectors/lab_span.py
Then experiment: change v and w, widen the coefficient range, try 3D (mpl 3D axes) with
the u1, u2, u3 from Problem 4 and watch everything land on the plane z = x + y.
"""

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(0)
coeffs = rng.uniform(-2, 2, size=(3000, 2))  # rows of (a, b)


def plot_span(ax, v, w, title):
    basis = np.array([v, w])          # 2x2, rows are v and w
    points = coeffs @ basis           # each row: a*v + b*w
    ax.scatter(points[:, 0], points[:, 1], s=2, alpha=0.4)
    for vec, color, name in [(v, "red", "v"), (w, "green", "w")]:
        ax.quiver(0, 0, *vec, angles="xy", scale_units="xy", scale=1, color=color, width=0.012)
        ax.annotate(name, vec, fontsize=12, color=color)
    ax.axhline(0, color="gray", lw=0.5)
    ax.axvline(0, color="gray", lw=0.5)
    ax.set_aspect("equal")
    ax.set_xlim(-10, 10)
    ax.set_ylim(-10, 10)
    ax.set_title(title)


fig, (left, right) = plt.subplots(1, 2, figsize=(12, 6))
plot_span(left, np.array([2, 1]), np.array([-1, 3]), "independent: span fills the plane")
plot_span(right, np.array([1, 2]), np.array([2, 4]), "collinear: span collapses to a line")
plt.tight_layout()
plt.show()
