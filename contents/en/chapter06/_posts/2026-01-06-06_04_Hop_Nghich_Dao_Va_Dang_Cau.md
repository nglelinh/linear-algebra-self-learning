---
layout: post
title: "Composition, inverses and isomorphisms"
chapter: '06'
order: 4
lang: en
categories:
- chapter06
lesson_type: required
excerpt: "Composition corresponds to the matrix product, invertible maps to invertible matrices, and two spaces are isomorphic exactly when they have the same dimension."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- compute the matrix of a composition of linear maps as a matrix product;
- check whether a linear map is invertible and find its inverse;
- define isomorphism and prove that two finite-dimensional spaces are isomorphic exactly when they have the same dimension;
- use the coordinate isomorphism to move problems to $\mathbb{R}^n$.

</div>

## 1. Opening Problem

Rotating the plane by $\alpha$ and then by $\beta$ is rotating by $\alpha + \beta$. In matrices:

$$
R_\beta R_\alpha = \begin{bmatrix} \cos\beta & -\sin\beta \\ \sin\beta & \cos\beta \end{bmatrix} \begin{bmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{bmatrix} = \begin{bmatrix} \cos(\alpha + \beta) & -\sin(\alpha + \beta) \\ \sin(\alpha + \beta) & \cos(\alpha + \beta) \end{bmatrix} .
$$

Comparing the top-left entries: $\cos(\alpha + \beta) = \cos\beta\cos\alpha - \sin\beta\sin\alpha$. The trigonometric addition formula is just a product of two rotation matrices. And rotating by $-\alpha$ undoes rotating by $\alpha$: $R_{-\alpha} = R_\alpha^{-1}$.

**Question:** How do composition and inversion of linear maps correspond to matrix multiplication and matrix inversion, and when are two vector spaces of different appearance ($P_3$, $M_{2 \times 2}$, $\mathbb{R}^4$) algebraically "the same space"?

## 2. Intuition and Exploration

When we compose two linear maps $T : U \to V$ followed by $S : V \to W$, we take two steps in sequence: $u \mapsto T(u) \mapsto S(T(u))$. In coordinates, each step is a matrix multiplication, so taking two steps in sequence is multiplying the two matrices (with the first map on the right). This makes associativity of matrix multiplication completely natural: composing three maps does not depend on whether we group the first two or the last two.

If a transformation $T$ can be completely "undone" without losing information (like a rotation or reflection), the reverse process $T^{-1}$ is also linear and corresponds to the inverse matrix $A^{-1}$. By contrast, when $\det A = 0$, part of the space collapses to $0$ and cannot be recovered. Drag the slider $t$ in the interactive below to watch the inverse matrix undo a warp:

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=inverse&lang=en" title="Interactive: the inverse map" description="Drag t to let A⁻¹ undo the warp; when det A = 0 there is no inverse." height="660px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Composition).** If $T : U \to V$ and $S : V \to W$ are linear, then $S \circ T$ is linear, and for bases $B, C, D$ of $U, V, W$:

$$
[S \circ T]_{D \leftarrow B} = [S]_{D \leftarrow C}\, [T]_{C \leftarrow B} .
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $S(T(au + bv)) = S(aT(u) + bT(v)) = aS(T(u)) + bS(T(v))$. For every $u$, by Theorem 2 of Lesson 6.2: $[S(T(u))]_D = [S]_{D \leftarrow C} [T(u)]_C = [S]_{D \leftarrow C} [T]_{C \leftarrow B} [u]_B$. The matrix of $S \circ T$ is uniquely determined by this identity for all $[u]_B$.
</div>

This is why matrix multiplication was defined as in Lesson 3.1: it encodes composition of maps. Associativity $(AB)C = A(BC)$ also becomes obvious when viewed as composition.

<div class="textbook-definition" markdown="1">
**Definition 1 (Invertible maps and isomorphisms).** A linear map $T : V \to W$ is *invertible* if there is a map $T^{-1} : W \to V$ with $T^{-1} \circ T = \operatorname{id}_V$ and $T \circ T^{-1} = \operatorname{id}_W$. An invertible linear map is an *isomorphism*. If there is an isomorphism from $V$ to $W$, we say $V$ and $W$ are *isomorphic* and write $V \cong W$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2.**

