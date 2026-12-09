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

## 1. Opening Problem

In Chapter 09, we saw two "troublesome" matrices: the rotation matrix $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ has no real eigenvalues, and the shear matrix $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ is not diagonalizable. Now consider $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$. Its eigenvalues are $3$ with eigenvector $(1, 1)$ and $1$ with eigenvector $(1, -1)$. These two eigenvectors are not only linearly independent—they are **perpendicular**: $(1, 1) \cdot (1, -1) = 0$.

**Question:** What is it about the symmetry $A^T = A$ that guarantees every real symmetric matrix has real eigenvalues, orthogonal eigendirections, and is always diagonalizable—even when eigenvalues repeat?

This is no coincidence: it holds for every symmetric matrix ($A^T = A$). Symmetric matrices appear throughout mathematics and data science—covariance matrices, Hessians in optimization, stiffness matrices in mechanics, and $A^TA$ in least squares.

## 2. Intuition and Exploration

### No rotation, only stretching along perpendicular axes

A general linear transformation $x \mapsto Mx$ can stretch, rotate, and shear space simultaneously. When $A^T = A$, however, $A$ contains no pure rotational component: if we choose the right set of perpendicular coordinate axes, the action of $A$ is simply **independent stretching or shrinking** along each of those axes.

The algebraic key is symmetry with respect to the dot product: for all $x, y \in \mathbb{R}^n$,

$$
(Ax) \cdot y = (Ax)^T y = x^T A^T y = x^T A y = x \cdot (Ay).
$$

In other words, $A$ can move freely from the left slot of the dot product to the right slot without changing anything. This balance rules out complex eigenvalues (no hidden planar rotation) and forces eigenspaces for distinct eigenvalues to be orthogonal.

### Interactive: Eigenvectors of a symmetric matrix

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=eig&preset=sym&lang=en" title="Interactive: eigenvectors of a symmetric matrix are orthogonal" description="Edit A keeping a₁₂ = a₂₁: the two eigen-directions stay perpendicular and the eigenvalues real." height="660px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Real symmetric matrix).** A square matrix $A \in \mathbb{R}^{n \times n}$ is **real symmetric** if $A^T = A$, i.e. $a_{ij} = a_{ji}$ for all $i, j$. Its defining inner-product property is

$$
(Ax) \cdot y = x \cdot (Ay) \quad \text{for all } x, y \in \mathbb{R}^n.
$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** Let $A$ be a real symmetric matrix.

1. Every eigenvalue of $A$ (including complex roots of the characteristic polynomial) is real.
2. If $Au = \lambda u$ and $Av = \mu v$ with $\lambda \neq \mu$, then $u \cdot v = 0$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) Suppose $Av = \lambda v$ with $v \in \mathbb{C}^n$, $v \neq 0$. Let $\bar v$ be the complex conjugate. Since $A$ is real, $A\bar v = \bar\lambda\bar v$. Compute $\bar v^TAv$ two ways: $\bar v^T(Av) = \lambda\,\bar v^Tv$ and $(A\bar v)^Tv = \bar\lambda\,\bar v^Tv$ (using $A^T = A$). Since $\bar v^Tv = \sum\lvert v_i\rvert^2 > 0$, we get $\lambda = \bar\lambda$, so $\lambda$ is real.

(2) $\lambda(u \cdot v) = (Au) \cdot v = u \cdot (Av) = \mu(u \cdot v)$, so $(\lambda - \mu)(u \cdot v) = 0$, and since $\lambda \neq \mu$, $u \cdot v = 0$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Spectral theorem).** A real $n \times n$ matrix $A$ is symmetric if and only if $\mathbb{R}^n$ has an orthonormal basis of eigenvectors of $A$.
</div>

<div class="textbook-proof" markdown="1">
**Proof sketch.** "If": if $Q$ is orthogonal with eigenvector columns, then $A = Q\Lambda Q^T$ and $A^T = Q\Lambda^TQ^T = A$.

