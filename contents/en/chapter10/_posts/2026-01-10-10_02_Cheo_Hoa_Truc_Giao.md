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

## A motivating example

Ordinary diagonalization $A = PDP^{-1}$ (Lesson 09-04) requires computing $P^{-1}$. For a symmetric matrix, the spectral theorem (Lesson 10-01) lets us choose $P = Q$ with orthonormal columns, and then $Q^{-1} = Q^T$: the inverse comes for free.

For $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, $q_1 = \tfrac{1}{\sqrt2}(1, 1)$ (eigenvalue $3$), $q_2 = \tfrac{1}{\sqrt2}(1, -1)$ (eigenvalue $1$):

$$
A = \underbrace{\frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}}_{Q}\begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}\underbrace{\frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}}_{Q^T}.
$$

## Orthogonal diagonalization and the spectral decomposition

<div class="textbook-definition" markdown="1">
**Definition.** A matrix $A$ is **orthogonally diagonalizable** if $A = Q\Lambda Q^T$ with $Q$ orthogonal ($Q^TQ = I$) and $\Lambda$ diagonal.
</div>

By the spectral theorem, $A$ is orthogonally diagonalizable if and only if $A$ is symmetric. The procedure:

1. Find the (real) eigenvalues of $A$.
2. For each eigenvalue, find a basis of its eigenspace and orthonormalize it with Gram–Schmidt.
3. Put the unit vectors as the columns of $Q$ and the matching eigenvalues on the diagonal of $\Lambda$.

Multiplying out $Q\Lambda Q^T$ column by row:

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Spectral decomposition).** If $A$ is symmetric with orthonormal eigenvectors $q_1, \dots, q_n$ and eigenvalues $\lambda_1, \dots, \lambda_n$, then

$$
A = \lambda_1q_1q_1^T + \lambda_2q_2q_2^T + \dots + \lambda_nq_nq_n^T.
$$

Each $q_iq_i^T$ is the orthogonal projection onto the line $\operatorname{span}(q_i)$ (Lesson 07-04).
</div>

Geometrically: to compute $Ax$, project $x$ onto each principal axis, stretch each component by $\lambda_i$, and add up.

<div class="textbook-example" markdown="1">
**Example 1.** For $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$: $q_1q_1^T = \tfrac12\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, $q_2q_2^T = \tfrac12\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}$, and $3q_1q_1^T + 1\cdot q_2q_2^T = \tfrac12\begin{bmatrix} 4 & 2 \\ 2 & 4 \end{bmatrix} = A$.
</div>

## Functions of a symmetric matrix

Since the $q_iq_i^T$ are mutually orthogonal projections ($q_i^Tq_j = 0$ for $i \neq j$), $A^k = \sum\lambda_i^kq_iq_i^T$. More generally, for a function $f$ defined at the eigenvalues, define

$$
f(A) = Q\,f(\Lambda)\,Q^T = \sum f(\lambda_i)\,q_iq_i^T.
$$

- $A^{-1} = \sum\lambda_i^{-1}q_iq_i^T$ when every $\lambda_i \neq 0$.
- $\sqrt{A} = \sum\sqrt{\lambda_i}\,q_iq_i^T$ when every $\lambda_i \ge 0$; it is the unique symmetric matrix with nonnegative eigenvalues whose square is $A$.
- $e^{tA} = \sum e^{t\lambda_i}q_iq_i^T$ (Lesson 09-07).

<div class="textbook-example" markdown="1">
**Example 2.** For $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$:

$$
A^k = \frac{3^k}{2}\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} + \frac12\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}, \qquad \sqrt{A} = \frac12\begin{bmatrix} \sqrt3 + 1 & \sqrt3 - 1 \\ \sqrt3 - 1 & \sqrt3 + 1 \end{bmatrix}.
$$

Check: the $(1,1)$ entry of $(\sqrt A)^2$ is $\tfrac14\big[(\sqrt3 + 1)^2 + (\sqrt3 - 1)^2\big] = \tfrac14 \cdot 8 = 2$, and the $(1,2)$ entry is $\tfrac14 \cdot 2(\sqrt3 + 1)(\sqrt3 - 1) = 1$.
</div>

## Application: whitening data

In machine learning, data with covariance matrix $C$ (symmetric, positive eigenvalues) is often **whitened** before training: replace each point $x$ with $C^{-1/2}x$, where $C^{-1/2} = \sum\lambda_i^{-1/2}q_iq_i^T$. The new data has covariance $C^{-1/2}CC^{-1/2} = I$: the features are uncorrelated with equal variance. Geometrically: rotate to the principal axes, shrink each axis by its standard deviation, and rotate back.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=diag&preset=sym&lang=en" title="Interactive: orthogonal diagonalization A = QΛQᵀ" description="For symmetric A, P is a rotation (orthogonal): rotate to the principal axes, stretch by Λ, rotate back." height="660px" %}

## Exercises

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