1. $T$ is invertible if and only if it is a bijection; then $T^{-1}$ is also linear.
2. If $\dim V = \dim W = n$ with bases $B, C$: $T$ is invertible $\iff [T]_{C \leftarrow B}$ is invertible, and $[T^{-1}]_{B \leftarrow C} = ([T]_{C \leftarrow B})^{-1}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) A bijection has an inverse map (as sets). It is linear: with $w_1 = T(v_1)$, $w_2 = T(v_2)$ we have $T(av_1 + bv_2) = aw_1 + bw_2$, so $T^{-1}(aw_1 + bw_2) = av_1 + bv_2 = aT^{-1}(w_1) + bT^{-1}(w_2)$. (2) If $T$ is invertible, Theorem 1 gives $[T^{-1}][T] = [\operatorname{id}_V]_{B \leftarrow B} = I$, and similarly in the other order. Conversely, if $A = [T]$ is invertible then $\operatorname{Nul} A = \{0\}$, so $\ker T = \{0\}$, $T$ is one-to-one, and by Corollary 1 of Lesson 6.3 also onto.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3.** Two finite-dimensional vector spaces are isomorphic if and only if they have the same dimension. In particular, every $n$-dimensional space is isomorphic to $\mathbb{R}^n$ via the coordinate map $v \mapsto [v]_B$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $T : V \to W$ is an isomorphism, then $\ker T = \{0\}$ and $\operatorname{im} T = W$, so by Theorem 2 of Lesson 6.3, $\dim V = 0 + \dim W$. Conversely, if $\dim V = \dim W = n$ with bases $b_1, \dots, b_n$ and $c_1, \dots, c_n$, the linear map with $T(b_i) = c_i$ (Theorem 2 of Lesson 6.1) has matrix $I$ in these bases, so it is invertible.
</div>

Meaning: as far as linear algebra is concerned, $P_3$, $M_{2 \times 2}$ and $\mathbb{R}^4$ are "the same space" under three names. Every question about independence, span or bases in $P_3$ can be solved with matrices in $\mathbb{R}^4$, as we did in Lessons 5.6 and 5.7.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1.** $T(x, y) = (x + y,\ x - y)$ with matrix $A = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, $\det A = -2 \ne 0$. The inverse is $A^{-1} = \tfrac12 \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, i.e. $T^{-1}(u, v) = \big(\tfrac{u + v}{2}, \tfrac{u - v}{2}\big)$. Check: $T^{-1}(T(3, 1)) = T^{-1}(4, 2) = (3, 1)$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** $T : P_2 \to \mathbb{R}^3$, $T(p) = (p(0), p(1), p(2))$ is an isomorphism (Exercise 5, Lesson 6.3). Its inverse gives the interpolating polynomial: $T^{-1}(a, b, c) = aL_0 + bL_1 + cL_2$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (not invertible).** The projection $P(x, y) = (x, 0)$ is not invertible: $\det = 0$, and geometrically we cannot tell which point of the vertical line through a point of the $x$-axis it came from. The composition $P \circ P = P$: projecting twice is the same as projecting once.
</div>

## 5. Applications

In image editing software, rotations, flips and scalings are isomorphisms, so they can be undone exactly with the inverse matrix. "Flattening" an image onto a line (a projection) cannot: the information is gone into the kernel. In the Hill cipher (Lessons 3.3, 4.3) the key $K$ must be an isomorphism of $(\mathbb{Z}_{26})^n$ for the receiver to decrypt; a key whose $\det K$ is not invertible modulo 26 sends two different plaintexts to the same ciphertext.

## 6. Exercises and Extensions

**Tier 1 — Recognition & Direct Computation**

1. Let $T(x, y) = (x - 2y, 3x + y)$ and $S(x, y) = (2x, x - y)$. Find the matrix of $S \circ T$ and check by computing $S(T(x, y))$ directly.
2. Determine whether $T : \mathbb{R}^2 \to \mathbb{R}^2$ given by $T(x, y) = (5x - 2y, -2x + y)$ is invertible, and write the formula for $T^{-1}(u, v)$.

<details markdown="1">
<summary>Answer</summary>

1. $[S \circ T] = \begin{bmatrix} 2 & 0 \\ 1 & -1 \end{bmatrix} \begin{bmatrix} 1 & -2 \\ 3 & 1 \end{bmatrix} = \begin{bmatrix} 2 & -4 \\ -2 & -3 \end{bmatrix}$. Directly: $S(x - 2y, 3x + y) = (2x - 4y, -2x - 3y)$.
2. $\det A = 5 - 4 = 1 \ne 0$, so $T$ is invertible; $A^{-1} = \begin{bmatrix} 1 & 2 \\ 2 & 5 \end{bmatrix}$, hence $T^{-1}(u, v) = (u + 2v, 2u + 5v)$.

</details>

**Tier 2 — Conceptual Understanding & Explanation**

3. Are the space of $2 \times 2$ symmetric matrices and the polynomial space $P_2$ isomorphic? Explain why, and write down an explicit isomorphism if they are.

<details markdown="1">
<summary>Answer</summary>

