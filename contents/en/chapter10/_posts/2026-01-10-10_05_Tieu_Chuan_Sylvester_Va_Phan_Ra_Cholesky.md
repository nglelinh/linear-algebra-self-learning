---
layout: post
title: "Sylvester's Criterion and the Cholesky Factorization"
chapter: '10'
order: 5
lang: en
categories:
- chapter10
lesson_type: required
excerpt: "Test positive definiteness with leading principal minors; factor A = LLᵀ with L lower triangular, and use it to sample multivariate Gaussians."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- test positive definiteness with Sylvester's criterion (positive leading principal minors);
- compute the Cholesky factorization $A = LL^T$ of a positive definite matrix;
- use the Cholesky factorization to solve systems and to sample multivariate Gaussians with a given covariance.

</div>

## A motivating example

Finding the eigenvalues of a $3 \times 3$ matrix to test positive definiteness is laborious: it means solving a cubic. For

$$
A = \begin{bmatrix} 4 & 2 & 2 \\ 2 & 5 & 3 \\ 2 & 3 & 6 \end{bmatrix},
$$

is there a faster way? Yes: three small determinants, or a single pass of Gaussian elimination.

## Sylvester's criterion

Let $A_k$ be the upper-left $k \times k$ submatrix of $A$, and $D_k = \det A_k$ its $k$-th **leading principal minor**.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Sylvester).** A symmetric $n \times n$ matrix $A$ is positive definite if and only if $D_1 > 0, D_2 > 0, \dots, D_n > 0$.
</div>

<div class="textbook-proof" markdown="1">
**Proof sketch.** "Only if": for $x = (x_1, \dots, x_k, 0, \dots, 0)$, $x^TAx$ is exactly the quadratic form of $A_k$, so $A_k$ is positive definite and $D_k$ is the product of its positive eigenvalues.

"If": when every $D_k > 0$, Gaussian elimination needs no row swaps and the pivots are $d_1 = D_1$, $d_k = D_k/D_{k-1} > 0$ (elimination does not change the leading principal minors). Then $A = LDL^T$ with $L$ unit lower triangular and $D = \operatorname{diag}(d_k)$, so $x^TAx = \sum d_k(L^Tx)_k^2 > 0$ for $x \neq 0$.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** For $A$ in the motivating example: $D_1 = 4$, $D_2 = 4 \cdot 5 - 2 \cdot 2 = 16$, $D_3 = \det A = 64$. All three are positive, so $A$ is positive definite.
</div>

**Warning.** The analogous test does **not** work for semidefiniteness: $\begin{bmatrix} 0 & 0 \\ 0 & -1 \end{bmatrix}$ has $D_1 = D_2 = 0$ but is not positive semidefinite. For semidefiniteness you must check all principal minors (not just the leading ones). For negative definiteness: $A$ is negative definite $\iff$ $(-1)^kD_k > 0$ for every $k$.

## The Cholesky factorization

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Cholesky).** A symmetric matrix $A$ is positive definite if and only if $A = LL^T$ with $L$ lower triangular with positive diagonal. This $L$ is unique.
</div>

From the proof of Sylvester's criterion: $A = LDL^T = (LD^{1/2})(LD^{1/2})^T$. In practice, compute $L$ column by column by matching entries of $A = LL^T$:

$$
\ell_{jj} = \sqrt{a_{jj} - \textstyle\sum_{k < j}\ell_{jk}^2}, \qquad \ell_{ij} = \frac{1}{\ell_{jj}}\Big(a_{ij} - \textstyle\sum_{k < j}\ell_{ik}\ell_{jk}\Big)\quad (i > j).
$$

If at some step the quantity under the square root is not positive, the matrix is not positive definite: the Cholesky algorithm is also the cheapest positive-definiteness **test** on a computer.

<div class="textbook-example" markdown="1">
**Example 2.** For $A$ in the motivating example:

- column 1: $\ell_{11} = \sqrt4 = 2$, $\ell_{21} = 2/2 = 1$, $\ell_{31} = 2/2 = 1$;
- column 2: $\ell_{22} = \sqrt{5 - 1} = 2$, $\ell_{32} = (3 - 1 \cdot 1)/2 = 1$;
- column 3: $\ell_{33} = \sqrt{6 - 1 - 1} = 2$.

$$
L = \begin{bmatrix} 2 & 0 & 0 \\ 1 & 2 & 0 \\ 1 & 1 & 2 \end{bmatrix}, \qquad LL^T = \begin{bmatrix} 4 & 2 & 2 \\ 2 & 5 & 3 \\ 2 & 3 & 6 \end{bmatrix}.
$$

