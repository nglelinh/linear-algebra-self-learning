---
layout: post
title: "The Cayley–Hamilton Theorem and Jordan Form"
chapter: '09'
order: 8
lang: en
categories:
- chapter09
lesson_type: optional
excerpt: "Every matrix satisfies its own characteristic polynomial; a non-diagonalizable matrix is still similar to a nearly diagonal Jordan form."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- state the Cayley–Hamilton theorem and use it to compute $A^{-1}$ and powers of $A$;
- recognize a Jordan block and compute its powers and exponential;
- find the Jordan form of a $2 \times 2$ matrix with a repeated eigenvalue.

</div>

This lesson is **optional**: later chapters do not use it directly, but it explains what happens when a matrix is *not* diagonalizable (Lesson 09-04).

## A motivating example

For $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ the characteristic polynomial is $p(\lambda) = \lambda^2 - 7\lambda + 10$. Substitute $A$ for $\lambda$ (and $10I$ for $10$):

$$
A^2 = \begin{bmatrix} 18 & 7 \\ 14 & 11 \end{bmatrix}, \qquad A^2 - 7A + 10I = \begin{bmatrix} 18 - 28 + 10 & 7 - 7 \\ 14 - 14 & 11 - 21 + 10 \end{bmatrix} = 0.
$$

This is no coincidence.

## The Cayley–Hamilton theorem

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Cayley–Hamilton).** If $p(\lambda) = \det(\lambda I - A)$ is the characteristic polynomial of a square matrix $A$, then $p(A) = 0$.
</div>

<div class="textbook-proof" markdown="1">
**Proof (diagonalizable case).** With $A = PDP^{-1}$ we have $A^k = PD^kP^{-1}$, so $p(A) = Pp(D)P^{-1}$, where $p(D) = \operatorname{diag}(p(\lambda_1), \dots, p(\lambda_n)) = 0$ because each $\lambda_i$ is a root of $p$. The general case follows from the Jordan form (below) or from the adjugate matrix; we omit it here.
</div>

**Consequences.** For $n = 2$: $A^2 - (\operatorname{tr} A)A + (\det A)I = 0$.

- *Inverse.* If $\det A \neq 0$, multiply by $A^{-1}$: $A^{-1} = \dfrac{(\operatorname{tr} A)I - A}{\det A}$. In the motivating example: $A^{-1} = \tfrac{1}{10}(7I - A) = \tfrac{1}{10}\begin{bmatrix} 3 & -1 \\ -2 & 4 \end{bmatrix}$.
- *Powers.* Every $A^k$ can be written as $\alpha_kA + \beta_kI$, by repeatedly replacing $A^2$ with $7A - 10I$.

## Jordan blocks

The matrix $J = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$ has the double eigenvalue $2$ but only one eigendirection $(1, 0)$, so it is not diagonalizable. It is a **Jordan block**: the eigenvalue on the diagonal, $1$s just above it.

Write $J = 2I + N$ with $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, $N^2 = 0$. Since $2I$ commutes with $N$, the binomial expansion has only two terms:

$$
J^k = 2^kI + k2^{k-1}N = \begin{bmatrix} 2^k & k2^{k-1} \\ 0 & 2^k \end{bmatrix}, \qquad e^{tJ} = e^{2t}(I + tN) = e^{2t}\begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}.
$$

The factors $k$ and $t$ are the signature of a non-diagonalizable matrix, exactly like the term $te^{-t}$ in Exercise 5 of Lesson 09-07.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Jordan form, stated without proof).** Every complex square matrix $A$ is similar to a block-diagonal matrix $J = \operatorname{diag}(J_1, \dots, J_s)$, where each $J_i$ is a Jordan block (eigenvalue $\lambda_i$ on the diagonal, $1$s just above). This form is unique up to the order of the blocks. $A$ is diagonalizable if and only if every block is $1 \times 1$.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** $A = \begin{bmatrix} 3 & 1 \\ -1 & 1 \end{bmatrix}$ has $\operatorname{tr} A = 4$, $\det A = 4$, so $p(\lambda) = (\lambda - 2)^2$. The matrix $A - 2I = \begin{bmatrix} 1 & 1 \\ -1 & -1 \end{bmatrix}$ has rank $1$, so there is only one eigendirection $v_1 = (1, -1)$: $A$ is not diagonalizable, and its Jordan form is $\begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$.

To find $P$, solve $(A - 2I)v_2 = v_1$: $v_2 = (1, 0)$. With $P = [v_1\ v_2] = \begin{bmatrix} 1 & 1 \\ -1 & 0 \end{bmatrix}$ we get $AP = PJ$. Check: $Av_1 = 2v_1$, $Av_2 = (3, -1) = v_1 + 2v_2$.
</div>

## Application: fast powers in algorithms

