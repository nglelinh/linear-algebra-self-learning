---
layout: post
title: "Orthogonal Diagonalization"
chapter: '10'
order: 2
lang: en
categories:
- chapter10
lesson_type: required
excerpt: "A = QΛQᵀ with Q orthogonal; the spectral decomposition A = Σ λᵢ qᵢqᵢᵀ and functions of symmetric matrices such as Aᵏ, A⁻¹, √A."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- orthogonally diagonalize a symmetric matrix: $A = Q\Lambda Q^T$;
- write the spectral decomposition $A = \sum\lambda_iq_iq_i^T$ as a sum of projections;
- compute $A^k$, $A^{-1}$ and $\sqrt{A}$ for a symmetric matrix.

</div>

## 1. Opening Problem

Ordinary diagonalization $A = PDP^{-1}$ (Lesson 09-04) requires computing $P^{-1}$—a step that is both expensive and numerically sensitive in high dimensions. For a symmetric matrix, the spectral theorem (Lesson 10-01) lets us choose $P = Q$ with orthonormal columns, so $Q^{-1} = Q^T$: the inverse comes for free.

For $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, $q_1 = \tfrac{1}{\sqrt2}(1, 1)$ (eigenvalue $3$) and $q_2 = \tfrac{1}{\sqrt2}(1, -1)$ (eigenvalue $1$), giving

$$
A = \underbrace{\frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}}_{Q}\begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}\underbrace{\frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}}_{Q^T}.
$$

**Question:** How can $A = Q\Lambda Q^T$ be rewritten as a sum of rank-$1$ matrices, and why does this let us compute matrix functions like $A^k$, $A^{-1}$, $\sqrt{A}$, or $e^{tA}$ simply by applying the scalar function to each eigenvalue?

Multiplying $Q\Lambda Q^T$ column by row splits $A$ into independent orthogonal projections onto its principal axes. Because those axes are mutually perpendicular, repeated matrix multiplications cancel all cross terms.

## 2. Intuition and Exploration

### Rotate, stretch, and rotate back

Evaluating $Ax = Q(\Lambda(Q^T x))$ is a three-step geometric pipeline:

1. **$Q^T x$ (rotate to the principal axes):** express $x$ in the orthonormal eigenbasis $q_1, \dots, q_n$.
2. **$\Lambda(Q^T x)$ (stretch independently):** scale the $i$-th coordinate by $\lambda_i$ without mixing axes.
3. **$Q(\dots)$ (rotate back):** return the result to the standard coordinates.

Viewing the same action term by term gives $A = \sum_{i=1}^n \lambda_i q_i q_i^T$: to compute $Ax$, project $x$ onto each principal axis $q_i$ (giving $q_i q_i^T x$), scale each projection by $\lambda_i$, and add them up. Since $q_i \perp q_j$, the rank-$1$ projections $P_i = q_i q_i^T$ satisfy $P_i^2 = P_i$ and $P_i P_j = 0$ for $i \neq j$. This mutual orthogonality is why applying a function $f$ to $A$ reduces to applying $f$ to each $\lambda_i$.

### Interactive: Orthogonal diagonalization

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=diag&preset=sym&lang=en" title="Interactive: orthogonal diagonalization A = QΛQᵀ" description="For symmetric A, P is a rotation (orthogonal): rotate to the principal axes, stretch by Λ, rotate back." height="660px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Orthogonal diagonalizability).** A matrix $A \in \mathbb{R}^{n \times n}$ is **orthogonally diagonalizable** if there exist an orthogonal matrix $Q$ ($Q^TQ = I$) and a diagonal matrix $\Lambda$ such that

$$
A = Q\Lambda Q^T.
$$
</div>

By the spectral theorem (Lesson 10-01), $A$ is orthogonally diagonalizable if and only if $A$ is symmetric. The procedure has three steps:

1. Find the (real) eigenvalues of $A$.
2. For each eigenvalue, find a basis of its eigenspace and orthonormalize it with Gram–Schmidt.
3. Put the unit vectors as the columns of $Q$ and the matching eigenvalues on the diagonal of $\Lambda$.

Multiplying out $Q\Lambda Q^T$ column by row yields the spectral decomposition:

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Spectral decomposition).** If $A$ is symmetric with orthonormal eigenvectors $q_1, \dots, q_n$ and eigenvalues $\lambda_1, \dots, \lambda_n$, then

$$
A = \lambda_1q_1q_1^T + \lambda_2q_2q_2^T + \dots + \lambda_nq_nq_n^T.
$$

