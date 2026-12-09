---
layout: post
title: "The Characteristic Polynomial"
chapter: '09'
order: 2
lang: en
categories:
- chapter09
lesson_type: required
excerpt: "Eigenvalues are the roots of det(A − λI) = 0; their sum is the trace and their product the determinant."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- form the characteristic polynomial $\det(A - \lambda I)$ and find the eigenvalues of $2 \times 2$ and $3 \times 3$ matrices;
- find eigenvectors by solving $(A - \lambda I)v = 0$;
- use $\operatorname{tr} A = \sum \lambda_i$ and $\det A = \prod \lambda_i$ to check results.

</div>

## 1. Opening Problem

In Lesson 09-01 we were *given* eigenvectors and checked them. For a general matrix like $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, we cannot guess directions in $\mathbb{R}^2$ by trial and error.

**Question:** How do we turn the geometric problem of "finding unrotated directions" into a systematic algebraic equation?

Theorem 1 of Lesson 09-01 gives the key: $\lambda$ is an eigenvalue exactly when $\det(A - \lambda I) = 0$. Here

$$
\det\begin{bmatrix} 4 - \lambda & 1 \\ 2 & 3 - \lambda \end{bmatrix} = (4 - \lambda)(3 - \lambda) - 2 = \lambda^2 - 7\lambda + 10 = (\lambda - 5)(\lambda - 2).
$$

The eigenvalues immediately appear as $5$ and $2$. A single quadratic equation replaces searching through every direction in the plane.

## 2. Intuition and Exploration

### From singularity to a degree-$n$ polynomial

As the parameter $\lambda$ varies, the matrix $A - \lambda I$ varies continuously, and $\det(A - \lambda I)$ is a degree-$n$ polynomial in $\lambda$. For almost all values of $\lambda$, $\det(A - \lambda I) \ne 0$, so $(A - \lambda I)v = 0$ has only the trivial solution $v = 0$. Precisely at the zeros of this polynomial ($\det(A - \lambda I) = 0$), the null space $\operatorname{Null}(A - \lambda I)$ suddenly jumps from $\{0\}$ to at least a line—those are the eigendirections.

For a $2 \times 2$ matrix, the characteristic polynomial depends only on two familiar invariants: the **trace** ($\operatorname{tr} A$, sum of diagonal entries) and the **determinant** ($\det A$).

### Interactive: The characteristic polynomial

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=eig&preset=gen&lang=en" title="Interactive: the characteristic polynomial" description="Pick sample matrices; the trace and determinant give the characteristic polynomial and the eigenvalues." height="660px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Characteristic polynomial).** The *characteristic polynomial* of an $n \times n$ matrix $A$ is

$$
p_A(\lambda) = \det(A - \lambda I).
$$

It is a polynomial of degree $n$ in $\lambda$, and the eigenvalues of $A$ are the roots of the *characteristic equation* $p_A(\lambda) = 0$.
</div>

Expanding the determinant, each term is a product of $n$ entries, each of the form $a_{ij}$ or $a_{ii} - \lambda$, so $p_A$ has degree $n$ with leading coefficient $(-1)^n$. Hence an $n \times n$ matrix has at most $n$ eigenvalues; by the fundamental theorem of algebra (Lesson 00-02), it has exactly $n$ complex eigenvalues counted with multiplicity.

**Procedure for eigenvalues and eigenvectors.**

1. Compute $p_A(\lambda) = \det(A - \lambda I)$ and solve $p_A(\lambda) = 0$.
2. For each eigenvalue $\lambda$, solve the homogeneous system $(A - \lambda I)v = 0$ by elimination.

<div class="content-box insight-box textbook-block" markdown="1">
**Sanity check.** In step 2, the matrix $A - \lambda I$ *must* be singular. If elimination gives only $v = 0$, the eigenvalue in step 1 was computed wrongly.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Trace and determinant).** If $\lambda_1, \dots, \lambda_n$ are the (complex, with multiplicity) eigenvalues of $A$, then

$$
\lambda_1 + \dots + \lambda_n = \operatorname{tr} A = a_{11} + \dots + a_{nn}, \qquad \lambda_1 \lambda_2 \cdots \lambda_n = \det A.
$$

For a $2 \times 2$ matrix: $p_A(\lambda) = \lambda^2 - (\operatorname{tr} A)\lambda + \det A$.
</div>

<div class="textbook-proof" markdown="1">
**Proof (sketch).** Write $p_A(\lambda) = (\lambda_1 - \lambda)\cdots(\lambda_n - \lambda)$. Setting $\lambda = 0$: $\det A = p_A(0) = \lambda_1 \cdots \lambda_n$. The coefficient of $\lambda^{n-1}$ on the right is $(-1)^{n-1}\sum \lambda_i$. In the expansion of $\det(A - \lambda I)$, only the diagonal product $\prod(a_{ii} - \lambda)$ contributes to $\lambda^{n-1}$ (every other term misses at least two diagonal entries), with coefficient $(-1)^{n-1}\sum a_{ii}$.
</div>