Cayley–Hamilton turns a high power into a low-degree polynomial: for an $n \times n$ matrix $A$, $A^k$ is a combination of $I, A, \dots, A^{n-1}$. Algorithms for the $k$-th term of a linear recurrence (such as Fibonacci, Lesson 09-06) use this idea: reduce $\lambda^k$ modulo the characteristic polynomial, needing about $\log k$ multiplications of small polynomials instead of matrix products.

## Exercises

**Exercise 1.** Use Cayley–Hamilton to compute $A^{-1}$ for $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$.

<details>
<summary>Answer</summary>

$\operatorname{tr} A = 3$, $\det A = 1$. $A^{-1} = 3I - A = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}$.

</details>

**Exercise 2.** For $A$ in Example 1, write $A^2$ and $A^3$ in the form $\alpha A + \beta I$.

<details>
<summary>Answer</summary>

$A^2 = 4A - 4I$, $A^3 = 4A^2 - 4A = 4(4A - 4I) - 4A = 12A - 16I$. Check: $A^2 = \begin{bmatrix} 8 & 4 \\ -4 & 0 \end{bmatrix} = 4A - 4I$.

</details>

**Exercise 3.** Compute $J^{10}$ for $J = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$.

<details>
<summary>Answer</summary>

$J^{10} = \begin{bmatrix} 1024 & 10 \cdot 512 \\ 0 & 1024 \end{bmatrix} = \begin{bmatrix} 1024 & 5120 \\ 0 & 1024 \end{bmatrix}$.

</details>

**Exercise 4.** Let $N = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}$. Compute $N^2$, $N^3$ and $e^{tN}$.

<details>
<summary>Answer</summary>

$N^2$ has a single $1$ in position $(1, 3)$; $N^3 = 0$. So $e^{tN} = I + tN + \tfrac{t^2}{2}N^2 = \begin{bmatrix} 1 & t & t^2/2 \\ 0 & 1 & t \\ 0 & 0 & 1 \end{bmatrix}$.

</details>

## Chapter 9 Problem Set (10 Problems)

1. Find eigenvalues and eigenvectors of $A = \begin{pmatrix} 4 & 1 \\ 2 & 3 \end{pmatrix}$.
2. Diagonalize $A = \begin{pmatrix} 1 & 4 \\ 2 & 3 \end{pmatrix}$ as $P D P^{-1}$.
3. Compute $A^{10}$ for $A = \begin{pmatrix} 3 & 0 \\ 4 & 1 \end{pmatrix}$.
4. Find the complex eigenvalues of $R(\pi/2) = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$.
5. Solve $\vec{x}'(t) = \begin{pmatrix} 2 & 0 \\ 0 & -3 \end{pmatrix}\vec{x}(t)$ with $\vec{x}(0) = (1, 4)^T$.
6. Prove $\prod \lambda_i = \det(A)$ and $\sum \lambda_i = \text{tr}(A)$.
7. Verify Cayley–Hamilton ($A^2 - 5A - 2I = 0$) for $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$.
8. Use Cayley–Hamilton to express $A^{-1}$ in terms of $A$ and $I$ for Problem 7.
9. Explain why $J = \begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$ is not diagonalizable.
10. Derive Binet's Fibonacci formula using the eigenvalues of $\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$.

<details markdown="1">
<summary>Answers & Hints (Chapter 9)</summary>

1. $\lambda = 5$: $(1, 1)^T$; $\lambda = 2$: $(1, -2)^T$.
2. $P = \begin{pmatrix} 1 & 2 \\ 1 & -1 \end{pmatrix}, D = \text{diag}(5, -1)$.
3. $\begin{pmatrix} 3^{10} & 0 \\ 2(3^{10}-1) & 1 \end{pmatrix}$.
4. $\pm i$.
5. $(e^{2t}, 4e^{-3t})^T$.
6. Compare coefficients of $\det(\lambda I - A)$.
7. $A^2 = \begin{pmatrix} 7 & 10 \\ 15 & 22 \end{pmatrix} = 5A + 2I$.
8. $A^{-1} = \tfrac{1}{2}(A - 5I)$.
9. Algebraic multiplicity $2$, geometric multiplicity $1$.
10. $\lambda = (1 \pm \sqrt{5})/2$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Cayley–Hamilton: $p(A) = 0$; for $2 \times 2$, $A^2 - (\operatorname{tr} A)A + (\det A)I = 0$ and $A^{-1} = \frac{(\operatorname{tr} A)I - A}{\det A}$.
- A Jordan block is $J = \lambda I + N$ with $N$ nilpotent; $J^k$ and $e^{tJ}$ contain the factors $k$, $t$.
- Every complex matrix is similar to a Jordan form; diagonalizable $\iff$ every block has size $1$.
</div>