"Only if", by induction on $n$. By Theorem 1, $A$ has a real eigenvalue $\lambda_1$ with a unit eigenvector $q_1$. Let $W = q_1^{\perp}$. For $w \in W$: $(Aw) \cdot q_1 = w \cdot (Aq_1) = \lambda_1(w \cdot q_1) = 0$, so $A$ maps $W$ into $W$. The restriction of $A$ to $W$ (of dimension $n - 1$) is still "symmetric" in the sense $(Ax) \cdot y = x \cdot (Ay)$, so by induction $W$ has an orthonormal eigenbasis $q_2, \dots, q_n$. Adding $q_1$ gives the required basis.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Remark on repeated eigenvalues.** A symmetric matrix is **always** diagonalizable, even with repeated eigenvalues. When $\lambda$ has algebraic multiplicity $m$, its eigenspace has dimension exactly $m$; choose an orthonormal basis of it with Gram–Schmidt (Lesson 07-05). Eigenvectors from distinct eigenspaces are automatically orthogonal by Theorem 1.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1.** Find an orthonormal eigenbasis of $A = \begin{bmatrix} 1 & 2 \\ 2 & -2 \end{bmatrix}$.

The characteristic polynomial is $\det(A - \lambda I) = (\lambda - 1)(\lambda + 2) - 4 = \lambda^2 + \lambda - 6 = (\lambda - 2)(\lambda + 3)$, so the eigenvalues are $\lambda_1 = 2$ and $\lambda_2 = -3$.

- For $\lambda_1 = 2$: $A - 2I = \begin{bmatrix} -1 & 2 \\ 2 & -4 \end{bmatrix}$, giving eigenvector $v_1 = (2, 1)$.
- For $\lambda_2 = -3$: $A + 3I = \begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}$, giving eigenvector $v_2 = (1, -2)$.

Check orthogonality: $(2, 1) \cdot (1, -2) = 2 - 2 = 0$. Normalizing both vectors gives the orthonormal eigenbasis:

$$
q_1 = \frac{1}{\sqrt{5}}(2, 1), \qquad q_2 = \frac{1}{\sqrt{5}}(1, -2).
$$
</div>

<div class="textbook-example" markdown="1">
**Example 2 (a repeated eigenvalue).** Find an orthonormal eigenbasis of $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix} = I + \mathbf{1}\mathbf{1}^T$.

We have $A\mathbf{1} = 4\cdot\mathbf{1}$, and for every $v \perp \mathbf{1}$ we have $\mathbf{1}^T v = 0$, so $Av = v + \mathbf{1}(\mathbf{1}^T v) = v$. Thus the eigenvalues are $\lambda_1 = 4$ (multiplicity $1$) and $\lambda_2 = 1$ (multiplicity $2$), and the eigenspace $E_1$ is the plane $x_1 + x_2 + x_3 = 0$.

Choosing two orthogonal vectors in $x_1 + x_2 + x_3 = 0$ and normalizing (Gram–Schmidt) gives:

$$
q_1 = \frac{1}{\sqrt{3}}(1, 1, 1), \qquad q_2 = \frac{1}{\sqrt{2}}(1, -1, 0), \qquad q_3 = \frac{1}{\sqrt{6}}(1, 1, -2).
$$
</div>

## 5. Applications

The covariance matrix $C$ of a data set is symmetric. By the spectral theorem, $C$ has mutually perpendicular eigendirections; these are the **principal axes** of the point cloud, and the eigenvalues are the variances of the data along each axis. This is the foundation of Principal Component Analysis, or PCA (Chapter 11).

In mechanics, the inertia matrix of a rigid body is also symmetric; its eigendirections are the body's "balanced" principal axes of rotation, simplifying the equations of rigid-body motion.

## 6. Exercises and Extensions

### Tier 1: Computational