Each $q_iq_i^T$ is the orthogonal projection onto the line $\operatorname{span}(q_i)$ (Lesson 07-04).
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Write $Q = \begin{bmatrix} q_1 & \dots & q_n \end{bmatrix}$ and $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Then $Q\Lambda = \begin{bmatrix} \lambda_1 q_1 & \dots & \lambda_n q_n \end{bmatrix}$. Multiplying on the right by $Q^T$ (whose rows are $q_1^T, \dots, q_n^T$) via the column–row product gives $A = Q\Lambda Q^T = \sum_{i=1}^n \lambda_i q_i q_i^T$.
</div>

Since the $P_i = q_iq_i^T$ are mutually orthogonal projections ($P_i P_j = 0$ for $i \neq j$ and $P_i^2 = P_i$), we have $A^k = \sum_{i=1}^n \lambda_i^k q_iq_i^T$. More generally:

<div class="textbook-definition" markdown="1">
**Definition 2 (Functions of a symmetric matrix).** For $A = Q\Lambda Q^T$ and a function $f$ defined at every eigenvalue $\lambda_i$ of $A$, define

$$
f(A) = Q\,f(\Lambda)\,Q^T = \sum_{i=1}^n f(\lambda_i)\,q_iq_i^T.
$$
</div>

Key special cases include:

- $A^{-1} = \sum\lambda_i^{-1}q_iq_i^T$ when every $\lambda_i \neq 0$.
- $\sqrt{A} = \sum\sqrt{\lambda_i}\,q_iq_i^T$ when every $\lambda_i \ge 0$; it is the unique symmetric matrix with nonnegative eigenvalues whose square is $A$.
- $e^{tA} = \sum e^{t\lambda_i}q_iq_i^T$ (Lesson 09-07).

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Spectral decomposition).** For $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, we have $q_1 = \tfrac{1}{\sqrt2}(1, 1)^T$ ($\lambda_1 = 3$) and $q_2 = \tfrac{1}{\sqrt2}(1, -1)^T$ ($\lambda_2 = 1$). The rank-$1$ projections are

$$
q_1q_1^T = \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}, \qquad q_2q_2^T = \frac{1}{2}\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}.
$$

Thus $3q_1q_1^T + 1\cdot q_2q_2^T = \tfrac12\begin{bmatrix} 4 & 2 \\ 2 & 4 \end{bmatrix} = A$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Powers and matrix square root).** Still for $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, applying $f(A) = \sum f(\lambda_i)q_i q_i^T$ gives

$$
A^k = \frac{3^k}{2}\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} + \frac12\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}, \qquad \sqrt{A} = \frac12\begin{bmatrix} \sqrt3 + 1 & \sqrt3 - 1 \\ \sqrt3 - 1 & \sqrt3 + 1 \end{bmatrix}.
$$

Check: the $(1,1)$ entry of $(\sqrt A)^2$ is $\tfrac14\big[(\sqrt3 + 1)^2 + (\sqrt3 - 1)^2\big] = \tfrac14 \cdot 8 = 2$, and the $(1,2)$ entry is $\tfrac14 \cdot 2(\sqrt3 + 1)(\sqrt3 - 1) = 1$, matching $A$.
</div>

## 5. Applications

In machine learning, data with covariance matrix $C$ (symmetric, positive eigenvalues) is often **whitened** before training: replace each centered data point $x$ with $C^{-1/2}x$, where

$$
C^{-1/2} = \sum_{i=1}^n \lambda_i^{-1/2} q_i q_i^T.
$$

The transformed data has covariance $C^{-1/2} C C^{-1/2} = I$: features are uncorrelated and have unit variance. Geometrically, ZCA whitening rotates to the principal axes, scales each axis by the inverse standard deviation $1/\sqrt{\lambda_i}$, and rotates back.

## 6. Exercises and Extensions

### Tier 1: Computational

1. Orthogonally diagonalize $A = \begin{bmatrix} 3 & 4 \\ 4 & -3 \end{bmatrix}$ as $Q\Lambda Q^T$ and write its spectral decomposition.
2. Use the spectral decomposition of $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$ ($\lambda_1 = 6$, $\lambda_2 = 1$) to compute $A^{-1}$ and $A^2$.

<details markdown="1">
<summary>Answers & Hints (Tier 1)</summary>

