---
layout: post
title: "Positive Definite Matrices"
chapter: '10'
order: 4
lang: en
categories:
- chapter10
lesson_type: required
excerpt: "A symmetric matrix is positive definite when xᵀAx > 0 for all x ≠ 0, equivalently all its eigenvalues are positive; positive definite, semidefinite and indefinite matrices."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- define positive definite, positive semidefinite, negative definite and indefinite matrices (quadratic forms);
- test positive definiteness with eigenvalues;
- prove that $A^TA$ is always positive semidefinite, and positive definite when the columns of $A$ are independent.

</div>

## 1. Opening Problem

The function $f(x, y) = 2x^2 - 2xy + 2y^2$ has a critical point at $(0, 0)$ (since $\nabla f(0, 0) = (0, 0)$). Is $(0, 0)$ a minimum, a maximum, or a saddle point? In one variable, we simply check the sign of the second derivative $f''(0)$. In several variables, the local shape is governed by the quadratic form $q(x) = x^TAx$ with $A = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$.

**Question:** What algebraic condition on a symmetric matrix $A$ guarantees that $x^TAx$ is strictly positive in every nonzero direction $x \neq 0$, and how can we test it without checking infinitely many vectors?

In the principal-axis coordinates (Lesson 10-03), $x^TAx = \sum \lambda_i y_i^2$. This weighted sum of squares shows that the sign of $q(x)$ is completely determined by the signs of the eigenvalues of $A$.

## 2. Intuition and Exploration

### Bowls, saddles, and troughs

For $n = 2$, the graph $z = x^TAx$ gives an immediate geometric picture of definiteness:

- **Upward bowl (positive definite):** moving away from $(0, 0)$ in any direction increases $z$ strictly ($x^TAx > 0$). Both principal axes curve upward ($\lambda_1, \lambda_2 > 0$).
- **Flat trough (positive semidefinite):** $z$ never goes negative ($x^TAx \ge 0$), yet there is a completely flat line along the bottom ($\lambda_2 = 0$).
- **Saddle (indefinite):** walking along one axis goes uphill ($\lambda_1 > 0$), while walking along the perpendicular axis goes downhill ($\lambda_2 < 0$).

Thanks to the principal axes theorem, we never have to test $x^TAx$ in every direction—checking the signs of the eigenvalues (or just $a_{11}$ and $\det A$ for $2 \times 2$ matrices) tells the whole story.

### Interactive: Classifying quadratic forms

{% include interactive-frame.html path="interactives/chapter10/dang_toan_phuong.html?mode=def&preset=saddle&lang=en" title="Interactive: Classifying quadratic forms" description="Bowl, saddle or trough: eigenvalue signs and the 3D surface." height="900px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Definiteness).** A symmetric matrix $A$ (or the quadratic form $q(x) = x^TAx$) is

- **positive definite** if $x^TAx > 0$ for all $x \neq 0$;
- **positive semidefinite** if $x^TAx \ge 0$ for all $x$;
- **negative definite** (resp. **negative semidefinite**) if $-A$ is positive definite (resp. positive semidefinite);
- **indefinite** if $x^TAx$ takes both positive and negative values.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (The eigenvalue test).** A symmetric matrix $A$ is positive definite if and only if all its eigenvalues are positive; positive semidefinite if and only if all its eigenvalues are nonnegative; indefinite if and only if it has both a positive and a negative eigenvalue.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** By the principal axes theorem (Lesson 10-03), with $y = Q^Tx$: $x^TAx = \sum\lambda_iy_i^2$, and $x \neq 0 \iff y \neq 0$. If every $\lambda_i > 0$, the sum is positive for $y \neq 0$. Conversely, taking $x = q_i$ (i.e. $y = e_i$) gives $q_i^TAq_i = \lambda_i$, so positive definiteness forces $\lambda_i > 0$. The other cases are similar.
</div>

For $2 \times 2$ matrices, use $\operatorname{tr} A = \lambda_1 + \lambda_2$ and $\det A = \lambda_1\lambda_2$: $A$ is positive definite if and only if $\det A > 0$ and $a_{11} > 0$ (together these force the eigenvalues to have the same sign and a positive sum, since $\operatorname{tr}A > 0$ when $a_{11} > 0$ and $a_{11}a_{22} > b^2 \ge 0$).

The most important source of positive (semi)definite matrices in linear algebra is the Gram matrix $A^TA$:

<div class="textbook-theorem" markdown="1">
**Theorem 2 (The Gram matrix $A^TA$).** For every $m \times n$ matrix $A$, $A^TA$ is positive semidefinite. It is positive definite if and only if the columns of $A$ are linearly independent.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $x^TA^TAx = (Ax)^T(Ax) = \lVert Ax \rVert^2 \ge 0$, with equality if and only if $Ax = 0$. If the columns are independent, $Ax = 0$ only for $x = 0$, so $A^TA$ is positive definite; conversely, any $x \neq 0$ with $Ax = 0$ gives $x^TA^TAx = 0$.
</div>

This explains why the normal equations $A^TA\hat x = A^Tb$ (Lesson 08-02) have a unique solution when the columns of $A$ are independent: $A^TA$ is positive definite, hence invertible. Conversely, every positive definite matrix has the form $R^TR$ (Lesson 10-05, the Cholesky factorization).

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (opening problem).** Consider $A = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$. Since $\operatorname{tr} A = 4$ and $\det A = 3$, its eigenvalues are $1$ and $3$: both positive, so $A$ is positive definite and $(0, 0)$ is a strict minimum of $f$.

Alternatively, by completing the square:

$$
2x^2 - 2xy + 2y^2 = 2\left(x - \frac{y}{2}\right)^2 + \frac{3}{2}y^2 > 0 \quad \text{for } (x, y) \neq (0, 0).
$$
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Indefinite and positive semidefinite).**

