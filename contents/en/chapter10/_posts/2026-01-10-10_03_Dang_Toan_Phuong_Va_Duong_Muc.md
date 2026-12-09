---
layout: post
title: "Quadratic Forms and Level Curves"
chapter: '10'
order: 3
lang: en
categories:
- chapter10
lesson_type: required
excerpt: "Write a quadratic form q(x) = xᵀAx with a symmetric matrix; rotate to the principal axes to remove cross terms and tell whether a level curve is an ellipse or a hyperbola."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- write a quadratic form as $q(x) = x^TAx$ with $A$ symmetric;
- use the change of variables $x = Qy$ (the principal axes theorem) to bring $q$ to the canonical form $\sum\lambda_iy_i^2$;
- recognize whether the level curve $q(x) = 1$ is an ellipse, a hyperbola or degenerate, and find its axes and semi-axes.

</div>

## 1. Opening Problem

What kind of curve is $5x^2 + 4xy + 2y^2 = 1$? Without the $xy$ term it would be easy: $5x^2 + 2y^2 = 1$ is an ellipse aligned with the coordinate axes. The cross term $4xy$ **rotates** the ellipse, hiding its symmetry axes and semi-axis lengths.

**Question:** How can we rotate the coordinate axes to eliminate the cross term $4xy$ completely, identify the exact shape of $q(x, y) = 1$, and read off its principal axes and semi-axis lengths?

This lesson shows that every homogeneous quadratic polynomial can be written as $q(x) = x^TAx$ with $A$ symmetric. Orthogonally diagonalizing $A = Q\Lambda Q^T$ reveals that the axes of the level curve are the eigenvectors of $A$, and the semi-axis lengths come straight from the eigenvalues.

## 2. Intuition and Exploration

### Rotating the axes to remove cross terms

The change of variables $x = Qy$ (with $Q$ orthogonal) simply **rotates the paper** (possibly with a reflection) so the new coordinate axes $y_1, y_2$ align with the natural symmetry axes of the curve. The curve itself does not change shape or size, yet in $y$-coordinates every cross term $y_i y_j$ ($i \neq j$) vanishes, leaving a pure sum of squares $\lambda_1 y_1^2 + \dots + \lambda_n y_n^2$.

In 3D, the surface $z = q(x)$ is a **bowl** (elliptic paraboloid) when both eigenvalues are positive, and a **saddle** (hyperbolic paraboloid) when they have opposite signs. The level curve $q(x) = 1$ is simply the horizontal slice of this surface at height $z = 1$.

### Short video: Ellipses, hyperbolas and the principal directions of a quadratic form

{% include reel.html src="quadratic-form-ellipse.mp4" caption="5x² + 2y² = 1 is an ellipse aligned with the axes; adding 4xy tilts it. The axes of the ellipse are eigenvectors of A = [5 2; 2 2]: eigenvalue 6 (direction (2; 1), semi-axis 1/√6) and 1 (direction (1; −2), semi-axis 1). Rotating the axes: q = 6y₁² + y₂². Changing the sign of one eigenvalue turns the ellipse into a hyperbola. Silent version; on-screen text in Vietnamese." %}

### Interactive: Quadratic forms and level curves

{% include interactive-frame.html path="interactives/chapter10/dang_toan_phuong.html?mode=level&lang=en" title="Interactive: Quadratic forms and level curves" description="Drag a, b, c to see level curves and principal axes." height="640px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Quadratic form).** A **quadratic form** on $\mathbb{R}^n$ is a function $q(x) = x^TAx = \sum_{i,j}a_{ij}x_ix_j$, where $A$ is a symmetric $n \times n$ matrix (the matrix of $q$).
</div>

For $n = 2$: $q(x, y) = ax^2 + 2bxy + cy^2$ corresponds to $A = \begin{bmatrix} a & b \\ b & c \end{bmatrix}$. Note that the coefficient of $xy$ is **split in half** between the two off-diagonal positions. The opening example $5x^2 + 4xy + 2y^2$ has $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$.

Any square matrix $M$ gives a quadratic form $x^TMx$, but $x^TMx = x^T\tfrac{M + M^T}{2}x$, so we can always assume the matrix is symmetric; it is then unique.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Principal axes theorem).** Let $A = Q\Lambda Q^T$ be an orthogonal diagonalization of symmetric $A$. With the change of variables $x = Qy$ (i.e. $y = Q^Tx$),

