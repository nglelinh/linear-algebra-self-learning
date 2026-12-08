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

## A motivating example

Diagonal matrices are the easiest kind: $D = \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}$ just stretches the $x$-axis by 5 and the $y$-axis by 2, and $D^{100} = \operatorname{diag}(5^{100}, 2^{100})$. The matrix $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ is not diagonal, but it has eigenvectors $(1, 1)$ with $\lambda = 5$ and $(1, -2)$ with $\lambda = 2$ (Lesson 09-02). If we use these two vectors as coordinate axes, $A$ also just stretches the first axis by 5 and the second by 2: *in the right coordinates*, $A$ is $D$.

## The diagonalization theorem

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

<div class="textbook-example" markdown="1">
**Example 1.** For $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$:

$$
P = \begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix}, \quad D = \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}, \quad P^{-1} = \frac{1}{3}\begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix}.
$$

Check $AP = PD$: $AP = \begin{bmatrix} 5 & 2 \\ 5 & -4 \end{bmatrix}$ and $PD = \begin{bmatrix} 5 & 2 \\ 5 & -4 \end{bmatrix}$. The order of the columns of $P$ must match the order of the eigenvalues on the diagonal of $D$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** For $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$ (Lesson 09-03), the eigenvalue $1$ has algebraic and geometric multiplicity $2$, and the eigenvalue $4$ has both equal to $1$. So $A$ is diagonalizable:

$$
P = \begin{bmatrix} 1 & 1 & 1 \\ 1 & -1 & 0 \\ 1 & 0 & -1 \end{bmatrix}, \qquad D = \operatorname{diag}(4, 1, 1).
$$

By contrast, the shear $\begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$ and the matrix $C$ of Example 2 in Lesson 09-03 are not diagonalizable: a geometric multiplicity falls short of the algebraic one.
</div>

## Meaning: changing to the eigenvector basis

By Lesson 06-05, $P^{-1}AP$ is the matrix of $x \mapsto Ax$ in the basis formed by the columns of $P$. Diagonalizing means finding a basis in which the map *decouples* into $n$ independent stretchings. Read $A = PDP^{-1}$ from right to left acting on $x$:

1. $P^{-1}x$: compute the coordinates of $x$ in the eigenvector basis;
2. $D$: multiply coordinate $i$ by $\lambda_i$;
3. $P$: convert back to standard coordinates.

This is the most powerful way of thinking in the chapter: every question about $A$ (powers, exponentials, long-term behavior) becomes a question about $n$ numbers $\lambda_i$.

## Application: decoupling variables

Two species in an ecosystem have populations $x_k$, $y_k$ that change yearly by $\begin{bmatrix} x_{k+1} \\ y_{k+1} \end{bmatrix} = A\begin{bmatrix} x_k \\ y_k \end{bmatrix}$, with the variables coupled. The change of variables $\begin{bmatrix} u \\ w \end{bmatrix} = P^{-1}\begin{bmatrix} x \\ y \end{bmatrix}$ gives $u_{k+1} = \lambda_1 u_k$, $w_{k+1} = \lambda_2 w_k$: two independent equations, solved at once. This "move to eigen-coordinates" technique is the standard method for vibrating systems, circuits, and linear economic models (Lessons 09-06, 09-07).

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=diag&preset=gen&lang=en" title="Interactive: diagonalization A = PDP⁻¹ step by step" description="Drag the step slider: P⁻¹ switches to eigen-coordinates, D stretches, P switches back." height="660px" %}

### Short video: Diagonalization: choose axes so A only stretches

{% include reel.html src="diagonalization-eigenbasis.mp4" caption="A = P·D·P⁻¹ for A = [4 1; 2 3]: the eigenvector grid, powers A^k, decoupling, counting eigen-directions and the system x' = Ax." %}

## Exercises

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

## Extra Practice: Diagonalization (10 Problems)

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
