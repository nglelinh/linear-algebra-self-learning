---
layout: post
title: "Eigenspaces and Multiplicities"
chapter: '09'
order: 3
lang: en
categories:
- chapter09
lesson_type: required
excerpt: "The eigenspace Null(A − λI); algebraic and geometric multiplicity, and why the geometric never exceeds the algebraic."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- find a basis of the eigenspace $E_\lambda = \operatorname{Null}(A - \lambda I)$;
- distinguish the algebraic and geometric multiplicity of an eigenvalue;
- use $1 \le$ geometric multiplicity $\le$ algebraic multiplicity to predict how many independent eigenvectors exist.

</div>

## 1. Opening Problem

Consider the two matrices

$$
A = \begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix}, \qquad B = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}.
$$

Both have the same characteristic polynomial $(\lambda - 2)^2$ and the same double eigenvalue $\lambda = 2$. Yet $A = 2I$ doubles *every* vector: every direction in the plane is an eigendirection. Meanwhile, $B$ is a shear combined with scaling and keeps only the $x$-axis: $B - 2I = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ has only a one-dimensional null space.

**Question:** Why do two matrices with the exact same root repetition count for $\lambda = 2$ in their characteristic polynomial have different numbers of independent eigendirections, and how do we measure these two kinds of "multiplicity"?

The repetition count in the characteristic polynomial is the *algebraic multiplicity*, while the dimension of the space of eigenvectors for $\lambda$ is the *geometric multiplicity*. The geometric multiplicity can fall short of the algebraic multiplicity—and that shortfall determines whether a matrix has enough eigenvectors to form a basis.

## 2. Intuition and Exploration

### Subspaces of invariant directions

Instead of looking at eigenvectors one by one, we gather all eigenvectors for the same eigenvalue $\lambda$ (together with $0$) into a set $E_\lambda$. If $u, v \in E_\lambda$, then $A(c_1 u + c_2 v) = \lambda(c_1 u + c_2 v)$, so $E_\lambda$ is a genuine **subspace**: it may be a line ($\dim E_\lambda = 1$), a plane ($\dim E_\lambda = 2$), or larger.

When $\lambda$ appears $m$ times as a root of $p_A(\lambda)$, we might hope for $m$ independent eigendirections; however, a shear such as $B = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$ tilts other directions off-axis, causing the geometric multiplicity to drop below $m$.

### Interactive: Eigenspaces and multiplicity

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=eig&preset=shear&lang=en" title="Interactive: eigenspaces and multiplicity" description="Compare 2I (every vector is an eigenvector) with a shear (double λ but only one eigen-direction)." height="660px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Eigenspace).** For an eigenvalue $\lambda$ of $A$, the *eigenspace* is

$$
E_\lambda = \operatorname{Null}(A - \lambda I) = \{v : Av = \lambda v\}.
$$

It consists of all eigenvectors for $\lambda$ together with $0$, and it is a subspace.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Algebraic and geometric multiplicity).** For an eigenvalue $\lambda$ of $A$:

- the *algebraic multiplicity* is the number of times $\lambda$ is a root of the characteristic polynomial (the exponent of $(\lambda - \lambda_0)$ in the factorization of $p_A$);
- the *geometric multiplicity* is $\dim E_\lambda = n - \operatorname{rank}(A - \lambda I)$, the maximum number of independent eigenvectors for $\lambda$.
</div>

In the opening problem, $\lambda = 2$ has algebraic multiplicity $2$ for both matrices; its geometric multiplicity is $2$ for $A$ and $1$ for $B$.

<div class="textbook-theorem" markdown="1">
**Theorem 1.** For every eigenvalue $\lambda$: $1 \le \text{geometric multiplicity} \le \text{algebraic multiplicity}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The geometric multiplicity is $\ge 1$ because $\lambda$ has at least one eigenvector. Let $g = \dim E_\lambda$, choose a basis $v_1, \dots, v_g$ of $E_\lambda$, extend it to a basis of $\mathbb{R}^n$, and put these vectors as the columns of $P$. Then $P^{-1}AP = \begin{bmatrix} \lambda I_g & * \\ 0 & C \end{bmatrix}$, since $A$ sends the first $g$ columns to $\lambda v_i$. Similar matrices share the characteristic polynomial, which here is $(\lambda_0 - \lambda)^g \det(C - \lambda I)$ (with $\lambda_0$ the eigenvalue in question), so $(\lambda - \lambda_0)^g$ divides $p_A$: the algebraic multiplicity is at least $g$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Practical corollary.** If an eigenvalue is a simple root (algebraic multiplicity $1$), its geometric multiplicity is *automatically* $1$. A gap between the two multiplicities can only occur for repeated eigenvalues (algebraic multiplicity $\ge 2$).
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Full set of 3 independent eigenvectors).** For $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$ (Example 2, Lesson 09-02), $p_A(\lambda) = -(\lambda - 4)(\lambda - 1)^2$.