$$
q(x) = x^TAx = y^T\Lambda y = \lambda_1y_1^2 + \dots + \lambda_ny_n^2.
$$

The columns $q_1, \dots, q_n$ of $Q$ are called the **principal axes** of $q$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $x^TAx = (Qy)^TQ\Lambda Q^T(Qy) = y^T(Q^TQ)\Lambda(Q^TQ)y = y^T\Lambda y$.
</div>

In $y$-coordinates for $n = 2$, the level curve $q = 1$ is $\lambda_1y_1^2 + \lambda_2y_2^2 = 1$:

- $\lambda_1, \lambda_2 > 0$: an **ellipse** with semi-axis $1/\sqrt{\lambda_1}$ along $q_1$ and $1/\sqrt{\lambda_2}$ along $q_2$. A larger eigenvalue gives a shorter axis.
- $\lambda_1 > 0 > \lambda_2$: a **hyperbola**, crossing the $q_1$ axis at $\pm 1/\sqrt{\lambda_1}$.
- $\lambda_1 > 0 = \lambda_2$: a **pair of parallel lines** $y_1 = \pm1/\sqrt{\lambda_1}$.
- $\lambda_1, \lambda_2 \le 0$: the empty set.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (opening problem).** Consider $5x^2 + 4xy + 2y^2 = 1$. Its symmetric matrix is $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$, which has $\lambda_1 = 6$ with $q_1 = \tfrac{1}{\sqrt5}(2, 1)$ and $\lambda_2 = 1$ with $q_2 = \tfrac{1}{\sqrt5}(1, -2)$ (Exercise 1, Lesson 10-01).

So $5x^2 + 4xy + 2y^2 = 6y_1^2 + y_2^2$, and the level curve $q = 1$ is an **ellipse** with short semi-axis $1/\sqrt6 \approx 0.41$ along $(2, 1)$ and long semi-axis $1$ along $(1, -2)$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** Identify the level curve $x^2 + 4xy - 2y^2 = 1$. The matrix $A = \begin{bmatrix} 1 & 2 \\ 2 & -2 \end{bmatrix}$ has eigenvalues $2$ (direction $(2, 1)$) and $-3$ (direction $(1, -2)$) (Example 1, Lesson 10-01).

Canonical form: $2y_1^2 - 3y_2^2 = 1$, a **hyperbola** with vertices at $y_1 = \pm 1/\sqrt2$ along the $(2, 1)$ axis.
</div>

## 5. Applications

Near a minimum $x^\ast$ of a smooth function $f$, the second-order Taylor expansion gives

$$
f(x) \approx f(x^\ast) + \frac{1}{2}(x - x^\ast)^T H(x - x^\ast),
$$

where $H$ is the (symmetric) Hessian. Thus the level curves of a loss function near a minimum are **ellipses** (or ellipsoids in $\mathbb{R}^n$) whose principal axes are the eigenvectors of $H$. When the condition number $\lambda_{\max}/\lambda_{\min}$ is large, the ellipses are very flat and gradient descent zig-zags slowly across the narrow valley; this is why preconditioning and Adam try to "round out" these level curves.

## 6. Exercises and Extensions

### Tier 1: Computational

1. Write the symmetric matrix $A$ of the quadratic form $q(x, y) = 4x^2 - 6xy + 4y^2$, and reduce $q(x, y)$ to canonical form $\lambda_1 y_1^2 + \lambda_2 y_2^2$.
2. Write the symmetric matrix of $q(x_1, x_2, x_3) = 3x_1^2 + 2x_2^2 + x_3^2 - 4x_1x_2 + 2x_1x_3 + 8x_2x_3$.

<details markdown="1">
<summary>Answers & Hints (Tier 1)</summary>

