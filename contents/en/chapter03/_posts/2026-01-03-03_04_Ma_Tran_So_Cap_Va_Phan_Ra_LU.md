---
layout: post
title: "Elementary matrices and the LU factorization"
chapter: '03'
order: 4
owner: Nguyen Le Linh
lang: en
categories:
- chapter03
lesson_type: required
excerpt: "Each elementary row operation is left multiplication by an elementary matrix; Gaussian elimination gives A = LU, and PA = LU when rows must be swapped."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- write the elementary matrix of an elementary row operation, and its inverse;
- factor $A = LU$ by recording the multipliers of Gaussian elimination;
- solve $Ax = b$ by two substitutions: $Ly = b$, then $Ux = y$;
- use $PA = LU$ when elimination needs row swaps.

</div>

## A motivating example

A structural engineer must compute the deflection of the same steel frame under 50 different load cases. Each case is a system $Ax = b_k$ with the same matrix $A$ (the stiffness of the frame) and different right-hand sides $b_k$. Running Gaussian elimination 50 times is wasteful: the expensive part ($\approx n^3/3$ multiplications) depends only on $A$. We want to eliminate $A$ once, *record* the steps, and then apply them to each $b_k$ at a cost of only about $n^2$. That record is the factorization $A = LU$.

## Elementary matrices

<div class="textbook-definition" markdown="1">
**Definition 1 (Elementary matrix).** An *elementary matrix* is a matrix obtained from $I_n$ by exactly one elementary row operation.
</div>

For example with $n = 3$:

$$
E_{21}(-2) = \begin{bmatrix} 1 & 0 & 0 \\ -2 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix} \ (R_2 \to R_2 - 2R_1), \qquad
P_{23} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix} \ (R_2 \leftrightarrow R_3).
$$

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $E$ is obtained from $I$ by an elementary row operation, then for every matrix $A$ with $n$ rows, $EA$ is obtained from $A$ by that same operation. Every elementary matrix is invertible, and its inverse is the elementary matrix of the inverse operation.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** By the row view (Lesson 3.2), row $i$ of $EA$ is a combination of the rows of $A$ with coefficients from row $i$ of $E$. For $E = E_{ij}(c)$, row $i$ of $E$ is $e_i^T + c\, e_j^T$, so row $i$ of $EA$ is (row $i$) $+ c$ (row $j$) of $A$; the other rows of $E$ are rows of $I$ and keep the other rows of $A$. The other two types are checked the same way. Let $E'$ be the matrix of the inverse operation (Lemma 1, Lesson 2.2); applying the operation and then its inverse to $I$ gives $I$, i.e. $E'E = I$, and similarly $EE' = I$.
</div>

For example, $E_{21}(-2)^{-1} = E_{21}(2)$: after subtracting twice row 1, undo by adding twice row 1 back.

## The LU factorization

When Gaussian elimination *needs no row swaps*, it uses only operations $R_i \to R_i - \ell_{ij} R_j$ with $i > j$. Each is left multiplication by $E_{ij}(-\ell_{ij})$, a lower triangular matrix. The result is

$$
E_k \cdots E_2 E_1 A = U ,
$$

where $U$ is *upper triangular* (the echelon form). Hence $A = (E_1^{-1} E_2^{-1} \cdots E_k^{-1})\, U = LU$.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (LU factorization).** If Gaussian elimination on a square matrix $A$ of order $n$ needs no row swaps, then $A = LU$, where $U$ is the upper triangular matrix produced by elimination and $L$ is lower triangular with ones on the diagonal and entry $(i, j)$, $i > j$, equal to the multiplier $\ell_{ij}$ used.
</div>

<div class="textbook-proof" markdown="1">
**Proof (main idea).** We saw $L = E_1^{-1} \cdots E_k^{-1}$ with each $E^{-1} = E_{ij}(+\ell_{ij})$. The eliminations are done column by column, $1, 2, \dots$; multiplying the matrices $E_{ij}(\ell_{ij})$ in this order puts each $\ell_{ij}$ at position $(i, j)$ without mixing: multiplying on the right by $E_{ij}(\ell)$ only adds $\ell$ times column $i$ to column $j$, and column $i$ of the running product is still $e_i$ at that moment (columns beyond $j$ have not been touched). Check it on the example below.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** $A = \begin{bmatrix} 2 & 1 & 1 \\ 4 & -6 & 0 \\ -2 & 7 & 2 \end{bmatrix}$.

- $\ell_{21} = 4/2 = 2$: $R_2 \to R_2 - 2R_1$ gives $(0, -8, -2)$.
- $\ell_{31} = -2/2 = -1$: $R_3 \to R_3 + R_1$ gives $(0, 8, 3)$.
- $\ell_{32} = 8/(-8) = -1$: $R_3 \to R_3 + R_2$ gives $(0, 0, 1)$.

Hence

$$
L = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ -1 & -1 & 1 \end{bmatrix}, \qquad U = \begin{bmatrix} 2 & 1 & 1 \\ 0 & -8 & -2 \\ 0 & 0 & 1 \end{bmatrix}.
$$

Multiplying back gives $A$: for instance row 3 of $LU$ is $-1 \cdot (2, 1, 1) - 1 \cdot (0, -8, -2) + (0, 0, 1) = (-2, 7, 2)$.
</div>

### Solving with LU

$Ax = b$ becomes $L(Ux) = b$. Put $y = Ux$:

1. Solve $Ly = b$ by *forward substitution* (top to bottom), since $L$ is lower triangular.
2. Solve $Ux = y$ by *back substitution*.

Each step costs about $n^2/2$ multiplications.