- $\lambda = 1$, algebraic multiplicity $2$. $A - I$ is the all-ones matrix, of rank $1$, so $\dim E_1 = 3 - 1 = 2$. Basis: $(1, -1, 0)$, $(1, 0, -1)$. Geometric multiplicity $2$.
- $\lambda = 4$, algebraic multiplicity $1$, so the geometric multiplicity is also $1$: $E_4 = \operatorname{span}\{(1, 1, 1)\}$.

The geometric multiplicities add up to $3$: $A$ has three independent eigenvectors, enough for a basis of $\mathbb{R}^3$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Deficient eigenvectors).** For $C = \begin{bmatrix} 3 & 1 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 5 \end{bmatrix}$ (upper triangular): eigenvalues $3$ (algebraic multiplicity $2$) and $5$ (algebraic multiplicity $1$). $C - 3I = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 2 \end{bmatrix}$ has rank $2$, so $\dim E_3 = 3 - 2 = 1$, $E_3 = \operatorname{span}\{e_1\}$. The geometric multiplicities add up to only $1 + 1 = 2 < 3$: $C$ does not have three independent eigenvectors.
</div>

These two examples point to the criterion used in Lesson 09-04: a matrix has a basis of eigenvectors exactly when, for every eigenvalue, the geometric multiplicity equals the algebraic multiplicity (and the characteristic polynomial factors completely).

## 5. Applications

**Degenerate states in quantum mechanics.** In quantum mechanics, the energy levels of a system are the eigenvalues of a symmetric operator (matrix) called the Hamiltonian, and the states are its eigenvectors. An energy level with geometric multiplicity greater than $1$ is called *degenerate*: several independent states share one energy, usually because of a symmetry of the system (like $A$ in Example 1, which is symmetric under permuting the three coordinates). In a magnetic field the symmetry breaks and the degenerate level splits into several nearby levels (the Zeeman effect), visible in a spectrometer.

## 6. Exercises and Extensions

### Tier 1: Computational

1. Find the eigenvalues, algebraic and geometric multiplicities, and a basis for each eigenspace of $A = \begin{bmatrix} 3 & 0 & 0 \\ 2 & 3 & 0 \\ 0 & 0 & -1 \end{bmatrix}$.
2. Let $B = \begin{bmatrix} 1 & 2 & 1 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$. Compute $\operatorname{rank}(B - I)$ and deduce the geometric multiplicity and a basis of $E_1$.

<details markdown="1">
<summary>Answers & Hints (Tier 1)</summary>

1. Lower triangular, so the eigenvalues are $3$ (algebraic multiplicity $2$) and $-1$ (algebraic multiplicity $1$).
   - For $\lambda = 3$: $A - 3I = \begin{bmatrix} 0 & 0 & 0 \\ 2 & 0 & 0 \\ 0 & 0 & -4 \end{bmatrix}$ has rank $2$, so $\dim E_3 = 3 - 2 = 1$, basis $\{(0, 1, 0)\}$.
   - For $\lambda = -1$: $A + I = \begin{bmatrix} 4 & 0 & 0 \\ 2 & 4 & 0 \\ 0 & 0 & 0 \end{bmatrix}$ has rank $2$, so $\dim E_{-1} = 1$, basis $\{(0, 0, 1)\}$.
2. $B - I = \begin{bmatrix} 0 & 2 & 1 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}$ has rank $1$, so the geometric multiplicity is $3 - 1 = 2$. Solving $2x_2 + x_3 = 0$ gives basis $E_1 = \operatorname{span}\{(1, 0, 0), (0, 1, -2)\}$.

</details>

### Tier 2: Conceptual

3. Why do the geometric multiplicities of a $3 \times 3$ matrix with three distinct real eigenvalues always sum to $3$?
4. Two matrices with the same characteristic polynomial necessarily have the same algebraic multiplicities for all eigenvalues. Does that guarantee they have the same geometric multiplicities? Explain briefly.

<details markdown="1">
<summary>Answers & Hints (Tier 2)</summary>

3. Since $p_A(\lambda)$ has degree $3$ and $3$ distinct roots, each eigenvalue has algebraic multiplicity $1$. By Theorem 1, $1 \le \text{geometric multiplicity} \le 1$, so every geometric multiplicity equals $1$; their sum is $1 + 1 + 1 = 3$.
4. No. For example, $A = \begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix}$ and $B = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$ share $p(\lambda) = (\lambda - 2)^2$ (algebraic multiplicity $2$), yet $\dim E_2(A) = 2$ while $\dim E_2(B) = 1$.

