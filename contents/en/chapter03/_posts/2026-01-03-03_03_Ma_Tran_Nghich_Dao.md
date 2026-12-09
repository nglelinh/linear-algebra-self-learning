---
layout: post
title: "The inverse matrix"
chapter: '03'
order: 3
lang: en
categories:
- chapter03
lesson_type: required
excerpt: "Invertible matrices, the 2×2 inverse formula, computing inverses by Gauss–Jordan, and conditions equivalent to invertibility."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- decide whether a square matrix is invertible;
- compute the inverse of a $2 \times 2$ matrix by formula and of an $n \times n$ matrix by Gauss–Jordan on $[A \mid I]$;
- use $(AB)^{-1} = B^{-1}A^{-1}$ and $(A^T)^{-1} = (A^{-1})^T$;
- state and apply the conditions equivalent to "$A$ is invertible".

</div>

## 1. Opening Problem

The number equation $3x = 6$ is solved by multiplying both sides by $3^{-1}$. For a system $Ax = b$ we want to do the same: find a matrix $A^{-1}$ with $A^{-1}A = I$, and immediately conclude $x = A^{-1} b$.

Geometrically, $A$ transforms the plane, and $A^{-1}$ "plays the film backwards", sending every point back where it came from. Yet if $A$ squashes the whole plane onto a line, many points land on the same spot and there is no way to run backwards.

**Question:** What exact condition determines whether a square matrix $A$ can "run backwards" (is invertible), how do we compute $A^{-1}$ systematically for any order $n$, and how does invertibility tie together rank, linear independence, and solutions to $Ax = b$?

## 2. Intuition and Exploration

Picture $A$ as a transformation machine in $\mathbb{R}^n$: it takes an input $x$ and outputs $y = Ax$. We want to build an undo machine $A^{-1}$ that takes $y$ and uniquely recovers $x$. Two things can go wrong:

- **Information loss (collapsing dimensions):** Two distinct inputs $x_1 \ne x_2$ map to the same output $Ax_1 = Ax_2$, meaning $A(x_1 - x_2) = 0$. Looking only at $y$, the undo machine cannot tell whether $y$ came from $x_1$ or $x_2$.
- **Unreachable outputs:** Some targets $b$ can never be hit ($Ax = b$ has no solution).

For an $n \times n$ square matrix, the rank theorem from Chapter 2 tells us these two failures are locked together: no information loss ($\operatorname{Nul} A = \{0\}$, full $n$ pivots) automatically guarantees every target is reachable ($\operatorname{rank} A = n$). When that holds, the map is completely reversible. To find $A^{-1}$, we just find each column $x_j$ satisfying $Ax_j = e_j$, which means solving $n$ systems simultaneously on the augmented matrix $[A \mid I]$.

### Interactive Exploration

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=inverse&lang=en" title="Interactive: the inverse matrix undoes the warp" description="Drag t to watch A⁻¹ bring the warped grid back; try a singular matrix." height="640px" %}

### Short Video: The inverse plays the film backwards

{% include reel.html src="inverse-rewind.mp4" caption="A drags every point away and A⁻¹ rewinds each one back to where it started. When det A = 0 the plane is squashed onto a line, many points land on top of each other, and there is no way back. Silent version; on-screen text in Vietnamese." %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Invertible matrix).** A square matrix $A$ of order $n$ is *invertible* if there is a matrix $B$ of order $n$ with

$$
AB = BA = I_n .
$$

Then $B$ is the *inverse* of $A$, written $A^{-1}$. A matrix that is not invertible is *singular*.
</div>

<div class="textbook-lemma" markdown="1">
**Lemma 1.** The inverse, if it exists, is unique.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $AB = BA = I$ and $AC = CA = I$ then $B = BI = B(AC) = (BA)C = IC = C$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 ($2 \times 2$ inverse).** The matrix $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$ is invertible if and only if $ad - bc \ne 0$, and then

$$
A^{-1} = \frac{1}{ad - bc} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}.
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Multiply directly: $\begin{bmatrix} a & b \\ c & d \end{bmatrix}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix} = (ad - bc) I$, and likewise in the other order. If $ad - bc \ne 0$, dividing by it gives the inverse. If $ad - bc = 0$, the columns $(a, c)$ and $(b, d)$ are parallel (or one is zero), so every $Ax$ lies on one line through the origin. No $B$ can give $AB = I$, because the columns $e_1, e_2$ of $I$ do not lie on one line.
</div>

