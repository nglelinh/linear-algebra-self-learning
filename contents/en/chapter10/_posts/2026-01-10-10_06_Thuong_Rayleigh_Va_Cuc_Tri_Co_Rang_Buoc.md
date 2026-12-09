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

## 1. Opening Problem

Among all unit vectors $(x, y)$ on the circle $x^2 + y^2 = 1$, which one makes $q(x, y) = 5x^2 + 4xy + 2y^2$ largest? Geometrically, we are looking for the point on the unit circle where the surface $z = q(x, y)$ is highest. Lesson 10-03 showed that $q = 6y_1^2 + y_2^2$ in the principal axes. Since $y_1^2 + y_2^2 = 1$, we have $q = 1 + 5y_1^2$, which is largest ($6$) when $y_1 = \pm 1$, i.e. $x = \pm\tfrac{1}{\sqrt5}(2, 1)$, and smallest ($1$) at $\pm\tfrac{1}{\sqrt5}(1, -2)$. These extreme values are exactly the eigenvalues of $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$.

**Question:** Does "the extreme values on the unit sphere equal the largest and smallest eigenvalues" hold for every symmetric $n \times n$ matrix, and what role do the remaining eigenvalues play when we add orthogonality constraints to previous eigenvectors?

This is the core of the **Rayleigh quotient** and the **Courant–Fischer theorem**, linking eigenvalues directly to constrained optimization and PCA.

## 2. Intuition and Exploration

### A weighted average of eigenvalues

As $x$ moves on the unit sphere $\lVert x \rVert = 1$, expand $x$ in the orthonormal eigenbasis $q_1, \dots, q_n$ as $x = \sum_{i=1}^n y_i q_i$ (i.e. $y = Q^Tx$). Then $\sum_{i=1}^n y_i^2 = 1$, and the quadratic form becomes

$$
x^T A x = \lambda_1 y_1^2 + \lambda_2 y_2^2 + \dots + \lambda_n y_n^2.
$$

Because the weights $y_i^2 \ge 0$ sum to $1$, $x^T A x$ is simply a **weighted average** of the eigenvalues $\lambda_1, \dots, \lambda_n$! An average can never exceed the largest number ($\lambda_1$) or fall below the smallest ($\lambda_n$). To achieve the maximum $\lambda_1$, we put all the weight on $y_1^2 = 1$ (so $x = \pm q_1$). If we forbid the $q_1$ direction ($x \perp q_1$, so $y_1 = 0$), the best we can do is put all weight on the second-largest eigenvalue $\lambda_2$!

### Interactive: Rayleigh quotient on the unit circle

{% include interactive-frame.html path="interactives/chapter10/dang_toan_phuong.html?mode=ray&lang=en" title="Interactive: Rayleigh quotient on the unit circle" description="Drag x on the circle and watch R(x) stay between the eigenvalues." height="640px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Rayleigh quotient).** For a real symmetric matrix $A$ and $x \neq 0$, the **Rayleigh quotient** is

$$
R(x) = \frac{x^TAx}{x^Tx}.
$$
</div>

Notice that $R(cx) = R(x)$ for every $c \neq 0$, so it suffices to consider unit vectors $\lVert x \rVert = 1$, for which $R(x) = x^TAx$. If $Ax = \lambda x$ then $R(x) = \lambda$.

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

<div class="content-box insight-box textbook-block" markdown="1">
**The Lagrange multiplier view.** Extrema of $x^TAx$ subject to $x^Tx = 1$ satisfy $\nabla(x^TAx) = \mu\nabla(x^Tx)$, i.e. $2Ax = 2\mu x$: the critical points are exactly the eigenvectors, and the value there is $x^TAx = \mu$. The largest eigenvalue gives the maximum, and the smallest gives the minimum.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Extrema with orthogonality constraints).** With the notation above,

$$
\lambda_2 = \max\{x^TAx : \lVert x \rVert = 1,\ x \perp q_1\},
$$

attained at $x = q_2$. More generally, $\lambda_k$ is the maximum of $x^TAx$ over unit vectors orthogonal to $q_1, \dots, q_{k-1}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $x \perp q_1$ then $y_1 = q_1^Tx = 0$, so $x^TAx = \sum_{i \ge 2}\lambda_iy_i^2 \le \lambda_2\sum_{i \ge 2}y_i^2 = \lambda_2$, attained at $y = e_2$ (i.e. $x = q_2$). The general case for $\lambda_k$ follows similarly by induction.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1.** Find the maximum and minimum of $q(x, y, z) = 2(x^2 + y^2 + z^2 + xy + yz + zx)$ on the unit sphere $x^2 + y^2 + z^2 = 1$.