1. $\operatorname{tr} A = 0$ and $\det A = -25 \implies \lambda_1 = 5, \lambda_2 = -5$. For $\lambda_1 = 5$: $(A - 5I)v = 0 \implies q_1 = \frac{1}{\sqrt{5}}(2, 1)^T$. For $\lambda_2 = -5$: $q_2 = \frac{1}{\sqrt{5}}(-1, 2)^T$. Thus $Q = \frac{1}{\sqrt{5}}\begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}$, $\Lambda = \operatorname{diag}(5, -5)$, and $A = 5q_1q_1^T - 5q_2q_2^T$.
2. With $q_1 = \frac{1}{\sqrt{5}}(2, 1)^T$ and $q_2 = \frac{1}{\sqrt{5}}(1, -2)^T$:
   $A^{-1} = \frac{1}{6}q_1q_1^T + q_2q_2^T = \frac{1}{30}\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix} + \frac{1}{5}\begin{bmatrix} 1 & -2 \\ -2 & 4 \end{bmatrix} = \frac{1}{6}\begin{bmatrix} 2 & -2 \\ -2 & 5 \end{bmatrix}$.
   $A^2 = 36 q_1q_1^T + q_2q_2^T = \frac{1}{5}\begin{bmatrix} 145 & 70 \\ 70 & 40 \end{bmatrix} = \begin{bmatrix} 29 & 14 \\ 14 & 8 \end{bmatrix}$.

</details>

### Tier 2: Conceptual

3. In the spectral decomposition $A = \sum_{i=1}^n \lambda_i q_i q_i^T$, why does the sum of projections $\sum_{i=1}^n q_i q_i^T$ always equal the identity matrix $I$?
4. What condition must the eigenvalues of a symmetric matrix $A$ satisfy so that a real symmetric square root $\sqrt{A}$ exists, and so that $A^{-1}$ exists?

<details markdown="1">
<summary>Answers & Hints (Tier 2)</summary>

3. Since $q_1, \dots, q_n$ form an orthonormal basis of $\mathbb{R}^n$, $Q$ is orthogonal, so $\sum_{i=1}^n q_i q_i^T = Q I Q^T = Q Q^T = I$. Every vector equals the sum of its orthogonal projections onto the orthonormal basis.
4. For a real $\sqrt{A}$ to exist, all eigenvalues must be nonnegative ($\lambda_i \ge 0$). For $A^{-1}$ to exist, all eigenvalues must be nonzero ($\lambda_i \neq 0$).

</details>

### Tier 3: Analytical & Proofs

5. Let $A = Q\Lambda Q^T$ be symmetric and let $p(t) = c_0 + c_1 t + \dots + c_m t^m$ be any polynomial. Prove that $p(A) = c_0 I + c_1 A + \dots + c_m A^m$ equals $Q\,p(\Lambda)\,Q^T = \sum_{i=1}^n p(\lambda_i) q_i q_i^T$.
6. Prove that if $A$ is symmetric with all eigenvalues $\lambda_i \ge 0$, then $B = \sum_{i=1}^n \sqrt{\lambda_i}\,q_i q_i^T$ is the unique symmetric matrix with nonnegative eigenvalues satisfying $B^2 = A$.

<details markdown="1">
<summary>Answers & Hints (Tier 3)</summary>

5. Because $A^k = Q\Lambda^k Q^T$ for all $k \ge 0$ (including $A^0 = I = Q I Q^T$), we have $p(A) = \sum_{k=0}^m c_k Q\Lambda^k Q^T = Q\left(\sum_{k=0}^m c_k \Lambda^k\right)Q^T = Q\,p(\Lambda)\,Q^T = \sum_{i=1}^n p(\lambda_i) q_i q_i^T$.
6. Clearly $B^T = B$, its eigenvalues are $\sqrt{\lambda_i} \ge 0$, and $B^2 = \sum_i \lambda_i q_i q_i^T = A$. If another symmetric matrix $C$ has nonnegative eigenvalues $\mu_j \ge 0$ and $C^2 = A$, then every eigenspace of $C$ for $\mu_j$ lies inside the eigenspace of $A$ for $\lambda = \mu_j^2$; since $\mu_j \ge 0$ uniquely fixes $\mu_j = \sqrt{\lambda}$ on that eigenspace, $C = B$.

</details>

### Tier 4: Comparative & Critical Thinking

7. Compare two whitening transforms for a covariance matrix $C = Q\Lambda Q^T$: **PCA whitening** $W_{\text{PCA}} = \Lambda^{-1/2} Q^T$ and **ZCA whitening** $W_{\text{ZCA}} = Q\Lambda^{-1/2} Q^T$. Do both produce an identity covariance matrix $I$, and why is ZCA whitening often preferred for image data?