- $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$ has eigenvalues $3$ and $-1$: **indefinite** (for instance, $q(1, -1) = -2 < 0 < q(1, 1) = 6$).
- $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ has eigenvalues $2$ and $0$: **positive semidefinite**, since $q(x, y) = (x + y)^2 \ge 0$ everywhere, yet $q(1, -1) = 0$.
</div>

## 5. Applications

At a critical point $x^\ast$ ($\nabla f(x^\ast) = 0$) of a smooth function $f$, let $H$ be the Hessian:

- $H$ positive definite $\Rightarrow$ strict minimum; $H$ negative definite $\Rightarrow$ strict maximum;
- $H$ indefinite $\Rightarrow$ saddle point;
- $H$ only semidefinite: inconclusive from second derivatives alone.

In optimization, a function whose Hessian is positive definite everywhere is **strictly convex** and has at most one global minimum; this is the basis of the Optimization course. In probability, a covariance matrix $\operatorname{Cov}(X) = \mathbb{E}[(X - \mu)(X - \mu)^T]$ is always positive semidefinite, because for every vector $v$,

$$
v^T\operatorname{Cov}(X)v = \operatorname{Var}(v^TX) \ge 0.
$$

## 6. Exercises and Extensions

### Tier 1: Computational

1. Classify $A = \begin{bmatrix} 4 & 2 \\ 2 & 3 \end{bmatrix}$ (positive definite, positive semidefinite, or indefinite) using both the $2 \times 2$ test ($a_{11}, \det A$) and completing the square.
2. Let $B = \begin{bmatrix} 1 & -1 \\ 2 & 0 \\ 0 & 2 \end{bmatrix}$. Compute $A = B^T B$ and determine whether $A$ is positive definite.

<details markdown="1">
<summary>Answers & Hints (Tier 1)</summary>

1. $a_{11} = 4 > 0$ and $\det A = 12 - 4 = 8 > 0$, so $A$ is **positive definite**. Completing the square: $q(x, y) = 4x^2 + 4xy + 3y^2 = 4(x + \tfrac{1}{2}y)^2 + 2y^2 > 0$ for all $(x, y) \neq (0, 0)$.
2. $A = B^T B = \begin{bmatrix} 5 & -1 \\ -1 & 5 \end{bmatrix}$. Because the two columns of $B$ are linearly independent ($\operatorname{rank} B = 2$), Theorem 2 guarantees $A$ is positive definite (check: $a_{11} = 5 > 0$, $\det A = 24 > 0$).

</details>

### Tier 2: Conceptual

3. If every entry of a symmetric matrix $A$ is strictly positive ($a_{ij} > 0$), must $A$ be positive definite? Give an example to illustrate.
4. A $3 \times 3$ symmetric matrix $A$ satisfies $\det A > 0$. Is that enough to conclude $A$ is positive definite?

<details markdown="1">
<summary>Answers & Hints (Tier 2)</summary>

3. No! For instance, $A = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$ has all positive entries, yet $\det A = -3 < 0$, so it has eigenvalue $-1 < 0$ (indefinite).
4. Not enough: $\det A = \lambda_1 \lambda_2 \lambda_3 > 0$ also holds if $A$ has **two negative** eigenvalues and **one positive** eigenvalue (e.g. $\operatorname{diag}(2, -1, -1)$ has $\det = 2 > 0$ but is indefinite).

