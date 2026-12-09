---
layout: post
title: "Diagonalization"
chapter: '09'
order: 4
lang: en
categories:
- chapter09
lesson_type: required
excerpt: "A = PDP⁻¹ when A has n independent eigenvectors; in the eigenvector basis, A just stretches each axis."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- decide whether a matrix is diagonalizable from the multiplicities of its eigenvalues;
- write $A = PDP^{-1}$ with $P$ the matrix of eigenvectors and $D$ the diagonal matrix of eigenvalues;
- explain diagonalization as a change to the eigenvector basis (Lesson 06-05).

</div>

## 1. Opening Problem

Diagonal matrices are the easiest kind to work with: $D = \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}$ just stretches the $x$-axis by $5$ and the $y$-axis by $2$, and $D^{100} = \operatorname{diag}(5^{100}, 2^{100})$. The matrix $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ is not diagonal, yet it has eigenvectors $(1, 1)$ with $\lambda = 5$ and $(1, -2)$ with $\lambda = 2$ (Lesson 09-02).

**Question:** If we adopt these two eigenvectors as our new coordinate axes, does $A$ turn into the diagonal matrix $D$, and when can an arbitrary $n \times n$ matrix be simplified this way?

Using $(1, 1)$ and $(1, -2)$ as coordinate axes, $A$ also just stretches the first axis by $5$ and the second by $2$: *in the right coordinates*, $A$ is $D$. This change of axes works whenever $A$ has $n$ linearly independent eigenvectors forming a basis of $\mathbb{R}^n$.

## 2. Intuition and Exploration

### Diagonalizing means changing to the eigenvector basis

By Lesson 06-05, $P^{-1}AP$ is the matrix of $x \mapsto Ax$ in the basis formed by the columns of $P$. Diagonalizing means finding a basis in which the map *decouples* into $n$ independent stretchings. Read $A = PDP^{-1}$ from right to left acting on $x$:

1. $P^{-1}x$: compute the coordinates of $x$ in the eigenvector basis;
2. $D$: multiply coordinate $i$ by $\lambda_i$;
3. $P$: convert back to standard coordinates.

This is the most powerful way of thinking in the chapter: every question about $A$ (powers, exponentials, long-term behavior) becomes a question about $n$ numbers $\lambda_i$.

### Interactive: Diagonalization A = PDP⁻¹ step by step

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=diag&preset=gen&lang=en" title="Interactive: diagonalization A = PDP⁻¹ step by step" description="Drag the step slider: P⁻¹ switches to eigen-coordinates, D stretches, P switches back." height="660px" %}

### Short video: Diagonalization: choose axes so A only stretches

{% include reel.html src="diagonalization-eigenbasis.mp4" caption="A = P·D·P⁻¹ for A = [4 1; 2 3]: the eigenvector grid, powers A^k, decoupling, counting eigen-directions and the system x' = Ax." %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Diagonalizable).** A square matrix $A$ is *diagonalizable* if there are an invertible matrix $P$ and a diagonal matrix $D$ with

$$
A = PDP^{-1}, \quad\text{equivalently}\quad P^{-1}AP = D.
$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** An $n \times n$ matrix $A$ is diagonalizable if and only if $A$ has $n$ linearly independent eigenvectors. In that case, if $v_1, \dots, v_n$ are independent eigenvectors with eigenvalues $\lambda_1, \dots, \lambda_n$, then

$$
P = \begin{bmatrix} v_1 & \cdots & v_n \end{bmatrix}, \qquad D = \operatorname{diag}(\lambda_1, \dots, \lambda_n).
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Column by column, $AP = \begin{bmatrix} Av_1 & \cdots & Av_n \end{bmatrix}$ and $PD = \begin{bmatrix} \lambda_1 v_1 & \cdots & \lambda_n v_n \end{bmatrix}$. So $AP = PD$ exactly when each column $v_i$ of $P$ satisfies $Av_i = \lambda_i v_i$. If the columns are independent, $P$ is invertible and $A = PDP^{-1}$. Conversely, if $A = PDP^{-1}$ then $AP = PD$, so the columns of $P$ (nonzero, since $P$ is invertible) are eigenvectors, and they are independent.
</div>

<div class="textbook-theorem" markdown="1">
**Corollary 1.**