</details>

### Tier 3: Analytical & Proofs

5. Prove that if $\lambda_1 \ne \lambda_2$, then $E_{\lambda_1} \cap E_{\lambda_2} = \{0\}$.
6. Let $A$ be an $n \times n$ matrix and $P$ be invertible, and set $B = P^{-1}AP$. Prove that $v \in E_\lambda(B)$ if and only if $Pv \in E_\lambda(A)$, and deduce that $\dim E_\lambda(B) = \dim E_\lambda(A)$.

<details markdown="1">
<summary>Answers & Hints (Tier 3)</summary>

5. If $v \in E_{\lambda_1} \cap E_{\lambda_2}$, then $Av = \lambda_1 v$ and $Av = \lambda_2 v$. Subtracting gives $(\lambda_1 - \lambda_2)v = 0$. Since $\lambda_1 \ne \lambda_2$, we must have $v = 0$.
6. $Bv = \lambda v \iff P^{-1}APv = \lambda v \iff A(Pv) = \lambda(Pv)$. Since $P$ is an invertible linear map (a bijection), it maps a basis of $E_\lambda(B)$ to a basis of $E_\lambda(A)$, so the two eigenspaces have the same dimension.

</details>

### Tier 4: Comparative & Critical Thinking

7. A student sees that the characteristic polynomial of a $3 \times 3$ matrix $M$ is $-(\lambda - 2)^3$, and concludes: *"Since $\lambda = 2$ has algebraic multiplicity $3$, the eigenspace $E_2$ must be a line ($\dim E_2 = 1$)."* What is wrong with this reasoning, and which values of $\dim E_2$ are actually possible?

<details markdown="1">
<summary>Answers & Hints (Tier 4)</summary>

The reasoning mistakenly assumes that geometric multiplicity is always minimal or uniquely determined by algebraic multiplicity. By Theorem 1, $1 \le \dim E_2 \le 3$, so $\dim E_2$ can be $1$, $2$, or $3$ (realized by non-similar matrices such as $\begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 1 \\ 0 & 0 & 2 \end{bmatrix}$, $\begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{bmatrix}$, and $2I_3$).

</details>

### Tier 5: Exploratory

8. Let $N$ be a nonzero nilpotent $4 \times 4$ matrix ($N^k = 0$ for some $k \ge 2$). Every eigenvalue of $N$ is $0$, so $p_N(\lambda) = \lambda^4$. Construct examples of such matrices $N$ whose geometric multiplicity $\dim E_0$ equals $1$, $2$, and $3$, and explain why $\dim E_0$ can never equal $4$ when $N \ne 0$.

**Additional Practice.**

**Exercise 1.** Find the eigenvalues, algebraic and geometric multiplicities, and bases of the eigenspaces of $\begin{bmatrix} 5 & 0 & 0 \\ 0 & 5 & 0 \\ 1 & 0 & 5 \end{bmatrix}$.

<details>
<summary>Answer</summary>

Lower triangular, so the only eigenvalue is $5$, with algebraic multiplicity $3$. $A - 5I$ has a single nonzero entry at position $(3, 1)$, so it has rank 1 and $\dim E_5 = 2$, with basis $e_2$, $e_3$.

</details>

**Exercise 2.** For which $a$ does $\begin{bmatrix} 1 & a \\ 0 & 1 \end{bmatrix}$ have geometric multiplicity $2$ for $\lambda = 1$?

<details>
<summary>Answer</summary>

We need $A - I = \begin{bmatrix} 0 & a \\ 0 & 0 \end{bmatrix}$ to have rank $0$, i.e. $a = 0$.

</details>

**Exercise 3.** Let $P$ be the projection onto a plane $W$ in $\mathbb{R}^3$. Find its eigenspaces and multiplicities.

<details>
<summary>Answer</summary>

$E_1 = W$ (multiplicity $2$) and $E_0 = W^\perp$ (multiplicity $1$). Algebraic and geometric multiplicities agree, since the geometric ones already add up to $3$.

</details>

**Exercise 4 (advanced).** Prove: if $AB = BA$ and $v \in E_\lambda(A)$, then $Bv \in E_\lambda(A)$. (Eigenspaces of $A$ are invariant under $B$.)

<details>
<summary>Answer</summary>

$A(Bv) = B(Av) = B(\lambda v) = \lambda (Bv)$. This is the key step in simultaneously diagonalizing commuting matrices.

</details>

**Exercise 5.** Find the eigenvalues, algebraic multiplicities, geometric multiplicities, and bases of the eigenspaces of $A = \begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{bmatrix}$.