1. $A = \begin{bmatrix} 4 & -3 \\ -3 & 4 \end{bmatrix}$. Eigenvalues: $\operatorname{tr} A = 8$ and $\det A = 7 \implies \lambda_1 = 7$ (direction $(1, -1)$) and $\lambda_2 = 1$ (direction $(1, 1)$). Canonical form: $q = 7y_1^2 + y_2^2$.
2. Split off-diagonal coefficients in half: $A = \begin{bmatrix} 3 & -2 & 1 \\ -2 & 2 & 4 \\ 1 & 4 & 1 \end{bmatrix}$.

</details>

### Tier 2: Conceptual

3. Why do we insist on a **symmetric** matrix $A$ in $q(x) = x^T A x$ instead of using any matrix $M$? What goes wrong if we represent $5x^2 + 4xy + 2y^2$ by $M = \begin{bmatrix} 5 & 4 \\ 0 & 2 \end{bmatrix}$?
4. In the ellipse $\lambda_1 y_1^2 + \lambda_2 y_2^2 = 1$ with $\lambda_1 > \lambda_2 > 0$, why does the **larger** eigenvalue correspond to the **shorter** semi-axis?

<details markdown="1">
<summary>Answers & Hints (Tier 2)</summary>

3. Although $x^T M x = 5x^2 + 4xy + 2y^2$ gives the same function values, $M$ is not symmetric, so it cannot be orthogonally diagonalized and its eigenvectors do not give perpendicular axes of the ellipse. Symmetrizing to $A = \tfrac{M + M^T}{2} = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$ is required for the principal axes theorem.
4. On $q = 1$, the intercept along $q_i$ satisfies $\lambda_i y_i^2 = 1 \implies \lvert y_i \rvert = 1/\sqrt{\lambda_i}$. Because $\lambda_i$ is in the denominator, a larger $\lambda_i$ means $q$ grows faster in direction $q_i$, reaching $1$ sooner (a shorter semi-axis).

</details>

### Tier 3: Analytical & Proofs

5. Let $q(x) = x^T A x$ with $A$ symmetric. Prove that $\nabla q(x) = 2Ax$, and explain why at the vertices of the ellipse $q(x) = 1$, the normal vector is parallel to the position vector $x$ (i.e. $Ax = \lambda x$).
6. Let $A = \begin{bmatrix} a & b \\ b & c \end{bmatrix}$ be a $2 \times 2$ symmetric matrix. Prove using $\det A$ that the level curve $q(x, y) = 1$ is an ellipse if and only if $ac - b^2 > 0$ and $a > 0$, and a hyperbola if and only if $ac - b^2 < 0$.

<details markdown="1">
<summary>Answers & Hints (Tier 3)</summary>

5. Write $q(x) = \sum_{i,j} a_{ij}x_i x_j$. Differentiating with respect to $x_k$ gives $\frac{\partial q}{\partial x_k} = \sum_j a_{kj}x_j + \sum_i a_{ik}x_i = 2\sum_j a_{kj}x_j$ (since $a_{ik} = a_{ki}$), so $\nabla q(x) = 2Ax$. Vertices of the ellipse $q(x) = 1$ are points of minimum or maximum distance from the origin ($\lVert x \rVert^2$ subject to $q(x) = 1$). By Lagrange multipliers, $\nabla(\lVert x \rVert^2) = 2x$ is parallel to $\nabla q(x) = 2Ax$, hence $Ax = \lambda x$.
6. We have $\det A = ac - b^2 = \lambda_1 \lambda_2$. If $ac - b^2 < 0$, the eigenvalues have opposite signs, giving a hyperbola. If $ac - b^2 > 0$, both eigenvalues share the same sign; $a = e_1^T A e_1 > 0$ (which together with $ac > b^2 \ge 0$ forces $c > 0$ and $\operatorname{tr} A = a + c > 0$) forces both eigenvalues to be positive, giving an ellipse.

</details>

### Tier 4: Comparative & Critical Thinking

7. Consider two loss functions near a minimum with Hessians $H_1 = \begin{bmatrix} 1 & 0 \\ 0 & 100 \end{bmatrix}$ and $H_2 = \begin{bmatrix} 50.5 & 49.5 \\ 49.5 & 50.5 \end{bmatrix}$. Compare their eigenvalues and level curves: why does plain gradient descent struggle equally on both, even though $H_1$ has no cross term while $H_2$ has a large cross term?