<div class="textbook-example" markdown="1">
**Example 2.** With $A$ from Example 1 and $b = (5, -2, 9)$. Forward: $y_1 = 5$; $2y_1 + y_2 = -2$ so $y_2 = -12$; $-y_1 - y_2 + y_3 = 9$ so $y_3 = 2$. Back with $U$: $x_3 = 2$; $-8x_2 - 2x_3 = -12$ so $x_2 = 1$; $2x_1 + x_2 + x_3 = 5$ so $x_1 = 1$. Solution $x = (1, 1, 2)$.
</div>

## When rows must be swapped: $PA = LU$

If at some point the pivot position holds 0 (or we pivot as in Lesson 2.6), rows must be swapped. Collect all swaps in a *permutation matrix* $P$ (a reordering of the rows of $I$) and do them first.

<div class="textbook-theorem" markdown="1">
**Theorem 3.** For every invertible square matrix $A$ there is a permutation matrix $P$ with $PA = LU$, where $L$ is lower triangular with unit diagonal and $U$ is upper triangular with nonzero diagonal.
</div>

We accept this theorem; its proof checks that all row swaps can be moved to the front if the recorded multipliers in $L$ are permuted accordingly.

<div class="textbook-example" markdown="1">
**Example 3.** $A = \begin{bmatrix} 1 & 2 & 1 \\ 2 & 4 & 3 \\ 1 & 3 & 2 \end{bmatrix}$. Eliminating column 1 turns row 2 into $(0, 0, 1)$ and row 3 into $(0, 1, 1)$. The pivot position $(2, 2)$ is 0, so rows 2 and 3 must be swapped. Do that swap first with $P = P_{23}$:

$$
PA = \begin{bmatrix} 1 & 2 & 1 \\ 1 & 3 & 2 \\ 2 & 4 & 3 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 2 & 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 2 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}.
$$
</div>

## Application: many right-hand sides

Back to the opening example with $n = 1000$ and 50 load cases. Separate elimination for each case: $50 \times 3.3 \times 10^8 \approx 1.7 \times 10^{10}$ multiplications. One LU factorization ($3.3 \times 10^8$) plus 50 forward and back substitutions ($50 \times 10^6$): about $3.8 \times 10^8$ in total, roughly 40 times faster. In SciPy: `lu, piv = scipy.linalg.lu_factor(A)` once, then `scipy.linalg.lu_solve((lu, piv), b)` for each $b$. This is also why numerical libraries do not compute $A^{-1}$ to solve systems: LU is cheaper and more accurate.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter03/phan_ra_lu.html?lang=en" title="Interactive: LU factorization step by step" description="Each elimination step writes its multiplier into L; at the end L·U = A is checked." height="560px" %}

### Short video: LU factorization: eliminate once, reuse many times

{% include reel.html src="lu-factorization.mp4" caption="Gaussian elimination stores its multipliers in L, A·x = b is solved by two substitutions, and why LU is about 43 times faster than re-eliminating for 50 right-hand sides." %}

## Exercises

**Exercise 1 (basic).** Write the $3 \times 3$ elementary matrix of $R_3 \to R_3 + 5R_1$ and its inverse.

<details>
<summary>Answer</summary>

$E = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 5 & 0 & 1 \end{bmatrix}$, $E^{-1} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ -5 & 0 & 1 \end{bmatrix}$.

</details>

**Exercise 2 (basic).** Find the LU factorization of $\begin{bmatrix} 1 & 2 \\ 3 & 8 \end{bmatrix}$.

<details>
<summary>Answer</summary>

$\ell_{21} = 3$: $L = \begin{bmatrix} 1 & 0 \\ 3 & 1 \end{bmatrix}$, $U = \begin{bmatrix} 1 & 2 \\ 0 & 2 \end{bmatrix}$.

</details>

**Exercise 3 (applied).** Find the LU factorization of $\begin{bmatrix} 1 & 2 & 0 \\ 2 & 5 & 1 \\ 0 & 1 & 3 \end{bmatrix}$ and use it to solve $Ax = (3, 8, 4)$.

<details>
<summary>Answer</summary>

$L = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ 0 & 1 & 1 \end{bmatrix}$, $U = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 2 \end{bmatrix}$. Forward: $y = (3, 2, 2)$. Back: $x_3 = 1$, $x_2 = 1$, $x_1 = 1$.

</details>

**Exercise 4 (applied).** Reuse $L, U$ from Example 1 to solve $Ax = (2, -4, 7)$.

<details>
<summary>Answer</summary>

$y = (2, -8, 1)$; then $x_3 = 1$, $-8x_2 - 2 = -8$ so $x_2 = 3/4$, $2x_1 + 3/4 + 1 = 2$ so $x_1 = 1/8$. Hence $x = (1/8, 3/4, 1)$.

</details>

**Exercise 5 (advanced).** Show that $\begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}$ has no factorization $A = LU$ with $L$ lower and $U$ upper triangular, but does have $PA = LU$.

<details>
<summary>Answer</summary>

If $A = LU$ then $a_{11} = l_{11} u_{11} = 0$, so $l_{11} = 0$ or $u_{11} = 0$. Then row 1 of $L$ or column 1 of $U$ is zero, forcing row 1 or column 1 of $A$ to be zero, a contradiction. With $P = P_{12}$: $PA = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix} = I \cdot U$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- An elementary row operation = left multiplication by an elementary matrix; every elementary matrix is invertible.
- Elimination without swaps gives $A = LU$: $L$ records the multipliers, $U$ is the result of elimination.
- Solve $Ax = b$: forward $Ly = b$, back $Ux = y$, each about $n^2/2$ multiplications.
- With swaps: $PA = LU$. Factor once, reuse for many right-hand sides.
</div>
