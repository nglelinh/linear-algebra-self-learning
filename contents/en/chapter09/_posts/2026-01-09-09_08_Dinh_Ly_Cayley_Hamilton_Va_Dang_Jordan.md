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

## 1. Opening Problem

For $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ the characteristic polynomial is $p(\lambda) = \lambda^2 - 7\lambda + 10$. Substitute the matrix $A$ for $\lambda$ (and $10I$ for $10$):

$$
A^2 = \begin{bmatrix} 18 & 7 \\ 14 & 11 \end{bmatrix}, \qquad A^2 - 7A + 10I = \begin{bmatrix} 18 - 28 + 10 & 7 - 7 \\ 14 - 14 & 11 - 21 + 10 \end{bmatrix} = 0.
$$

**Question:** Why does a matrix vanish when plugged into its own characteristic polynomial, and when a matrix lacks enough eigenvectors to be diagonalized, what is the closest-to-diagonal form it can still reach?

The identity $p(A) = 0$ is not a coincidence—it is the Cayley–Hamilton theorem, valid for every square matrix whether diagonalizable or not. And when $A$ cannot be diagonalized, it is still similar to a *Jordan form*: nearly diagonal, with eigenvalues on the diagonal and $1$s just above it.

## 2. Intuition and Exploration

### Why $p(A) = 0$ holds and how Jordan blocks behave

When $A$ is diagonalizable ($A = PDP^{-1}$), any polynomial in $A$ evaluates the polynomial at each diagonal eigenvalue $\lambda_i$. Since every $\lambda_i$ is a root of $p(\lambda)$, $p(D)$ is the zero matrix, and hence $p(A) = Pp(D)P^{-1} = 0$.

Even when eigenvectors are missing—as in the shear $J = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$, which has only one eigendirection $(1, 0)$—we can split $J = 2I + N$ into a pure scaling $2I$ plus a nilpotent shift $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ ($N^2 = 0$). Because $2I$ commutes with $N$, the binomial expansion of $(2I + N)^k$ truncates after just two terms:

$$
J^k = 2^kI + k2^{k-1}N = \begin{bmatrix} 2^k & k2^{k-1} \\ 0 & 2^k \end{bmatrix}, \qquad e^{tJ} = e^{2t}(I + tN) = e^{2t}\begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}.
$$

The factors $k$ and $t$ are the unmistakable signature of a non-diagonalizable matrix, matching the $te^{-t}$ term in Exercise 5 of Lesson 09-07.

## 3. Formal Definitions and Main Results

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Cayley–Hamilton).** If $p(\lambda) = \det(\lambda I - A)$ is the characteristic polynomial of a square matrix $A$, then $p(A) = 0$.
</div>

<div class="textbook-proof" markdown="1">
**Proof (diagonalizable case).** With $A = PDP^{-1}$ we have $A^k = PD^kP^{-1}$, so $p(A) = Pp(D)P^{-1}$, where $p(D) = \operatorname{diag}(p(\lambda_1), \dots, p(\lambda_n)) = 0$ because each $\lambda_i$ is a root of $p$. The general case follows from the Jordan form (below) or from the adjugate matrix; we omit it here.
</div>

<div class="textbook-theorem" markdown="1">
**Corollary.** For $n = 2$: $A^2 - (\operatorname{tr} A)A + (\det A)I = 0$.
</div>

- *Inverse.* If $\det A \neq 0$, multiply by $A^{-1}$: $A^{-1} = \dfrac{(\operatorname{tr} A)I - A}{\det A}$.
- *Powers.* Every $A^k$ can be written as $\alpha_kA + \beta_kI$, by repeatedly replacing $A^2$ with $(\operatorname{tr} A)A - (\det A)I$.