1. Find the eigenvalues and an orthonormal eigenbasis of $A = \begin{bmatrix} 3 & 2 \\ 2 & 0 \end{bmatrix}$.
2. Let $A = \begin{bmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{bmatrix}$. Verify that $v_1 = (1, 1, 1)^T$ and $v_2 = (1, -1, 0)^T$ are eigenvectors of $A$, and find a third eigenvector $v_3$ orthogonal to both $v_1$ and $v_2$.

<details markdown="1">
<summary>Answers & Hints (Tier 1)</summary>

1. The characteristic polynomial is $\lambda^2 - 3\lambda - 4 = (\lambda - 4)(\lambda + 1) = 0$, so $\lambda_1 = 4, \lambda_2 = -1$. For $\lambda_1 = 4$: $(A - 4I)v = 0 \implies v_1 = (2, 1)$. For $\lambda_2 = -1$: $(A + I)v = 0 \implies v_2 = (-1, 2)$. Orthonormal basis: $q_1 = \frac{1}{\sqrt{5}}(2, 1)^T$, $q_2 = \frac{1}{\sqrt{5}}(-1, 2)^T$.
2. $Av_1 = (2, 2, 2)^T = 2v_1$ (eigenvalue $2$); $Av_2 = (-1, 1, 0)^T = -v_2$ (eigenvalue $-1$). Since $A$ is symmetric, $v_3$ lies in the orthogonal complement of $v_1, v_2$: take $v_3 = (1, 1, -2)^T$ (orthogonal to both, with $Av_3 = (-1, -1, 2)^T = -v_3$).

</details>

### Tier 2: Conceptual

3. Explain why a $3 \times 3$ symmetric matrix with eigenvalue $\lambda = 5$ of algebraic multiplicity $2$ cannot have a $1$-dimensional eigenspace, unlike the non-symmetric matrix $\begin{bmatrix} 5 & 1 & 0 \\ 0 & 5 & 0 \\ 0 & 0 & 2 \end{bmatrix}$.
4. Suppose a real symmetric matrix $A$ has $u = (1, 2, -1)^T$ as an eigenvector for $\lambda = 3$. If $v = (2, a, 4)^T$ is an eigenvector for $\mu = -1$, what must $a$ be?

<details markdown="1">
<summary>Answers & Hints (Tier 2)</summary>

3. By the spectral theorem, $\mathbb{R}^3$ has an orthonormal basis of $3$ eigenvectors of $A$, so $A$ is always diagonalizable; geometric multiplicity always equals algebraic multiplicity ($2$). The non-symmetric upper-triangular matrix lacks a second independent eigenvector for $5$.
4. Since $\lambda \neq \mu$ and $A$ is symmetric, $u \cdot v = 0 \implies 1(2) + 2a + (-1)(4) = 0 \implies 2a - 2 = 0 \implies a = 1$.

</details>

### Tier 3: Analytical & Proofs

5. Let $A$ be a real symmetric $n \times n$ matrix satisfying $A^3 = A$. Prove that every eigenvalue of $A$ lies in $\{-1, 0, 1\}$ and that $A^2$ is an orthogonal projection.
6. Prove that if $A$ is real symmetric and invertible, then $A^{-1}$ is also real symmetric and shares the same eigenvectors as $A$.

<details markdown="1">
<summary>Answers & Hints (Tier 3)</summary>

5. If $Av = \lambda v$ ($v \neq 0$), then $A^3 v = \lambda^3 v = Av = \lambda v \implies \lambda^3 = \lambda \implies \lambda \in \{-1, 0, 1\}$. Thus $A^2$ is symmetric ($(A^2)^T = (A^T)^2 = A^2$) with eigenvalues $\lambda_i^2 \in \{0, 1\}$, so $A^2$ is an orthogonal projection.
6. $(A^{-1})^T = (A^T)^{-1} = A^{-1}$, so $A^{-1}$ is symmetric. If $Av = \lambda v$ with $\lambda \neq 0$, multiplying by $A^{-1}$ gives $v = \lambda A^{-1}v \implies A^{-1}v = \lambda^{-1}v$, so $v$ is also an eigenvector of $A^{-1}$ with eigenvalue $\lambda^{-1}$.

</details>

### Tier 4: Comparative & Critical Thinking

7. A student claims: "Every square matrix $A$ that has $n$ real eigenvalues and is diagonalizable must be symmetric." Is this claim true or false? Contrast it with the spectral theorem and give a $2 \times 2$ counterexample if false.

<details markdown="1">
<summary>Answers & Hints (Tier 4)</summary>

The claim is **false**. The spectral theorem requires an **orthonormal** eigenbasis ($A = Q\Lambda Q^T$), not merely a linearly independent one ($A = P\Lambda P^{-1}$). For example, $A = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}$ has distinct real eigenvalues $1$ and $2$ and is diagonalizable, yet its eigenvectors $(1, 0)$ and $(1, 1)$ are not perpendicular, and $A$ is not symmetric.

</details>

### Tier 5: Exploratory

8. The spectral theorem holds for real symmetric matrices ($A^T = A$). What happens when we generalize to complex **Hermitian** matrices ($A^* = \overline{A}^T = A$) or real **skew-symmetric** matrices ($A^T = -A$)? Experiment with a $2 \times 2$ and a $3 \times 3$ skew-symmetric matrix to conjecture what their eigenvalues and eigenvector orthogonality look like.

**Additional Practice.**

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

**Extra Practice: Spectral Theorem for Symmetric Matrices (10 Problems)**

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
