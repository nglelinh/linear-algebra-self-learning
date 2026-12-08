---
layout: post
title: "The Rayleigh Quotient and Constrained Extrema"
chapter: '10'
order: 6
lang: en
categories:
- chapter10
lesson_type: required
excerpt: "On the unit sphere, the quadratic form xᵀAx is maximized by the largest eigenvalue and minimized by the smallest, at the corresponding eigenvectors."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- define the Rayleigh quotient $R(x) = \dfrac{x^TAx}{x^Tx}$ and prove $\lambda_{\min} \le R(x) \le \lambda_{\max}$;
- find the maximum and minimum of $x^TAx$ on $\lVert x \rVert = 1$ and where they are attained;
- extend this to orthogonality constraints: the second eigenvalue is the maximum on the orthogonal complement of the first eigenvector.

</div>

## A motivating example

Among unit vectors $(x, y)$, which one makes $q = 5x^2 + 4xy + 2y^2$ largest? Geometrically: on the unit circle, find where the surface $z = q(x, y)$ is highest. Lesson 10-03 showed that $q = 6y_1^2 + y_2^2$ in the principal axes. On the unit circle $y_1^2 + y_2^2 = 1$, so $q = 1 + 5y_1^2$, which is largest ($6$) when $y_1 = \pm1$, i.e. $x = \pm\tfrac{1}{\sqrt5}(2, 1)$, and smallest ($1$) at $\pm\tfrac{1}{\sqrt5}(1, -2)$. The extreme values are exactly the eigenvalues.

## The Rayleigh quotient

<div class="textbook-definition" markdown="1">
**Definition.** For symmetric $A$ and $x \neq 0$, the **Rayleigh quotient** is $R(x) = \dfrac{x^TAx}{x^Tx}$.
</div>

$R(cx) = R(x)$ for every $c \neq 0$, so it suffices to consider unit $x$, for which $R(x) = x^TAx$. If $Ax = \lambda x$ then $R(x) = \lambda$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Rayleigh).** Let $A$ be symmetric with eigenvalues $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n$ and an orthonormal eigenbasis $q_1, \dots, q_n$. Then

$$
\lambda_n \le R(x) \le \lambda_1 \quad\text{for all } x \neq 0,
$$

$\max_{\lVert x \rVert = 1} x^TAx = \lambda_1$ is attained at $x = q_1$, and $\min_{\lVert x \rVert = 1} x^TAx = \lambda_n$ is attained at $x = q_n$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** For $\lVert x \rVert = 1$, let $y = Q^Tx$; then $\lVert y \rVert = 1$ and $x^TAx = \sum\lambda_iy_i^2$. Since $\sum y_i^2 = 1$, this is a weighted average of the $\lambda_i$ with nonnegative weights, so it lies between $\lambda_n$ and $\lambda_1$. The value $\lambda_1$ is attained at $y = e_1$, i.e. $x = q_1$; similarly for $\lambda_n$.
</div>

**The Lagrange multiplier view.** Extrema of $x^TAx$ subject to $x^Tx = 1$ satisfy $\nabla(x^TAx) = \mu\nabla(x^Tx)$, i.e. $2Ax = 2\mu x$: the critical points are exactly the eigenvectors, and the value there is $x^TAx = \mu$. The largest eigenvalue gives the maximum.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Extrema with orthogonality constraints).** With the notation above,

$$
\lambda_2 = \max\{x^TAx : \lVert x \rVert = 1,\ x \perp q_1\},
$$

attained at $x = q_2$. More generally, $\lambda_k$ is the maximum of $x^TAx$ over unit vectors orthogonal to $q_1, \dots, q_{k-1}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $x \perp q_1$ then $y_1 = q_1^Tx = 0$, so $x^TAx = \sum_{i \ge 2}\lambda_iy_i^2 \le \lambda_2$, attained at $y = e_2$.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** Find the maximum and minimum of $q = 2(x^2 + y^2 + z^2 + xy + yz + zx)$ on the unit sphere. Its matrix is $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$ with eigenvalues $4, 1, 1$ (Lesson 10-01). The maximum $4$ is attained at $\pm\tfrac{1}{\sqrt3}(1, 1, 1)$; the minimum $1$ at every unit vector in the plane $x + y + z = 0$.
</div>

## Application: the direction of largest variance

Take mean-centered data with covariance matrix $C$. Project every point onto a unit direction $u$; the variance of the projections is $u^TCu$. The direction that keeps the most "information" (largest variance) solves $\max_{\lVert u \rVert = 1} u^TCu$: by Theorem 1, it is the eigenvector of $C$ with the largest eigenvalue. By Theorem 2, the second-best direction (orthogonal to the first) is the second eigenvector. These are the **principal components** of PCA (Chapter 11).

