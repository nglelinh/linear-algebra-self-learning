---
layout: post
title: "Working with Matrices on a Computer"
chapter: '00'
order: 3
lang: en
categories:
- chapter00
lesson_type: optional
excerpt: "Use NumPy and SymPy to check hand computations; tell exact arithmetic from floating-point approximation."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- create vectors and matrices and do basic operations with NumPy and SymPy;
- use SymPy to check a hand computation (Gaussian elimination, inverse, determinant) with exact fractions;
- explain why `0.1 + 0.2 == 0.3` returns `False` and how to compare floating-point numbers correctly.

</div>

## A motivating example

Open Python and type:

```python
>>> 0.1 + 0.2 == 0.3
False
>>> 0.1 + 0.2
0.30000000000000004
```

The computer is not wrong: it stores real numbers in binary with 53 bits, and $0.1$ has no exact binary representation, just as $1/3$ has no finite decimal expansion. In matrix computations these tiny errors can accumulate. This lesson introduces two tools, NumPy (fast, approximate) and SymPy (slower, exact), and when to use which.

## Installation

Both libraries install with `pip`:

```bash
python3 -m venv la-venv
source la-venv/bin/activate
pip install numpy sympy
```

Jupyter or Google Colab (which ship with both libraries) work too if you prefer not to install anything.

## NumPy: approximate and fast

```python
import numpy as np

A = np.array([[2, 1], [1, 3]])
b = np.array([3, 5])

A @ b               # matrix-vector product: array([11, 18])
A.T                 # transpose
np.linalg.det(A)    # determinant: 5.000000000000001
np.linalg.inv(A)    # inverse (floating point)
np.linalg.solve(A, b)   # solution of Ax = b: array([0.8, 1.4])
```

Note: matrix multiplication is `@`, while `*` multiplies *entrywise*. The determinant comes out as `5.000000000000001`, not `5`: NumPy computes it through an LU factorization in floating point (Chapter 03).

<div class="textbook-definition" markdown="1">
**Definition 1 (Floating-point number).** A double-precision *floating-point number* (type `float64`) has the form $\pm m \cdot 2^e$ with $m$ having 53 binary digits. Rounding a real number to `float64` has relative error at most $\varepsilon = 2^{-53} \approx 1.1 \times 10^{-16}$, called the *unit roundoff*.
</div>

Practical consequence: **do not compare two floats with `==`**. Check that the difference is small instead:

```python
np.isclose(0.1 + 0.2, 0.3)          # True
np.allclose(A @ np.linalg.inv(A), np.eye(2))   # True
```

## SymPy: exact and symbolic

```python
from sympy import Matrix, Rational, symbols

A = Matrix([[2, 1], [1, 3]])
A.det()         # 5
A.inv()         # Matrix([[3/5, -1/5], [-1/5, 2/5]])
A.rref()        # (Matrix([[1, 0], [0, 1]]), (0, 1))
A.nullspace()   # [] (the kernel is only the zero vector)

Rational(1, 10) + Rational(2, 10) == Rational(3, 10)   # True
```

SymPy stores rationals as fractions, so Gaussian elimination is exact. It also computes with variables:

```python
t = symbols('t')
M = Matrix([[1, t], [t, 1]])
M.det()         # 1 - t**2
```

So $M$ is singular exactly when $t = \pm 1$.

<div class="textbook-example" markdown="1">
**Example 1 (checking an elimination).** Suppose that by hand we reduced

$$
B = \begin{bmatrix} 1 & 2 & 0 & 1 \\ 2 & 4 & 1 & 3 \\ 3 & 6 & 1 & 4 \end{bmatrix}
$$

to reduced row echelon form and found pivots in columns 1 and 3. Check with SymPy:

```python
B = Matrix([[1, 2, 0, 1], [2, 4, 1, 3], [3, 6, 1, 4]])
R, pivots = B.rref()
# R = Matrix([[1, 2, 0, 1], [0, 0, 1, 1], [0, 0, 0, 0]]), pivots = (0, 2)
```

SymPy numbers columns from $0$, so `(0, 2)` means columns 1 and 3. The rank is 2, matching the hand computation.
</div>

## Which tool when

- **SymPy** for small matrices with integer or fraction entries when you need exact answers: checking exercises, finding a basis of a kernel, determinants with parameters.
- **NumPy** for large matrices or measured data (which already carries errors): least squares (Chapter 08), eigenvalues of large matrices (Chapter 09), SVD and PCA (Chapter 11).

One phenomenon to know: in floating point, "rank" is no longer clear-cut. A matrix that is singular in theory may give determinant $10^{-17}$ instead of $0$. The right fix uses singular values (Chapter 11) with a tolerance, as `np.linalg.matrix_rank` does.

