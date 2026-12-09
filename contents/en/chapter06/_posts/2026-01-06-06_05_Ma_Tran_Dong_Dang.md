---
layout: post
title: "Matrices in different bases and similar matrices"
chapter: '06'
order: 5
lang: en
categories:
- chapter06
lesson_type: required
excerpt: "The same map has different matrices in different bases, related by B = P⁻¹AP; similar matrices share determinant, trace and rank."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- compute the matrix of an operator in a new basis with $[T]_B = P^{-1} A P$;
- go the other way: build the standard matrix from the matrix in a "good" basis;
- prove that similar matrices have the same determinant, trace and rank;
- explain why a well-chosen basis makes a matrix simpler.

</div>

## 1. Opening Problem

What does $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ do to the plane? The columns do not say much. But try two special vectors: $A(1, 1) = (3, 3) = 3(1, 1)$ and $A(1, -1) = (1, -1)$. So $A$ stretches by 3 along the diagonal $y = x$ and leaves the diagonal $y = -x$ unchanged. In the basis $B = \{(1, 1), (1, -1)\}$ the map is just

$$
[T]_B = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix} .
$$

Same transformation, but with the right axes the matrix leaves almost nothing to compute.

**Question:** How are two matrices representing *the same* linear operator in different bases related to each other, and which quantities of a matrix stay invariant no matter which basis we choose?

## 2. Intuition and Exploration

Imagine describing an operator $T$ on the plane in a new coordinate system $B = \{b_1, b_2\}$, where a vector is written as $[v]_B$. To see how the standard matrix $A$ acts on those $B$-coordinates, we take a three-step detour:

1. Multiply by $P = [b_1\ \ b_2]$ to convert $B$-coordinates into standard coordinates.
2. Multiply by $A$ to apply the transformation in standard coordinates.
3. Multiply by $P^{-1}$ to convert the result back into $B$-coordinates.

The product $P^{-1} A P$ is the matrix $[T]_B$ in the new basis. Because both matrices describe *the exact same* geometric transformation, area scaling ($\det$), trace ($\operatorname{tr}$), and image dimension ($\operatorname{rank}$) cannot depend on the choice of axes. Explore the synchronized panels in the interactive and short video below:

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=similar&lang=en" title="Interactive: similar matrices P⁻¹AP" description="The same map written in the basis {p₁, p₂}; trace and determinant stay the same." height="660px" %}

### Short video: One transformation, two coordinate systems: similar matrices

{% include reel.html src="similar-matrices.mp4" caption="Two synchronized panels, standard and basis-B coordinates: P⁻¹AP, projection, reflection, the power A¹⁰, equal traces and the principal axes of stress." %}

## 3. Formal Definitions and Main Results

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Change of basis for operators).** Let $T : \mathbb{R}^n \to \mathbb{R}^n$ have standard matrix $A$, and let $B = \{b_1, \dots, b_n\}$ be a basis. Put $P = [b_1\ \cdots\ b_n]$. Then

$$
[T]_B = P^{-1} A P, \qquad A = P\, [T]_B\, P^{-1} .
$$

More generally, for an operator $T$ on $V$ and bases $B, C$: $[T]_B = P^{-1} [T]_C P$ with $P = P_{C \leftarrow B}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Write $T = \operatorname{id} \circ T \circ \operatorname{id}$ and apply Theorem 1 of Lesson 6.4 with bases $B \to C \to C \to B$:

$$
[T]_{B \leftarrow B} = [\operatorname{id}]_{B \leftarrow C}\, [T]_{C \leftarrow C}\, [\operatorname{id}]_{C \leftarrow B} = P_{B \leftarrow C}\, [T]_C\, P_{C \leftarrow B} = P^{-1} [T]_C P,
$$

since $P_{B \leftarrow C} = (P_{C \leftarrow B})^{-1}$ (Lesson 5.6). With $C$ the standard basis, $P_{C \leftarrow B}$ is the matrix with columns $b_i$.
</div>

Read right to left: $P$ converts $B$-coordinates to standard coordinates, $A$ performs the transformation, $P^{-1}$ converts back to $B$-coordinates.

<div class="textbook-definition" markdown="1">
**Definition 1 (Similar matrices).** Two square matrices $A$, $A'$ of the same size are *similar* if $A' = P^{-1} A P$ for some invertible $P$.
</div>

