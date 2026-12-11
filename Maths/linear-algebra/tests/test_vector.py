"""Tests for M1. Several reuse answers from 01-vectors/PROBLEMS.md so paper and code check each other."""

import math

import pytest

from linalg.vector import Vector, are_collinear_2d, linear_combination, solve_combination_2d

v = Vector([2, 1])
w = Vector([-1, 3])


def test_add_and_sub():
    assert v + w == Vector([1, 4])  # Problem 1
    assert v - w == Vector([3, -2])


def test_scale():
    assert 3 * v - 2 * w == Vector([8, -3])  # Problem 1
    assert v * 0 == Vector([0, 0])


def test_dimension_mismatch():
    with pytest.raises(ValueError):
        v + Vector([1, 2, 3])


def test_dot_and_norm():
    assert v.dot(w) == 1
    assert Vector([1, 2, 2]).norm() == 3  # Problem 5
    assert Vector([3, 4]).norm() == 5


def test_normalize():
    assert Vector([1, 2, 2]).normalize() == Vector([1 / 3, 2 / 3, 2 / 3])  # Problem 5
    assert math.isclose(Vector([7, -3, 2]).normalize().norm(), 1.0)
    with pytest.raises(ValueError):
        Vector([0, 0]).normalize()


def test_linear_combination():
    u1, u2, u3 = Vector([1, 0, 1]), Vector([0, 1, 1]), Vector([1, 1, 2])
    assert linear_combination([1, 1], [u1, u2]) == u3  # Problem 4
    assert linear_combination([1, 1, -1], [u1, u2, u3]) == Vector([0, 0, 0])


def test_collinear():
    assert are_collinear_2d(Vector([1, 2]), Vector([2, 4]))  # Problem 3
    assert not are_collinear_2d(v, w)


def test_solve_combination():
    a, b = solve_combination_2d(v, w, Vector([4, 9]))  # Problem 2
    assert math.isclose(a, 3) and math.isclose(b, 2)

    a, b = solve_combination_2d(Vector([1, 1]), Vector([1, -1]), Vector([5, 1]))  # Problem 6
    assert math.isclose(a, 3) and math.isclose(b, 2)

    with pytest.raises(ValueError):
        solve_combination_2d(Vector([1, 2]), Vector([2, 4]), Vector([3, 5]))
