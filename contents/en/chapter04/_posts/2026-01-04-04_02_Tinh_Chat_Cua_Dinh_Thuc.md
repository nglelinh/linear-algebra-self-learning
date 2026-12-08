---
layout: post
title: "Properties of determinants"
chapter: '04'
order: 2
lang: en
categories:
- chapter04
lesson_type: required
excerpt: "Three row properties determine the determinant; from them we compute determinants by Gaussian elimination and detect invertible matrices."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state the three basic row properties of the determinant;
- derive how each elementary row operation changes the determinant;
- compute determinants of size 4 and larger by Gaussian elimination;
- use the determinant to test whether a matrix is invertible.

</div>

## A motivating example

The $3 \times 3$ formula has 6 terms. The analogous formula for $4 \times 4$ has $4! = 24$ terms, and for $10 \times 10$ more than 3.6 million. Nobody computes that way. Look at the upper triangular matrix

$$
U = \begin{bmatrix} 2 & 5 & -1 \\ 0 & 3 & 4 \\ 0 & 0 & -1 \end{bmatrix} .
$$

In the $3 \times 3$ formula only the term $2 \cdot 3 \cdot (-1) = -6$ survives; every other term contains a zero from below the diagonal. This lesson shows that the same holds in every size: the determinant of a triangular matrix is the product of its diagonal entries. So if we know how row operations change the determinant, we only need to run Gaussian elimination down to triangular form.

## Three basic properties

Write $r_1, \dots, r_n$ for the rows of $A$ and $\det A = D(r_1, \dots, r_n)$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Defining properties).** For every $n$ there is exactly one function $D$ on $n \times n$ matrices such that:

1. **Linear in each row.** With the other rows fixed, $D(\dots, \alpha r + \beta r', \dots) = \alpha D(\dots, r, \dots) + \beta D(\dots, r', \dots)$.
2. **Sign change on swaps.** Swapping two rows changes the sign of $D$.
3. **Normalisation.** $D(I) = 1$.

This function is the *determinant*. For $n = 2, 3$ it agrees with the formulas of Lesson 4.1.
</div>

We take existence and uniqueness as known (one proof uses the permutation formula; Lesson 4.3 gives another explicit formula). For $n = 2$ you can check the three properties for $ad - bc$ directly. Geometrically, property 1 says that stretching one edge by $\alpha$ multiplies the volume by $\alpha$; property 3 says the unit cube has volume 1.

## Consequences

<div class="textbook-lemma" markdown="1">
**Lemma 1.** If $A$ has two equal rows, then $\det A = 0$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Swapping the two equal rows leaves the matrix unchanged, but by property 2 it changes the sign of the determinant. So $\det A = -\det A$, hence $\det A = 0$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Determinants and row operations).**

1. Swapping two rows changes the sign.
2. Multiplying a row by $c$ multiplies the determinant by $c$.
3. Adding $k$ times row $j$ to row $i$ ($i \ne j$) leaves the determinant unchanged.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) is property 2 and (2) is property 1 with $\beta = 0$. For (3), by property 1,

$$
D(\dots, r_i + k r_j, \dots, r_j, \dots) = D(\dots, r_i, \dots, r_j, \dots) + k\, D(\dots, r_j, \dots, r_j, \dots),
$$

and the last term is 0 by Lemma 1.
</div>

Operation (3) is the one used most in elimination, and it does *not* change the determinant. Geometrically it is a shear: one edge slides parallel to another, keeping base and height.

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Triangular matrices).** If $U$ is triangular (upper or lower), then $\det U = u_{11} u_{22} \cdots u_{nn}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Take $U$ upper triangular. If every $u_{ii} \ne 0$: use operation (3) with the last row to clear the entries above $u_{nn}$, then with row $n-1$, and so on, until the matrix is diagonal; the determinant does not change. By property 1, pulling $u_{11}, \dots, u_{nn}$ out of the rows gives $u_{11} \cdots u_{nn} \det I$. If some $u_{ii} = 0$, take the largest such $i$; back-substituting with rows $i+1, \dots, n$ turns row $i$ into a zero row, and a determinant with a zero row is 0 (property 1 with $\alpha = 0$). Both sides are 0. The lower triangular case is similar.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 4.** A square matrix $A$ is invertible if and only if $\det A \ne 0$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Elimination takes $A$ to an echelon form $U$. Each step multiplies the determinant by a nonzero number (a sign change, a factor $c \ne 0$, or 1), so $\det A \ne 0 \iff \det U \ne 0$. $U$ is upper triangular, so $\det U \ne 0 \iff$ all diagonal entries are nonzero $\iff$ there are $n$ pivots $\iff A$ is invertible (Theorem 3 of Lesson 3.3).
</div>