By Theorem 1, two similar matrices are the matrices of *the same* operator in two bases.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Similarity invariants).** If $A$ and $A'$ are similar, then $\det A' = \det A$, $\operatorname{tr} A' = \operatorname{tr} A$ and $\operatorname{rank} A' = \operatorname{rank} A$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Determinant: Corollary 1 of Lesson 4.5. Trace: for any $X, Y$ of the same size, $\operatorname{tr}(XY) = \sum_{i,k} x_{ik} y_{ki} = \operatorname{tr}(YX)$; with $X = P^{-1}$, $Y = AP$ we get $\operatorname{tr}(P^{-1}AP) = \operatorname{tr}(APP^{-1}) = \operatorname{tr} A$. Rank: $A$ and $A'$ are matrices of the same operator $T$, and the rank is $\dim \operatorname{im} T$, which does not depend on the basis.
</div>

Quantities that do not change under a change of basis are properties of the *transformation*, not of the coordinates. The determinant is the volume scaling factor, so of course it does not depend on the axes.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1.** For $A$ in the motivating example and $P = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, $P^{-1} = \tfrac12 \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$:

$$
P^{-1} A P = \tfrac12 \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} \begin{bmatrix} 3 & 1 \\ 3 & -1 \end{bmatrix} = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix} .
$$

Checking Theorem 2: $\det = 3$ and $\operatorname{tr} = 4$ for both matrices.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (projection onto a line).** Find the standard matrix of orthogonal projection onto the line $y = 2x$. Choose a good basis: $b_1 = (1, 2)$ on the line (kept), $b_2 = (-2, 1)$ perpendicular to it (sent to 0). So $[T]_B = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ and, with $P = \begin{bmatrix} 1 & -2 \\ 2 & 1 \end{bmatrix}$, $P^{-1} = \tfrac15 \begin{bmatrix} 1 & 2 \\ -2 & 1 \end{bmatrix}$:

$$
A = P \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix} P^{-1} = \frac15 \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix} .
$$

Check: $A(1, 2) = (1, 2)$, $A(-2, 1) = (0, 0)$, $\det A = 0$, $\operatorname{tr} A = 1$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (reflection).** Reflection in the same line $y = 2x$ keeps $b_1$ and negates $b_2$, so $[T]_B = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$ and

$$
A = P \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} P^{-1} = \frac15 \begin{bmatrix} -3 & 4 \\ 4 & 3 \end{bmatrix} .
$$

$\det A = -1$ (orientation flipped), $\operatorname{tr} A = 0$, as for $\operatorname{diag}(1, -1)$.
</div>

## 5. Applications

An engineer analysing stress in a steel plate does not use fixed $x, y$ axes, but looks for the *principal axes*, where the stress matrix is diagonal: along those directions the material is only stretched or compressed, not sheared. In statistics, PCA (Chapter 11) chooses axes along the directions in which the data vary most. Both are the problem of finding a basis $B$ in which $P^{-1}AP$ is diagonal, as in the motivating example. The vectors $(1, 1)$ and $(1, -1)$ there are *eigenvectors* and the numbers 3 and 1 are *eigenvalues*; Chapter 9 shows how to find them systematically.

## 6. Exercises and Extensions

**Tier 1 — Recognition & Direct Computation**

1. Let $A = \begin{bmatrix} 3 & -1 \\ 0 & 5 \end{bmatrix}$ and $P = \begin{bmatrix} 1 & 1 \\ 0 & -2 \end{bmatrix}$. Compute $B = P^{-1} A P$ and verify that $\operatorname{tr} A = \operatorname{tr} B$ and $\det A = \det B$.
2. Consider $A = \begin{bmatrix} 2 & 4 \\ 1 & 2 \end{bmatrix}$ and $B = \begin{bmatrix} 1 & 0 \\ 0 & 3 \end{bmatrix}$. Without searching for $P$, explain immediately why $A$ and $B$ are not similar.

<details markdown="1">
<summary>Answer</summary>

1. $P^{-1} = \begin{bmatrix} 1 & 1/2 \\ 0 & -1/2 \end{bmatrix}$, $P^{-1} A P = \begin{bmatrix} 3 & 0 \\ 0 & 5 \end{bmatrix}$. Both have $\operatorname{tr} = 8$ and $\det = 15$.
2. $\det A = 0 \ne \det B = 3$ (and $\operatorname{rank} A = 1 \ne \operatorname{rank} B = 2$), so they cannot be similar.

</details>