Immediate consequence: $A$ is invertible if and only if $0$ is not an eigenvalue of $A$.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Continuing the opening problem).** For $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, we found $\lambda = 5$ and $\lambda = 2$.
- For $\lambda = 5$: $A - 5I = \begin{bmatrix} -1 & 1 \\ 2 & -2 \end{bmatrix}$, the second row is $-2$ times the first, and the solutions satisfy $v_1 = v_2$: eigenvector $(1, 1)$.
- For $\lambda = 2$: $A - 2I = \begin{bmatrix} 2 & 1 \\ 2 & 1 \end{bmatrix}$, solutions $2v_1 + v_2 = 0$: eigenvector $(1, -2)$. Check: $A(1, -2) = (2, -4) = 2(1, -2)$.

Trace and determinant check: $5 + 2 = 7 = 4 + 3 = \operatorname{tr} A$ and $5 \cdot 2 = 10 = 12 - 2 = \det A$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (A structured $3 \times 3$ matrix).** Let $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$. Instead of expanding the $3 \times 3$ determinant, observe that $A = I + J$ where $J$ is the all-ones matrix. Then $J(1,1,1) = 3(1,1,1)$, and $J$ has rank 1, so $Jv = 0$ for every $v$ in the plane $v_1 + v_2 + v_3 = 0$. Hence the eigenvalues of $A$ are $1 + 3 = 4$ (eigenvector $(1,1,1)$) and $1 + 0 = 1$ (the two-dimensional plane $v_1 + v_2 + v_3 = 0$). The characteristic polynomial is $p_A(\lambda) = -(\lambda - 4)(\lambda - 1)^2$. Check: $4 + 1 + 1 = 6 = \operatorname{tr} A$ and $4 \cdot 1 \cdot 1 = 4 = \det A$.
</div>

## 5. Applications

**Vibration frequencies.** Two masses connected to each other and to two walls by three identical springs vibrate according to $x'' = -Kx$ with $K = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$ (in suitable units). Looking for solutions $x = v\cos(\omega t)$ leads to $Kv = \omega^2 v$: squared frequencies are eigenvalues of $K$. The characteristic polynomial $\lambda^2 - 4\lambda + 3$ gives $\lambda = 1$ and $3$: two *normal modes*, one with the masses moving together ($v = (1, 1)$, $\omega = 1$) and one with them moving opposite ($v = (1, -1)$, $\omega = \sqrt{3}$). Engineers compute such eigenvalues so that bridges and buildings do not resonate with wind or earthquakes.

## 6. Exercises and Extensions

### Tier 1: Computational

1. Form the characteristic polynomial, find the eigenvalues, and find one eigenvector per eigenvalue for $A = \begin{bmatrix} 5 & -2 \\ -2 & 2 \end{bmatrix}$.
2. A $2 \times 2$ matrix $B$ has $\operatorname{tr}(B) = -1$ and $\det(B) = -6$. Write down its characteristic polynomial and find both eigenvalues.

<details markdown="1">
<summary>Answers & Hints (Tier 1)</summary>

1. $p_A(\lambda) = \lambda^2 - 7\lambda + 6 = (\lambda - 6)(\lambda - 1)$, so $\lambda_1 = 6, \lambda_2 = 1$. For $\lambda = 6$: $A - 6I = \begin{bmatrix} -1 & -2 \\ -2 & -4 \end{bmatrix}$, eigenvector $(2, -1)$. For $\lambda = 1$: $A - I = \begin{bmatrix} 4 & -2 \\ -2 & 1 \end{bmatrix}$, eigenvector $(1, 2)$.
2. $p_B(\lambda) = \lambda^2 + \lambda - 6 = (\lambda + 3)(\lambda - 2)$, so the eigenvalues are $-3$ and $2$.

</details>

### Tier 2: Conceptual

3. Why must every $3 \times 3$ matrix with real entries have at least one real eigenvalue?
4. If you know that a $3 \times 3$ matrix $A$ satisfies $\det A = 0$, which value is guaranteed to be an eigenvalue of $A$?

<details markdown="1">
<summary>Answers & Hints (Tier 2)</summary>

3. The characteristic polynomial $p_A(\lambda)$ has degree $3$ with real coefficients. Every odd-degree real polynomial has at least one real root because $\lim_{\lambda \to -\infty} p_A(\lambda)$ and $\lim_{\lambda \to +\infty} p_A(\lambda)$ have opposite signs.
4. Since $\det A = \lambda_1 \lambda_2 \lambda_3 = 0$, at least one eigenvalue must be $0$ (equivalently, $A - 0I = A$ is singular).

