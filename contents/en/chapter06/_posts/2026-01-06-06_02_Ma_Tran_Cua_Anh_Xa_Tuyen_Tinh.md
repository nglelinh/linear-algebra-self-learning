---
layout: post
title: "The matrix of a linear map"
chapter: '06'
order: 2
lang: en
categories:
- chapter06
lesson_type: required
excerpt: "Column j of the matrix is the image of the j-th basis vector: the standard matrix on ℝⁿ and the matrix relative to any pair of bases."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- write the standard matrix of a linear map $\mathbb{R}^n \to \mathbb{R}^m$ from the images of $e_1, \dots, e_n$;
- write the matrix of a linear map relative to any pair of bases;
- use the matrix to compute the image of a vector;
- read the geometry of a transformation from the columns of its matrix.

</div>

## A motivating example

Rotation by $60^\circ$ sends $e_1 = (1, 0)$ to $(\cos 60^\circ, \sin 60^\circ) = (\tfrac12, \tfrac{\sqrt3}{2})$ and $e_2 = (0, 1)$ to $(-\sin 60^\circ, \cos 60^\circ) = (-\tfrac{\sqrt3}{2}, \tfrac12)$. Any vector $(x, y) = x e_1 + y e_2$ goes to $x T(e_1) + y T(e_2)$ (Lesson 6.1). In matrix form:

$$
T(x, y) = \begin{bmatrix} 1/2 & -\sqrt3/2 \\ \sqrt3/2 & 1/2 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} .
$$

The two columns of the matrix are exactly the image vectors $T(e_1)$, $T(e_2)$. Knowing where those two arrows go means knowing where the whole grid goes.

## The standard matrix

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Standard matrix).** Every linear map $T : \mathbb{R}^n \to \mathbb{R}^m$ has the form $T(x) = Ax$ for exactly one $m \times n$ matrix $A$, namely

$$
A = \big[\, T(e_1) \ \ T(e_2) \ \ \cdots \ \ T(e_n) \,\big] .
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** For $x = \sum x_j e_j$, $T(x) = \sum x_j T(e_j)$, which is $Ax$ in the "combination of columns" view of Lesson 3.2. If $Bx = T(x)$ for all $x$, then $Be_j = T(e_j)$, so column $j$ of $B$ equals column $j$ of $A$.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** Reflection in the line $y = x$ swaps the coordinates: $e_1 \mapsto e_2$, $e_2 \mapsto e_1$, so its matrix is $F = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$. "Rotate by $60^\circ$, then reflect" has matrix $FR$ (R is applied first, so it stands on the right):

$$
FR = \begin{bmatrix} \sqrt3/2 & 1/2 \\ 1/2 & -\sqrt3/2 \end{bmatrix} .
$$

Its determinant is $-1$: area is kept and orientation is flipped (Lesson 4.5). In fact it is a reflection in another line (Lesson 6.6).
</div>

<div class="textbook-example" markdown="1">
**Example 2.** For $T$ from Example 3 of Lesson 6.1 ($T(1, 1) = (2, 0, 1)$, $T(1, -1) = (0, 2, 1)$): $e_1 = \tfrac12[(1, 1) + (1, -1)]$, so $T(e_1) = (1, 1, 1)$; $e_2 = \tfrac12[(1, 1) - (1, -1)]$, so $T(e_2) = (1, -1, 0)$. Hence

$$
A = \begin{bmatrix} 1 & 1 \\ 1 & -1 \\ 1 & 0 \end{bmatrix}, \qquad A \begin{bmatrix} 5 \\ 1 \end{bmatrix} = \begin{bmatrix} 6 \\ 4 \\ 5 \end{bmatrix},
$$

matching Lesson 6.1.
</div>

## The matrix relative to a pair of bases

A general space has no "standard coordinates", so we must choose bases.

<div class="textbook-definition" markdown="1">
**Definition 1.** Let $T : V \to W$ be linear, $B = \{b_1, \dots, b_n\}$ a basis of $V$ and $C$ a basis of $W$. The *matrix of $T$ relative to $B$ and $C$* is