</details>

### Tier 3: Analytical & Proofs

5. Prove that if $A$ is positive definite and $M$ is an $n \times k$ matrix with linearly independent columns, then the $k \times k$ matrix $M^T A M$ is also positive definite.
6. Prove that every symmetric positive definite matrix $A$ satisfies $\operatorname{tr}(A) > 0$ and $\det(A) > 0$.

<details markdown="1">
<summary>Answers & Hints (Tier 3)</summary>

5. First, $(M^T A M)^T = M^T A^T M = M^T A M$, so $M^T A M$ is symmetric. For any $y \in \mathbb{R}^k \setminus \{0\}$, linear independence of the columns of $M$ implies $My \neq 0$. Since $A$ is positive definite, $y^T(M^T A M)y = (My)^T A (My) > 0$. Hence $M^T A M$ is positive definite.
6. By Theorem 1, every eigenvalue $\lambda_1, \dots, \lambda_n$ of $A$ is strictly positive ($\lambda_i > 0$). Therefore $\operatorname{tr}(A) = \sum_{i=1}^n \lambda_i > 0$ and $\det(A) = \prod_{i=1}^n \lambda_i > 0$.

</details>

### Tier 4: Comparative & Critical Thinking

7. In Ridge regression, the normal equations $X^T X \hat{\beta} = X^T y$ are replaced by $(X^T X + \lambda I)\hat{\beta} = X^T y$ with $\lambda > 0$. Explain through positive definiteness why $X^T X$ may fail to be invertible (especially when the number of features $p > n$), whereas $X^T X + \lambda I$ is always positive definite and invertible.

<details markdown="1">
<summary>Answers & Hints (Tier 4)</summary>

By Theorem 2, $X^T X$ is always positive semidefinite ($\lambda_i \ge 0$), but when the columns of $X$ are linearly dependent (for example when $p > n$), $X^T X$ has a zero eigenvalue and is singular. Adding $\lambda I$ ($\lambda > 0$) gives $v^T(X^T X + \lambda I)v = \lVert Xv \rVert^2 + \lambda \lVert v \rVert^2 \ge \lambda \lVert v \rVert^2 > 0$ for all $v \neq 0$ (shifting every eigenvalue to $\lambda_i + \lambda \ge \lambda > 0$). Thus $X^T X + \lambda I$ is strictly positive definite and uniquely invertible.

</details>

### Tier 5: Exploratory

8. Suppose $A$ and $B$ are two $n \times n$ symmetric positive definite matrices. We know $A + B$ is positive definite, while $AB$ is not necessarily symmetric. Are the eigenvalues of the product $AB$ still always real and positive? Try to prove it by considering the similar matrix $A^{1/2} B A^{1/2}$.

**Additional Practice.**

**Exercise 1.** Determine the sign of the quadratic form $q = 2x^2 + 2xy + 2y^2$ in two ways: eigenvalues and completing the square.

<details>
<summary>Answer</summary>

$A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, eigenvalues $3$ and $1$: positive definite. Completing the square: $q = 2\big(x + \tfrac{y}{2}\big)^2 + \tfrac32y^2 > 0$ for $(x, y) \neq 0$.

</details>

**Exercise 2.** For which $k$ is $\begin{bmatrix} 1 & k \\ k & 4 \end{bmatrix}$ positive definite?

<details>
<summary>Answer</summary>

$a_{11} = 1 > 0$ and $\det = 4 - k^2 > 0$, i.e. $\lvert k \rvert < 2$.

</details>

**Exercise 3.** Prove: if $A$ is positive definite, then $A$ is invertible and $A^{-1}$ is also positive definite.

<details>
<summary>Answer</summary>

All eigenvalues $\lambda_i > 0$, so $\det A = \prod\lambda_i > 0$ and $A$ is invertible. $A^{-1}$ is symmetric with eigenvalues $1/\lambda_i > 0$, so it is positive definite.

</details>

**Exercise 4.** Classify the critical point $(0, 0)$ of $f(x, y) = x^2 + 6xy + y^2$.

<details>
<summary>Answer</summary>

$f = x^TAx$ with $A = \begin{bmatrix} 1 & 3 \\ 3 & 1 \end{bmatrix}$, eigenvalues $4$ and $-2$: indefinite, so $(0, 0)$ is a saddle point.

</details>

**Exercise 5.** Prove: if $A$ and $B$ are positive definite, so is $A + B$. Is the product $AB$ necessarily symmetric?

<details>
<summary>Answer</summary>