Yes, because both have dimension $3$. One explicit isomorphism is $T\begin{pmatrix} a & b \\ b & c \end{pmatrix} = a + bx + cx^2$.

</details>

**Tier 3 — Application & Connection**

4. Let $T : P_1 \to \mathbb{R}^2$ be defined by $T(p) = (p(0) + p(1),\; p(1) - p(0))$. Prove that $T$ is an isomorphism and find $T^{-1}(6, 2)$.

<details markdown="1">
<summary>Answer</summary>

For $p(x) = a + bx$, $T(p) = (2a + b,\ b)$. Its matrix relative to $\{1, x\}$ and the standard basis is $\begin{bmatrix} 2 & 1 \\ 0 & 1 \end{bmatrix}$ with $\det = 2 \ne 0$, so $T$ is an isomorphism. Solving $(2a + b, b) = (6, 2)$ yields $b = 2, a = 2$, so $T^{-1}(6, 2) = 2 + 2x$.

</details>

**Tier 4 — Proof & Analysis**

5. Let $T : V \to W$ and $S : W \to U$ be isomorphisms of vector spaces. Prove that $S \circ T : V \to U$ is also an isomorphism and that $(S \circ T)^{-1} = T^{-1} \circ S^{-1}$.

<details markdown="1">
<summary>Answer & Hint</summary>

$S \circ T$ is linear by Theorem 1. Check directly: $(T^{-1} \circ S^{-1}) \circ (S \circ T) = T^{-1} \circ (S^{-1} \circ S) \circ T = T^{-1} \circ \operatorname{id}_W \circ T = \operatorname{id}_V$, and similarly $(S \circ T) \circ (T^{-1} \circ S^{-1}) = \operatorname{id}_U$.

</details>

**Tier 5 — Challenge & Extension**

6. On the infinite-dimensional space $P$ of all polynomials of arbitrary degree, consider the right-shift operator $R(p)(x) = x\,p(x)$ and the left-shift operator $L(a_0 + a_1 x + \dots + a_n x^n) = a_1 + a_2 x + \dots + a_n x^{n-1}$. Verify that $L \circ R = \operatorname{id}_P$ while $R \circ L \ne \operatorname{id}_P$. Why does this not contradict Exercise 5 below?

**Additional Practice.**

**Exercise 1 (basic).** Let $T(x, y) = (2x + y,\ x + y)$. Find $T^{-1}$.

<details>
<summary>Answer</summary>

$\det = 1$, $A^{-1} = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}$: $T^{-1}(u, v) = (u - v,\ -u + 2v)$.

</details>

**Exercise 2 (basic).** Use $R_\alpha R_\alpha = R_{2\alpha}$ to derive the formulas for $\sin 2\alpha$ and $\cos 2\alpha$.

<details>
<summary>Answer</summary>

Squaring the rotation matrix: $\cos 2\alpha = \cos^2\alpha - \sin^2\alpha$, $\sin 2\alpha = 2\sin\alpha\cos\alpha$.

</details>

**Exercise 3 (applied).** Which of these are isomorphic: $\mathbb{R}^6$, $P_5$, $M_{2 \times 3}$, the symmetric $3 \times 3$ matrices, $P_6$?

<details>
<summary>Answer</summary>

The first four all have dimension 6, so they are isomorphic to each other. $P_6$ has dimension 7.

</details>

**Exercise 4 (applied).** Let $T : P_2 \to P_2$, $T(p) = p + p'$. Prove $T$ is an isomorphism and find $T^{-1}(x^2)$.

<details>
<summary>Answer</summary>

Its matrix in $\{1, x, x^2\}$ is $\begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 2 \\ 0 & 0 & 1 \end{bmatrix}$, triangular with ones on the diagonal, hence invertible. Solving $p + p' = x^2$: $p = x^2 - 2x + 2$.

</details>

**Exercise 5 (advanced).** Let $S, T$ be operators on a finite-dimensional $V$ with $S \circ T = \operatorname{id}$. Prove $T \circ S = \operatorname{id}$. Does this hold on $F(\mathbb{R})$ or on the space of all polynomials?

<details>
<summary>Answer</summary>

$S \circ T = \operatorname{id}$ makes $T$ one-to-one, so (equal dimensions) $T$ is an isomorphism and $S = T^{-1}$. In infinite dimensions it fails: on all polynomials, $D \circ J = \operatorname{id}$ with $J(p) = \int_0^x p$, but $J \circ D \ne \operatorname{id}$ since $J(D(1)) = 0$.

</details>

**Exercise 6 (basic).** Let $T(x, y) = (3x - 2y,\; 4x - 3y)$. Determine whether $T$ is invertible, and if so, find $T^{-1}(u, v)$.