Note that $D_3 = (\det L)^2 = 8^2 = 64$, matching Example 1.
</div>

To solve $Ax = b$: solve $Ly = b$ (forward substitution), then $L^Tx = y$ (back substitution). The cost is about $n^3/3$ operations, half that of LU, and it is numerically stable without row swaps.

## Application: sampling multivariate Gaussians

Suppose we want random vectors $x \in \mathbb{R}^n$ that are normally distributed with a given mean $\mu$ and (positive definite) covariance $\Sigma$. A computer easily generates $z$ made of $n$ independent standard normals, with $\operatorname{Cov}(z) = I$. With $\Sigma = LL^T$, set

$$
x = \mu + Lz, \qquad \operatorname{Cov}(x) = L\operatorname{Cov}(z)L^T = LL^T = \Sigma.
$$

This is how `numpy.random.multivariate_normal` and Monte Carlo simulation libraries (finance, Gaussian processes) work.

```python
import numpy as np
Sigma = np.array([[4., 2., 2.], [2., 5., 3.], [2., 3., 6.]])
L = np.linalg.cholesky(Sigma)          # lower triangular
z = np.random.default_rng(0).standard_normal((3, 100_000))
x = L @ z
print(np.cov(x).round(1))              # approximately Sigma
```

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter10/dang_toan_phuong.html?mode=sylv&lang=en" title="Interactive: Sylvester criterion and Cholesky" description="Check leading minors and compute L with A = LLᵀ." height="640px" %}

## Exercises

**Exercise 1.** Use Sylvester's criterion to check that $\begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix}$ is positive definite.

<details>
<summary>Answer</summary>

$D_1 = 2$, $D_2 = 3$, $D_3 = 2 \cdot 3 - (-1)(-2) = 4$. All positive, so it is positive definite.

</details>

**Exercise 2.** Is $\begin{bmatrix} 1 & 2 & 0 \\ 2 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$ positive definite?

<details>
<summary>Answer</summary>

$D_1 = 1 > 0$ but $D_2 = 1 - 4 = -3 < 0$: not positive definite (in fact indefinite, with eigenvalues $3, -1, 1$).

</details>

**Exercise 3.** Compute the Cholesky factorization of $\begin{bmatrix} 4 & 2 \\ 2 & 5 \end{bmatrix}$ and use it to solve $Ax = (2, 7)$.

<details>
<summary>Answer</summary>

$L = \begin{bmatrix} 2 & 0 \\ 1 & 2 \end{bmatrix}$. $Ly = (2, 7)$ gives $y = (1, 3)$; $L^Tx = y$ gives $x_2 = \tfrac32$, $x_1 = \tfrac{1 - 3/2}{2} = -\tfrac14$. Check: $4(-\tfrac14) + 2 \cdot \tfrac32 = 2$, $2(-\tfrac14) + 5 \cdot \tfrac32 = 7$.

</details>

**Exercise 4.** Find all $a$ for which $\begin{bmatrix} a & 1 & 1 \\ 1 & a & 1 \\ 1 & 1 & a \end{bmatrix}$ is positive definite.

<details>
<summary>Answer</summary>

$D_1 = a > 0$, $D_2 = a^2 - 1 > 0$, $D_3 = (a - 1)^2(a + 2) > 0$. Together: $a > 1$. (Alternatively: the eigenvalues are $a + 2$, $a - 1$, $a - 1$.)

</details>

**Exercise 5 (programming).** Generate $10^5$ two-dimensional Gaussian samples with $\mu = (1, -1)$, $\Sigma = \begin{bmatrix} 4 & 2 \\ 2 & 5 \end{bmatrix}$ and check the sample mean and covariance.

<details>
<summary>Answer</summary>

With $L$ from Exercise 3: `x = mu[:, None] + L @ z`, where `z` is a $2 \times 10^5$ array of standard normals. `x.mean(axis=1)` is close to $(1, -1)$ and `np.cov(x)` is close to $\Sigma$ (errors of about $0.02$).

</details>

**Exercise 6.** Use Sylvester's criterion to check whether $A = \begin{bmatrix} 3 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 1 & 3 \end{bmatrix}$ is positive definite.

<details markdown="1">
<summary>Answer</summary>

The leading principal minors are $D_1 = 3 > 0$, $D_2 = 9 - 1 = 8 > 0$, and $D_3 = 3 \cdot 8 - 1 \cdot 3 = 21 > 0$. All three are positive, so $A$ is positive definite.

