---
layout: post
title: "Laplace expansion and the adjugate"
chapter: '04'
order: 3
lang: en
categories:
- chapter04
lesson_type: required
excerpt: "Computing determinants by cofactor expansion along a row or column, cofactors, the adjugate matrix and A⁻¹ = adj(A)/det A."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- compute minors and cofactors, using the checkerboard sign pattern;
- expand a determinant along any row or column, choosing one with many zeros;
- build the adjugate and use it to invert $2 \times 2$ and $3 \times 3$ matrices;
- decide when to use Laplace expansion and when to use elimination.

</div>

## 1. Opening Problem

The $3 \times 3$ formula of Lesson 4.1 reads:

$$
\det A = a_{11} \begin{vmatrix} a_{22} & a_{23} \\ a_{32} & a_{33} \end{vmatrix} - a_{12} \begin{vmatrix} a_{21} & a_{23} \\ a_{31} & a_{33} \end{vmatrix} + a_{13} \begin{vmatrix} a_{21} & a_{22} \\ a_{31} & a_{32} \end{vmatrix} .
$$

Each entry of row 1 is multiplied by the $2 \times 2$ determinant left after deleting its row and column, with alternating signs $+, -, +$. Yet if a matrix has many zeros in row 3 or column 2, or contains symbolic parameters, being forced to expand along row 1 is inconvenient.

**Question:** Can we expand a determinant along *any* row or column in every size $n$, and does the resulting table of signed minors give an explicit formula for the inverse $A^{-1}$?

## 2. Intuition and Exploration

Two core ideas explain Laplace expansion and the adjugate:

- **Breaking the problem down along a row or column:** By linearity in each row (Lesson 4.2), we can split a row into a sum of $n$ standard basis vectors. Each piece keeps one scalar entry $a_{ij}$, while the remaining determinant depends only on the $(n-1) \times (n-1)$ submatrix obtained by deleting row $i$ and column $j$. The checkerboard sign $(-1)^{i+j}$ arises naturally from swapping row $i$ to the top and column $j$ to the left.
- **An inverse formula without division:** When we collect all cofactors into a matrix and transpose them to form $\operatorname{adj}(A)$, the product $A \operatorname{adj}(A)$ automatically performs Laplace expansion along the diagonal (giving $\det A$) and expands a matrix with two equal rows off the diagonal (giving $0$). This yields $A^{-1} = \frac{1}{\det A} \operatorname{adj}(A)$ — especially valuable when working with integers or symbolic entries.

Pick a row or column in the interactive widget below to inspect the checkerboard signs, minors, and expansion sum:

{% include interactive-frame.html path="interactives/chapter04/laplace.html?lang=en" title="Interactive: Laplace expansion term by term" description="Pick a row or column; see the sign pattern, the minors and the sum." height="640px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Minors and cofactors).** Let $A$ be $n \times n$.

- The *minor* $M_{ij}$ is the $(n-1) \times (n-1)$ determinant of the matrix obtained by deleting row $i$ and column $j$ of $A$.
- The *cofactor* of $a_{ij}$ is $C_{ij} = (-1)^{i+j} M_{ij}$.
</div>

The signs $(-1)^{i+j}$ form a checkerboard with a plus in the top-left corner:

$$
\begin{bmatrix} + & - & + & - \\ - & + & - & + \\ + & - & + & - \\ - & + & - & + \end{bmatrix} .
$$

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Laplace expansion).** For every row $i$,

$$
\det A = a_{i1} C_{i1} + a_{i2} C_{i2} + \dots + a_{in} C_{in},
$$

and for every column $j$, $\det A = a_{1j} C_{1j} + a_{2j} C_{2j} + \dots + a_{nj} C_{nj}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof (sketch, for row 1).** Write row 1 as $\sum_j a_{1j} e_j^T$. By linearity (Lesson 4.2), $\det A = \sum_j a_{1j} \det A^{(j)}$, where $A^{(j)}$ has row 1 equal to $e_j^T$. In $A^{(j)}$, subtract multiples of row 1 from the other rows to clear column $j$ below it (no change in the determinant). Swap column $j$ successively with columns $j-1, \dots, 1$: that is $j - 1$ column swaps, each changing the sign (column swaps change sign too, because $\det A^T = \det A$, Lesson 4.5). We get the block matrix $\begin{bmatrix} 1 & 0 \\ 0 & A_{1j} \end{bmatrix}$, where $A_{1j}$ is $A$ with row 1 and column $j$ deleted; its determinant is $M_{1j}$ (eliminate by rows as in Theorem 3 of Lesson 4.2). So $\det A^{(j)} = (-1)^{j-1} M_{1j} = (-1)^{1+j} M_{1j} = C_{1j}$. For row $i$, first move row $i$ to the top with $i - 1$ adjacent swaps; for columns, apply the result to $A^T$.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Adjugate).** The *adjugate* of $A$ is the transpose of its matrix of cofactors:

$$
\operatorname{adj}(A) = [C_{ij}]^T, \qquad \text{so the } (i, j) \text{ entry of } \operatorname{adj}(A) \text{ is } C_{ji} .
$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Adjugate inverse formula).** $A \operatorname{adj}(A) = \operatorname{adj}(A) A = (\det A) I$. Hence if $\det A \ne 0$,

$$
A^{-1} = \frac{1}{\det A} \operatorname{adj}(A) .
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The $(i, k)$ entry of $A \operatorname{adj}(A)$ is $\sum_j a_{ij} C_{kj}$. For $k = i$ this is the Laplace expansion along row $i$, equal to $\det A$. For $k \ne i$ it is the expansion along row $k$ of the matrix $A'$ obtained from $A$ by replacing row $k$ with row $i$ (the cofactors $C_{kj}$ do not involve row $k$, so they are unchanged). $A'$ has two equal rows, so $\det A' = 0$ (Lemma 1, Lesson 4.2). The identity $\operatorname{adj}(A) A = (\det A) I$ follows the same way using column expansions.
</div>

For $2 \times 2$, $\operatorname{adj} \begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$, recovering the formula of Lesson 3.3.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (choose a row with a zero).**

$$
A = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 0 & 1 \\ 2 & 1 & 5 \end{bmatrix} .
$$

Row 2 has a zero, and its signs are $-, +, -$:

$$
\det A = -4 \begin{vmatrix} 2 & 3 \\ 1 & 5 \end{vmatrix} + 0 - 1 \begin{vmatrix} 1 & 2 \\ 2 & 1 \end{vmatrix} = -4 \cdot 7 - 1 \cdot (-3) = -25 .
$$
</div>

<div class="textbook-example" markdown="1">
**Example 2 (the 3×3 Vandermonde determinant).**

$$
V = \begin{vmatrix} 1 & a & a^2 \\ 1 & b & b^2 \\ 1 & c & c^2 \end{vmatrix} .
$$

Subtract row 1 from rows 2 and 3: the new rows are $(0, b - a, b^2 - a^2)$ and $(0, c - a, c^2 - a^2)$. Expand along column 1:

$$
V = \begin{vmatrix} b - a & (b-a)(b+a) \\ c - a & (c-a)(c+a) \end{vmatrix} = (b - a)(c - a) \begin{vmatrix} 1 & b + a \\ 1 & c + a \end{vmatrix} = (b - a)(c - a)(c - b) .
$$

So $V \ne 0$ exactly when $a, b, c$ are distinct. This is why exactly one parabola $y = p_0 + p_1 x + p_2 x^2$ passes through three points with distinct $x$-coordinates: the coefficient matrix of the system for $p_0, p_1, p_2$ is the Vandermonde matrix.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (inverting via the adjugate).** Let $C = \begin{bmatrix} 2 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 1 & 2 \end{bmatrix}$. Expanding along row 1 gives $\det C = 2(6 - 1) - 1(2 - 0) = 8$. The cofactors are:

$$
C_{11} = 5,\ C_{12} = -2,\ C_{13} = 1,\quad C_{21} = -2,\ C_{22} = 4,\ C_{23} = -2,\quad C_{31} = 1,\ C_{32} = -2,\ C_{33} = 5 .
$$

The matrix is symmetric, so the transpose changes nothing:

$$
C^{-1} = \frac{1}{8} \begin{bmatrix} 5 & -2 & 1 \\ -2 & 4 & -2 \\ 1 & -2 & 5 \end{bmatrix} .
$$

Check row 1 times column 1: $\frac{1}{8}(2 \cdot 5 + 1 \cdot (-2) + 0) = 1$.
</div>

## 5. Applications