<details markdown="1">
<summary>Answers & Hints (Tier 4)</summary>

We have $\operatorname{tr} H_2 = 101$ and $\det H_2 = 50.5^2 - 49.5^2 = 100$, so $H_2$ has the exact same eigenvalues $\lambda_1 = 100$ and $\lambda_2 = 1$ as $H_1$. Geometrically, the level ellipses of $H_2$ are simply those of $H_1$ rotated by $45^\circ$. Both have the same condition number $\lambda_{\max}/\lambda_{\min} = 100$ and the same narrow valley geometry, so gradient descent zig-zags identically—the cross term reflects only the orientation of the axes, not the intrinsic conditioning.

</details>

### Tier 5: Exploratory

8. In $\mathbb{R}^3$, what quadric surfaces can a quadratic form $q(x_1, x_2, x_3) = \lambda_1 y_1^2 + \lambda_2 y_2^2 + \lambda_3 y_3^2 = 1$ produce depending on the signs of $(\lambda_1, \lambda_2, \lambda_3)$? Classify the cases (ellipsoid, one-sheet hyperboloid, two-sheet hyperboloid, cylinder) and test an example with $\lambda_1 > 0 > \lambda_2 \ge \lambda_3$.

**Additional Practice.**

**Exercise 1.** Write the matrix of $q(x_1, x_2, x_3) = x_1^2 + 3x_2^2 - x_3^2 + 4x_1x_2 - 6x_2x_3$.

<details>
<summary>Answer</summary>

$A = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 3 & -3 \\ 0 & -3 & -1 \end{bmatrix}$.

</details>

**Exercise 2.** Identify $3x^2 + 2xy + 3y^2 = 1$ and find its principal axes and semi-axes.

<details>
<summary>Answer</summary>

$A = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$, eigenvalues $4$ (direction $(1, 1)$) and $2$ (direction $(1, -1)$). Canonical form $4y_1^2 + 2y_2^2 = 1$: an ellipse with semi-axes $\tfrac12$ along $(1, 1)$ and $\tfrac{1}{\sqrt2}$ along $(1, -1)$.

</details>

**Exercise 3.** Identify the curve $xy = 1$ with the principal axes theorem.

<details>
<summary>Answer</summary>

$A = \begin{bmatrix} 0 & 1/2 \\ 1/2 & 0 \end{bmatrix}$, eigenvalues $\tfrac12$ (direction $(1, 1)$) and $-\tfrac12$ (direction $(1, -1)$). Canonical form $\tfrac12y_1^2 - \tfrac12y_2^2 = 1$: a rectangular hyperbola with vertices at $y_1 = \pm\sqrt2$ on the line $y = x$, i.e. the points $(1, 1)$ and $(-1, -1)$.

</details>

**Exercise 4.** What is the curve $x^2 + 2xy + y^2 = 1$?

<details>
<summary>Answer</summary>

$A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ has eigenvalues $2$ and $0$. In fact $q = (x + y)^2$, so the level curve is the pair of parallel lines $x + y = \pm 1$.

</details>

**Exercise 5.** Write the symmetric matrix of the quadratic form $q(x_1, x_2, x_3) = 2x_1^2 - x_2^2 + 4x_3^2 - 2x_1x_2 + 8x_1x_3$.

<details markdown="1">
<summary>Answer</summary>

$A = \begin{bmatrix} 2 & -1 & 4 \\ -1 & -1 & 0 \\ 4 & 0 & 4 \end{bmatrix}$.

</details>

**Exercise 6.** Identify the conic $5x^2 - 4xy + 8y^2 = 36$, and find its principal axes and semi-axis lengths.

<details markdown="1">
<summary>Answer</summary>

$A = \begin{bmatrix} 5 & -2 \\ -2 & 8 \end{bmatrix}$ has $\operatorname{tr} A = 13$ and $\det A = 36$, giving eigenvalues $\lambda_1 = 9$ (direction $(1, -2)$) and $\lambda_2 = 4$ (direction $(2, 1)$). Canonical form: $9y_1^2 + 4y_2^2 = 36 \iff \frac{y_1^2}{4} + \frac{y_2^2}{9} = 1$. This is an ellipse with semi-axis $2$ along $(1, -2)$ and semi-axis $3$ along $(2, 1)$.