$$
[T]_{C \leftarrow B} = \big[\, [T(b_1)]_C \ \ \cdots \ \ [T(b_n)]_C \,\big] .
$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2.** $[T(v)]_C = [T]_{C \leftarrow B}\, [v]_B$ for every $v \in V$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $[v]_B = (c_1, \dots, c_n)$ then $T(v) = \sum c_j T(b_j)$, so by Theorem 1 of Lesson 5.6, $[T(v)]_C = \sum c_j [T(b_j)]_C$, which is the matrix–vector product on the right.
</div>

The picture: going from $v$ to $T(v)$ in the original spaces corresponds to going from $[v]_B$ to $[T(v)]_C$ by matrix multiplication. The change-of-basis matrix of Lesson 5.6 is the special case $P_{C \leftarrow B} = [\operatorname{id}]_{C \leftarrow B}$.

<div class="textbook-example" markdown="1">
**Example 3.** $D : P_2 \to P_1$, $D(p) = p'$, with $B = \{1, x, x^2\}$, $C = \{1, x\}$. $D(1) = 0$, $D(x) = 1$, $D(x^2) = 2x$:

$$
[D]_{C \leftarrow B} = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \end{bmatrix} .
$$

For $p = 5 - 3x + 4x^2$: $[D]\,(5, -3, 4) = (-3, 8)$, i.e. $p' = -3 + 8x$. The matrix is $2 \times 3$ because $\dim P_1 = 2$ and $\dim P_2 = 3$.
</div>

## Application: computer graphics

A 2D game draws thousands of vertices of a character every frame. To rotate, scale or flip the character, the program does not recompute each vertex with geometric formulas; it multiplies every vertex by a $2 \times 2$ matrix. Chaining several operations (rotate, then scale, then flip) means multiplying the matrices once in advance and applying the product to every vertex. Graphics cards are built to do exactly this very fast. Theorem 1 guarantees that every linear transformation can be handled this way, given only the images of $e_1, e_2$.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=map&lang=en" title="Interactive: the matrix of a linear map" description="The two columns are the images of e₁, e₂; try the samples: scaling, rotation, shear, reflection, projection." height="660px" %}

### Short video: The images of the basis give the columns

{% include reel.html src="basis-images-columns.mp4" caption="Drag e₁ and column 1 of the matrix follows, drag e₂ and column 2 follows, with the whole grid along: M = [T(e₁) T(e₂)]. Then a 30° rotation, the reflection across y = x, a shear and the projection onto the x-axis in turn. Silent version; on-screen text in Vietnamese." %}

## Exercises

**Exercise 1 (basic).** Write the standard matrix of $T(x, y, z) = (x - 2z,\ 3y + z)$.

<details>
<summary>Answer</summary>

$\begin{bmatrix} 1 & 0 & -2 \\ 0 & 3 & 1 \end{bmatrix}$.

</details>

**Exercise 2 (basic).** Write the matrix of rotating by $60^\circ$ then reflecting in $y = x$, and of reflecting first then rotating. Are they equal?

<details>
<summary>Answer</summary>

$FR = \begin{bmatrix} \sqrt3/2 & 1/2 \\ 1/2 & -\sqrt3/2 \end{bmatrix}$, $RF = \begin{bmatrix} -\sqrt3/2 & 1/2 \\ 1/2 & \sqrt3/2 \end{bmatrix}$. They differ.

</details>

**Exercise 3 (applied).** Find the matrix of $T : M_{2 \times 2} \to M_{2 \times 2}$, $T(A) = A^T$, in the basis $\{E_{11}, E_{12}, E_{21}, E_{22}\}$.

<details>
<summary>Answer</summary>

$E_{12} \leftrightarrow E_{21}$ and $E_{11}, E_{22}$ stay: $\begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$.

</details>

**Exercise 4 (applied).** Find the matrix of $I : P_2 \to \mathbb{R}$, $I(p) = \int_0^1 p(x)\,dx$, relative to $\{1, x, x^2\}$ and $\{1\}$. Compute $I(3 - 6x + x^2)$ with the matrix.

<details>
<summary>Answer</summary>

$[1\ \ \tfrac12\ \ \tfrac13]$. $3 - 3 + \tfrac13 = \tfrac13$.

</details>

**Exercise 5 (programming).** With Matplotlib, draw the unit square and its images under five matrices: rotation by $60^\circ$, reflection in $y = x$, scaling $\operatorname{diag}(2, \tfrac12)$, the shear $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, projection onto the $x$-axis.