**Tier 2 — Conceptual Understanding & Explanation**

3. Explain why two similar matrices always have the same rank ($\operatorname{rank} A' = \operatorname{rank} A$), both from the linear-map perspective and from the invertible-matrix multiplication perspective.

<details markdown="1">
<summary>Answer</summary>

From the linear-map perspective, $A$ and $A'$ represent the same operator $T$ in two different bases, so both ranks equal $\dim \operatorname{im} T$. From the matrix perspective, multiplying on the left or right by invertible matrices ($P^{-1}$ and $P$) corresponds to elementary row and column operations, which preserve rank.

</details>

**Tier 3 — Application & Connection**

4. Let $T : \mathbb{R}^2 \to \mathbb{R}^2$ send $b_1 = (1, 1)$ to $2b_1$ and $b_2 = (1, 0)$ to $-b_2$. Write $[T]_B$ in the basis $B = \{b_1, b_2\}$, find the standard matrix $A$, and compute $A^{10}$.

<details markdown="1">
<summary>Answer</summary>

$[T]_B = \begin{bmatrix} 2 & 0 \\ 0 & -1 \end{bmatrix}$ with $P = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$ and $P^{-1} = \begin{bmatrix} 0 & 1 \\ 1 & -1 \end{bmatrix}$. Thus $A = P [T]_B P^{-1} = \begin{bmatrix} -1 & 3 \\ 0 & 2 \end{bmatrix}$. Since $[T]_B^{10} = \operatorname{diag}(2^{10}, (-1)^{10}) = \operatorname{diag}(1024, 1)$, we obtain $A^{10} = P \operatorname{diag}(1024, 1) P^{-1} = \begin{bmatrix} 1 & 1023 \\ 0 & 1024 \end{bmatrix}$.

</details>

**Tier 4 — Proof & Analysis**

5. Prove that if $A$ and $B$ are similar and $A$ is invertible, then $B$ is also invertible, and $A^{-1}$ is similar to $B^{-1}$.

<details markdown="1">
<summary>Answer & Hint</summary>

From $B = P^{-1} A P$, we have $\det B = \det A \ne 0$, so $B$ is invertible. Taking inverses of both sides gives $B^{-1} = (P^{-1} A P)^{-1} = P^{-1} A^{-1} (P^{-1})^{-1} = P^{-1} A^{-1} P$. Hence $A^{-1}$ and $B^{-1}$ are similar (via the same matrix $P$).

</details>

**Tier 5 — Challenge & Extension**

6. Let $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ and $B = \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix}$. Both $A$ and $B$ have $\det = 0$ and $\operatorname{tr} = 0$, yet are they similar? More generally, how many distinct similarity classes exist among all $2 \times 2$ matrices with trace $0$ and determinant $0$?

**Additional Practice.**

**Exercise 1 (basic).** Let $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ and $B = \{(1, 1), (1, -2)\}$. Compute $[T]_B = P^{-1}AP$.

<details>
<summary>Answer</summary>

$A(1, 1) = (5, 5)$, $A(1, -2) = (2, -4)$. So $[T]_B = \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}$.

</details>

**Exercise 2 (basic).** Are $\begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix}$ and $\begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix}$ similar?

<details>
<summary>Answer</summary>

No: both traces are 4 but the determinants are 3 and 4. (Also $P^{-1}(2I)P = 2I$ for every $P$.)

</details>

**Exercise 3 (applied).** Find the standard matrices of orthogonal projection onto the line $y = x$ and of reflection in that line.

<details>
<summary>Answer</summary>

Projection: $\tfrac12 \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$. Reflection: $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ (matching Lesson 6.2).

</details>

**Exercise 4 (applied).** Prove: if $A' = P^{-1} A P$ then $A'^k = P^{-1} A^k P$. Use Example 1 to compute $A^5$ for $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$.

<details>
<summary>Answer</summary>

The inner pairs $PP^{-1}$ cancel. $A^5 = P \operatorname{diag}(243, 1) P^{-1} = \begin{bmatrix} 122 & 121 \\ 121 & 122 \end{bmatrix}$.

</details>

**Exercise 5 (advanced).** Show that the projection matrix of Example 2 satisfies $A^2 = A$ and the reflection matrix of Example 3 satisfies $A^2 = I$, just by looking at $[T]_B$.

<details>
<summary>Answer</summary>

