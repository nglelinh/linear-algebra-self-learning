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

## A motivating example

What is the curve $5x^2 + 4xy + 2y^2 = 1$? Without the $xy$ term it would be easy: $5x^2 + 2y^2 = 1$ is an ellipse with axes along the coordinate axes. The cross term $4xy$ **rotates** the ellipse. This lesson shows that the axes of the ellipse are eigenvectors of a symmetric matrix, and the semi-axis lengths can be read off the eigenvalues.

## Quadratic forms

<div class="textbook-definition" markdown="1">
**Definition.** A **quadratic form** on $\mathbb{R}^n$ is a function $q(x) = x^TAx = \sum_{i,j}a_{ij}x_ix_j$, where $A$ is a symmetric $n \times n$ matrix (the matrix of $q$).
</div>

For $n = 2$: $q(x, y) = ax^2 + 2bxy + cy^2$ corresponds to $A = \begin{bmatrix} a & b \\ b & c \end{bmatrix}$. Note that the coefficient of $xy$ is **split in half** between the two off-diagonal positions. The motivating example $5x^2 + 4xy + 2y^2$ has $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$.

Any square matrix $M$ gives a quadratic form $x^TMx$, but $x^TMx = x^T\tfrac{M + M^T}{2}x$, so we can always assume the matrix is symmetric; it is then unique.

## The principal axes theorem

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Principal axes).** Let $A = Q\Lambda Q^T$ be an orthogonal diagonalization of symmetric $A$. With the change of variables $x = Qy$ (i.e. $y = Q^Tx$),

$$
q(x) = x^TAx = y^T\Lambda y = \lambda_1y_1^2 + \dots + \lambda_ny_n^2.
$$

The columns $q_1, \dots, q_n$ of $Q$ are called the **principal axes** of $q$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $x^TAx = (Qy)^TQ\Lambda Q^T(Qy) = y^T(Q^TQ)\Lambda(Q^TQ)y = y^T\Lambda y$.
</div>

Since $Q$ is orthogonal, $y = Q^Tx$ is just a **rotation** (possibly with a reflection) of the axes: the shape of the level curve does not change, we only view it in new coordinates.

## Recognizing level curves for $n = 2$

In $y$-coordinates, the level curve $q = 1$ is $\lambda_1y_1^2 + \lambda_2y_2^2 = 1$:

- $\lambda_1, \lambda_2 > 0$: an **ellipse** with semi-axis $1/\sqrt{\lambda_1}$ along $q_1$ and $1/\sqrt{\lambda_2}$ along $q_2$. A larger eigenvalue gives a shorter axis.
- $\lambda_1 > 0 > \lambda_2$: a **hyperbola**, crossing the $q_1$ axis at $\pm 1/\sqrt{\lambda_1}$.
- $\lambda_1 > 0 = \lambda_2$: a **pair of parallel lines** $y_1 = \pm1/\sqrt{\lambda_1}$.
- $\lambda_1, \lambda_2 \le 0$: the empty set.

<div class="textbook-example" markdown="1">
**Example 1 (the motivating example).** $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$ has $\lambda_1 = 6$ with $q_1 = \tfrac{1}{\sqrt5}(2, 1)$ and $\lambda_2 = 1$ with $q_2 = \tfrac{1}{\sqrt5}(1, -2)$ (Exercise 1, Lesson 10-01). So $5x^2 + 4xy + 2y^2 = 6y_1^2 + y_2^2$, and the curve $q = 1$ is an ellipse with short semi-axis $1/\sqrt6 \approx 0.41$ along $(2, 1)$ and long semi-axis $1$ along $(1, -2)$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** $x^2 + 4xy - 2y^2 = 1$: $A = \begin{bmatrix} 1 & 2 \\ 2 & -2 \end{bmatrix}$ has eigenvalues $2$ (direction $(2, 1)$) and $-3$ (direction $(1, -2)$) (Example 1, Lesson 10-01). Canonical form $2y_1^2 - 3y_2^2 = 1$: a hyperbola with vertices at $y_1 = \pm 1/\sqrt2$ on the $(2, 1)$ axis.
</div>

The 3D picture: the surface $z = q(x)$ is a **bowl** (elliptic paraboloid) when both eigenvalues are positive, and a **saddle** (hyperbolic paraboloid) when they have opposite signs. Level curves are horizontal slices of this surface.

## Application: quadratic approximation and loss functions

Near a minimum $x^\ast$ of a smooth function $f$, the second-order Taylor expansion gives $f(x) \approx f(x^\ast) + \tfrac12(x - x^\ast)^TH(x - x^\ast)$, where $H$ is the (symmetric) Hessian. So the level curves of a loss function near a minimum are ellipses whose principal axes are the eigenvectors of $H$. When $\lambda_{\max}/\lambda_{\min}$ is large, the ellipses are very flat and gradient descent zig-zags across the narrow valley; this is why preconditioning and Adam try to "round out" these ellipses.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter10/dang_toan_phuong.html?mode=level&lang=en" title="Interactive: Quadratic forms and level curves" description="Drag a, b, c to see level curves and principal axes." height="640px" %}

### Short video: Ellipses, hyperbolas and the principal directions of a quadratic form

{% include reel.html src="quadratic-form-ellipse.mp4" caption="5x² + 2y² = 1 is an ellipse aligned with the axes; adding 4xy tilts it. The axes of the ellipse are eigenvectors of A = [5 2; 2 2]: eigenvalue 6 (direction (2; 1), semi-axis 1/√6) and 1 (direction (1; −2), semi-axis 1). Rotating the axes: q = 6y₁² + y₂². Changing the sign of one eigenvalue turns the ellipse into a hyperbola. Silent version; on-screen text in Vietnamese." %}

## Exercises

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