1. If $A$ has $n$ distinct eigenvalues, $A$ is diagonalizable.
2. In general, $A$ is diagonalizable (over $\mathbb{R}$) if and only if its characteristic polynomial splits into real linear factors and, for every eigenvalue, the geometric multiplicity equals the algebraic multiplicity.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) By Theorem 3 of Lesson 09-01, $n$ eigenvectors for $n$ distinct eigenvalues are independent. (2) Combine bases of all eigenspaces; the resulting set is independent (an extension of Theorem 3, Lesson 09-01) and its size is the sum of the geometric multiplicities. That sum is $n$ exactly when every geometric multiplicity equals the algebraic one and the algebraic multiplicities add up to $n$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Column ordering matters.** The order of the columns of $P$ must match the order of the eigenvalues along the diagonal of $D$. Swapping two columns of $P$ requires swapping the corresponding diagonal entries of $D$.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (A $2 \times 2$ matrix).** For $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$:

$$
P = \begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix}, \quad D = \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}, \quad P^{-1} = \frac{1}{3}\begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix}.
$$

Check $AP = PD$: $AP = \begin{bmatrix} 5 & 2 \\ 5 & -4 \end{bmatrix}$ and $PD = \begin{bmatrix} 5 & 2 \\ 5 & -4 \end{bmatrix}$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (A diagonalizable vs. non-diagonalizable $3 \times 3$ matrix).** For $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$ (Lesson 09-03), the eigenvalue $1$ has algebraic and geometric multiplicity $2$, and the eigenvalue $4$ has both equal to $1$. So $A$ is diagonalizable:

$$
P = \begin{bmatrix} 1 & 1 & 1 \\ 1 & -1 & 0 \\ 1 & 0 & -1 \end{bmatrix}, \qquad D = \operatorname{diag}(4, 1, 1).
$$

By contrast, the shear $\begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$ and the matrix $C$ of Example 2 in Lesson 09-03 are not diagonalizable: a geometric multiplicity falls short of the algebraic one.
</div>

## 5. Applications

**Decoupling variables in dynamical models.** Two species in an ecosystem have populations $x_k$, $y_k$ that change yearly by $\begin{bmatrix} x_{k+1} \\ y_{k+1} \end{bmatrix} = A\begin{bmatrix} x_k \\ y_k \end{bmatrix}$, with the variables coupled. The change of variables $\begin{bmatrix} u \\ w \end{bmatrix} = P^{-1}\begin{bmatrix} x \\ y \end{bmatrix}$ gives $u_{k+1} = \lambda_1 u_k$, $w_{k+1} = \lambda_2 w_k$: two independent equations, solved at once. This "move to eigen-coordinates" technique is the standard method for vibrating systems, circuits, and linear economic models (Lessons 09-06, 09-07).

## 6. Exercises and Extensions

### Tier 1: Computational

1. Diagonalize the matrix $A = \begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix}$ (find $P$, $D$, and $P^{-1}$).
2. Let $A = PDP^{-1}$ with $P = \begin{bmatrix} 1 & 2 \\ 1 & 1 \end{bmatrix}$ and $D = \begin{bmatrix} 2 & 0 \\ 0 & -1 \end{bmatrix}$. Compute $A$ and $A^4$.

<details markdown="1">
<summary>Answers & Hints (Tier 1)</summary>

1. Distinct eigenvalues $3$ and $2$. For $\lambda = 3$: $v_1 = (1, 0)$; for $\lambda = 2$: $v_2 = (1, -1)$. Thus $P = \begin{bmatrix} 1 & 1 \\ 0 & -1 \end{bmatrix}$, $D = \begin{bmatrix} 3 & 0 \\ 0 & 2 \end{bmatrix}$, $P^{-1} = \begin{bmatrix} 1 & 1 \\ 0 & -1 \end{bmatrix}$.
2. $P^{-1} = \begin{bmatrix} -1 & 2 \\ 1 & -1 \end{bmatrix}$. $A = PDP^{-1} = \begin{bmatrix} 1 & 2 \\ 1 & 1 \end{bmatrix}\begin{bmatrix} -2 & 4 \\ -1 & 1 \end{bmatrix} = \begin{bmatrix} -4 & 6 \\ -3 & 5 \end{bmatrix}$. Using $A^4 = PD^4 P^{-1}$ with $D^4 = \operatorname{diag}(16, 1)$ gives $A^4 = \begin{bmatrix} -14 & 30 \\ -15 & 31 \end{bmatrix}$.