$\operatorname{diag}(1, 0)^2 = \operatorname{diag}(1, 0)$ and $\operatorname{diag}(1, -1)^2 = I$; use Exercise 4 with $k = 2$.

</details>

**Exercise 6 (basic).** Let $A = \begin{bmatrix} 1 & 3 \\ 0 & 2 \end{bmatrix}$ and $P = \begin{bmatrix} 1 & 3 \\ 0 & 1 \end{bmatrix}$. Compute $B = P^{-1} A P$ and verify that $\operatorname{tr}(B) = \operatorname{tr}(A)$ and $\det(B) = \det(A)$.

<details markdown="1">
<summary>Answer</summary>

$P^{-1} = \begin{bmatrix} 1 & -3 \\ 0 & 1 \end{bmatrix}$, so $P^{-1} A P = \begin{bmatrix} 1 & -3 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} 1 & 6 \\ 0 & 2 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$. Both $A$ and $B$ have trace $3$ and determinant $2$.

</details>

**Exercise 7 (basic).** Are $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ and $B = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$ similar? What does this show about trace and determinant?

<details markdown="1">
<summary>Answer</summary>

No: for every invertible matrix $P$, $P^{-1} I P = I \ne A$. Even though $A$ and $B$ share trace $2$ and determinant $1$, they are not similar; equal trace and determinant are necessary but not sufficient.

</details>

**Exercise 8 (applied).** Let $T : \mathbb{R}^2 \to \mathbb{R}^2$ be reflection across the line $y = 2x$. Use the adapted basis $B = \{(1, 2), (-2, 1)\}$ to write $[T]_B$, then compute the standard matrix $[T]_E = P [T]_B P^{-1}$.

<details markdown="1">
<summary>Answer</summary>

$T(1, 2) = (1, 2)$ and $T(-2, 1) = (2, -1) = -(-2, 1)$, so $[T]_B = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$. With $P = \begin{bmatrix} 1 & -2 \\ 2 & 1 \end{bmatrix}$ and $P^{-1} = \frac{1}{5}\begin{bmatrix} 1 & 2 \\ -2 & 1 \end{bmatrix}$, we obtain $[T]_E = \frac{1}{5}\begin{bmatrix} -3 & 4 \\ 4 & 3 \end{bmatrix}$.

</details>

**Exercise 9 (applied).** Suppose $A = P D P^{-1}$ with $D = \begin{bmatrix} 3 & 0 \\ 0 & -1 \end{bmatrix}$ and $P = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$. Compute $A$ and $A^4$ without multiplying $A$ four times.

<details markdown="1">
<summary>Answer</summary>

$P^{-1} = \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, so $A = P D P^{-1} = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$. Since $D^4 = \operatorname{diag}(81, 1)$, we get $A^4 = P D^4 P^{-1} = \begin{bmatrix} 41 & 40 \\ 40 & 41 \end{bmatrix}$.

</details>

**Exercise 10 (applied).** Prove that if $A$ and $B$ are similar ($B = P^{-1} A P$), then $A^T$ and $B^T$ are also similar.

<details markdown="1">
<summary>Answer</summary>

Taking transposes of $B = P^{-1} A P$ yields $B^T = P^T A^T (P^{-1})^T = (P^T) A^T (P^T)^{-1}$. Setting $Q = (P^T)^{-1}$ (which is invertible) gives $B^T = Q^{-1} A^T Q$, so $A^T$ and $B^T$ are similar.

</details>

**Exercise 11 (advanced).** Prove that matrix similarity is an equivalence relation on $M_{n \times n}$ (reflexive, symmetric, transitive), and that similar matrices have the same rank.

<details markdown="1">
<summary>Answer</summary>

Reflexive: $A = I^{-1} A I$. Symmetric: $B = P^{-1} A P \implies A = (P^{-1})^{-1} B P^{-1}$. Transitive: $B = P^{-1} A P$ and $C = Q^{-1} B Q \implies C = (PQ)^{-1} A (PQ)$. If $B = P^{-1} A P$, multiplying by invertible matrices preserves rank, so $\operatorname{rank} B = \operatorname{rank} A$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- In the basis $B$ (columns of $P$): $[T]_B = P^{-1} A P$ and $A = P [T]_B P^{-1}$.
- Similar matrices are matrices of the same operator in two bases; they share determinant, trace and rank.
- A suitable basis (directions kept, directions killed) makes the matrix diagonal; this is the idea behind diagonalisation in Chapter 9.
</div>