- **Inverting integer matrices in the Hill cipher:** In Lesson 3.3 we decoded a $2 \times 2$ Hill cipher modulo $26$. For a $3 \times 3$ key, $K^{-1} = (\det K)^{-1} \operatorname{adj}(K)$ still holds modulo $26$, because $\operatorname{adj}(K)$ uses only integer multiplication and addition, with no division. Decoding is possible when $\det K$ is coprime to $26$, that is, odd and not divisible by $13$. Ordinary elimination divides at every step, so the adjugate formula is far more convenient here.
- **Choosing the right algorithm:** Outside such cases, Laplace expansion costs about $n!$ operations, so use it only for $n \le 3$, for sparse matrices with many zeros, or for matrices with symbolic entries as in Example 2. For large dense matrices, always use Gaussian elimination.

## 6. Exercises and Extensions

### Tier 1: Concept Check

**Question 1.** For a $4 \times 4$ matrix $A$, does the cofactor $C_{23}$ carry a $+$ or $-$ sign relative to the minor $M_{23}$?

<details markdown="1">
<summary>Answer & Hint</summary>

The sign is $(-1)^{2+3} = (-1)^5 = -1$, so it carries a minus sign ($C_{23} = -M_{23}$).

</details>

**Question 2.** Why must we **transpose** the cofactor matrix $[C_{ij}]$ when forming the adjugate $\operatorname{adj}(A)$?

<details markdown="1">
<summary>Answer & Hint</summary>

Transposing ensures that multiplying row $i$ of $A$ by column $i$ of $\operatorname{adj}(A)$ computes $\sum_j a_{ij} C_{ij} = \det A$ on the main diagonal, while multiplying row $i$ by column $k \ne i$ computes $\sum_j a_{ij} C_{kj} = 0$ off the diagonal.

</details>

### Tier 2: Computational Practice

**Question 3.** Compute the determinant by choosing the most convenient row or column:
$$\begin{vmatrix} 3 & 0 & 2 & 1 \\ 0 & 4 & 0 & 0 \\ 1 & 2 & -1 & 3 \\ 2 & 5 & 1 & 0 \end{vmatrix}.$$

<details markdown="1">
<summary>Answer & Hint</summary>

Expand along row 2 (only $a_{22} = 4 \ne 0$, sign $(-1)^{2+2} = +1$):
$4 \begin{vmatrix} 3 & 2 & 1 \\ 1 & -1 & 3 \\ 2 & 1 & 0 \end{vmatrix}$.
Next expand along column 3 of the $3 \times 3$ determinant:
$4 \left[ 1(1 + 2) - 3(3 - 4) + 0 \right] = 4(3 + 3) = 24$.

</details>

**Question 4.** Compute $\operatorname{adj}(A)$ and $A^{-1}$ for $A = \begin{bmatrix} 1 & 2 & 1 \\ 0 & 1 & 2 \\ 0 & 0 & 3 \end{bmatrix}$.

<details markdown="1">
<summary>Answer & Hint</summary>

$\det A = 1 \cdot 1 \cdot 3 = 3$.
Cofactors: $C_{11}=3, C_{12}=0, C_{13}=0$; $C_{21}=-6, C_{22}=3, C_{23}=0$; $C_{31}=3, C_{32}=-2, C_{33}=1$.
Hence $\operatorname{adj}(A) = \begin{bmatrix} 3 & -6 & 3 \\ 0 & 3 & -2 \\ 0 & 0 & 1 \end{bmatrix}$ and $A^{-1} = \frac{1}{3}\operatorname{adj}(A) = \begin{bmatrix} 1 & -2 & 1 \\ 0 & 1 & -2/3 \\ 0 & 0 & 1/3 \end{bmatrix}$.

</details>

### Tier 3: Application & Modeling

**Question 5.** A $3 \times 3$ Hill cipher key is $K = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & 0 \\ 1 & 0 & 5 \end{bmatrix}$. Is this key invertible modulo $26$? If so, find $K^{-1} \pmod{26}$.

<details markdown="1">
<summary>Answer & Hint</summary>

$\det K = 1(5) - 0 + 2(0 - 1) = 3$. Since $\gcd(3, 26) = 1$, it is invertible modulo $26$, with $3 \cdot 9 = 27 \equiv 1 \pmod{26}$, so $3^{-1} \equiv 9 \pmod{26}$.
$\operatorname{adj}(K) = \begin{bmatrix} 5 & 0 & -2 \\ 0 & 3 & 0 \\ -1 & 0 & 1 \end{bmatrix}$.
Multiplying by $9 \pmod{26}$: $K^{-1} \equiv \begin{bmatrix} 45 & 0 & -18 \\ 0 & 27 & 0 \\ -9 & 0 & 9 \end{bmatrix} \equiv \begin{bmatrix} 19 & 0 & 8 \\ 0 & 1 & 0 \\ 17 & 0 & 9 \end{bmatrix} \pmod{26}$.