<div class="textbook-definition" markdown="1">
**Definition 1 (Jordan block).** An $m \times m$ *Jordan block* for eigenvalue $\lambda$ has the form $J_m(\lambda) = \lambda I_m + N$, with $\lambda$ on the main diagonal, $1$s on the superdiagonal immediately above, and $0$s elsewhere.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Jordan form, stated without proof).** Every complex square matrix $A$ is similar to a block-diagonal matrix $J = \operatorname{diag}(J_1, \dots, J_s)$, where each $J_i$ is a Jordan block (eigenvalue $\lambda_i$ on the diagonal, $1$s just above). This form is unique up to the order of the blocks. $A$ is diagonalizable if and only if every block is $1 \times 1$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Meaning of the superdiagonal $1$s.** An $m \times m$ Jordan block has only one eigenvector (geometric multiplicity $1$); the remaining $m - 1$ basis vectors in the Jordan chain are *generalized eigenvectors* satisfying $(A - \lambda I)v_j = v_{j-1}$.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Inverse and powers via Cayley–Hamilton).** For the opening matrix $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, $\operatorname{tr} A = 7$ and $\det A = 10$, so $A^2 - 7A + 10I = 0$.
- *Inverse:* $A^{-1} = \tfrac{1}{10}(7I - A) = \tfrac{1}{10}\begin{bmatrix} 3 & -1 \\ -2 & 4 \end{bmatrix}$.
- *Powers:* $A^3 = A(7A - 10I) = 7A^2 - 10A = 7(7A - 10I) - 10A = 39A - 70I$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Finding a Jordan form and change-of-basis matrix $P$).** $A = \begin{bmatrix} 3 & 1 \\ -1 & 1 \end{bmatrix}$ has $\operatorname{tr} A = 4$, $\det A = 4$, so $p(\lambda) = (\lambda - 2)^2$. The matrix $A - 2I = \begin{bmatrix} 1 & 1 \\ -1 & -1 \end{bmatrix}$ has rank $1$, so there is only one eigendirection $v_1 = (1, -1)$: $A$ is not diagonalizable, and its Jordan form is $\begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$.

To find $P$, solve $(A - 2I)v_2 = v_1$: $v_2 = (1, 0)$. With $P = [v_1\ v_2] = \begin{bmatrix} 1 & 1 \\ -1 & 0 \end{bmatrix}$ we get $AP = PJ$. Check: $Av_1 = 2v_1$, $Av_2 = (3, -1) = v_1 + 2v_2$.
</div>

## 5. Applications

**Fast powers in algorithms.** Cayley–Hamilton turns a high power into a low-degree polynomial: for an $n \times n$ matrix $A$, $A^k$ is a combination of $I, A, \dots, A^{n-1}$. Algorithms for the $k$-th term of a linear recurrence (such as Fibonacci, Lesson 09-06) use this idea: reduce $\lambda^k$ modulo the characteristic polynomial, needing about $\log k$ multiplications of small polynomials instead of matrix products.

## 6. Exercises and Extensions

### Tier 1: Computational

1. Use Cayley–Hamilton to express $A^{-1}$ and $A^3$ in terms of $A$ and $I$ for $A = \begin{bmatrix} 3 & 2 \\ 1 & 4 \end{bmatrix}$.
2. For the Jordan block $J = \begin{bmatrix} -1 & 1 \\ 0 & -1 \end{bmatrix}$, compute $J^5$ and $e^{tJ}$.

<details markdown="1">
<summary>Answers & Hints (Tier 1)</summary>

1. $\operatorname{tr} A = 7$, $\det A = 10$, so $A^2 - 7A + 10I = 0$. Hence $A^{-1} = \frac{1}{10}(7I - A) = \frac{1}{10}\begin{bmatrix} 4 & -2 \\ -1 & 3 \end{bmatrix}$, and $A^3 = 7A^2 - 10A = 7(7A - 10I) - 10A = 39A - 70I$.
2. Write $J = -I + N$ with $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}, N^2 = 0$. Then:
   $$J^5 = (-1)^5 I + 5(-1)^4 N = \begin{bmatrix} -1 & 5 \\ 0 & -1 \end{bmatrix}, \qquad e^{tJ} = e^{-t}(I + tN) = e^{-t}\begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}.$$

</details>

### Tier 2: Conceptual

3. If a $3 \times 3$ matrix $A$ has three $1 \times 1$ Jordan blocks, what does that say about diagonalizability? If $A$ has one $2 \times 2$ Jordan block and one $1 \times 1$ block (for a different eigenvalue), what is the geometric multiplicity of the eigenvalue in the $2 \times 2$ block?
4. Why does Cayley–Hamilton *not* let us reduce $A^k$ to a combination of just $I$ and $A$ for a general $4 \times 4$ matrix $A$?

<details markdown="1">
<summary>Answers & Hints (Tier 2)</summary>