</details>

**Exercise 7.** Compute the Cholesky factorization $A = LL^T$ of $A = \begin{bmatrix} 9 & 6 & -3 \\ 6 & 5 & -4 \\ -3 & -4 & 14 \end{bmatrix}$.

<details markdown="1">
<summary>Answer</summary>

- Column 1: $l_{11} = \sqrt{9} = 3$, $l_{21} = 6/3 = 2$, $l_{31} = -3/3 = -1$.
- Column 2: $l_{22} = \sqrt{5 - 2^2} = 1$, $l_{32} = (-4 - 2(-1))/1 = -2$.
- Column 3: $l_{33} = \sqrt{14 - (-1)^2 - (-2)^2} = \sqrt{9} = 3$.
Thus $L = \begin{bmatrix} 3 & 0 & 0 \\ 2 & 1 & 0 \\ -1 & -2 & 3 \end{bmatrix}$.

</details>

**Exercise 8.** Use the Cholesky factorization from Exercise 7 to solve $Ax = \begin{bmatrix} 18 \\ 12 \\ 3 \end{bmatrix}$.

<details markdown="1">
<summary>Answer</summary>

Forward substitution $Ly = (18, 12, 3)^T$: $3y_1 = 18 \implies y_1 = 6$; $2(6) + y_2 = 12 \implies y_2 = 0$; $-6 - 2(0) + 3y_3 = 3 \implies y_3 = 3$.
Back substitution $L^T x = (6, 0, 3)^T$: $3x_3 = 3 \implies x_3 = 1$; $x_2 - 2(1) = 0 \implies x_2 = 2$; $3x_1 + 2(2) - 1 = 6 \implies x_1 = 1$. Hence $x = (1, 2, 1)^T$.

</details>

**Exercise 9.** Use Sylvester's criterion to find all real values of $a$ for which $A = \begin{bmatrix} 1 & 2 & 0 \\ 2 & a & 1 \\ 0 & 1 & 1 \end{bmatrix}$ is positive definite.

<details markdown="1">
<summary>Answer</summary>

$D_1 = 1 > 0$; $D_2 = a - 4 > 0 \iff a > 4$; $D_3 = \det A = 1(a - 1) - 2(2) = a - 5 > 0 \iff a > 5$. Combining these gives $a > 5$.

</details>

**Exercise 10.** Give an example of a $2 \times 2$ symmetric matrix with $D_1 \ge 0$ and $D_2 \ge 0$ (even $D_1 = D_2 = 0$) that is **not** positive semidefinite. Explain why Sylvester's criterion requires strict inequalities $> 0$.

<details markdown="1">
<summary>Answer</summary>

Take $A = \begin{bmatrix} 0 & 0 \\ 0 & -1 \end{bmatrix}$. Here $D_1 = 0 \ge 0$ and $D_2 = \det A = 0 \ge 0$, yet $e_2^T A e_2 = -1 < 0$, so $A$ is not positive semidefinite. When a leading minor vanishes, Cholesky elimination breaks down and the remaining trailing entries are no longer controlled by the leading minors alone (positive semidefiniteness requires *all* principal minors $\ge 0$).

</details>

**Exercise 11 (advanced).** Let $A = LL^T$ be the Cholesky factorization of a symmetric positive definite matrix $A$. Prove that $\det A = \prod_{i=1}^n l_{ii}^2$ and $\operatorname{tr} A = \sum_{i \ge j} l_{ij}^2$.

<details markdown="1">
<summary>Answer</summary>

Since $L$ is lower triangular, $\det L = \prod_{i=1}^n l_{ii}$, so $\det A = (\det L)(\det L^T) = \prod_{i=1}^n l_{ii}^2$. Moreover, the $i$-th diagonal entry of $A = LL^T$ is $(LL^T)_{ii} = \sum_{j=1}^i l_{ij}^2$, hence $\operatorname{tr} A = \sum_{i=1}^n \sum_{j=1}^i l_{ij}^2 = \sum_{i \ge j} l_{ij}^2$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Sylvester: symmetric $A$ is positive definite $\iff$ every leading principal minor $D_k > 0$; this does not directly extend to semidefiniteness.
- Cholesky: $A$ is positive definite $\iff A = LL^T$ with $L$ lower triangular with positive diagonal.
- The Cholesky algorithm both factors and tests positive definiteness; it solves systems at half the cost of LU.
- Gaussian sampling: $x = \mu + Lz$ has covariance $LL^T = \Sigma$.
</div>