$x^T(A + B)x = x^TAx + x^TBx > 0$ for $x \neq 0$. $AB$ need not be symmetric: with $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$, $B = \begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$, $AB = \begin{bmatrix} 2 & 2 \\ 1 & 2 \end{bmatrix}$.

</details>

**Exercise 6.** Classify $q(x, y) = 3x^2 - 4xy + 2y^2$ using both eigenvalues (or $2 \times 2$ determinant) and completing the square.

<details markdown="1">
<summary>Answer</summary>

$A = \begin{bmatrix} 3 & -2 \\ -2 & 2 \end{bmatrix}$ has $a_{11} = 3 > 0$ and $\det A = 6 - 4 = 2 > 0$, so both eigenvalues are positive ($\frac{5 \pm \sqrt{17}}{2} > 0$): positive definite. Completing the square:
$$q(x, y) = 3\left(x - \frac{2}{3}y\right)^2 + \frac{2}{3}y^2 > 0 \quad \forall (x, y) \ne (0, 0).$$

</details>

**Exercise 7.** For which real values of $k$ is $A = \begin{bmatrix} 2 & k & 0 \\ k & 2 & 0 \\ 0 & 0 & 5 \end{bmatrix}$: (a) positive definite; (b) positive semidefinite but not positive definite; (c) indefinite?

<details markdown="1">
<summary>Answer</summary>

The eigenvalues of $A$ are $5$, $2 + k$, and $2 - k$.
- (a) Positive definite $\iff 2 + k > 0$ and $2 - k > 0 \iff \lvert k \rvert < 2$.
- (b) Positive semidefinite (not PD) $\iff k = \pm 2$.
- (c) Indefinite $\iff \lvert k \rvert > 2$.

</details>

**Exercise 8.** Is $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ positive definite or positive semidefinite? Find a nonzero vector $x$ with $x^T A x = 0$.

<details markdown="1">
<summary>Answer</summary>

$\operatorname{tr} A = 5$ and $\det A = 0$, so the eigenvalues are $5$ and $0$: $A$ is positive semidefinite (not positive definite). Since $q(x_1, x_2) = (x_1 + 2x_2)^2$, $x = (2, -1) \ne 0$ gives $x^T A x = 0$.

</details>

**Exercise 9.** Prove that if $A$ is symmetric positive definite, then every diagonal entry satisfies $a_{ii} > 0$. Give a counterexample showing the converse is false.

<details markdown="1">
<summary>Answer</summary>

For each standard basis vector $e_i \ne 0$, $a_{ii} = e_i^T A e_i > 0$. The converse fails: $A = \begin{bmatrix} 1 & 3 \\ 3 & 1 \end{bmatrix}$ has $a_{11} = a_{22} = 1 > 0$, yet $\det A = -8 < 0$ (eigenvalues $4, -2$, indefinite).

</details>

**Exercise 10.** Classify the stationary point $(0, 0, 0)$ of $f(x, y, z) = x^2 + 2y^2 + 3z^2 + 2xy + 2yz$.

<details markdown="1">
<summary>Answer</summary>

$f(x, y, z) = (x + y)^2 + (y + z)^2 + 2z^2 > 0$ for all $(x, y, z) \ne (0, 0, 0)$ (equivalently, the leading principal minors of $A = \begin{bmatrix} 1 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 3 \end{bmatrix}$ are $1, 1, 2 > 0$). Hence $(0, 0, 0)$ is a strict local (and global) minimum.

</details>

**Exercise 11 (advanced).** Let $B$ be any $m \times n$ matrix. Prove that $B^T B$ is always positive semidefinite, and that $B^T B$ is positive definite if and only if $\operatorname{rank}(B) = n$.

<details markdown="1">
<summary>Answer</summary>

$B^T B$ is symmetric, and for every $x \in \mathbb{R}^n$, $x^T(B^T B)x = \|Bx\|^2 \ge 0$, so $B^T B$ is positive semidefinite. Equality holds iff $Bx = 0$. Thus $x^T(B^T B)x > 0$ for all $x \ne 0 \iff \operatorname{Null}(B) = \{0\} \iff \operatorname{rank}(B) = n$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Positive definite: $x^TAx > 0$ for all $x \neq 0$ $\iff$ all eigenvalues positive.
- Positive semidefinite: all eigenvalues $\ge 0$; indefinite: eigenvalues of both signs.
- $2 \times 2$: positive definite $\iff a_{11} > 0$ and $\det A > 0$.
- $A^TA$ is positive semidefinite, and positive definite when the columns of $A$ are independent.
- A positive definite Hessian at a critical point $\Rightarrow$ a strict minimum.
</div>