The number $ad - bc$ is the *determinant* of $A$. Chapter 04 extends it to order $n$ and explains it as an area ratio.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Properties of the inverse).** Let $A, B$ be invertible of the same order. Then

1. $A^{-1}$ is invertible and $(A^{-1})^{-1} = A$;
2. $AB$ is invertible and $(AB)^{-1} = B^{-1} A^{-1}$;
3. $A^T$ is invertible and $(A^T)^{-1} = (A^{-1})^T$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) The identity $AA^{-1} = A^{-1}A = I$ also says that $A$ is the inverse of $A^{-1}$. (2) $(AB)(B^{-1}A^{-1}) = A(BB^{-1})A^{-1} = AA^{-1} = I$, and similarly $(B^{-1}A^{-1})(AB) = I$. (3) Using $(XY)^T = Y^T X^T$ (Lesson 3.5): $A^T (A^{-1})^T = (A^{-1}A)^T = I^T = I$, and similarly in the other order.
</div>

The reversed order in (2) has an everyday analogy: you put on socks and then shoes, so to undo you take off the shoes first and then the socks.

To compute $A^{-1}$ for general $n$, finding $A^{-1}$ means solving the $n$ systems $A x_j = e_j$ at once (column $j$ of $A^{-1}$ is $x_j$). Put all $n$ right-hand sides side by side and eliminate once:

$$
[A \mid I] \ \xrightarrow{\text{Gauss–Jordan}}\ [I \mid A^{-1}].
$$

If during elimination a zero row appears on the left (i.e. $\operatorname{rank} A < n$), then $A$ is not invertible.

<div class="textbook-theorem" markdown="1">
**Theorem 3 (The invertible matrix theorem).** For a square matrix $A$ of order $n$ the following are equivalent:

1. $A$ is invertible;
2. $Ax = b$ has a unique solution for every $b$;
3. $Ax = 0$ has only the trivial solution;
4. $\operatorname{rank} A = n$;
5. the reduced echelon form of $A$ is $I_n$;
6. the columns of $A$ are linearly independent;
7. the columns of $A$ span $\mathbb{R}^n$;
8. there is a matrix $B$ with $BA = I$ (one side suffices).
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) ⇒ (2): $x = A^{-1}b$ is a solution, and if $Ax = b$ then multiplying on the left by $A^{-1}$ gives $x = A^{-1}b$. (2) ⇒ (3): take $b = 0$. (3) ⇒ (4): by Lesson 2.4 there are no free variables, hence $n$ pivots. (4) ⇔ (5): a square matrix with $n$ pivots has reduced form $I$. (5) ⇒ (1): Gauss–Jordan on $[A \mid I]$ reaches $[I \mid X]$, so $AX = I$; the elementary operations are invertible (Lesson 3.4 writes them as matrices $E_k$ with $E_k \cdots E_1 A = I$), hence $XA = I$ with $X = E_k \cdots E_1$. (3) ⇔ (6): $Ax = 0$ is $\sum x_j a_j = 0$, exactly the definition of independence. (4) ⇔ (7): $n$ pivots means the last column of $[A \mid b]$ never has a pivot, i.e. every $b$ is in the span of the columns. (1) ⇒ (8) is clear; (8) ⇒ (3): if $Ax = 0$ then $x = BAx = 0$.
</div>

Condition (8) says that for square matrices a one-sided inverse is automatically two-sided. For non-square matrices this fails.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 ($2 \times 2$ inverse).** $A = \begin{bmatrix} 2 & 1 \\ 5 & 3 \end{bmatrix}$ has $ad - bc = 6 - 5 = 1$, so $A^{-1} = \begin{bmatrix} 3 & -1 \\ -5 & 2 \end{bmatrix}$. Solve $Ax = (1, 2)$: $x = A^{-1}(1, 2) = (3 - 2, -5 + 4) = (1, -1)$. Check: $2 - 1 = 1$, $5 - 3 = 2$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (computing the inverse by Gauss–Jordan).** Find the inverse of $A = \begin{bmatrix} 1 & 2 & 3 \\ 0 & 1 & 4 \\ 5 & 6 & 0 \end{bmatrix}$.