## Computing determinants by elimination

The procedure: eliminate, count the number $s$ of row swaps (and any scaling factors), then

$$
\det A = (-1)^s \times (\text{product of the pivots}).
$$

<div class="textbook-example" markdown="1">
**Example 1.**

$$
A = \begin{bmatrix} 1 & 2 & 1 & 0 \\ 2 & 5 & 3 & 1 \\ 1 & 3 & 4 & 2 \\ 0 & 1 & 2 & 5 \end{bmatrix} .
$$

$R_2 - 2R_1$, $R_3 - R_1$:

$$
\begin{bmatrix} 1 & 2 & 1 & 0 \\ 0 & 1 & 1 & 1 \\ 0 & 1 & 3 & 2 \\ 0 & 1 & 2 & 5 \end{bmatrix}
\xrightarrow{R_3 - R_2,\ R_4 - R_2}
\begin{bmatrix} 1 & 2 & 1 & 0 \\ 0 & 1 & 1 & 1 \\ 0 & 0 & 2 & 1 \\ 0 & 0 & 1 & 4 \end{bmatrix}
\xrightarrow{R_4 - \frac12 R_3}
\begin{bmatrix} 1 & 2 & 1 & 0 \\ 0 & 1 & 1 & 1 \\ 0 & 0 & 2 & 1 \\ 0 & 0 & 0 & 7/2 \end{bmatrix} .
$$

Only operation (3) was used, no swaps: $\det A = 1 \cdot 1 \cdot 2 \cdot \tfrac72 = 7$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (with a row swap).**

$$
\begin{vmatrix} 0 & 2 & 1 \\ 1 & 3 & 2 \\ 2 & 4 & 1 \end{vmatrix}
= -\begin{vmatrix} 1 & 3 & 2 \\ 0 & 2 & 1 \\ 2 & 4 & 1 \end{vmatrix}
= -\begin{vmatrix} 1 & 3 & 2 \\ 0 & 2 & 1 \\ 0 & -2 & -3 \end{vmatrix}
= -\begin{vmatrix} 1 & 3 & 2 \\ 0 & 2 & 1 \\ 0 & 0 & -2 \end{vmatrix}
= -(1 \cdot 2 \cdot (-2)) = 4 .
$$
</div>

<div class="textbook-example" markdown="1">
**Example 3 (pulling out a factor).** $\begin{vmatrix} 3 & 6 & 9 \\ 1 & 0 & 2 \\ 2 & 1 & 1 \end{vmatrix} = 3 \begin{vmatrix} 1 & 2 & 3 \\ 1 & 0 & 2 \\ 2 & 1 & 1 \end{vmatrix}$. Eliminate: $R_2 - R_1 = (0, -2, -1)$, $R_3 - 2R_1 = (0, -3, -5)$, then $R_3 - \tfrac32 R_2 = (0, 0, -\tfrac72)$. The determinant is $3 \cdot 1 \cdot (-2) \cdot (-\tfrac72) = 21$.
</div>

## Application: computational cost

Elimination takes about $\tfrac23 n^3$ operations, while the full expansion has $n!$ terms. For $n = 20$: $\tfrac23 \cdot 8000 \approx 5300$ operations versus $20! \approx 2.4 \cdot 10^{18}$ terms. `numpy.linalg.det` does exactly this: it factors $PA = LU$ (Lesson 3.4) and multiplies the diagonal of $U$, with the sign of $P$.

A practical warning: the determinant is a poor measure of being "nearly singular". The $20 \times 20$ matrix $0.1 I$ has determinant $10^{-20}$ yet is trivial to invert. To measure closeness to singularity we use the condition number (Chapter 11).

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=shear&lang=en" title="Interactive: adding a multiple of a column keeps the determinant" description="Drag k: the parallelogram shears but its area stays the same." height="640px" %}

### Short video: Determinant properties through the area of a parallelogram

{% include reel.html src="determinant-properties.mp4" caption="Scaling a row, adding a multiple of another row, swapping rows, linearity in a row; triangular matrices, Gaussian elimination, and why elimination beats n! terms." %}