The Rayleigh quotient is also a tool for estimating eigenvalues: if $x$ is within $\varepsilon$ of an eigenvector, $R(x)$ is within about $\varepsilon^2$ of the eigenvalue. Power iteration combined with the Rayleigh quotient converges very fast.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter10/dang_toan_phuong.html?mode=ray&lang=en" title="Interactive: Rayleigh quotient on the unit circle" description="Drag x on the circle and watch R(x) stay between the eigenvalues." height="640px" %}

## Exercises

**Exercise 1.** Find $\max x^TAx$ and $\min x^TAx$ over $\lVert x \rVert = 1$ for $A = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$, and where they are attained.

<details>
<summary>Answer</summary>

Eigenvalues $4$ (direction $(1, 1)$) and $2$ (direction $(1, -1)$). Maximum $4$ at $\pm\tfrac{1}{\sqrt2}(1, 1)$, minimum $2$ at $\pm\tfrac{1}{\sqrt2}(1, -1)$.

</details>

**Exercise 2.** For $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, compute $R(x)$ at $x = (1, 0)$ and $x = (1, 0.9)$. Compare with the largest eigenvalue.

<details>
<summary>Answer</summary>

$R(1, 0) = 2$. For $x = (1, 0.9)$: $x^TAx = 2 + 1.8 + 1.62 = 5.42$, $x^Tx = 1.81$, $R \approx 2.9945$. The largest eigenvalue is $3$; $x$ is already close to $(1, 1)$, so $R$ is very close to $3$.

</details>

**Exercise 3.** Prove: for symmetric $A$, $\lambda_{\max} \ge a_{ii} \ge \lambda_{\min}$ for every $i$.

<details>
<summary>Answer</summary>

$a_{ii} = e_i^TAe_i = R(e_i)$, which lies between $\lambda_{\min}$ and $\lambda_{\max}$ by Theorem 1.

</details>

**Exercise 4.** Prove: $\max_{\lVert x \rVert = 1}\lVert Ax \rVert = \sqrt{\lambda_{\max}(A^TA)}$ for every matrix $A$.

<details>
<summary>Answer</summary>

$\lVert Ax \rVert^2 = x^T(A^TA)x$, with $A^TA$ symmetric positive semidefinite. By Theorem 1, the maximum over $\lVert x \rVert = 1$ is $\lambda_{\max}(A^TA)$; take the square root. This number is the largest singular value of $A$ (Chapter 11).

</details>

## Chapter 10 Problem Set (10 Problems)

1. Orthogonally diagonalize $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ as $Q \Lambda Q^T$.
2. Orthogonally diagonalize $A = \begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}$.
3. Write the symmetric matrix for $q(x, y) = 3x^2 - 4xy + 5y^2$.
4. Rotate $5x^2 + 4xy + 5y^2 = 9$ to principal axes and identify the conic.
5. Use Sylvester's criterion to test positive definiteness of $\begin{pmatrix} 2 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 2 \end{pmatrix}$.
6. Find all $c$ such that $\begin{pmatrix} 1 & 2 \\ 2 & c \end{pmatrix}$ is positive definite.
7. Find the Cholesky factorization $A = L L^T$ of $\begin{pmatrix} 4 & 2 \\ 2 & 10 \end{pmatrix}$.
8. Find the min and max of the Rayleigh quotient for $A = \begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$.
9. Prove eigenvectors of a real symmetric matrix with distinct eigenvalues are orthogonal.
10. Prove every positive definite matrix has strictly positive eigenvalues and is invertible.

<details markdown="1">
<summary>Answers & Hints (Chapter 10)</summary>

1. $\Lambda = \text{diag}(3, 1)$, $Q = \tfrac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$.
2. $\Lambda = \text{diag}(5, 0)$, $Q = \tfrac{1}{\sqrt{5}}\begin{pmatrix} 1 & -2 \\ 2 & 1 \end{pmatrix}$.
3. $\begin{pmatrix} 3 & -2 \\ -2 & 5 \end{pmatrix}$.
4. $7u^2 + 3v^2 = 9$ (ellipse).
5. Leading principal minors $2, 3, 4 > 0$: positive definite.
6. $c > 4$.
7. $L = \begin{pmatrix} 2 & 0 \\ 1 & 3 \end{pmatrix}$.
8. Min $2$, max $4$.
9. $(\lambda_1 - \lambda_2)(v_1\cdot v_2) = 0$.
10. $v^T A v = \lambda \lVert v\rVert^2 > 0$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- The Rayleigh quotient $R(x) = x^TAx / x^Tx$ satisfies $\lambda_{\min} \le R(x) \le \lambda_{\max}$.
- On the unit sphere: maximum $\lambda_{\max}$ at the eigenvector $q_1$, minimum $\lambda_{\min}$ at $q_n$; the (Lagrange) critical points are the eigenvectors.
- $\lambda_k$ is the maximum over unit vectors orthogonal to $q_1, \dots, q_{k-1}$.
- Applications: the direction of largest variance (PCA), eigenvalue estimation.
</div>