<details markdown="1">
<summary>Answer</summary>

The matrix $A = \begin{bmatrix} 3 & -2 \\ 4 & -3 \end{bmatrix}$ has $\det A = -9 + 8 = -1 \ne 0$, so $T$ is invertible. Moreover, $A^{-1} = \begin{bmatrix} 3 & -2 \\ 4 & -3 \end{bmatrix} = A$, so $T^{-1}(u, v) = (3u - 2v,\ 4u - 3v)$.

</details>

**Exercise 7 (basic).** Let $T(x, y) = (2x, x + y)$ and $S(x, y) = (x - y, 3y)$. Compute $(S \circ T)(x, y)$ and $(T \circ S)(x, y)$ to verify that composition is not commutative.

<details markdown="1">
<summary>Answer</summary>

$(S \circ T)(x, y) = S(2x, x + y) = (x - y,\ 3x + 3y)$, whereas $(T \circ S)(x, y) = T(x - y, 3y) = (2x - 2y,\ x + 2y)$. The two maps differ.

</details>

**Exercise 8 (applied).** Is $T : P_2 \to \mathbb{R}^3$ given by $T(p) = (p(-1),\, p(0),\, p(1))$ an isomorphism? If so, find $T^{-1}(2, 1, 4)$.

<details markdown="1">
<summary>Answer</summary>

If $T(p) = (0, 0, 0)$, then $p$ has degree $\le 2$ with $3$ distinct roots $-1, 0, 1$, forcing $p = 0$. Since $\dim P_2 = \dim \mathbb{R}^3 = 3$, injectivity implies $T$ is an isomorphism. Writing $p(x) = a + bx + cx^2$, $p(0) = 1 \implies a = 1$, and $a - b + c = 2$, $a + b + c = 4$ give $b = 1, c = 2$. Thus $T^{-1}(2, 1, 4) = 1 + x + 2x^2$.

</details>

**Exercise 9 (applied).** In an undoable graphics editor, an object undergoes a horizontal shear $H(x, y) = (x + 2y, y)$ followed by a scaling $S(x, y) = (3x, \tfrac{1}{2}y)$. Find the matrix of the undo operation $(S \circ H)^{-1}$ and verify it equals $H^{-1} S^{-1}$.

<details markdown="1">
<summary>Answer</summary>

$S H = \begin{bmatrix} 3 & 0 \\ 0 & 1/2 \end{bmatrix} \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 3 & 6 \\ 0 & 1/2 \end{bmatrix}$, whose inverse is $\begin{bmatrix} 1/3 & -4 \\ 0 & 2 \end{bmatrix}$. Also $H^{-1}S^{-1} = \begin{bmatrix} 1 & -2 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} 1/3 & 0 \\ 0 & 2 \end{bmatrix} = \begin{bmatrix} 1/3 & -4 \\ 0 & 2 \end{bmatrix}$.

</details>

**Exercise 10 (applied).** Prove that $M_{2 \times 3}$ is isomorphic to $P_5$ by constructing an explicit isomorphism $T : M_{2 \times 3} \to P_5$.

<details markdown="1">
<summary>Answer</summary>

Define $T\left(\begin{bmatrix} a_0 & a_1 & a_2 \\ a_3 & a_4 & a_5 \end{bmatrix}\right) = a_0 + a_1 x + a_2 x^2 + a_3 x^3 + a_4 x^4 + a_5 x^5$. This map is linear and bijective (every polynomial of degree $\le 5$ uniquely determines the $6$ matrix entries), hence an isomorphism.

</details>

**Exercise 11 (advanced).** Let $T : V \to W$ be an isomorphism of vector spaces. Prove that $T$ maps any basis $\{v_1, \dots, v_n\}$ of $V$ to a basis $\{T(v_1), \dots, T(v_n)\}$ of $W$.

<details markdown="1">
<summary>Answer</summary>

If $\sum c_i T(v_i) = \mathbf{0}$, then $T(\sum c_i v_i) = \mathbf{0}$; injectivity gives $\sum c_i v_i = \mathbf{0}$, so every $c_i = 0$ (linear independence). For any $w \in W$, surjectivity gives $v = \sum d_i v_i \in V$ with $T(v) = w$, so $w = \sum d_i T(v_i)$ (spanning). Thus the image is a basis of $W$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- The matrix of $S \circ T$ is $[S][T]$; matrix multiplication encodes composition.
- $T$ is invertible $\iff$ bijective $\iff$ (with equal dimensions) its matrix is invertible; $[T^{-1}] = [T]^{-1}$.
- $V \cong W \iff \dim V = \dim W$; every $n$-dimensional space is isomorphic to $\mathbb{R}^n$ via coordinates.
</div>