## Application: checking your own work

Every exercise in the course can be checked with a few lines of SymPy. A good habit: solve by hand first, then check by machine; if they disagree, find the wrong step instead of copying the machine's answer. With NumPy, check a solution $x$ of $Ax = b$ with `np.allclose(A @ x, b)`.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter00/may_tinh_ma_tran.html?lang=en" title="Interactive: run NumPy and SymPy in the browser" description="Edit and run Python code to compare NumPy's approximate results with SymPy's exact ones." height="760px" %}

## Exercises

**Exercise 1 (programming).** Compare `0.1 + 0.2 == 0.3` in NumPy (`np.float64(0.1) + np.float64(0.2) == np.float64(0.3)`) with `Rational(1,10) + Rational(2,10) == Rational(3,10)` in SymPy. Explain the results.

<details>
<summary>Answer</summary>

NumPy gives `False` because $0.1$, $0.2$, $0.3$ are all rounded when stored in binary, and the rounded sum differs from the rounded $0.3$ in the last bit. SymPy gives `True` because it stores the fractions $1/10$, $2/10$, $3/10$ exactly.

</details>

**Exercise 2 (programming).** Use SymPy to invert $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ and check by hand.

<details>
<summary>Answer</summary>

`Matrix([[1, 2], [3, 4]]).inv()` gives $\begin{bmatrix} -2 & 1 \\ 3/2 & -1/2 \end{bmatrix}$. By the formula $\frac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$ with $ad - bc = -2$, the results agree.

</details>

**Exercise 3 (programming).** The Hilbert matrix $H_n$ has entries $1/(i + j - 1)$. For $n = 12$, compute `np.linalg.inv(H) @ H` with NumPy and compare with the identity. Redo it with SymPy (`sympy.hilbert(12)`). Comment.

<details>
<summary>Answer</summary>

With NumPy the result is visibly far from the identity (errors of order $10^{-2}$ or larger) because $H_{12}$ has condition number about $10^{16}$ (Chapter 11): rounding errors are amplified about $10^{16}$ times. SymPy works with fractions and returns exactly the identity.

</details>

**Exercise 4.** Use SymPy to find the values of $t$ for which $\begin{bmatrix} 1 & 1 & 1 \\ 1 & t & 1 \\ 1 & 1 & t \end{bmatrix}$ is singular.

<details>
<summary>Answer</summary>

The determinant is $(t - 1)^2$, so the matrix is singular exactly when $t = 1$.

</details>

## Chapter 0 Problem Set (10 Problems)

1. Show that $f: \mathbb{R} \to \mathbb{R}$, $f(x) = x^3$, is bijective and find $f^{-1}$.
2. For $f(x) = x^2$ on $\mathbb{R}$, find the preimage $f^{-1}([1, 4])$.
3. Write $z = 1 - i\sqrt{3}$ in polar (trigonometric) form.
4. Compute $(1 + i)^{10}$ using De Moivre's theorem.
5. Solve $z^3 = 8$ in $\mathbb{C}$.
6. Compute $(2 + 3i)(4 - i)$ and its modulus.
7. If $A$ is $3\times 4$ and $B$ is $4\times 2$, what is the shape of $AB$ and how many scalar multiplications does it take?
8. In NumPy, if `A` has shape `(100, 50)` and `x` has shape `(50,)`, what are the shapes of `A @ x` and `x.T @ A.T`?
9. Why does floating-point arithmetic give $(10^{16} + 1) - 10^{16} = 0$?
10. Verify distributivity for $z_1 = 1+i$, $z_2 = 2$, $z_3 = -i$.

<details markdown="1">
<summary>Answers & Hints (Chapter 0)</summary>

1. Strictly increasing and unbounded; $f^{-1}(y) = \sqrt[3]{y}$.
2. $[-2, -1] \cup [1, 2]$.
3. $2(\cos(-\pi/3) + i\sin(-\pi/3))$.
4. $32i$.
5. $2, -1 \pm i\sqrt{3}$.
6. $11 + 10i$, modulus $\sqrt{221}$.
7. $3\times 2$; $24$ multiplications.
8. Both `(100,)`.
9. IEEE-754 double precision has 53 mantissa bits ($\approx 16$ decimal digits), absorbing $1$.
10. Both sides equal $3 + i$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- NumPy computes fast in floating point (`float64`, relative error about $10^{-16}$); use `@` for matrix products and `np.isclose`/`np.allclose` for comparisons.
- SymPy computes exactly with fractions and symbols: `Matrix`, `rref`, `inv`, `det`, `nullspace`.
- Solve by hand first, check by machine after; small matrices with SymPy, large data with NumPy.
</div>