$$
\left[\begin{array}{rrr|rrr} 1 & 2 & 3 & 1 & 0 & 0 \\ 0 & 1 & 4 & 0 & 1 & 0 \\ 5 & 6 & 0 & 0 & 0 & 1 \end{array}\right]
\xrightarrow{R_3 \to R_3 - 5R_1}
\left[\begin{array}{rrr|rrr} 1 & 2 & 3 & 1 & 0 & 0 \\ 0 & 1 & 4 & 0 & 1 & 0 \\ 0 & -4 & -15 & -5 & 0 & 1 \end{array}\right]
\xrightarrow{R_3 \to R_3 + 4R_2}
\left[\begin{array}{rrr|rrr} 1 & 2 & 3 & 1 & 0 & 0 \\ 0 & 1 & 4 & 0 & 1 & 0 \\ 0 & 0 & 1 & -5 & 4 & 1 \end{array}\right].
$$

Clear above: $R_2 \to R_2 - 4R_3$ gives $(0, 1, 0 \mid 20, -15, -4)$; $R_1 \to R_1 - 3R_3$ gives $(1, 2, 0 \mid 16, -12, -3)$; then $R_1 \to R_1 - 2R_2$ gives $(1, 0, 0 \mid -24, 18, 5)$. Hence

$$
A^{-1} = \begin{bmatrix} -24 & 18 & 5 \\ 20 & -15 & -4 \\ -5 & 4 & 1 \end{bmatrix}.
$$

Check one entry: row 1 of $A$ times column 1 of $A^{-1}$ is $-24 + 40 - 15 = 1$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (singular).** $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ has $ad - bc = 0$. Eliminating $[A \mid I]$: $R_2 \to R_2 - 2R_1$ gives the row $(0, 0 \mid -2, 1)$. The left part has a zero row, so $A$ is not invertible. Geometrically: $A$ squashes the plane onto the line $y = 2x$; the points $(2, 0)$ and $(0, 1)$ both go to $(2, 4)$.
</div>

## 5. Applications

The Hill cipher (1929) encrypts pairs of letters with an invertible matrix. Number the letters $A = 0, B = 1, \dots, Z = 25$ and compute modulo 26. Choose the key $K = \begin{bmatrix} 3 & 3 \\ 2 & 5 \end{bmatrix}$.

- Encrypt "HI" $= (7, 8)$: $K(7, 8) = (45, 54) \equiv (19, 2)$, i.e. "TC".
- Decryption needs $K^{-1}$ modulo 26. Here $ad - bc = 9$, and $9 \cdot 3 = 27 \equiv 1$, so $9^{-1} \equiv 3$. The formula of Theorem 1 gives $K^{-1} \equiv 3\begin{bmatrix} 5 & -3 \\ -2 & 3 \end{bmatrix} \equiv \begin{bmatrix} 15 & 17 \\ 20 & 9 \end{bmatrix}$.
- Check: $K^{-1}(19, 2) = (319, 398) \equiv (7, 8)$, which is "HI".

A key works only if $ad - bc$ is invertible modulo 26, i.e. coprime to 26. The Hill cipher is no longer secure (a few plaintext–ciphertext pairs reveal $K$ by solving a linear system), but modern block ciphers such as AES still contain a mixing step that multiplies by an invertible matrix.

## 6. Exercises and Extensions

**Tier 1 — Recognition & Basic Computation.** Check whether $A = \begin{bmatrix} 3 & 5 \\ 2 & 4 \end{bmatrix}$ is invertible; if so, compute $A^{-1}$ and use it to solve $Ax = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$.

<details markdown="1">
<summary>Answer & Hint</summary>

- $ad - bc = 3\cdot 4 - 5\cdot 2 = 2 \ne 0$, so $A$ is invertible.
- $A^{-1} = \dfrac{1}{2}\begin{bmatrix} 4 & -5 \\ -2 & 3 \end{bmatrix} = \begin{bmatrix} 2 & -5/2 \\ -1 & 3/2 \end{bmatrix}$.
- $x = A^{-1}\begin{bmatrix} 1 \\ 2 \end{bmatrix} = \begin{bmatrix} -3 \\ 2 \end{bmatrix}$.