<details markdown="1">
<summary>Answers & Hints (Tier 4)</summary>

Both yield identity covariance: $W_{\text{PCA}} C W_{\text{PCA}}^T = \Lambda^{-1/2} Q^T (Q\Lambda Q^T) Q \Lambda^{-1/2} = I$, and $W_{\text{ZCA}} C W_{\text{ZCA}}^T = Q \Lambda^{-1/2} \Lambda \Lambda^{-1/2} Q^T = I$. However, $W_{\text{PCA}}$ leaves data in rotated principal-component coordinates, scrambling spatial structure in images, whereas $W_{\text{ZCA}}$ rotates back via $Q$ on the left so the whitened images remain as close as possible to the original images in mean-squared distance.

</details>

### Tier 5: Exploratory

8. If a real symmetric matrix $A$ has a negative eigenvalue (say $\lambda = -1$), we cannot take a real $\sqrt{A}$, but can we still define $\cos(A)$ and $\sin(A)$ via the spectral decomposition? Check whether the identity $\cos^2(A) + \sin^2(A) = I$ holds for every real symmetric matrix $A$.

**Additional Practice.**

**Exercise 1.** Orthogonally diagonalize $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$ and write its spectral decomposition.

<details>
<summary>Answer</summary>

$\lambda = 6$ with $q_1 = \tfrac{1}{\sqrt5}(2, 1)$, $\lambda = 1$ with $q_2 = \tfrac{1}{\sqrt5}(1, -2)$. $Q = \tfrac{1}{\sqrt5}\begin{bmatrix} 2 & 1 \\ 1 & -2 \end{bmatrix}$, $\Lambda = \operatorname{diag}(6, 1)$, $A = \tfrac65\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix} + \tfrac15\begin{bmatrix} 1 & -2 \\ -2 & 4 \end{bmatrix}$.

</details>

**Exercise 2.** Use the spectral decomposition to compute $A^{-1}$ for $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$.

<details>
<summary>Answer</summary>

$A^{-1} = \tfrac13 q_1q_1^T + q_2q_2^T = \tfrac16\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} + \tfrac12\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix} = \tfrac13\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$.

</details>

**Exercise 3.** Orthogonally diagonalize $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$ (Example 2, Lesson 10-01) and compute $A^k$.

<details>
<summary>Answer</summary>

With $P_1 = \tfrac13\mathbf{1}\mathbf{1}^T$ (projection onto $\mathbf{1}$) and $P_2 = I - P_1$ (projection onto the plane): $A = 4P_1 + P_2$, so $A^k = 4^kP_1 + P_2 = I + \tfrac{4^k - 1}{3}\mathbf{1}\mathbf{1}^T$.

</details>

**Exercise 4.** Prove: if $A$ is symmetric and $A^2 = A$, then $A$ is the orthogonal projection onto $\operatorname{Col}(A)$.

<details>
<summary>Answer</summary>

Eigenvalues satisfy $\lambda^2 = \lambda$, so $\lambda \in \{0, 1\}$. The spectral decomposition gives $A = \sum_{\lambda_i = 1}q_iq_i^T$, the orthogonal projection onto the span of the $q_i$ with eigenvalue $1$, which is $\operatorname{Col}(A)$.

</details>

**Exercise 5.** Orthogonally diagonalize $A = \begin{bmatrix} 7 & 2 \\ 2 & 4 \end{bmatrix}$ as $A = Q\Lambda Q^T$ and write its spectral decomposition.

<details markdown="1">
<summary>Answer</summary>

$\operatorname{tr} A = 11$ and $\det A = 24$, so $\lambda_1 = 8$ with $q_1 = \frac{1}{\sqrt{5}}(2, 1)$ and $\lambda_2 = 3$ with $q_2 = \frac{1}{\sqrt{5}}(-1, 2)$. Thus
$$Q = \frac{1}{\sqrt{5}}\begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}, \quad \Lambda = \operatorname{diag}(8, 3), \quad A = \frac{8}{5}\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix} + \frac{3}{5}\begin{bmatrix} 1 & -2 \\ -2 & 4 \end{bmatrix}.$$

</details>

**Exercise 6.** Compute the symmetric positive definite square root $\sqrt{A}$ of $A = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}$ such that $(\sqrt{A})^2 = A$.

<details markdown="1">
<summary>Answer</summary>

