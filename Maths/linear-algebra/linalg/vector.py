"""M1: A vector type written from scratch. No NumPy allowed in this package.

Fill in every `raise NotImplementedError`. Run `pytest` from linear-algebra/ until green.
Tip: write each function on paper first: what's the formula? what's the loop?
"""

from __future__ import annotations

import math
from typing import Sequence


class Vector:
    def __init__(self, components: Sequence[float]):
        self.components = [float(c) for c in components]

    # --- basics (given) ---------------------------------------------------
    def __len__(self) -> int:
        return len(self.components)

    def __getitem__(self, i: int) -> float:
        return self.components[i]

    def __repr__(self) -> str:
        return f"Vector({self.components})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector) or len(self) != len(other):
            return False
        return all(math.isclose(a, b, abs_tol=1e-9) for a, b in zip(self, other))

    def _check_same_dim(self, other: Vector) -> None:
        if len(self) != len(other):
            raise ValueError(f"dimension mismatch: {len(self)} vs {len(other)}")

    # --- your job ----------------------------------------------------------
    def __add__(self, other: Vector) -> Vector:
        """Component-wise addition (tip-to-tail)."""
        raise NotImplementedError

    def __sub__(self, other: Vector) -> Vector:
        raise NotImplementedError

    def scale(self, c: float) -> Vector:
        """Stretch/squish/flip by scalar c."""
        raise NotImplementedError

    def __mul__(self, c: float) -> Vector:  # v * 3
        return self.scale(c)

    def __rmul__(self, c: float) -> Vector:  # 3 * v
        return self.scale(c)

    def dot(self, other: Vector) -> float:
        """Sum of products of components. (You'll *understand* it properly in M6.)"""
        raise NotImplementedError

    def norm(self) -> float:
        """Length: sqrt(v . v)."""
        raise NotImplementedError

    def normalize(self) -> Vector:
        """Unit vector in the same direction. Raise ValueError for the zero vector."""
        raise NotImplementedError


def linear_combination(coeffs: Sequence[float], vectors: Sequence[Vector]) -> Vector:
    """c1*v1 + c2*v2 + ... + cn*vn"""
    raise NotImplementedError


def are_collinear_2d(v: Vector, w: Vector) -> bool:
    """True if v and w (in R^2) lie on the same line through the origin,
    i.e. their span is a line (or a point), not the whole plane.
    Hint: v[0]*w[1] - v[1]*w[0]. What does it mean when this is 0? (Preview of M4!)
    """
    raise NotImplementedError


def solve_combination_2d(v: Vector, w: Vector, target: Vector) -> tuple[float, float]:
    """Find (a, b) with a*v + b*w == target, by elimination, the same way you did it on paper.
    Raise ValueError if v and w are collinear (no unique answer).
    """
    raise NotImplementedError