Its symmetric matrix is $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$ with eigenvalues $\lambda_1 = 4$ and $\lambda_2 = \lambda_3 = 1$ (Example 2, Lesson 10-01).

Hence on the unit sphere:
- The maximum is $\max q = 4$, attained at $\pm\tfrac{1}{\sqrt3}(1, 1, 1)$.
- The minimum is $\min q = 1$, attained at every unit vector in the plane $x + y + z = 0$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Orthogonality-constrained maximum).** For $A = \begin{bmatrix} 4 & 1 & 0 \\ 1 & 4 & 0 \\ 0 & 0 & 2 \end{bmatrix}$, the eigenvalues are $\lambda_1 = 5$ with $q_1 = \tfrac{1}{\sqrt2}(1, 1, 0)^T$, $\lambda_2 = 3$ with $q_2 = \tfrac{1}{\sqrt2}(1, -1, 0)^T$, and $\lambda_3 = 2$ with $q_3 = (0, 0, 1)^T$.

Maximizing $x^T A x$ subject to $\lVert x \rVert = 1$ and $x \perp q_1$ (i.e. $x_1 + x_2 = 0$), Theorem 2 gives the maximum value $\lambda_2 = 3$, attained at $x = \pm q_2 = \pm\tfrac{1}{\sqrt2}(1, -1, 0)^T$.
</div>

## 5. Applications

Take mean-centered data with covariance matrix $C$. Project every point onto a unit direction $u$; the variance of the projections is $u^TCu$. The direction that keeps the most "information" (largest variance) solves $\max_{\lVert u \rVert = 1} u^TCu$: by Theorem 1, it is the eigenvector of $C$ with the largest eigenvalue. By Theorem 2, the second-best direction (orthogonal to the first) is the second eigenvector. These are the **principal components** of PCA (Chapter 11).

The Rayleigh quotient is also a remarkably accurate eigenvalue estimator in numerical computing: if $x$ is within $\varepsilon$ of an eigenvector, $R(x)$ is within $\mathcal{O}(\varepsilon^2)$ of the eigenvalue (quadratic accuracy!). Power iteration combined with the Rayleigh quotient converges very fast.

## 6. Exercises and Extensions

### Tier 1: Computational

1. Compute the Rayleigh quotient $R(x)$ of $A = \begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}$ at $x = (1, 0)^T$ and $x = (2, 0.9)^T$, and compare with $\lambda_{\max} = 5$ and $\lambda_{\min} = 0$.
2. Find $\max_{\lVert x \rVert = 1} x^T A x$ and $\min_{\lVert x \rVert = 1} x^T A x$ for $A = \begin{bmatrix} 1 & 3 \\ 3 & 1 \end{bmatrix}$, and state the unit vectors where they are attained.

<details markdown="1">
<summary>Answers & Hints (Tier 1)</summary>

1. At $x = (1, 0)^T$: $R(x) = \frac{4}{1} = 4$. At $x = (2, 0.9)^T$: $x^T A x = 4(4) + 4(2)(0.9) + 0.81 = 24.01$, $x^T x = 4.81$, so $R(x) = \frac{24.01}{4.81} \approx 4.9917$, very close to $\lambda_{\max} = 5$ because $(2, 0.9)$ is close to the eigenvector $(2, 1)$.
2. $\operatorname{tr} A = 2$, $\det A = -8 \implies \lambda_1 = 4$ (direction $(1, 1)$) and $\lambda_2 = -2$ (direction $(1, -1)$). Maximum $4$ at $\pm\tfrac{1}{\sqrt2}(1, 1)^T$; minimum $-2$ at $\pm\tfrac{1}{\sqrt2}(1, -1)^T$.

</details>

### Tier 2: Conceptual

3. Suppose a $3 \times 3$ symmetric matrix $A$ has eigenvalues $\lambda_1 = 7$, $\lambda_2 = 3$, $\lambda_3 = -1$. Can there exist a nonzero vector $x$ with $R(x) = 8$ or $R(x) = 0$? Explain.
4. In PCA, once the first principal component $q_1$ is found, why do we impose the orthogonality constraint $u \perp q_1$ when searching for the second principal component $q_2$?

<details markdown="1">
<summary>Answers & Hints (Tier 2)</summary>