</details>

**Tier 2 — Conceptual Understanding & Explanation.** Suppose a $3 \times 3$ matrix $A$ has the sum of entries in every row equal to $0$. Without using determinants, explain why $A$ must be singular (not invertible).

<details markdown="1">
<summary>Answer & Hint</summary>

Let $v = (1, 1, 1)^T \ne 0$. The $i$-th component of $Av$ is the sum of row $i$ of $A$, which is $0$ for every $i$. Thus $Av = 0$ has a nontrivial solution $v \ne 0$. By Theorem 3 (condition 3), $A$ is not invertible.

</details>

**Tier 3 — Applied & Multi-Step Problem Solving.** In the Hill cipher modulo 26, can the key $K = \begin{bmatrix} 5 & 2 \\ 3 & 3 \end{bmatrix}$ be used for encryption? If so, find $K^{-1} \pmod{26}$ and decrypt the ciphertext "BC" $= (1, 2)$.

<details markdown="1">
<summary>Answer & Hint</summary>

- $ad - bc = 5\cdot 3 - 2\cdot 3 = 9$, which is coprime to $26$ ($\gcd(9, 26) = 1$, and $9 \cdot 3 = 27 \equiv 1 \pmod{26}$). So $K$ is invertible modulo 26.
- $K^{-1} \equiv 3 \begin{bmatrix} 3 & -2 \\ -3 & 5 \end{bmatrix} = \begin{bmatrix} 9 & -6 \\ -9 & 15 \end{bmatrix} \equiv \begin{bmatrix} 9 & 20 \\ 17 & 15 \end{bmatrix} \pmod{26}$.
- Decrypt $(1, 2)$: $K^{-1}(1, 2)^T = (49, 47)^T \equiv (23, 21)^T$, which is "XV".

</details>

**Tier 4 — Proof & Rigorous Reasoning.** Suppose $A$ and $B$ are $n \times n$ matrices such that their product $AB$ is invertible. Prove that both $A$ and $B$ must be invertible.

<details markdown="1">
<summary>Answer & Hint</summary>

Let $C = (AB)^{-1}$. Then $(AB)C = I \implies A(BC) = I$, and $C(AB) = I \implies (CA)B = I$. By Theorem 3 (condition 8, one-sided inverses for square matrices), $(CA)B = I$ implies $B$ is invertible with $B^{-1} = CA$, and similarly $A(BC) = I$ implies $A$ is invertible with $A^{-1} = BC$.

</details>

**Tier 5 — Extension & Exploration (Open-Ended).** In numerical computing, two matrices can both have full rank $n$ yet differ wildly in how "nearly singular" they are. Write a short Python script using `numpy.linalg.cond` and `numpy.linalg.inv` for the Hilbert matrix $H_n$ with $n = 3, 6, 10$ (where $(H_n)_{ij} = \frac{1}{i+j-1}$), measure the error $\|H_n H_n^{-1} - I\|$, and explore the concept of a matrix's *condition number*.

---

**Additional Practice.**

**Exercise 1 (basic).** Find the inverse of $\begin{bmatrix} 4 & 7 \\ 2 & 6 \end{bmatrix}$.

<details>
<summary>Answer</summary>

$ad - bc = 10$, inverse $\dfrac{1}{10}\begin{bmatrix} 6 & -7 \\ -2 & 4 \end{bmatrix}$.

</details>

**Exercise 2 (basic).** Find the inverse of $\begin{bmatrix} 1 & 0 & 1 \\ 1 & 1 & 0 \\ 0 & 1 & 1 \end{bmatrix}$ by Gauss–Jordan.

<details>
<summary>Answer</summary>

$\dfrac12 \begin{bmatrix} 1 & 1 & -1 \\ -1 & 1 & 1 \\ 1 & -1 & 1 \end{bmatrix}$.

</details>

