---
layout: post
title: "The Spectral Theorem for Real Symmetric Matrices"
chapter: '10'
order: 1
lang: en
categories:
- chapter10
lesson_type: required
excerpt: "A real symmetric matrix has only real eigenvalues, eigenvectors for distinct eigenvalues are orthogonal, and there is always an orthonormal eigenbasis."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- prove that the eigenvalues of a real symmetric matrix are real;
- prove that eigenvectors of a symmetric matrix for distinct eigenvalues are orthogonal;
- state the spectral theorem and find an orthonormal eigenbasis of a $2 \times 2$ symmetric matrix.

</div>

## A motivating example

In Chapter 09, the rotation matrix $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ had no real eigenvalues, and $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ was not diagonalizable. What about $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$? Its eigenvalues are $3$ with $(1, 1)$ and $1$ with $(1, -1)$. The two eigenvectors are not just independent but **perpendicular**: $(1, 1) \cdot (1, -1) = 0$.

This happens for every symmetric matrix ($A^T = A$). Symmetric matrices are everywhere: covariance matrices, Hessians, stiffness matrices, $A^TA$ in least squares.

## Real eigenvalues, orthogonal eigenvectors

A key property: for symmetric $A$ and all $x, y$,

$$
(Ax) \cdot y = x^TA^Ty = x^TAy = x \cdot (Ay).
$$

<div class="textbook-theorem" markdown="1">
**Theorem 1.** Let $A$ be a real symmetric matrix.

1. Every eigenvalue of $A$ (including complex roots of the characteristic polynomial) is real.
2. If $Au = \lambda u$ and $Av = \mu v$ with $\lambda \neq \mu$, then $u \cdot v = 0$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) Suppose $Av = \lambda v$ with $v \in \mathbb{C}^n$, $v \neq 0$. Let $\bar v$ be the complex conjugate. Since $A$ is real, $A\bar v = \bar\lambda\bar v$. Compute $\bar v^TAv$ two ways: $\bar v^T(Av) = \lambda\,\bar v^Tv$ and $(A\bar v)^Tv = \bar\lambda\,\bar v^Tv$ (using $A^T = A$). Since $\bar v^Tv = \sum\lvert v_i\rvert^2 > 0$, we get $\lambda = \bar\lambda$, so $\lambda$ is real.

(2) $\lambda(u \cdot v) = (Au) \cdot v = u \cdot (Av) = \mu(u \cdot v)$, so $(\lambda - \mu)(u \cdot v) = 0$, and since $\lambda \neq \mu$, $u \cdot v = 0$.
</div>

## The spectral theorem

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Spectral theorem).** A real $n \times n$ matrix $A$ is symmetric if and only if $\mathbb{R}^n$ has an orthonormal basis of eigenvectors of $A$.
</div>

<div class="textbook-proof" markdown="1">
**Proof sketch.** "If": if $Q$ is orthogonal with eigenvector columns, then $A = Q\Lambda Q^T$ and $A^T = Q\Lambda^TQ^T = A$.

"Only if", by induction on $n$. By Theorem 1, $A$ has a real eigenvalue $\lambda_1$ with a unit eigenvector $q_1$. Let $W = q_1^{\perp}$. For $w \in W$: $(Aw) \cdot q_1 = w \cdot (Aq_1) = \lambda_1(w \cdot q_1) = 0$, so $A$ maps $W$ into $W$. The restriction of $A$ to $W$ (of dimension $n - 1$) is still "symmetric" in the sense $(Ax) \cdot y = x \cdot (Ay)$, so by induction $W$ has an orthonormal eigenbasis $q_2, \dots, q_n$. Adding $q_1$ gives the required basis.
</div>

Note: a symmetric matrix is **always** diagonalizable, even with repeated eigenvalues. When $\lambda$ has multiplicity $m$, its eigenspace has dimension exactly $m$; choose an orthonormal basis of it with Gram–Schmidt (Lesson 07-05).

<div class="textbook-example" markdown="1">
**Example 1.** $A = \begin{bmatrix} 1 & 2 \\ 2 & -2 \end{bmatrix}$. The characteristic polynomial is $\lambda^2 + \lambda - 6 = (\lambda - 2)(\lambda + 3)$. For $\lambda = 2$: $A - 2I = \begin{bmatrix} -1 & 2 \\ 2 & -4 \end{bmatrix}$, eigenvector $(2, 1)$. For $\lambda = -3$: $A + 3I = \begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}$, eigenvector $(1, -2)$. Check $(2, 1) \cdot (1, -2) = 0$. Orthonormal basis: $q_1 = \tfrac{1}{\sqrt5}(2, 1)$, $q_2 = \tfrac{1}{\sqrt5}(1, -2)$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (a repeated eigenvalue).** $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix} = I + \mathbf{1}\mathbf{1}^T$. Then $A\mathbf{1} = 4\cdot\mathbf{1}$ and $Av = v$ for every $v \perp \mathbf{1}$. So the eigenvalues are $4$ (multiplicity 1) and $1$ (multiplicity 2), and the eigenspace of $1$ is the plane $x_1 + x_2 + x_3 = 0$. Choose an orthonormal basis of it, for example $\tfrac{1}{\sqrt2}(1, -1, 0)$ and $\tfrac{1}{\sqrt6}(1, 1, -2)$, together with $\tfrac{1}{\sqrt3}(1, 1, 1)$.
</div>