</details>

### Tier 3: Analytical & Proofs

5. Prove that for any square matrix $A$ and any real number $c$, the characteristic polynomial of $A + cI$ satisfies $p_{A + cI}(\lambda) = p_A(\lambda - c)$, and deduce that the eigenvalues of $A + cI$ are $\lambda_i + c$.
6. Let $A$ be a $2 \times 2$ matrix with trace $0$ and determinant $-1$. Prove that $A^2 = I$.

<details markdown="1">
<summary>Answers & Hints (Tier 3)</summary>

5. $p_{A + cI}(\lambda) = \det((A + cI) - \lambda I) = \det(A - (\lambda - c)I) = p_A(\lambda - c)$. Hence $\lambda$ is a root of $p_{A + cI}$ if and only if $\lambda - c$ is an eigenvalue of $A$.
6. By Theorem 1, $p_A(\lambda) = \lambda^2 - 0 \cdot \lambda - 1 = \lambda^2 - 1 = (\lambda - 1)(\lambda + 1)$, so $A$ has two distinct eigenvalues $1$ and $-1$ with linearly independent eigenvectors $v_1, v_2$. Since $A^2 v_1 = 1^2 v_1 = v_1$ and $A^2 v_2 = (-1)^2 v_2 = v_2$ on a basis of $\mathbb{R}^2$, we conclude $A^2 = I$.

</details>

### Tier 4: Comparative & Critical Thinking

7. A student attempts to find the eigenvalues of $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ by mistakenly solving $\det(A + \lambda I) = 0$ instead of $\det(A - \lambda I) = 0$, obtaining $\lambda = -3, -1$. How is this mistake related to the true eigenvalues of $A$, and how does a quick trace check immediately catch the sign error?

<details markdown="1">
<summary>Answers & Hints (Tier 4)</summary>

Solving $\det(A + \lambda I) = \det(A - (-\lambda)I) = 0$ actually finds the **negatives** of the eigenvalues (the eigenvalues of $-A$). Checking the trace catches the error immediately: $\operatorname{tr} A = 2 + 2 = 4$, whereas the sum of the mistaken roots is $(-3) + (-1) = -4 \ne 4$.

</details>

### Tier 5: Exploratory

8. Consider the family of matrices $A_t = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ t & 0 & 0 \end{bmatrix}$ depending on a parameter $t \in \mathbb{R}$. Compute $p_{A_t}(\lambda)$ and investigate for which values of $t$ the matrix $A_t$ has three distinct real eigenvalues, one real and two complex conjugate eigenvalues, or only $0$ as an eigenvalue.

**Additional Practice.**

**Exercise 1.** Find the eigenvalues and eigenvectors of $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$.

<details>
<summary>Answer</summary>

$p(\lambda) = \lambda^2 - 2\lambda - 3 = (\lambda - 3)(\lambda + 1)$. $\lambda = 3$: $(1, 1)$; $\lambda = -1$: $(1, -1)$.

</details>

**Exercise 2.** Find the eigenvalues and eigenvectors of $A = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 3 & 0 \\ 2 & -4 & 2 \end{bmatrix}$.

<details>
<summary>Answer</summary>

Expanding along column 3: $p(\lambda) = (2 - \lambda)\left[(1 - \lambda)(3 - \lambda)\right]$, so $\lambda = 1, 2, 3$. Eigenvectors: $\lambda = 1$: $(1, 0, -2)$; $\lambda = 2$: $(0, 0, 1)$; $\lambda = 3$: $(1, 1, -2)$. Trace check: $1 + 2 + 3 = 6 = 1 + 3 + 2$.

</details>

**Exercise 3.** A $2 \times 2$ matrix has trace $6$ and determinant $8$. Find its eigenvalues.

<details>
<summary>Answer</summary>

$\lambda^2 - 6\lambda + 8 = 0$, so $\lambda = 2$ and $4$.

</details>

**Exercise 4.** Prove: if $A^2 = 0$, every eigenvalue of $A$ is $0$. Give an example of such an $A \ne 0$.

<details>
<summary>Answer</summary>

If $Av = \lambda v$, $v \ne 0$, then $0 = A^2v = \lambda^2v$, so $\lambda = 0$. Example: $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$.

</details>

**Exercise 5 (advanced).** Prove that similar matrices $B = P^{-1}AP$ have the same characteristic polynomial.

<details>
<summary>Answer</summary>

$B - \lambda I = P^{-1}(A - \lambda I)P$, so $\det(B - \lambda I) = \det(P^{-1})\det(A - \lambda I)\det P = \det(A - \lambda I)$. So eigenvalues, trace and determinant belong to the linear map, independent of the basis (Lesson 06-05).