## Exercises

**Exercise 1 (basic).** Compute by elimination: $\begin{vmatrix} 1 & 1 & 1 & 1 \\ 1 & 2 & 2 & 2 \\ 1 & 2 & 3 & 3 \\ 1 & 2 & 3 & 4 \end{vmatrix}$.

<details>
<summary>Answer</summary>

Subtract from each row the row just above it (working from the bottom up) to get an upper triangular matrix with all ones on the diagonal. The determinant is 1.

</details>

**Exercise 2 (basic).** Given $\det A = 5$ for a $3 \times 3$ matrix $A$, find $\det(2A)$, $\det(-A)$, and the determinant after swapping rows 1 and 3 of $A$.

<details>
<summary>Answer</summary>

$2^3 \cdot 5 = 40$; $(-1)^3 \cdot 5 = -5$; $-5$.

</details>

**Exercise 3 (applied).** Prove: if one row of $A$ is a linear combination of the other rows, then $\det A = 0$.

<details>
<summary>Answer</summary>

If $r_i = \sum_{j \ne i} c_j r_j$, subtract each $c_j r_j$ from row $i$ (operation (3), no change) to get a zero row, so the determinant is 0.

</details>

**Exercise 4 (applied).** For which $x$ is $\begin{bmatrix} 1 & 1 & 1 \\ 1 & x & 1 \\ 1 & 1 & x \end{bmatrix}$ not invertible?

<details>
<summary>Answer</summary>

Subtract row 1 from the other rows: diagonal $1, x - 1, x - 1$. The determinant $(x-1)^2$ is 0 when $x = 1$.

</details>

**Exercise 5 (programming).** Write a determinant function using elimination with partial pivoting (Lesson 2.6) and compare it with `numpy.linalg.det` on a random $100 \times 100$ matrix.

<details>
<summary>Answer</summary>

Flip a `sign` variable at each row swap; the result is `sign * prod(diag(U))`. The two agree to about $10^{-12}$ relative error. For large $n$ the product can overflow; then sum logarithms instead, as `numpy.linalg.slogdet` does.

</details>

## Extra Practice: Determinant Properties (10 Problems)

1. Compute $\det\begin{pmatrix} 101 & 102 & 103 \\ 104 & 105 & 106 \\ 107 & 108 & 109 \end{pmatrix}$ by row operations.
2. Evaluate $\det\begin{pmatrix} a & b & c \\ a+x & b+x & c+x \\ a+y & b+y & c+y \end{pmatrix}$.
3. Compute the block-triangular determinant $\det\begin{pmatrix} 2 & 1 & 5 & 7 \\ 3 & 4 & -1 & 2 \\ 0 & 0 & 1 & 3 \\ 0 & 0 & 2 & 8 \end{pmatrix}$.
4. If $A$ is $4\times 4$ with $\det(A) = -2$, find $\det(-3A)$ and $\det(A^{-1})$.
5. Solve $\det\begin{pmatrix} x & 1 & 1 \\ 1 & x & 1 \\ 1 & 1 & x \end{pmatrix} = 0$.
6. Compute $\det\begin{pmatrix} 0 & 1 & 1 & 1 \\ 1 & 0 & 1 & 1 \\ 1 & 1 & 0 & 1 \\ 1 & 1 & 1 & 0 \end{pmatrix}$.
7. Prove $A^2 = I \implies \det(A) = \pm 1$.
8. Prove $A^k = 0 \implies \det(A) = 0$.
9. Find the determinant of the permutation swapping rows $1$ and $3$ of $I_4$.
10. Given $\det(AB) = 12$ and $\det(A) = 3$, find $\det(B^T A)$.

<details markdown="1">
<summary>Answers & Hints</summary>

1. $0$.
2. $0$.
3. $5 \times 2 = 10$.
4. $-162$ and $-1/2$.
5. $x \in \{-2, 1\}$.
6. $-3$.
7. $(\det A)^2 = 1$.
8. $(\det A)^k = 0$.
9. $-1$.
10. $12$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- The determinant is the unique function that is linear in each row, changes sign when two rows are swapped, and equals 1 at $I$.
- Row swap: sign change; scaling a row by $c$: multiply by $c$; adding a multiple of another row: no change.
- Triangular matrix: product of the diagonal. Compute determinants by elimination, about $\tfrac23 n^3$ operations.
- $A$ is invertible $\iff \det A \ne 0$.
</div>