</details>

### Tier 2: Conceptual

3. If $A$ is diagonalizable, is the diagonal matrix $D$ unique? Is the matrix $P$ unique?
4. Can a matrix $A$ be both invertible and *not* diagonalizable? Give a $2 \times 2$ example.

<details markdown="1">
<summary>Answers & Hints (Tier 2)</summary>

3. $D$ is unique only **up to the order** of the eigenvalues on its diagonal. Meanwhile, $P$ is **not unique**: you can reorder its columns, scale any column by a nonzero constant, or choose a different basis for any eigenspace of dimension $\ge 2$.
4. Yes! Invertibility ($\lambda \ne 0$) and diagonalizability ($n$ independent eigenvectors) are independent properties. For example, $A = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$ has $\det A = 4 \ne 0$ (invertible), yet is not diagonalizable ($\lambda = 2$ has algebraic multiplicity $2$ and geometric multiplicity $1$).

</details>

### Tier 3: Analytical & Proofs

5. Prove that if $A$ is diagonalizable and invertible, then $A^{-1}$ is also diagonalizable (with the same matrix $P$).
6. Prove that similar matrices $A$ and $B = Q^{-1}AQ$ are either both diagonalizable or both non-diagonalizable.

<details markdown="1">
<summary>Answers & Hints (Tier 3)</summary>

5. Since $A = PDP^{-1}$ is invertible, every eigenvalue $\lambda_i \ne 0$, so $D$ is invertible with $D^{-1} = \operatorname{diag}(\lambda_1^{-1}, \dots, \lambda_n^{-1})$. Inverting both sides gives $A^{-1} = (PDP^{-1})^{-1} = PD^{-1}P^{-1}$.
6. If $A = PDP^{-1}$, then $B = Q^{-1}(PDP^{-1})Q = (Q^{-1}P)D(Q^{-1}P)^{-1}$, so $B$ is diagonalizable. The converse follows identically since $A = QBQ^{-1}$.

</details>

### Tier 4: Comparative & Critical Thinking

7. A student inspects $A = \begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{bmatrix}$ and argues: *"Because $A$ is upper triangular, its eigenvalues are $2, 2, 3$, so $A$ has 3 eigenvalues and is diagonalizable."* Identify the flaw in this reasoning and state the correct conclusion about $A$.

<details markdown="1">
<summary>Answers & Hints (Tier 4)</summary>

The flaw is that $2, 2, 3$ gives only **two** distinct eigenvalues, not three! Corollary 1(1) applies only when all $n$ eigenvalues are *distinct*. Because $\lambda = 2$ is repeated, we must check its geometric multiplicity: $A - 2I = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}$ has rank $2$, so $\dim E_2 = 3 - 2 = 1 < 2$. Hence $A$ is **not** diagonalizable.

</details>

### Tier 5: Exploratory

8. In Exercise 4 of Lesson 09-03 we saw that if $AB = BA$, every eigenspace of $A$ is invariant under $B$. Test this on a pair of commuting $2 \times 2$ matrices (such as $A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ and $B = \begin{bmatrix} 2 & 3 \\ 3 & 2 \end{bmatrix}$): can you find a **single** matrix $P$ that simultaneously diagonalizes both $A$ and $B$ ($P^{-1}AP$ and $P^{-1}BP$ both diagonal)?

**Additional Practice.**

**Exercise 1.** Diagonalize $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$.

<details>
<summary>Answer</summary>

Eigenvalues $3$, $-1$ with eigenvectors $(1, 1)$, $(1, -1)$ (Exercise 1, Lesson 09-02). $P = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, $D = \operatorname{diag}(3, -1)$, $P^{-1} = \tfrac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$.

</details>

**Exercise 2.** Diagonalize $\begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}$.

<details>
<summary>Answer</summary>

Triangular, with distinct eigenvalues $1$ and $2$. $\lambda = 1$: $(1, 0)$; $\lambda = 2$: $(1, 1)$. $P = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, $D = \operatorname{diag}(1, 2)$.