**Exercise 3 (applied).** Prove $(AB)^{-1} = B^{-1}A^{-1}$ and give a $2 \times 2$ example with $(AB)^{-1} \ne A^{-1}B^{-1}$.

<details>
<summary>Answer</summary>

The proof is as in Theorem 2. Example: $A = R$ ($90^\circ$ rotation), $B = S$ (shear) from Lesson 3.2. $B^{-1}A^{-1} = S^{-1}R^{-1}$, whereas $A^{-1}B^{-1} = R^{-1}S^{-1}$ is the inverse of $SR \ne RS$.

</details>

**Exercise 4 (applied).** For which $k$ is $\begin{bmatrix} 1 & k \\ k & 4 \end{bmatrix}$ singular? Explain geometrically.

<details>
<summary>Answer</summary>

$4 - k^2 = 0$, i.e. $k = \pm 2$. Then the two columns are parallel and the matrix squashes the plane onto a line.

</details>

**Exercise 5 (advanced).** Suppose $A^2 - 3A + 2I = 0$. Prove that $A$ is invertible and express $A^{-1}$ in terms of $A$ and $I$.

<details>
<summary>Answer</summary>

$A(3I - A) = 2I$, so $A \cdot \tfrac12(3I - A) = I$. By Theorem 3 (condition 8, applied to one side), $A^{-1} = \tfrac12 (3I - A)$.

</details>

**Extra Practice: Matrix Inverses (10 Problems)**

1. Invert $A = \begin{pmatrix} 3 & 7 \\ 2 & 5 \end{pmatrix}$.
2. Solve $Ax = (1, 1)^T$ using $A^{-1}$ from Problem 1.
3. When is $\begin{pmatrix} a & b \\ -b & a \end{pmatrix}$ invertible, and what is its inverse?
4. Invert $A = \begin{pmatrix} 1 & 2 & 3 \\ 0 & 1 & 4 \\ 5 & 6 & 0 \end{pmatrix}$.
5. Invert the lower-triangular matrix $\begin{pmatrix} 1 & 0 & 0 \\ -3 & 1 & 0 \\ 2 & 0 & 1 \end{pmatrix}$ by inspection.
6. If $A^2 - 3A + 2I = 0$, prove $A$ is invertible and express $A^{-1}$.
7. Prove $(A^T)^{-1} = (A^{-1})^T$.
8. Simplify $(A B^{-1} C)^{-1}$ for invertible $A, B, C$.
9. Solve $\begin{pmatrix} 1 & 2 \\ 1 & 3 \end{pmatrix} X = \begin{pmatrix} 3 & 1 \\ 4 & 2 \end{pmatrix}$.
10. Why can a matrix with an all-zero column never be invertible?

<details markdown="1">
<summary>Answers & Hints</summary>

1. $\begin{pmatrix} 5 & -7 \\ -2 & 3 \end{pmatrix}$.
2. $(-2, 1)^T$.
3. $a^2 + b^2 \ne 0$; $\tfrac{1}{a^2+b^2}\begin{pmatrix} a & -b \\ b & a \end{pmatrix}$.
4. $\begin{pmatrix} -24 & 18 & 5 \\ 20 & -15 & -4 \\ -5 & 4 & 1 \end{pmatrix}$.
5. Negate off-diagonals: $\begin{pmatrix} 1 & 0 & 0 \\ 3 & 1 & 0 \\ -2 & 0 & 1 \end{pmatrix}$.
6. $\tfrac{1}{2}(3I - A)$.
7. Transpose $A A^{-1} = I$.
8. $C^{-1} B A^{-1}$.
9. $\begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}$.
10. $A e_j = 0$ with $e_j \ne 0$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $A^{-1}$ satisfies $AA^{-1} = A^{-1}A = I$; it is unique if it exists.
- For $2 \times 2$: invertible if and only if $ad - bc \ne 0$, with an explicit formula.
- Compute $A^{-1}$ by Gauss–Jordan on $[A \mid I]$.
- $(AB)^{-1} = B^{-1}A^{-1}$, $(A^T)^{-1} = (A^{-1})^T$.
- Invertible ⇔ rank $n$ ⇔ $Ax = 0$ has only $0$ ⇔ independent columns ⇔ columns span $\mathbb{R}^n$.
</div>