<details markdown="1">
<summary>Answer</summary>

- $\lambda = 2$: algebraic multiplicity $2$. $A - 2I = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}$ has rank $2$, so geometric multiplicity is $3 - 2 = 1$, with basis $\{(1, 0, 0)\}$.
- $\lambda = 3$: algebraic multiplicity $1$, geometric multiplicity $1$, with basis $\{(0, 0, 1)\}$.

</details>

**Exercise 6.** For $A = \begin{bmatrix} 4 & 1 & 0 \\ 0 & 4 & 1 \\ 0 & 0 & 4 \end{bmatrix}$, find the algebraic multiplicity, geometric multiplicity, and a basis of the eigenspace $E_4$.

<details markdown="1">
<summary>Answer</summary>

$p_A(\lambda) = (4 - \lambda)^3$, so $\lambda = 4$ has algebraic multiplicity $3$. Since $A - 4I = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}$ has rank $2$, the geometric multiplicity is $3 - 2 = 1$, and $E_4 = \operatorname{span}\{(1, 0, 0)\}$.

</details>

**Exercise 7.** For which values of $a, b \in \mathbb{R}$ does $A = \begin{bmatrix} 2 & a & b \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{bmatrix}$ have geometric multiplicity $3$ for $\lambda = 2$? When is the geometric multiplicity $2$?

<details markdown="1">
<summary>Answer</summary>

$A - 2I = \begin{bmatrix} 0 & a & b \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}$, so $\dim E_2 = 3 - \operatorname{rank}(A - 2I)$.
- $\dim E_2 = 3 \iff \operatorname{rank}(A - 2I) = 0 \iff a = b = 0$.
- $\dim E_2 = 2 \iff \operatorname{rank}(A - 2I) = 1 \iff (a, b) \ne (0, 0)$.

</details>

**Exercise 8.** Suppose a $3 \times 3$ matrix has eigenvalues $\lambda_1 = 1$ (algebraic multiplicity $2$) and $\lambda_2 = 4$ (algebraic multiplicity $1$). What pairs $(\dim E_1, \dim E_4)$ are possible?

<details markdown="1">
<summary>Answer</summary>

Since $1 \le \text{geometric multiplicity} \le \text{algebraic multiplicity}$, we must have $\dim E_4 = 1$ and $\dim E_1 \in \{1, 2\}$. The possible pairs are $(1, 1)$ (deficient) and $(2, 1)$ (enough independent eigenvectors).

</details>

**Exercise 9.** Prove that $E_\lambda(A)$ is always a subspace of $\mathbb{R}^n$. Moreover, if $A$ is invertible and $\lambda$ is an eigenvalue of $A$, prove that $E_\lambda(A) = E_{\lambda^{-1}}(A^{-1})$.

<details markdown="1">
<summary>Answer</summary>

$E_\lambda(A) = \operatorname{Null}(A - \lambda I)$ is the null space of a matrix, hence a subspace. If $A$ is invertible then $\lambda \ne 0$, and for every $v$:
$$Av = \lambda v \iff \lambda^{-1} v = A^{-1} v \iff v \in E_{\lambda^{-1}}(A^{-1}).$$

</details>

**Exercise 10 (advanced).** Let $A = \begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix}$. Without expanding $\det(A - \lambda I)$, find all eigenvalues, their algebraic and geometric multiplicities, and bases for each eigenspace.

<details markdown="1">
<summary>Answer</summary>

$A$ has rank $1$, so $\dim E_0 = \dim \operatorname{Null}(A) = 3 - 1 = 2$, with basis $\{(1, -1, 0), (1, 0, -1)\}$. Also $A(1, 1, 1) = 3(1, 1, 1)$, so $\lambda = 3$ is an eigenvalue with $(1, 1, 1) \in E_3$. Since the geometric multiplicities already sum to $2 + 1 = 3$, there are no other eigenvalues, and each eigenvalue has geometric multiplicity equal to its algebraic multiplicity ($2$ for $\lambda = 0$, $1$ for $\lambda = 3$).

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- The eigenspace $E_\lambda = \operatorname{Null}(A - \lambda I)$ consists of the eigenvectors for $\lambda$ and $0$.
- Algebraic multiplicity: number of times $\lambda$ is a root of $p_A$; geometric multiplicity: $\dim E_\lambda = n - \operatorname{rank}(A - \lambda I)$.
- $1 \le$ geometric $\le$ algebraic; the same characteristic polynomial does not mean the same number of eigendirections.
- There are $n$ independent eigenvectors exactly when every geometric multiplicity equals the algebraic one.
</div>