</details>

**Exercise 3.** Which are diagonalizable? (a) $\begin{bmatrix} 3 & 0 \\ 0 & 3 \end{bmatrix}$; (b) $\begin{bmatrix} 3 & 1 \\ 0 & 3 \end{bmatrix}$; (c) $\begin{bmatrix} 1 & 2 & 3 \\ 0 & 4 & 5 \\ 0 & 0 & 6 \end{bmatrix}$.

<details>
<summary>Answer</summary>

(a) Yes, it is already diagonal. (b) No: $\lambda = 3$ has algebraic multiplicity $2$ and geometric multiplicity $1$. (c) Yes: three distinct eigenvalues $1, 4, 6$.

</details>

**Exercise 4.** Find a matrix $A$ with eigenvalue $2$ for eigenvector $(1, 1)$ and eigenvalue $-1$ for eigenvector $(1, 2)$.

<details>
<summary>Answer</summary>

$A = PDP^{-1}$ with $P = \begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix}$, $D = \operatorname{diag}(2, -1)$, $P^{-1} = \begin{bmatrix} 2 & -1 \\ -1 & 1 \end{bmatrix}$. This gives $A = \begin{bmatrix} 5 & -3 \\ 6 & -4 \end{bmatrix}$. Check: $A(1,1) = (2, 2)$, $A(1,2) = (-1, -2)$.

</details>

**Exercise 5 (advanced).** Prove: if $A$ is diagonalizable and every eigenvalue equals $\lambda$, then $A = \lambda I$.

<details>
<summary>Answer</summary>

$D = \lambda I$, so $A = P(\lambda I)P^{-1} = \lambda PP^{-1} = \lambda I$. Consequence: a matrix with a single eigenvalue that is not $\lambda I$ (such as a shear) is not diagonalizable.

</details>

**Extra Practice: Diagonalization (10 Problems)**

1. Find the characteristic polynomial and eigenvalues of $A = \begin{pmatrix} 5 & -2 \\ 2 & 1 \end{pmatrix}$.
2. Is $A$ in Problem 1 diagonalizable? Explain.
3. Diagonalize $A = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ and compute $A^{2025}$.
4. Explain why $\begin{pmatrix} 2 & 0 & 0 \\ 1 & 3 & 0 \\ 0 & 1 & 4 \end{pmatrix}$ is diagonalizable.
5. If $A$ has eigenvalues $1, -2, 3$, find $\det(A)$, $\text{tr}(A)$, and $\det(A + I)$.
6. For which $a$ is $\begin{pmatrix} 1 & a \\ 0 & 1 \end{pmatrix}$ diagonalizable?
7. Prove $Av = \lambda v \implies A^{-1}v = \lambda^{-1}v$ when $A$ is invertible.
8. Prove $A$ and $A^T$ have the same eigenvalues.
9. What are the possible eigenvalues of a projection matrix ($P^2 = P$)?
10. Find a matrix square root $B$ ($B^2 = A$) for $A = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{pmatrix}$.

<details markdown="1">
<summary>Answers & Hints</summary>

1. $(\lambda - 3)^2 = 0$, $\lambda = 3$.
2. No: geometric multiplicity is $1 < 2$.
3. $A^{2025} = A$.
4. Three distinct eigenvalues $2, 3, 4$.
5. $-6$, $2$, $-8$.
6. $a = 0$.
7. Multiply $Av = \lambda v$ by $A^{-1}/\lambda$.
8. $\det(\lambda I - A^T) = \det(\lambda I - A)$.
9. $0$ or $1$.
10. $P\,\text{diag}(1, \sqrt{2}, \sqrt{3})\,P^{-1}$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $A = PDP^{-1}$: the columns of $P$ are eigenvectors, the diagonal of $D$ the eigenvalues in the same order; check with $AP = PD$.
- Diagonalizable $\iff$ $n$ independent eigenvectors $\iff$ every geometric multiplicity equals the algebraic one (and $p_A$ splits).
- $n$ distinct eigenvalues guarantee diagonalizability.
- Diagonalizing is changing to the eigenvector basis, where $A$ splits into $n$ independent stretchings.
</div>