## Application: principal axes of a point cloud

The covariance matrix $C$ of a data set is symmetric. By the spectral theorem, $C$ has mutually perpendicular eigendirections; these are the **principal axes** of the point cloud, and the eigenvalues are the variances of the data along each axis. This is the foundation of PCA (Chapter 11). In mechanics, the inertia matrix of a rigid body is also symmetric; its eigendirections are the body's "balanced" rotation axes.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=eig&preset=sym&lang=en" title="Interactive: eigenvectors of a symmetric matrix are orthogonal" description="Edit A keeping a₁₂ = a₂₁: the two eigen-directions stay perpendicular and the eigenvalues real." height="660px" %}

## Exercises

**Exercise 1.** Find an orthonormal eigenbasis of $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$.

<details>
<summary>Answer</summary>

$\lambda^2 - 7\lambda + 6 = 0$, $\lambda = 6, 1$. For $6$: $(2, 1)$; for $1$: $(1, -2)$. Basis $\tfrac{1}{\sqrt5}(2, 1)$, $\tfrac{1}{\sqrt5}(1, -2)$.

</details>

**Exercise 2.** Prove that the eigenvalues of a $2 \times 2$ symmetric matrix $\begin{bmatrix} a & b \\ b & c \end{bmatrix}$ are real by looking at the discriminant.

<details>
<summary>Answer</summary>

The characteristic polynomial $\lambda^2 - (a + c)\lambda + (ac - b^2)$ has discriminant $(a + c)^2 - 4(ac - b^2) = (a - c)^2 + 4b^2 \ge 0$.

</details>

**Exercise 3.** Does $\begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix}$ have two orthogonal eigenvectors? Does this contradict Theorem 1?

<details>
<summary>Answer</summary>

Eigenvectors $(1, 0)$ (for $1$) and $(1, 1)$ (for $3$), not orthogonal. No contradiction: the matrix is not symmetric.

</details>

**Exercise 4.** Let $A$ be symmetric with eigenvalues $\lambda_1, \dots, \lambda_n$. Prove $\operatorname{tr}(A^2) = \sum \lambda_i^2 = \sum_{i,j} a_{ij}^2$.

<details>
<summary>Answer</summary>

$A^2$ has eigenvalues $\lambda_i^2$, so $\operatorname{tr}(A^2) = \sum\lambda_i^2$. Also $(A^2)_{ii} = \sum_j a_{ij}a_{ji} = \sum_j a_{ij}^2$ (as $A$ is symmetric); summing over $i$ gives $\sum_{i,j}a_{ij}^2$.

</details>

## Extra Practice: Spectral Theorem for Symmetric Matrices (10 Problems)

1. Find the eigenvalues and orthonormal eigenvectors of $A = \begin{pmatrix} 4 & 2 \\ 2 & 1 \end{pmatrix}$.
2. Write the spectral decomposition $A = \lambda_1 q_1 q_1^T + \lambda_2 q_2 q_2^T$ for Problem 1.
3. Orthogonally diagonalize $\begin{pmatrix} 1 & 0 & 0 \\ 0 & 3 & 1 \\ 0 & 1 & 3 \end{pmatrix}$.
4. Classify $q(x, y, z) = x^2 + 2y^2 + 5z^2$.
5. Classify $q(x, y) = 2x^2 + 6xy + 2y^2$.
6. Prove $B^T B$ is symmetric positive semidefinite for any matrix $B$.
7. Prove all diagonal entries of a positive definite matrix are strictly positive.
8. Find $k$ such that $x^2 + 2kxy + 9y^2$ is positive definite.
9. If a symmetric matrix $A$ has eigenvalues $2$ and $8$, what is its spectral norm $\lVert A\rVert_2$?
10. Show $e^A$ is always positive definite for any real symmetric $A$.

<details markdown="1">
<summary>Answers & Hints</summary>

1. $5, 0$ with $\tfrac{1}{\sqrt{5}}(2,1)^T$ and $\tfrac{1}{\sqrt{5}}(-1,2)^T$.
2. $5 q_1 q_1^T$.
3. Eigenvalues $1, 4, 2$.
4. Positive definite.
5. Indefinite ($\det = -5 < 0$).
6. $x^T B^T B x = \lVert Bx\rVert^2 \ge 0$.
7. Evaluate $e_i^T A e_i = a_{ii} > 0$.
8. $-3 < k < 3$.
9. $8$.
10. Eigenvalues $e^{\lambda_i} > 0$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Real symmetric matrices satisfy $(Ax) \cdot y = x \cdot (Ay)$.
- Their eigenvalues are real; eigenvectors for distinct eigenvalues are orthogonal.
- Spectral theorem: $A$ is symmetric $\iff$ it has an orthonormal eigenbasis; symmetric matrices are always diagonalizable.
- Applications: principal axes of data (covariance), axes of inertia.
</div>
