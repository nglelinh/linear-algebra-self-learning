---
layout: post
title: "Elementary matrices and the LU factorization"
chapter: '03'
order: 4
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

## 1. Opening Problem

A structural engineer must compute the deflection of the same steel frame under 50 different load cases. Each case is a system $Ax = b_k$ with the same matrix $A$ (the stiffness of the frame) and different right-hand sides $b_k$. Running Gaussian elimination 50 times is wasteful: the expensive part ($\approx n^3/3$ multiplications) depends only on $A$. We want to eliminate $A$ once, *record* the steps, and then apply them to each $b_k$ at a cost of only about $n^2$. That record is the factorization $A = LU$.

**Question:** How can each elementary row operation be represented as matrix multiplication, why does the entire Gaussian elimination process condense into $A = LU$ (or $PA = LU$), and why is solving via $L$ and $U$ dramatically faster than re-eliminating from scratch?

## 2. Intuition and Exploration

By the row view from Lesson 3.2, row $i$ of $EA$ is a linear combination of the rows of $A$ with coefficients from row $i$ of $E$. Therefore, to perform an elementary row operation on $A$, we simply apply that operation to the identity matrix $I$ to obtain an *elementary matrix* $E$, and multiply $A$ on the left by $E$.

When Gaussian elimination needs no row swaps, each elimination step multiplies on the left by $E_{ij}(-\ell_{ij})$ (subtracting $\ell_{ij}$ times row $j$ from row $i$ below it). Chaining these operations turns $A$ into an upper triangular echelon matrix $U$:

$$
E_k \cdots E_1 A = U \implies A = (E_1^{-1} \cdots E_k^{-1}) U = L U.
$$

Remarkably, when we multiply the inverses $E_{ij}(+\ell_{ij})$ in the exact column-by-column elimination order, the multipliers $\ell_{ij}$ do not mix with one another—they drop cleanly into position $(i, j)$ below the diagonal of $L$. Thus $L$ is literally a "logbook" of the elimination!

### Interactive Exploration

{% include interactive-frame.html path="interactives/chapter03/phan_ra_lu.html?lang=en" title="Interactive: LU factorization step by step" description="Each elimination step writes its multiplier into L; at the end L·U = A is checked." height="560px" %}

### Short Video: LU factorization: eliminate once, reuse many times

{% include reel.html src="lu-factorization.mp4" caption="Gaussian elimination stores its multipliers in L, A·x = b is solved by two substitutions, and why LU is about 43 times faster than re-eliminating for 50 right-hand sides." %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Elementary matrix).** An *elementary matrix* is a matrix obtained from $I_n$ by exactly one elementary row operation.
</div>

For example with $n = 3$:

$$
E_{21}(-2) = \begin{bmatrix} 1 & 0 & 0 \\ -2 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix} \ (R_2 \to R_2 - 2R_1), \qquad
P_{23} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix} \ (R_2 \leftrightarrow R_3).
$$

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Action and invertibility of elementary matrices).** If $E$ is obtained from $I$ by an elementary row operation, then for every matrix $A$ with $n$ rows, $EA$ is obtained from $A$ by that same operation. Every elementary matrix is invertible, and its inverse is the elementary matrix of the inverse operation.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** By the row view (Lesson 3.2), row $i$ of $EA$ is a combination of the rows of $A$ with coefficients from row $i$ of $E$. For $E = E_{ij}(c)$, row $i$ of $E$ is $e_i^T + c\, e_j^T$, so row $i$ of $EA$ is (row $i$) $+ c$ (row $j$) of $A$; the other rows of $E$ are rows of $I$ and keep the other rows of $A$. The other two types are checked the same way. Let $E'$ be the matrix of the inverse operation (Lemma 1, Lesson 2.2); applying the operation and then its inverse to $I$ gives $I$, i.e. $E'E = I$, and similarly $EE' = I$.
</div>

For example, $E_{21}(-2)^{-1} = E_{21}(2)$: after subtracting twice row 1, undo by adding twice row 1 back.

When Gaussian elimination *needs no row swaps*, it uses only operations $R_i \to R_i - \ell_{ij} R_j$ with $i > j$. Each is left multiplication by $E_{ij}(-\ell_{ij})$, a lower triangular matrix. The result is $E_k \cdots E_2 E_1 A = U$, where $U$ is *upper triangular* (the echelon form), hence $A = (E_1^{-1} E_2^{-1} \cdots E_k^{-1})\, U = LU$.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (LU factorization).** If Gaussian elimination on a square matrix $A$ of order $n$ needs no row swaps, then $A = LU$, where $U$ is the upper triangular matrix produced by elimination and $L$ is lower triangular with ones on the diagonal and entry $(i, j)$, $i > j$, equal to the multiplier $\ell_{ij}$ used.
</div>