The eigenvalues are $\lambda_1 = 9$ with $q_1 = \frac{1}{\sqrt{2}}(1, 1)$ and $\lambda_2 = 1$ with $q_2 = \frac{1}{\sqrt{2}}(-1, 1)$. Hence
$$\sqrt{A} = Q\begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}Q^T = \frac{1}{2}\begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}\begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix} = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}.$$
Check: $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}^2 = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}$.

</details>

**Exercise 7.** Use orthogonal diagonalization to compute $e^{tA}$ for $A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$.

<details markdown="1">
<summary>Answer</summary>

Eigenvalues $\lambda_1 = 2$ with $q_1 = \frac{1}{\sqrt{2}}(1, 1)$ and $\lambda_2 = 0$ with $q_2 = \frac{1}{\sqrt{2}}(-1, 1)$. Thus
$$e^{tA} = e^{2t}q_1 q_1^T + e^0 q_2 q_2^T = \frac{e^{2t}}{2}\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} + \frac{1}{2}\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix} = \frac{1}{2}\begin{bmatrix} e^{2t}+1 & e^{2t}-1 \\ e^{2t}-1 & e^{2t}+1 \end{bmatrix}.$$

</details>

**Exercise 8.** Orthogonally diagonalize $A = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 2 & 0 \\ 1 & 0 & 1 \end{bmatrix}$.

<details markdown="1">
<summary>Answer</summary>

$\det(A - \lambda I) = (2 - \lambda)\left[(1 - \lambda)^2 - 1\right] = -\lambda(2 - \lambda)^2$, giving $\lambda = 2$ (multiplicity $2$) and $\lambda = 0$ (multiplicity $1$).
- $E_2$: orthonormal basis $\left\{(0, 1, 0),\, \frac{1}{\sqrt{2}}(1, 0, 1)\right\}$.
- $E_0$: orthonormal basis $\left\{\frac{1}{\sqrt{2}}(-1, 0, 1)\right\}$.
Thus $Q = \begin{bmatrix} 0 & 1/\sqrt{2} & -1/\sqrt{2} \\ 1 & 0 & 0 \\ 0 & 1/\sqrt{2} & 1/\sqrt{2} \end{bmatrix}$ and $\Lambda = \operatorname{diag}(2, 2, 0)$.

</details>

**Exercise 9.** Prove that if $A = Q\Lambda Q^T$ is orthogonally diagonalizable, then $\sum_{i,j} a_{ij}^2 = \operatorname{tr}(A^2) = \sum_{i=1}^n \lambda_i^2$.

<details markdown="1">
<summary>Answer</summary>

Since $A$ is symmetric, $\operatorname{tr}(A^2) = \operatorname{tr}(A^T A) = \sum_{i,j} a_{ij}^2$. On the other hand, $A^2 = Q\Lambda^2 Q^T$, and trace is similarity-invariant, so $\operatorname{tr}(A^2) = \operatorname{tr}(Q\Lambda^2 Q^T) = \operatorname{tr}(\Lambda^2) = \sum_{i=1}^n \lambda_i^2$.

</details>

**Exercise 10 (advanced).** Let $C$ be a symmetric covariance matrix with positive eigenvalues $\lambda_1, \dots, \lambda_n > 0$ and spectral decomposition $C = \sum_{i=1}^n \lambda_i q_i q_i^T$. Prove that the whitening matrix $W = C^{-1/2} = \sum_{i=1}^n \lambda_i^{-1/2} q_i q_i^T$ satisfies $W^T C W = I$.

<details markdown="1">
<summary>Answer</summary>

Write $C = Q\Lambda Q^T$ and $W = Q\Lambda^{-1/2}Q^T$. Since $W$ is symmetric, $W^T = W$, and therefore
$$W^T C W = (Q\Lambda^{-1/2}Q^T)(Q\Lambda Q^T)(Q\Lambda^{-1/2}Q^T) = Q\Lambda^{-1/2}\Lambda\Lambda^{-1/2}Q^T = QQ^T = I.$$

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Symmetric matrices: $A = Q\Lambda Q^T$, $Q^{-1} = Q^T$.
- Spectral decomposition: $A = \sum\lambda_iq_iq_i^T$, a weighted sum of projections onto the principal axes.
- $f(A) = Qf(\Lambda)Q^T$: $A^k$, $A^{-1}$, $\sqrt A$, $e^{tA}$.
- Application: whitening data with $C^{-1/2}$.
</div>