3. When every Jordan block is $1 \times 1$, the Jordan form is diagonal, so $A$ is diagonalizable. If $A$ has a $2 \times 2$ block (and a $1 \times 1$ block for a distinct eigenvalue), the $2 \times 2$ block contributes exactly $1$ independent eigenvector, so its geometric multiplicity is $1$ (while its algebraic multiplicity is $2$).
4. For a $4 \times 4$ matrix, $p(\lambda)$ has degree $4$, so Cayley–Hamilton only expresses $A^4$ in terms of $I, A, A^2, A^3$. In general, $A^k$ reduces to a linear combination of $I, A, A^2, A^3$ (degree at most $n - 1 = 3$), not degree $1$, unless the minimal polynomial has smaller degree.

</details>

### Tier 3: Analytical & Proofs

5. Use the Cayley–Hamilton theorem to prove that if an $n \times n$ matrix $A$ is invertible, then $A^{-1}$ is always a polynomial in $A$ (of degree at most $n - 1$).
6. Let $J = \lambda I + N$ be a $3 \times 3$ Jordan block with $N = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}$. Derive the general formula for $J^k$ ($k \ge 2$) and $e^{tJ}$.

<details markdown="1">
<summary>Answers & Hints (Tier 3)</summary>

5. Write $p(\lambda) = (-1)^n \lambda^n + c_{n-1}\lambda^{n-1} + \dots + c_1 \lambda + c_0$, where $c_0 = p(0) = \det A \ne 0$. By Cayley–Hamilton, $(-1)^n A^n + \dots + c_1 A + c_0 I = 0$. Multiply by $A^{-1}$ and divide by $-c_0$:
   $$A^{-1} = -\frac{1}{c_0}\left((-1)^n A^{n-1} + c_{n-1}A^{n-2} + \dots + c_1 I\right).$$
6. Since $N^3 = 0$ and $\lambda I$ commutes with $N$, the binomial expansion keeps only three terms:
   $$J^k = \lambda^k I + k\lambda^{k-1}N + \frac{k(k-1)}{2}\lambda^{k-2}N^2 = \begin{bmatrix} \lambda^k & k\lambda^{k-1} & \frac{k(k-1)}{2}\lambda^{k-2} \\ 0 & \lambda^k & k\lambda^{k-1} \\ 0 & 0 & \lambda^k \end{bmatrix}.$$
   Similarly, $e^{tJ} = e^{\lambda t}\left(I + tN + \frac{t^2}{2}N^2\right) = e^{\lambda t}\begin{bmatrix} 1 & t & t^2/2 \\ 0 & 1 & t \\ 0 & 0 & 1 \end{bmatrix}$.

</details>

### Tier 4: Comparative & Critical Thinking

7. A student tries to verify the Cayley–Hamilton theorem for $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ in one line: *"Since $p(\lambda) = \det(\lambda I - A) = \lambda^2 - 5\lambda - 2$, plugging in $\lambda = A$ gives $p(A) = \det(AI - A) = \det(0) = 0$!"* What is the fallacy in this "one-line proof"?

<details markdown="1">
<summary>Answers & Hints (Tier 4)</summary>

The fallacy is substituting the matrix $A$ directly inside $\det(\lambda I - A)$! $p(\lambda)$ is a scalar polynomial; to form $p(A)$, you must first expand $p(\lambda)$ into powers of $\lambda$ and then substitute $\lambda \mapsto A$ (producing the $n \times n$ **zero matrix** $0_{n\times n}$), rather than plugging $A$ into a determinant (which is either ill-typed or produces the scalar $0$, proving nothing about $A^2 - 5A - 2I = 0$).

</details>

### Tier 5: Exploratory

8. A $4 \times 4$ matrix has characteristic polynomial $p(\lambda) = (\lambda - 2)^4$. List all possible Jordan form structures for this matrix (hint: partition $4$ into sums of Jordan block sizes), and for each structure determine the geometric multiplicity $\dim E_2$.

**Additional Practice.**

**Exercise 1.** Use Cayley–Hamilton to compute $A^{-1}$ for $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$.

<details>
<summary>Answer</summary>

$\operatorname{tr} A = 3$, $\det A = 1$. $A^{-1} = 3I - A = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}$.

</details>

**Exercise 2.** For $A$ in Example 2, write $A^2$ and $A^3$ in the form $\alpha A + \beta I$.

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

**Chapter 9 Problem Set (10 Problems)**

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