<div class="textbook-proof" markdown="1">
**Proof (main idea).** We saw $L = E_1^{-1} \cdots E_k^{-1}$ with each $E^{-1} = E_{ij}(+\ell_{ij})$. The eliminations are done column by column, $1, 2, \dots$; multiplying the matrices $E_{ij}(\ell_{ij})$ in this order puts each $\ell_{ij}$ at position $(i, j)$ without mixing: multiplying on the right by $E_{ij}(\ell)$ only adds $\ell$ times column $i$ to column $j$, and column $i$ of the running product is still $e_i$ at that moment (columns beyond $j$ have not been touched). Check it on Example 1 below.
</div>

To solve $Ax = b$ once $A = LU$ is known, write $L(Ux) = b$ and put $y = Ux$:

1. Solve $Ly = b$ by *forward substitution* (top to bottom), since $L$ is lower triangular.
2. Solve $Ux = y$ by *back substitution*.

Each step costs about $n^2/2$ multiplications.

If at some point the pivot position holds 0 (or we pivot as in Lesson 2.6), rows must be swapped. Collect all swaps in a *permutation matrix* $P$ (a reordering of the rows of $I$) and do them first.

<div class="textbook-theorem" markdown="1">
**Theorem 3 ($PA = LU$ factorization).** For every invertible square matrix $A$ there is a permutation matrix $P$ with $PA = LU$, where $L$ is lower triangular with unit diagonal and $U$ is upper triangular with nonzero diagonal.
</div>

We accept this theorem; its proof checks that all row swaps can be moved to the front if the recorded multipliers in $L$ are permuted accordingly.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (LU factorization).** $A = \begin{bmatrix} 2 & 1 & 1 \\ 4 & -6 & 0 \\ -2 & 7 & 2 \end{bmatrix}$.

- $\ell_{21} = 4/2 = 2$: $R_2 \to R_2 - 2R_1$ gives $(0, -8, -2)$.
- $\ell_{31} = -2/2 = -1$: $R_3 \to R_3 + R_1$ gives $(0, 8, 3)$.
- $\ell_{32} = 8/(-8) = -1$: $R_3 \to R_3 + R_2$ gives $(0, 0, 1)$.

Hence

$$
L = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ -1 & -1 & 1 \end{bmatrix}, \qquad U = \begin{bmatrix} 2 & 1 & 1 \\ 0 & -8 & -2 \\ 0 & 0 & 1 \end{bmatrix}.
$$

Multiplying back gives $A$: for instance row 3 of $LU$ is $-1 \cdot (2, 1, 1) - 1 \cdot (0, -8, -2) + (0, 0, 1) = (-2, 7, 2)$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (solving with LU).** With $A$ from Example 1 and $b = (5, -2, 9)$. Forward: $y_1 = 5$; $2y_1 + y_2 = -2$ so $y_2 = -12$; $-y_1 - y_2 + y_3 = 9$ so $y_3 = 2$. Back with $U$: $x_3 = 2$; $-8x_2 - 2x_3 = -12$ so $x_2 = 1$; $2x_1 + x_2 + x_3 = 5$ so $x_1 = 1$. Solution $x = (1, 1, 2)$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (when rows must be swapped: $PA = LU$).** $A = \begin{bmatrix} 1 & 2 & 1 \\ 2 & 4 & 3 \\ 1 & 3 & 2 \end{bmatrix}$. Eliminating column 1 turns row 2 into $(0, 0, 1)$ and row 3 into $(0, 1, 1)$. The pivot position $(2, 2)$ is 0, so rows 2 and 3 must be swapped. Do that swap first with $P = P_{23}$:

$$
PA = \begin{bmatrix} 1 & 2 & 1 \\ 1 & 3 & 2 \\ 2 & 4 & 3 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 2 & 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 2 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}.
$$
</div>

## 5. Applications

Back to the opening example with $n = 1000$ and 50 load cases:

- Separate elimination for each case: $50 \times 3.3 \times 10^8 \approx 1.7 \times 10^{10}$ multiplications.
- One LU factorization ($3.3 \times 10^8$) plus 50 forward and back substitutions ($50 \times 10^6$): about $3.8 \times 10^8$ in total, roughly 43 times faster.

In SciPy: call `lu, piv = scipy.linalg.lu_factor(A)` once, then `scipy.linalg.lu_solve((lu, piv), b)` for each $b$. This is also why numerical libraries do not compute $A^{-1}$ to solve systems: LU is cheaper and far more numerically accurate.

