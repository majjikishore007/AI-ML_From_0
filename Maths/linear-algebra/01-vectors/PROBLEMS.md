# M1 Pen & Paper: Vectors, Span, Basis

Do these **by hand in your notebook**. Draw on graph paper where asked.
Answers are at the bottom. Don't look until you've committed to an answer.

---

**1. Arithmetic + drawing.** Let **v** = (2, 1), **w** = (−1, 3).
Compute **v** + **w** and 3**v** − 2**w**. Draw both tip-to-tail on graph paper.

**2. Hitting a target.** Find scalars a, b with a**v** + b**w** = (4, 9).
Then draw the path: a copies of **v**, then b copies of **w**.

**3. Collapsed span.** What is the span of (1, 2) and (2, 4)? Describe it as an equation in x, y.
Is (3, 6) in the span? Is (3, 5)?

**4. Dependence in 3D.** Are **u₁** = (1, 0, 1), **u₂** = (0, 1, 1), **u₃** = (1, 1, 2) linearly independent?
If not, write the dependency, and find the equation of the plane they span.

**5. Length.** Find ‖(1, 2, 2)‖ and the unit vector in that direction.

**6. A different basis.** Using the basis **b₁** = (1, 1), **b₂** = (1, −1), find the coordinates of (5, 1).
Sketch the "tilted grid" made by **b₁**, **b₂** and locate the point on it.

**7. Concept (write 3–4 sentences).** Why is the span of two non-parallel vectors in ℝ³ always a
plane *through the origin*, and never a plane that misses the origin?

**8. Concept.** Can 3 vectors in ℝ² be linearly independent? Argue why or why not, without formulas.

**9. Strang Problem Set 1.2.** Pick 8 problems. Mix computing and "describe geometrically" ones.

---

**Verify step:** once your `linalg/vector.py` tests pass, check answers 1, 2, 5, 6 with your own
code, then with NumPy (`np.linalg.solve`).

---
---
---

<details>
<summary>Answers (click only after attempting)</summary>

1. (1, 4) and (8, −3)
2. a = 3, b = 2 (check: (6−2, 3+6) = (4, 9))
3. The line y = 2x. (3, 6) yes; (3, 5) no.
4. Dependent: **u₃** = **u₁** + **u₂**. Plane: z = x + y (normal **u₁** × **u₂** = (−1, −1, 1)).
5. 3; (1/3, 2/3, 2/3)
6. (3, 2): 3·(1,1) + 2·(1,−1) = (5, 1)
7. Hint: the combination with a = b = 0 is always in the span.
8. No: two independent vectors already span all of ℝ², so the third is a combination of them.

</details>