</details>

**Exercise 6.** Find the characteristic polynomial, eigenvalues, and eigenvectors of $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$.

<details markdown="1">
<summary>Answer</summary>

$p_A(\lambda) = \lambda^2 - 7\lambda + 10 = (\lambda - 5)(\lambda - 2)$, so the eigenvalues are $5$ and $2$. Eigenvectors: $\lambda = 5$: $(1, 1)$; $\lambda = 2$: $(1, -2)$.

</details>

**Exercise 7.** Find the eigenvalues and eigenvectors of the upper triangular matrix $A = \begin{bmatrix} 2 & 1 & 1 \\ 0 & 3 & 2 \\ 0 & 0 & -1 \end{bmatrix}$.

<details markdown="1">
<summary>Answer</summary>

Since $A$ is upper triangular, its eigenvalues lie on the diagonal: $\lambda = 2, 3, -1$.
- $\lambda = 2$: $(1, 0, 0)$.
- $\lambda = 3$: $(1, 1, 0)$.
- $\lambda = -1$: $(1, 3, -6)$.

</details>

**Exercise 8.** A $2 \times 2$ matrix $A$ has eigenvalues $3$ and $-5$. Find $\operatorname{tr}(A^2)$, $\det(A^2)$, and $\det(A + 2I)$.

<details markdown="1">
<summary>Answer</summary>

The eigenvalues of $A^2$ are $3^2 = 9$ and $(-5)^2 = 25$, so $\operatorname{tr}(A^2) = 9 + 25 = 34$ and $\det(A^2) = 9 \cdot 25 = 225$. The eigenvalues of $A + 2I$ are $3 + 2 = 5$ and $-5 + 2 = -3$, so $\det(A + 2I) = 5 \cdot (-3) = -15$.

</details>

**Exercise 9.** For which real values of $k$ does $A = \begin{bmatrix} 1 & k \\ 4 & 1 \end{bmatrix}$ have: (a) two distinct real eigenvalues; (b) a repeated real eigenvalue; (c) no real eigenvalues?

<details markdown="1">
<summary>Answer</summary>

$p_A(\lambda) = (1 - \lambda)^2 - 4k = \lambda^2 - 2\lambda + (1 - 4k)$, with discriminant $\Delta = 4 - 4(1 - 4k) = 16k$.
(a) $k > 0$; (b) $k = 0$; (c) $k < 0$.

</details>

**Exercise 10.** Prove that for any $n \times n$ matrix $A$, the constant term of $p_A(\lambda) = \det(A - \lambda I)$ is $\det A$, and for a $3 \times 3$ matrix $A$, the coefficient of $\lambda^2$ is $-\operatorname{tr} A$.

<details markdown="1">
<summary>Answer</summary>

Setting $\lambda = 0$ gives $p_A(0) = \det A$, which is the constant term. For $3 \times 3$, in the expansion of $\det(A - \lambda I)$, only the diagonal product $(a_{11} - \lambda)(a_{22} - \lambda)(a_{33} - \lambda)$ contains $\lambda^3$ and $\lambda^2$ (every other term uses at most one diagonal entry, so its degree in $\lambda$ is at most $1$). Thus the $\lambda^2$ coefficient is $-(a_{11} + a_{22} + a_{33}) = -\operatorname{tr} A$.

</details>

**Exercise 11 (advanced).** Let $A = uv^T \in \mathbb{R}^{n \times n}$ be a rank-$1$ matrix with $u, v \ne 0$. Find all eigenvalues of $A$ and the dimensions of their eigenspaces.

<details markdown="1">
<summary>Answer</summary>

Since $\operatorname{rank}(A) = 1$, $\dim \operatorname{Null}(A) = n - 1$, so $\lambda = 0$ is an eigenvalue with $\dim E_0 \ge n - 1$. Also $Au = (uv^T)u = (v^T u)u$, so $\lambda = v^T u$ is an eigenvalue with eigenvector $u$. If $v^T u \ne 0$, the eigenvalues are $v^T u$ (multiplicity $1$) and $0$ (multiplicity $n - 1$); if $v^T u = 0$, every eigenvalue is $0$ and $\dim E_0 = n - 1$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- The characteristic polynomial $p_A(\lambda) = \det(A - \lambda I)$ has degree $n$; its roots are the eigenvalues.
- Eigenvectors: solve $(A - \lambda I)v = 0$; this matrix must be singular.
- $\sum \lambda_i = \operatorname{tr} A$, $\prod \lambda_i = \det A$; for $2 \times 2$: $p_A(\lambda) = \lambda^2 - (\operatorname{tr} A)\lambda + \det A$.
- Similar matrices have the same characteristic polynomial.
</div>