## 6. Exercises and Extensions

**Tier 1 — Recognition & Basic Computation.** Write the $3 \times 3$ elementary matrix $E$ corresponding to $R_3 \to R_3 - 4R_2$, find $E^{-1}$, and verify directly that $E \cdot E^{-1} = I_3$.

<details markdown="1">
<summary>Answer & Hint</summary>

$E = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & -4 & 1 \end{bmatrix}$, $E^{-1} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 4 & 1 \end{bmatrix}$. Multiplying directly gives $I_3$.

</details>

**Tier 2 — Conceptual Understanding & Explanation.** Suppose Gaussian elimination without row swaps on a $4 \times 4$ matrix $A$ used the multipliers $\ell_{21} = -2, \ell_{31} = 1, \ell_{41} = 3, \ell_{32} = 0, \ell_{42} = -1, \ell_{43} = 2$. Without knowing $A$ or $U$, write down $L$ immediately and explain why the subdiagonal entries of $L$ do not interfere with each other when multiplying the elementary matrices.

<details markdown="1">
<summary>Answer & Hint</summary>

$$L = \begin{bmatrix} 1 & 0 & 0 & 0 \\ -2 & 1 & 0 & 0 \\ 1 & 0 & 1 & 0 \\ 3 & -1 & 2 & 1 \end{bmatrix}.$$
Because at column $j$, multiplying on the right by $E_{ij}(\ell_{ij})$ only adds $\ell_{ij}$ times column $i$ ($i > j$) to column $j$, and all columns after $j$ are still untouched standard basis vectors $e_i$.

</details>

**Tier 3 — Applied & Multi-Step Problem Solving.** Find the $A = LU$ factorization of $A = \begin{bmatrix} 1 & -1 & 2 \\ 2 & -1 & 3 \\ -1 & 3 & -1 \end{bmatrix}$, then use $L$ and $U$ to solve $Ax = \begin{bmatrix} 2 \\ 5 \\ 1 \end{bmatrix}$.

<details markdown="1">
<summary>Answer & Hint</summary>

- Eliminate: $R_2 \to R_2 - 2R_1$ ($\ell_{21} = 2$), $R_3 \to R_3 + R_1$ ($\ell_{31} = -1$) gives $\begin{bmatrix} 1 & -1 & 2 \\ 0 & 1 & -1 \\ 0 & 2 & 1 \end{bmatrix}$; then $R_3 \to R_3 - 2R_2$ ($\ell_{32} = 2$) gives $U = \begin{bmatrix} 1 & -1 & 2 \\ 0 & 1 & -1 \\ 0 & 0 & 3 \end{bmatrix}$ and $L = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ -1 & 2 & 1 \end{bmatrix}$.
- Forward $Ly = (2, 5, 1)^T$: $y_1 = 2$, $y_2 = 5 - 4 = 1$, $y_3 = 1 + 2 - 2 = 1$.
- Back $Ux = (2, 1, 1)^T$: $x_3 = 1/3$, $x_2 = 1 + 1/3 = 4/3$, $x_1 = 2 + 4/3 - 2/3 = 8/3$.

</details>

**Tier 4 — Proof & Rigorous Reasoning.** Let $P$ be an $n \times n$ permutation matrix (obtained by permuting the rows of $I_n$). Prove that $P$ is always invertible and that $P^{-1} = P^T$.

<details markdown="1">
<summary>Answer & Hint</summary>

Each row of $P$ is a distinct standard basis row vector $e_{\pi(i)}^T$. Hence column $i$ of $P^T$ is $e_{\pi(i)}$, and entry $(j, i)$ of $P P^T$ is $e_{\pi(j)} \cdot e_{\pi(i)}$, which equals $1$ if $i = j$ and $0$ if $i \ne j$. Thus $P P^T = I_n$, so $P^{-1} = P^T$.

</details>

**Tier 5 — Extension & Exploration (Open-Ended).** For a *symmetric positive definite* matrix (such as $X^T X$ in Lesson 3.5), the $LU$ factorization specializes to the *Cholesky factorization* $A = L L^T$, cutting memory and arithmetic in half. Implement a Python function for the Cholesky factorization of a $3 \times 3$ matrix, and benchmark `scipy.linalg.lu_solve` against `numpy.linalg.solve` when solving 100 systems with the same $500 \times 500$ matrix $A$.

---

**Additional Practice.**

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

**Exercise 6 (basic).** Write the $3 \times 3$ elementary matrix $E$ for each operation and find $E^{-1}$:
(a) $R_2 \to -4R_2$,
(b) $R_1 \leftrightarrow R_3$.

<details markdown="1">
<summary>Answer & Hint</summary>