</details>

### Tier 4: Proof & Reasoning

**Question 6.** Prove that if every entry of an $n \times n$ matrix $A$ is an integer and $\det A = \pm 1$, then every entry of $A^{-1}$ is also an integer.

<details markdown="1">
<summary>Answer & Hint</summary>

Each cofactor $C_{ij}$ is computed using only integer additions, subtractions, and multiplications, so $\operatorname{adj}(A)$ has integer entries. Since $A^{-1} = \frac{1}{\det A}\operatorname{adj}(A) = \pm \operatorname{adj}(A)$, every entry of $A^{-1}$ is an integer.

</details>

### Tier 5: Extension & Exploration

**Question 7.** Derive the factored form of the $4 \times 4$ Vandermonde determinant:
$$V(x_1, x_2, x_3, x_4) = \begin{vmatrix} 1 & x_1 & x_1^2 & x_1^3 \\ 1 & x_2 & x_2^2 & x_2^3 \\ 1 & x_3 & x_3^2 & x_3^3 \\ 1 & x_4 & x_4^2 & x_4^3 \end{vmatrix}.$$
Generalize the formula to size $n \times n$ and explain what it implies for polynomial interpolation of degree $n-1$ through $n$ points.

---

**Additional Practice.**

**Exercise 1 (basic).** Compute $\begin{vmatrix} 2 & 0 & 1 & 0 \\ 1 & 3 & 0 & 0 \\ 0 & 1 & 2 & 0 \\ 4 & 2 & 1 & 5 \end{vmatrix}$ by expanding along column 4.

<details>
<summary>Answer</summary>

Only the entry $5$ at $(4, 4)$ remains, with sign $+$: $5 \begin{vmatrix} 2 & 0 & 1 \\ 1 & 3 & 0 \\ 0 & 1 & 2 \end{vmatrix} = 5(2 \cdot 6 - 0 + 1 \cdot 1) = 65$.

</details>

**Exercise 2 (basic).** Invert $\begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 3 \\ 2 & 0 & 1 \end{bmatrix}$ (determinant 13, Example 1 of Lesson 4.1) with the adjugate.

<details>
<summary>Answer</summary>

$\dfrac{1}{13} \begin{bmatrix} 1 & -2 & 6 \\ 6 & 1 & -3 \\ -2 & 4 & 1 \end{bmatrix}$.

</details>

**Exercise 3 (applied).** Prove $\det(\operatorname{adj} A) = (\det A)^{n-1}$ when $\det A \ne 0$.

<details>
<summary>Answer</summary>

Take determinants in $A \operatorname{adj}(A) = (\det A) I$ and use $\det(AB) = \det A \det B$ (Lesson 4.5): $\det A \cdot \det(\operatorname{adj} A) = (\det A)^n$, then divide by $\det A$.

</details>

**Exercise 4 (applied).** Find the parabola $y = p_0 + p_1 x + p_2 x^2$ through $(0, 1)$, $(1, 2)$, $(2, 5)$, and compute the Vandermonde determinant of the system.

<details>
<summary>Answer</summary>

$y = 1 + x^2$. With $a, b, c = 0, 1, 2$: $V = (1)(2)(1) = 2$.

</details>

**Exercise 5 (programming).** Implement the determinant by recursive Laplace expansion, time it for $n = 5, 6, \dots, 10$ and compare with `numpy.linalg.det`.

<details>
<summary>Answer</summary>

The Laplace time grows by about a factor $n$ each time $n$ increases by 1 (like $n!$); by $n = 10$ it takes on the order of seconds in Python, while `numpy.linalg.det` stays under a millisecond.

</details>

**Exercise 6 (basic).** Compute the determinant via Laplace expansion along the row or column with the most zeros:
$$\det A = \begin{vmatrix} 1 & 0 & 2 & 0 \\ 3 & 1 & -1 & 4 \\ 0 & 0 & 5 & 0 \\ 2 & -2 & 1 & 1 \end{vmatrix}.$$

<details markdown="1">
<summary>Answer & Hint</summary>

