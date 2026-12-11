# Linear Algebra for ML: Hands-On Plan

**Goal:** understand linear algebra well enough to *derive* it on paper and *build* it in code,
then use it for real ML pieces (regression, embeddings search, PageRank, PCA, SVD compression).

**Pace:** 8 modules, about 1 week each at ~1–1.5 hrs/day. Go slower if a module needs it.
The goal is to understand each idea, not to finish on schedule.

---

## The loop for every module (do it in this order)

| Step | What | Time | Why |
|---|---|---|---|
| 1. **Watch** | 3Blue1Brown episode(s), no notes the first time | 15–20 min | Picture first |
| 2. **Read** | Strang sections (main text) + MML book sections | 30–45 min | Precise definitions and notation |
| 3. **Pen** | `PROBLEMS.md` in the module + Strang problem set, **by hand in your notebook** | 45–60 min | Builds fluency you can't get from code |
| 4. **Build** | Implement the idea in `linalg/` (pure Python, **no NumPy**) and make the tests pass | 45–60 min | If you can code it, you understand the algorithm |
| 5. **Verify** | Check your pen answers with your own code, then with NumPy | 10 min | Closes the loop: paper ↔ code |
| 6. **Apply** | Small ML-flavoured lab/project (uses NumPy + matplotlib) | weekend | Shows why it matters for ML |
| 7. **Explain** | Write 5–10 lines in `JOURNAL.md` as if teaching a friend | 10 min | Shows gaps in your understanding |

**Rule:** do not write code for a concept until you've done at least 3 pen problems on it.

Books in the parent folder:
- **Strang**: *Linear Algebra and Its Applications*, 4th ed. Read the main text and do the "Problem Set" at the end of each section.
- **MML**: *Mathematics for Machine Learning* (Deisenroth, Faisal, Ong). Read it after Strang; it uses ML notation.

---

## Modules

### M1: Vectors, linear combinations, span, basis → [`01-vectors/`](01-vectors/)
- **Watch:** 3B1B Ch 1 *Vectors*, Ch 2 *Linear combinations, span, and basis vectors*
- **Read:** Strang 1.1–1.2 · MML 2.1, skim 2.4–2.6
- **Pen:** `01-vectors/PROBLEMS.md` + Strang Problem Set 1.2 (pick 8)
- **Build:** `linalg/vector.py`: add, scale, dot, norm, linear combination, solve 2D combination
- **Apply:** `01-vectors/lab_span.py`: see a span as a filled plane vs a collapsed line

### M2: Linear transformations & matrix multiplication
- **Watch:** 3B1B Ch 3, 4, 5
- **Read:** Strang 1.4 · MML 2.2, 2.7
- **Pen:** For rotation-by-90°, shear, and reflection: write the matrix by tracking where î and ĵ land. Compose two of them both ways (AB vs BA) and show they differ.
- **Build:** `linalg/matrix.py`: Matrix class, transpose, mat-vec, mat-mat (implement mat-mat as "apply B, then A" column by column)
- **Apply:** Transformation visualiser: warp a grid + unit square with any 2×2 matrix (matplotlib). Animate `I → A`.

### M3: Solving Ax = b: Gaussian elimination, LU, inverses
- **Watch:** 3B1B Ch 7 *Inverse matrices, column space and null space*
- **Read:** Strang 1.3, 1.5, 1.6 · MML 2.3
- **Pen:** Eliminate 3×3 systems by hand (Strang PS 1.3, 1.5); find one inverse by Gauss-Jordan; one system with no solution and one with infinitely many.
- **Build:** `gaussian_elimination` with partial pivoting, `lu_decompose`, `solve`, `inverse`
- **Apply:** Compare your `solve` with `np.linalg.solve` on random 100×100 systems (accuracy and speed). Show why pivoting matters on `[[1e-20, 1],[1, 1]]`.