(a) $E = \begin{bmatrix} 1 & 0 & 0 \\ 0 & -4 & 0 \\ 0 & 0 & 1 \end{bmatrix}$, $E^{-1} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & -1/4 & 0 \\ 0 & 0 & 1 \end{bmatrix}$.
(b) $E = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 0 & 0 \end{bmatrix}$, $E^{-1} = E$.

</details>

**Exercise 7 (basic).** Given $L = \begin{bmatrix} 1 & 0 \\ 3 & 1 \end{bmatrix}$ and $U = \begin{bmatrix} 2 & -1 \\ 0 & 5 \end{bmatrix}$, solve $LUx = \begin{bmatrix} 4 \\ 17 \end{bmatrix}$ via forward substitution $Ly = b$ and back-substitution $Ux = y$.

<details markdown="1">
<summary>Answer & Hint</summary>

- Forward $Ly = b$: $y_1 = 4$, $3y_1 + y_2 = 17 \implies y_2 = 5$.
- Backward $Ux = y$: $5x_2 = 5 \implies x_2 = 1$, $2x_1 - x_2 = 4 \implies x_1 = \tfrac52$.
Solution: $x = (5/2, 1)^T$.

</details>

**Exercise 8 (applied).** Find the $A = LU$ factorization of $A = \begin{bmatrix} 2 & 4 & -2 \\ 4 & 9 & -3 \\ -2 & -3 & 7 \end{bmatrix}$.

<details markdown="1">
<summary>Answer & Hint</summary>

Eliminating $R_2 \to R_2 - 2R_1$ ($l_{21} = 2$), $R_3 \to R_3 + R_1$ ($l_{31} = -1$), and $R_3 \to R_3 - R_2$ ($l_{32} = 1$) gives:
$$L = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ -1 & 1 & 1 \end{bmatrix},\quad U = \begin{bmatrix} 2 & 4 & -2 \\ 0 & 1 & 1 \\ 0 & 0 & 4 \end{bmatrix}.$$

</details>

**Exercise 9 (applied).** Find a $PA = LU$ factorization for $A = \begin{bmatrix} 0 & 2 & 1 \\ 1 & -1 & 3 \\ 2 & 0 & 1 \end{bmatrix}$.

<details markdown="1">
<summary>Answer & Hint</summary>

Swap $R_1 \leftrightarrow R_2$ ($P = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}$) so $PA = \begin{bmatrix} 1 & -1 & 3 \\ 0 & 2 & 1 \\ 2 & 0 & 1 \end{bmatrix}$.
Then $R_3 \to R_3 - 2R_1$ ($l_{31} = 2$) and $R_3 \to R_3 - R_2$ ($l_{32} = 1$) give:
$$L = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 2 & 1 & 1 \end{bmatrix},\quad U = \begin{bmatrix} 1 & -1 & 3 \\ 0 & 2 & 1 \\ 0 & 0 & -6 \end{bmatrix}.$$

</details>

**Exercise 10 (applied).** Explain why solving $Ax = b_k$ for $k = 1, \dots, 100$ with a fixed $n \times n$ matrix $A$ is much faster via one $LU$ factorization ($O(n^3)$) plus $100$ triangular solves ($O(n^2)$ each) than running Gaussian elimination $100$ times.

<details markdown="1">
<summary>Answer & Hint</summary>

Independent elimination takes $100 \times \tfrac23 n^3$ flops. Factoring $A = LU$ once takes $\tfrac23 n^3$ flops, and each right-hand side takes only $2n^2$ flops for forward and back-substitution—total $\tfrac23 n^3 + 200n^2$, nearly $100\times$ faster for large $n$.

</details>

**Exercise 11 (advanced).** Prove that if $A$ is invertible and admits a factorization $A = LU$ ($L$ unit lower triangular, $U$ upper triangular), then the factorization is **unique**.

<details markdown="1">
<summary>Answer & Hint</summary>

Suppose $A = L_1 U_1 = L_2 U_2$. Since $A$ is invertible, all four factors are invertible, giving $L_2^{-1} L_1 = U_2 U_1^{-1}$. The left-hand side is unit lower triangular and the right-hand side is upper triangular, so both must equal $I$. Hence $L_1 = L_2$ and $U_1 = U_2$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- An elementary row operation = left multiplication by an elementary matrix; every elementary matrix is invertible.
- Elimination without swaps gives $A = LU$: $L$ records the multipliers, $U$ is the result of elimination.
- Solve $Ax = b$: forward $Ly = b$, back $Ux = y$, each about $n^2/2$ multiplications.
- With swaps: $PA = LU$. Factor once, reuse for many right-hand sides.
</div>