</details>

**Exercise 7.** Identify the level curve $2x^2 + 4xy - y^2 = 1$ using the principal axis theorem.

<details markdown="1">
<summary>Answer</summary>

$A = \begin{bmatrix} 2 & 2 \\ 2 & -1 \end{bmatrix}$ has $\operatorname{tr} A = 1$ and $\det A = -6$, giving eigenvalues $\lambda_1 = 3$ (direction $(2, 1)$) and $\lambda_2 = -2$ (direction $(-1, 2)$). Canonical form: $3y_1^2 - 2y_2^2 = 1$, a hyperbola whose transverse axis lies along $(2, 1)$.

</details>

**Exercise 8.** Find the maximum and minimum values of $q(x, y) = 5x^2 + 4xy + 2y^2$ on the unit circle $x^2 + y^2 = 1$, and state where they are attained.

<details markdown="1">
<summary>Answer</summary>

$A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$ has eigenvalues $\lambda_{\max} = 6$ (along $\pm \frac{1}{\sqrt{5}}(2, 1)$) and $\lambda_{\min} = 1$ (along $\pm \frac{1}{\sqrt{5}}(1, -2)$). On $y_1^2 + y_2^2 = 1$, $q = 6y_1^2 + y_2^2$, so $\max q = 6$ at $\pm \frac{1}{\sqrt{5}}(2, 1)$ and $\min q = 1$ at $\pm \frac{1}{\sqrt{5}}(1, -2)$.

</details>

**Exercise 9.** Identify the quadric surface $x_1^2 + x_2^2 + x_3^2 + 2x_1x_2 = 1$ in $\mathbb{R}^3$.

<details markdown="1">
<summary>Answer</summary>

$A = \begin{bmatrix} 1 & 1 & 0 \\ 1 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$ has eigenvalues $2, 1, 0$. The canonical form is $2y_1^2 + y_2^2 = 1$ (independent of $y_3$, the $(1, -1, 0)$ direction). This is an elliptic cylinder with axis parallel to $(1, -1, 0)$.

</details>

**Exercise 10 (advanced).** Consider $f(x, y) = x^2 + 4xy + 5y^2 - 2x - 6y + 3$. Find its stationary point $(x_0, y_0)$ and rewrite $f$ in shifted coordinates $u = x - x_0$, $v = y - y_0$ to show that its level curves $f(x, y) = c$ ($c > 1$) are concentric ellipses.

<details markdown="1">
<summary>Answer</summary>

Setting $\nabla f = (2x + 4y - 2,\, 4x + 10y - 6) = (0, 0)$ yields $(x_0, y_0) = (-1, 1)$ with $f(-1, 1) = 1$. Expanding around $(-1, 1)$ gives
$$f(x, y) = 1 + u^2 + 4uv + 5v^2 = 1 + \begin{bmatrix} u & v \end{bmatrix}\begin{bmatrix} 1 & 2 \\ 2 & 5 \end{bmatrix}\begin{bmatrix} u \\ v \end{bmatrix}.$$
The Hessian $\begin{bmatrix} 1 & 2 \\ 2 & 5 \end{bmatrix}$ has $\operatorname{tr} = 6 > 0$ and $\det = 1 > 0$, so both eigenvalues are positive. Thus for $c > 1$, $f(x, y) = c$ is an ellipse centered at $(-1, 1)$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $q(x) = x^TAx$ with $A$ symmetric; the coefficient of $x_ix_j$ ($i \neq j$) is split in half between $a_{ij}$ and $a_{ji}$.
- Principal axes theorem: $x = Qy$ turns $q$ into $\sum\lambda_iy_i^2$; the principal axes are eigenvectors.
- $q = 1$: an ellipse (both eigenvalues positive, semi-axes $1/\sqrt{\lambda_i}$), a hyperbola (opposite signs), degenerate (a zero eigenvalue).
- Near a minimum, a loss function has elliptical level curves given by the Hessian.
</div>