### M4: Determinants
- **Watch:** 3B1B Ch 6 *The determinant*, Ch 12 *Cramer's rule*
- **Read:** Strang 4.1–4.3 · MML 4.1
- **Pen:** 2×2 det as signed area (draw it); 3×3 by cofactors AND by elimination; prove det(AB)=det(A)det(B) for 2×2 by brute force.
- **Build:** `det` via your LU (product of pivots × sign of row swaps); compare with cofactor version (and notice it's O(n!))
- **Apply:** Plot how a matrix scales the area of a polygon; show det < 0 flips orientation.

### M5: Vector spaces, rank, the four fundamental subspaces
- **Watch:** 3B1B Ch 7 (again), Ch 8 *Nonsquare matrices*, Ch 16 *Abstract vector spaces*
- **Read:** Strang 2.1–2.4, 2.6 · MML 2.4–2.6
- **Pen:** Reduce matrices to RREF; find bases for column space, null space, row space, left null space; check rank + nullity = n.
- **Build:** `rref`, `rank`, `null_space_basis`
- **Apply:** **Redundant feature detector**: build a small tabular dataset where one column = 2·colA − colB; use rank / null space to find the dependency automatically. (This is multicollinearity in regression.)

### M6: Dot products, orthogonality, projections, least squares
- **Watch:** 3B1B Ch 9 *Dot products and duality*, Ch 10–11 *Cross products*
- **Read:** Strang 3.1–3.4 · MML 3.1–3.8, then Ch 9 (Linear Regression) up to 9.2
- **Pen:** Project a vector onto a line and onto a plane; derive the normal equations AᵀAx̂ = Aᵀb from "error ⟂ column space"; run Gram-Schmidt on 3 vectors by hand.
- **Build:** `project`, `gram_schmidt`, `qr`, `least_squares`
- **Apply (2 projects):**
  1. **Linear regression from scratch** via normal equations on a real dataset (e.g. house prices); compare with scikit-learn.
  2. **Mini embedding search**: cosine similarity top-k over sentence embeddings. This is the core operation in vector DBs / RAG.

### M7: Change of basis, eigenvalues & eigenvectors, diagonalization
- **Watch:** 3B1B Ch 13 *Change of basis*, Ch 14 *Eigenvectors and eigenvalues*, Ch 15 *A quick trick for computing eigenvalues*
- **Read:** Strang 5.1–5.3, 5.6 · MML 4.2, 4.4
- **Pen:** Eigenvalues/vectors of 2×2 and 3×3 by characteristic polynomial; diagonalize A and compute A¹⁰ by hand; derive closed-form Fibonacci.
- **Build:** `power_iteration`, `eig_2x2` (closed form), `matrix_power` via diagonalization
- **Apply:** **PageRank** from scratch on a small web graph (Markov matrix → dominant eigenvector). Compare with `networkx.pagerank`.

### M8: Symmetric matrices, positive definiteness, SVD, PCA
- **Watch:** no 3B1B episode. Use Strang's MIT 18.06 lectures on SVD (Lecture 29) and positive definite matrices (Lecture 27).
- **Read:** Strang 6.1–6.3 · MML 4.3, 4.5–4.6, Ch 10 (PCA)
- **Pen:** Test positive definiteness 3 ways; compute SVD of a 2×2 by hand via AᵀA; derive PCA as "maximise variance of projection" ⇒ eigenvectors of covariance.
- **Build:** `svd` via eigendecomposition of AᵀA (using your power iteration + deflation), `pca`
- **Apply (2 projects):**
  1. **Image compression with SVD**: keep top-k singular values; plot quality vs k.
  2. **PCA from scratch** on sklearn's digits dataset → 2D scatter; compare with `sklearn.decomposition.PCA`.

### Capstone
Your `linalg/` package is now a small NumPy-like library you wrote yourself. Write a short
README for it, benchmark it against NumPy, and write up one thing you understand now that you
didn't before. Then move on to **multivariable calculus** (gradients → backprop).

---

## Progress tracker

| Module | Watch | Read | Pen | Build (tests pass) | Apply | Journal |
|---|---|---|---|---|---|---|
| M1 Vectors | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ |
| M2 Transformations | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ |
| M3 Ax = b | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ |
| M4 Determinants | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ |
| M5 Subspaces & rank | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ |
| M6 Orthogonality & LS | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ |
| M7 Eigen | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ |
| M8 SVD & PCA | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ |

## Setup (once)

```bash
cd ~/AI-ML
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cd linear-algebra && pytest            # runs tests for your linalg/ library
```