<details>
<summary>Answer</summary>

Store the four corners as a $2 \times 4$ matrix `S` and plot `A @ S` for each `A`. The image under the projection is the segment $[0, 1]$ on the $x$-axis (area 0, matching $\det = 0$).

</details>

**Exercise 6 (basic).** Write the standard matrix of $T(x_1, x_2, x_3) = (2x_1 - x_2 + 4x_3,\; x_2 - 3x_3,\; 5x_1)$ and compute $T(1, 2, -1)$ via matrix multiplication.

<details markdown="1">
<summary>Answer</summary>

$A = \begin{bmatrix} 2 & -1 & 4 \\ 0 & 1 & -3 \\ 5 & 0 & 0 \end{bmatrix}$. Multiplying by $(1, 2, -1)^T$ gives $(-4, 5, 5)^T$.

</details>

**Exercise 7 (basic).** Find the matrix of the derivative operator $D : P_2 \to P_2$, $D(p) = p'$, with respect to the basis $B = \{1, x, x^2\}$ on both domain and codomain.

<details markdown="1">
<summary>Answer</summary>

$D(1) = 0$, $D(x) = 1$, and $D(x^2) = 2x$. Writing their coordinate vectors in $B$ as columns gives $[D]_B = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{bmatrix}$.

</details>

**Exercise 8 (applied).** Find the matrix of $T : \mathbb{R}^2 \to \mathbb{R}^2$, $T(x, y) = (2x + y,\ x - y)$, with respect to the domain basis $B = \{(1, 1), (1, -1)\}$ and codomain basis $C = \{(1, 0), (0, 2)\}$.

<details markdown="1">
<summary>Answer</summary>

$T(1, 1) = (3, 0) = 3(1, 0) + 0(0, 2)$ and $T(1, -1) = (1, 2) = 1(1, 0) + 1(0, 2)$. Thus $[T]_{C \leftarrow B} = \begin{bmatrix} 3 & 1 \\ 0 & 1 \end{bmatrix}$.

</details>

**Exercise 9 (applied).** In 2D computer graphics, write the $2 \times 2$ matrix that first scales $x$ by $2$ and $y$ by $3$, then rotates counterclockwise by $90^\circ$. Apply it to $(1, 1)$.

<details markdown="1">
<summary>Answer</summary>

$R_{90^\circ} S = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix} \begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix} = \begin{bmatrix} 0 & -3 \\ 2 & 0 \end{bmatrix}$. The image of $(1, 1)$ is $(-3, 2)$.

</details>

**Exercise 10 (applied).** Consider the trace map $\operatorname{tr} : M_{2 \times 2} \to \mathbb{R}$, $\operatorname{tr}(A) = a_{11} + a_{22}$. Find its matrix with respect to $\{E_{11}, E_{12}, E_{21}, E_{22}\}$ and $\{1\}$.

<details markdown="1">
<summary>Answer</summary>

Since $\operatorname{tr}(E_{11}) = 1$, $\operatorname{tr}(E_{12}) = 0$, $\operatorname{tr}(E_{21}) = 0$, and $\operatorname{tr}(E_{22}) = 1$, the matrix is $[1\ \ 0\ \ 0\ \ 1]$.

</details>

**Exercise 11 (advanced).** Let $T : V \to W$ and $S : W \to U$ be linear maps, with bases $B, C, D$ of $V, W, U$ respectively. Prove that $[S \circ T]_{D \leftarrow B} = [S]_{D \leftarrow C}\,[T]_{C \leftarrow B}$.

<details markdown="1">
<summary>Answer</summary>

For every $v \in V$, $[(S \circ T)(v)]_D = [S(T(v))]_D = [S]_{D \leftarrow C}[T(v)]_C = [S]_{D \leftarrow C}[T]_{C \leftarrow B}[v]_B$. Because this holds for all $[v]_B \in \mathbb{R}^{\dim V}$, the two matrices are equal.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Standard matrix: column $j$ is $T(e_j)$; $T(x) = Ax$.
- Relative to bases $B, C$: column $j$ of $[T]_{C \leftarrow B}$ is $[T(b_j)]_C$, and $[T(v)]_C = [T]_{C \leftarrow B} [v]_B$.
- Composing transformations is multiplying matrices, with the map applied first on the right.
</div>