Expand along row 3 (only $a_{33} = 5 \ne 0$, sign $(-1)^{3+3} = +1$):
$$\det A = 5 \begin{vmatrix} 1 & 0 & 0 \\ 3 & 1 & 4 \\ 2 & -2 & 1 \end{vmatrix} = 5 \cdot 1 \cdot (1 + 8) = 45.$$

</details>

**Exercise 7 (basic).** Find the adjugate $\operatorname{adj} A$ and $A^{-1}$ for $A = \begin{bmatrix} 3 & 5 \\ 1 & 2 \end{bmatrix}$.

<details markdown="1">
<summary>Answer & Hint</summary>

$\det A = 6 - 5 = 1$. Cofactors: $C_{11} = 2$, $C_{12} = -1$, $C_{21} = -5$, $C_{22} = 3$. Hence:
$$A^{-1} = \operatorname{adj} A = \begin{bmatrix} 2 & -5 \\ -1 & 3 \end{bmatrix}.$$

</details>

**Exercise 8 (applied).** Find $\operatorname{adj} A$ for $A = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 3 & 0 \\ 1 & 0 & 1 \end{bmatrix}$ and verify $A(\operatorname{adj} A) = (\det A)I$.

<details markdown="1">
<summary>Answer & Hint</summary>

$\det A = -3$. The cofactor matrix and adjugate are:
$$C = \begin{bmatrix} 3 & 0 & -3 \\ 0 & -1 & 0 \\ -6 & 0 & 3 \end{bmatrix},\quad \operatorname{adj} A = C^T = \begin{bmatrix} 3 & 0 & -6 \\ 0 & -1 & 0 \\ -3 & 0 & 3 \end{bmatrix}.$$
Multiplying gives $A(\operatorname{adj} A) = -3I$.

</details>

**Exercise 9 (applied).** In a Hill cipher modulo $26$, the key matrix $K = \begin{bmatrix} 3 & 3 \\ 2 & 5 \end{bmatrix}$ has $\det K = 9$. Find $K^{-1} \pmod{26}$ using $K^{-1} \equiv (\det K)^{-1} \operatorname{adj} K \pmod{26}$.

<details markdown="1">
<summary>Answer & Hint</summary>

Since $9 \cdot 3 = 27 \equiv 1 \pmod{26}$, we have $9^{-1} \equiv 3 \pmod{26}$. Also $\operatorname{adj} K = \begin{bmatrix} 5 & -3 \\ -2 & 3 \end{bmatrix}$, so:
$$K^{-1} \equiv 3 \begin{bmatrix} 5 & -3 \\ -2 & 3 \end{bmatrix} = \begin{bmatrix} 15 & -9 \\ -6 & 9 \end{bmatrix} \equiv \begin{bmatrix} 15 & 17 \\ 20 & 9 \end{bmatrix} \pmod{26}.$$

</details>

**Exercise 10 (applied).** Evaluate the $3 \times 3$ Vandermonde determinant:
$$V(x_1, x_2, x_3) = \begin{vmatrix} 1 & x_1 & x_1^2 \\ 1 & x_2 & x_2^2 \\ 1 & x_3 & x_3^2 \end{vmatrix}.$$

<details markdown="1">
<summary>Answer & Hint</summary>

Subtract row 1 from rows 2 and 3, then expand along column 1:
$$V = \begin{vmatrix} x_2 - x_1 & x_2^2 - x_1^2 \\ x_3 - x_1 & x_3^2 - x_1^2 \end{vmatrix} = (x_2 - x_1)(x_3 - x_1)(x_3 - x_2).$$

</details>

**Exercise 11 (advanced).** For a block upper-triangular matrix $M = \begin{bmatrix} A & B \\ 0 & D \end{bmatrix}$ where $A, D$ are $2 \times 2$, prove that $\det M = (\det A)(\det D)$.

<details markdown="1">
<summary>Answer & Hint</summary>

Row-reducing $A$ in the first $2$ rows and $D$ in the last $2$ rows reduces $M$ to upper-triangular form without mixing the two blocks, so $\det M = (\det A)(\det D)$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $C_{ij} = (-1)^{i+j} M_{ij}$, with checkerboard signs.
- $\det A = \sum_j a_{ij} C_{ij}$ for every row $i$, and likewise for every column. Pick a row or column with many zeros.
- $\operatorname{adj}(A) = [C_{ij}]^T$ and $A^{-1} = \operatorname{adj}(A) / \det A$.
- Laplace expansion costs about $n!$ operations; for large $n$ use elimination.
</div>