3. No $x$ can give $R(x) = 8$, because Theorem 1 guarantees $-1 \le R(x) \le 7$ for all $x \neq 0$. By contrast, $R(x) = 0$ **is** possible (since $0$ lies between $-1$ and $7$): for example, take $x = \sqrt{1}\,q_1 + \sqrt{7}\,q_3$ so that $7y_1^2 - y_3^2 = 0$.
4. Without the constraint $u \perp q_1$, maximizing $u^T C u$ over $\lVert u \rVert = 1$ would simply return $q_1$ again. Requiring $u \perp q_1$ ensures the new direction is uncorrelated with the first component while capturing the maximum remaining variance $\lambda_2$.

</details>

### Tier 3: Analytical & Proofs

5. Let $A$ be real symmetric with eigenvalues $\lambda_1 \ge \dots \ge \lambda_n$ and unit eigenvector $q_1$ for $\lambda_1$. Suppose $x = q_1 + \varepsilon v$ with $v \perp q_1$ and $\lVert v \rVert = 1$. Prove that $R(x) = \lambda_1 - \mathcal{O}(\varepsilon^2)$, so the eigenvalue error is quadratic in the eigenvector error $\varepsilon$.
6. Prove the trace inequality for an $n \times n$ symmetric matrix $A$: if $U$ is an $n \times k$ matrix with orthonormal columns ($U^T U = I_k$), then $\operatorname{tr}(U^T A U) \le \lambda_1 + \dots + \lambda_k$ (Ky Fan's inequality).

<details markdown="1">
<summary>Answers & Hints (Tier 3)</summary>

5. Since $q_1 \perp v$, $x^T x = 1 + \varepsilon^2$. Also $q_1^T A v = \lambda_1 q_1^T v = 0$, so $x^T A x = q_1^T A q_1 + 2\varepsilon q_1^T A v + \varepsilon^2 v^T A v = \lambda_1 + \varepsilon^2 R(v)$. Therefore
   $$R(x) = \frac{\lambda_1 + \varepsilon^2 R(v)}{1 + \varepsilon^2} = \lambda_1 - \frac{\varepsilon^2(\lambda_1 - R(v))}{1 + \varepsilon^2},$$
   which differs from $\lambda_1$ by $\mathcal{O}(\varepsilon^2)$.
6. For $k = 1$, this is $u_1^T A u_1 \le \lambda_1$. In general, write $U = \begin{bmatrix} u_1 & \dots & u_k \end{bmatrix}$ and define $w_i = \sum_{j=1}^k (q_i^T u_j)^2$. Since the columns of $U$ are orthonormal, $0 \le w_i \le 1$ and $\sum_{i=1}^n w_i = k$. Expanding in the eigenbasis gives $\operatorname{tr}(U^T A U) = \sum_{i=1}^n \lambda_i w_i \le \sum_{i=1}^k \lambda_i$.

</details>

### Tier 4: Comparative & Critical Thinking

7. For a real symmetric matrix $A$, the maximum of $x^T A x$ on the unit sphere $\lVert x \rVert = 1$ is always $\lambda_{\max}(A)$. What happens if $A$ is **not symmetric**, such as $A = \begin{bmatrix} 0 & 4 \\ 0 & 0 \end{bmatrix}$? Compute $\lambda_{\max}(A)$ and $\max_{\lVert x \rVert = 1} x^T A x$ to see why symmetry is essential in Theorem 1.

<details markdown="1">
<summary>Answers & Hints (Tier 4)</summary>

For $A = \begin{bmatrix} 0 & 4 \\ 0 & 0 \end{bmatrix}$, both eigenvalues are $0$ ($\lambda_{\max} = 0$). Yet $x^T A x = 4x_1 x_2$: taking $x = \tfrac{1}{\sqrt2}(1, 1)^T$ ($\lVert x \rVert = 1$) gives $x^T A x = 2 > 0 = \lambda_{\max}$! In general, $x^T A x = x^T \left(\frac{A + A^T}{2}\right) x$, so the extrema of $x^T A x$ equal the eigenvalues of the **symmetric part** $\frac{A + A^T}{2} = \begin{bmatrix} 0 & 2 \\ 2 & 0 \end{bmatrix}$ (which has eigenvalues $\pm 2$), not those of $A$.

</details>

### Tier 5: Exploratory

8. Theorem 2 characterizes $\lambda_k$ by maximizing $R(x)$ on the orthogonal complement of $q_1, \dots, q_{k-1}$. If we do not know $q_1, \dots, q_{k-1}$ in advance, how can we characterize $\lambda_k$ using subspaces alone (the Courant–Fischer Min-Max Theorem: $\lambda_k = \max_{\dim V = k} \min_{x \in V \setminus \{0\}} R(x)$)? Test this formula on a $3 \times 3$ diagonal matrix for $k = 2$.

**Additional Practice.**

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

**Chapter 10 Problem Set (10 Problems)**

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
