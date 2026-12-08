---
layout: post
title: "Coordinates and change of basis"
chapter: '05'
order: 6
lang: en
categories:
- chapter05
lesson_type: required
excerpt: "The coordinates of a vector in a basis, the change-of-basis matrix and the coordinate conversion formula."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- compute the coordinates $[v]_B$ of a vector in a basis $B$;
- build the change-of-basis matrix $P_{C \leftarrow B}$ and use it to convert coordinates;
- explain why $P_{B \leftarrow C} = (P_{C \leftarrow B})^{-1}$;
- use coordinates in polynomial spaces.

</div>

## A motivating example

Take the point $v = (5, 1)$ in the plane. On the standard grid we walk 5 steps along $e_1$ and 1 step along $e_2$. Now draw another grid with the vectors $b_1 = (1, 1)$ and $b_2 = (1, -1)$ (rotated by $45^\circ$ and stretched). To reach the same point $v$ on the new grid we solve $c_1 (1, 1) + c_2 (1, -1) = (5, 1)$: $c_1 + c_2 = 5$, $c_1 - c_2 = 1$, so $c_1 = 3$, $c_2 = 2$. The point does not move; only its address changes: $(5, 1)$ on the standard grid, $(3, 2)$ on the new one.

## Coordinates

<div class="textbook-definition" markdown="1">
**Definition 1 (Coordinates).** Let $B = \{b_1, \dots, b_n\}$ be an ordered basis of $V$. For $v = c_1 b_1 + \dots + c_n b_n$ (a unique representation, Lesson 5.3), the vector

$$
[v]_B = (c_1, \dots, c_n) \in \mathbb{R}^n
$$

is the *coordinate vector* of $v$ in the basis $B$.
</div>

In $\mathbb{R}^n$, let $B$ also denote the matrix with columns $b_1, \dots, b_n$. Then $v = B[v]_B$, so $[v]_B = B^{-1} v$. The matrix $B$ is invertible because its columns form a basis.

<div class="textbook-theorem" markdown="1">
**Theorem 1.** The map $v \mapsto [v]_B$ preserves the operations: $[u + v]_B = [u]_B + [v]_B$ and $[cv]_B = c[v]_B$. The family $v_1, \dots, v_k$ is independent in $V$ if and only if $[v_1]_B, \dots, [v_k]_B$ are independent in $\mathbb{R}^n$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $u = \sum a_i b_i$ and $v = \sum c_i b_i$, then $u + v = \sum (a_i + c_i) b_i$ and $cv = \sum (c c_i) b_i$; by uniqueness these are the coordinates of $u + v$ and $cv$. Hence $\sum x_j v_j = 0 \iff \sum x_j [v_j]_B = [0]_B = 0$, so the two families satisfy the same linear relations.
</div>

Theorem 1 lets us move any question about an $n$-dimensional space (polynomials, matrices) to $\mathbb{R}^n$ and use elimination.

## The change-of-basis matrix

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Change of basis).** Let $B = \{b_1, \dots, b_n\}$ and $C$ be bases of $V$. Set

$$
P_{C \leftarrow B} = \big[\, [b_1]_C \ \ [b_2]_C \ \ \cdots \ \ [b_n]_C \,\big] .
$$

Then $[v]_C = P_{C \leftarrow B}\, [v]_B$ for every $v$. The matrix $P_{C \leftarrow B}$ is invertible and $(P_{C \leftarrow B})^{-1} = P_{B \leftarrow C}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $[v]_B = (c_1, \dots, c_n)$ then $v = \sum c_i b_i$, so by Theorem 1, $[v]_C = \sum c_i [b_i]_C = P_{C \leftarrow B} [v]_B$. Applying this twice: $[v]_B = P_{B \leftarrow C} P_{C \leftarrow B} [v]_B$ for all $v$, and $[v]_B$ ranges over all of $\mathbb{R}^n$, so $P_{B \leftarrow C} P_{C \leftarrow B} = I$.
</div>

In $\mathbb{R}^n$: $v = B[v]_B = C[v]_C$, so $P_{C \leftarrow B} = C^{-1} B$. A way to remember: the columns of the change-of-basis matrix are the *old basis vectors written in the new basis*.

<div class="textbook-example" markdown="1">
**Example 1.** $B = \{(1, 1), (1, -1)\}$, $C = \{(1, 0), (1, 1)\}$. Write the vectors of $B$ in terms of $C$: $(1, 1) = 0 \cdot (1, 0) + 1 \cdot (1, 1)$ and $(1, -1) = 2(1, 0) - 1(1, 1)$. So

$$
P_{C \leftarrow B} = \begin{bmatrix} 0 & 2 \\ 1 & -1 \end{bmatrix} .
$$

For $v = (5, 1)$, $[v]_B = (3, 2)$, hence $[v]_C = (0 \cdot 3 + 2 \cdot 2,\ 3 - 2) = (4, 1)$. Check: $4(1, 0) + 1(1, 1) = (5, 1)$. The other way: $P_{B \leftarrow C} = \begin{bmatrix} 1/2 & 1 \\ 1/2 & 0 \end{bmatrix}$, and multiplying by $(4, 1)$ gives back $(3, 2)$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (orthonormal basis).** $u_1 = \tfrac{1}{\sqrt2}(1, 1)$, $u_2 = \tfrac{1}{\sqrt2}(-1, 1)$ is the standard basis rotated by $45^\circ$. The matrix $Q = [u_1\ u_2]$ has $Q^{-1} = Q^T$ (Lesson 4.5, Example 2), so $[v]_U = Q^T v = (u_1 \cdot v, u_2 \cdot v)$: coordinates are just dot products. For $v = (2, 0)$: $[v]_U = (\sqrt2, -\sqrt2)$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (polynomials).** In $P_2$, find the coordinates of $p(x) = 3 + 2x + x^2$ in the basis $\{1,\ x - 1,\ (x - 1)^2\}$. Taylor expansion at $x = 1$: $p(1) = 6$, $p'(1) = 4$, $p''(1)/2 = 1$, so $p = 6 + 4(x - 1) + (x - 1)^2$ and the coordinates are $(6, 4, 1)$. Check: $6 + 4x - 4 + x^2 - 2x + 1 = 3 + 2x + x^2$.
</div>

## Application: coordinate frames in robotics and graphics

A robot arm has several joints, each with its own coordinate frame. The camera sees an object at $[v]_{\text{camera}}$; to steer the gripper, the controller needs $[v]_{\text{base}}$ and multiplies by a change-of-basis matrix (plus a translation). In 3D graphics each object has "local coordinates"; the model and view matrices convert them to world coordinates and then to camera coordinates. In image processing, converting RGB to YCbCr (brightness and two colour components) is a change of basis in $\mathbb{R}^3$, which lets JPEG discard colour detail the eye barely notices.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter01/to_hop_tuyen_tinh.html?mode=coords&lang=en" title="Interactive: coordinates and change of basis in ℝ²" description="Drag b₁ = a, b₂ = b and the point w; read the standard and the new coordinates." height="640px" %}

### Short video: One point, two sets of coordinates

{% include reel.html src="change-of-basis.mp4" caption="The point x stays put: in e₁, e₂ it is (3; 3), in b₁, b₂ it is (2; 1). Drag the basis vectors and only the coordinates change; x = B [x]_B and [x]_B = B⁻¹ x. Silent version; on-screen text in Vietnamese." %}

## Exercises

**Exercise 1 (basic).** Find $[v]_B$ for $v = (7, 4)$, $B = \{(2, 1), (1, 1)\}$.

<details>
<summary>Answer</summary>

$2c_1 + c_2 = 7$, $c_1 + c_2 = 4$: $(3, 1)$.

</details>

**Exercise 2 (basic).** Given $[v]_B = (2, -1)$ with $B$ from Exercise 1, find $v$.

<details>
<summary>Answer</summary>

$2(2, 1) - (1, 1) = (3, 1)$.

</details>

**Exercise 3 (applied).** With $B$ from Exercise 1 and $C = \{(1, 0), (1, 1)\}$, compute $P_{C \leftarrow B}$ and check it on $v = (7, 4)$.

<details>
<summary>Answer</summary>

$(2, 1) = 1(1, 0) + 1(1, 1)$, $(1, 1) = 0(1, 0) + 1(1, 1)$, so $P_{C \leftarrow B} = \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix}$. $[v]_C = (3, 4)$, and $3(1, 0) + 4(1, 1) = (7, 4)$.

</details>

**Exercise 4 (applied).** In $P_2$, write the change-of-basis matrix from $B = \{1, x - 1, (x - 1)^2\}$ to the standard basis $E = \{1, x, x^2\}$, and use it to check Example 3.

<details>
<summary>Answer</summary>

$P_{E \leftarrow B} = \begin{bmatrix} 1 & -1 & 1 \\ 0 & 1 & -2 \\ 0 & 0 & 1 \end{bmatrix}$. Multiplying by $(6, 4, 1)$ gives $(3, 2, 1)$.

</details>

**Exercise 5 (advanced).** For three bases $B, C, D$, prove $P_{D \leftarrow B} = P_{D \leftarrow C}\, P_{C \leftarrow B}$.

<details>
<summary>Answer</summary>

$P_{D \leftarrow C} P_{C \leftarrow B} [v]_B = P_{D \leftarrow C} [v]_C = [v]_D$ for every $v$, and a matrix is determined by its action on every vector of $\mathbb{R}^n$.

</details>

**Exercise 6 (basic).** In $\mathbb{R}^2$, let $B = \{(1, 2), (3, 5)\}$. Find the coordinate vector $[v]_B$ of $v = (4, 7)$.

<details markdown="1">
<summary>Answer</summary>

Solving $c_1(1, 2) + c_2(3, 5) = (4, 7)$ gives $c_1 + 3c_2 = 4$ and $2c_1 + 5c_2 = 7$, so $c_2 = 1$ and $c_1 = 1$. Hence $[v]_B = (1, 1)$.

</details>

**Exercise 7 (basic).** Let $B = \{(1, 0, 1), (0, 1, 1), (1, 1, 0)\}$ in $\mathbb{R}^3$, and let $E$ be the standard basis. Write $P_{E \leftarrow B}$ and $P_{B \leftarrow E}$, then compute $[(2, 4, 2)]_B$.

<details markdown="1">
<summary>Answer</summary>

$P_{E \leftarrow B} = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \\ 1 & 1 & 0 \end{bmatrix}$ and its inverse is $P_{B \leftarrow E} = \frac{1}{2}\begin{bmatrix} 1 & -1 & 1 \\ -1 & 1 & 1 \\ 1 & 1 & -1 \end{bmatrix}$. Multiplying by $(2, 4, 2)$ gives $[(2, 4, 2)]_B = (0, 2, 2)$.

</details>

**Exercise 8 (applied).** In $P_2$, let $B = \{1, 1 + t, 1 + t + t^2\}$ and $C = \{1, t, t^2\}$. Find $P_{C \leftarrow B}$, $P_{B \leftarrow C}$, and $[3 - t + 2t^2]_B$.

<details markdown="1">
<summary>Answer</summary>

$P_{C \leftarrow B} = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}$, so $P_{B \leftarrow C} = \begin{bmatrix} 1 & -1 & 0 \\ 0 & 1 & -1 \\ 0 & 0 & 1 \end{bmatrix}$. Since $[p]_C = (3, -1, 2)$, we get $[p]_B = P_{B \leftarrow C}[p]_C = (4, -3, 2)$. Check: $4(1) - 3(1 + t) + 2(1 + t + t^2) = 3 - t + 2t^2$.

</details>

**Exercise 9 (applied).** A planar robot's body frame $B$ has forward axis $b_1 = (\tfrac{3}{5}, \tfrac{4}{5})$ and left axis $b_2 = (-\tfrac{4}{5}, \tfrac{3}{5})$. An obstacle sits at world coordinates $p = (5, 5)$. Find $[p]_B$ to determine how far ahead and to the left the obstacle is from the robot's viewpoint.

<details markdown="1">
<summary>Answer</summary>

$P_{E \leftarrow B} = \begin{bmatrix} 3/5 & -4/5 \\ 4/5 & 3/5 \end{bmatrix}$ is orthogonal, so $P_{B \leftarrow E} = P_{E \leftarrow B}^T = \begin{bmatrix} 3/5 & 4/5 \\ -4/5 & 3/5 \end{bmatrix}$. Hence $[p]_B = (7, -1)$: the obstacle is $7$ units ahead and $1$ unit to the right.

</details>

**Exercise 10 (applied).** Suppose the change-of-basis matrix between $B = \{b_1, b_2\}$ and $C = \{c_1, c_2\}$ is $P_{C \leftarrow B} = \begin{bmatrix} 2 & 1 \\ -1 & 3 \end{bmatrix}$. Express $b_1, b_2$ in terms of $c_1, c_2$, and find $[v]_B$ given $[v]_C = (1, 5)$.

<details markdown="1">
<summary>Answer</summary>

The columns of $P_{C \leftarrow B}$ are $[b_1]_C$ and $[b_2]_C$, so $b_1 = 2c_1 - c_2$ and $b_2 = c_1 + 3c_2$. Inverting gives $P_{B \leftarrow C} = \frac{1}{7}\begin{bmatrix} 3 & -1 \\ 1 & 2 \end{bmatrix}$, so $[v]_B = (-\tfrac{2}{7}, \tfrac{11}{7})$.

</details>

**Exercise 11 (advanced).** Prove that for any two bases $B, C$ of an $n$-dimensional vector space $V$, the change-of-basis matrix $P_{C \leftarrow B}$ is invertible and $(P_{C \leftarrow B})^{-1} = P_{B \leftarrow C}$.

<details markdown="1">
<summary>Answer</summary>

For every $v \in V$, $[v]_B = P_{B \leftarrow C} [v]_C = P_{B \leftarrow C} P_{C \leftarrow B} [v]_B$. Since $[v]_B$ ranges over all of $\mathbb{R}^n$, we must have $P_{B \leftarrow C} P_{C \leftarrow B} = I_n$. Similarly $P_{C \leftarrow B} P_{B \leftarrow C} = I_n$, so $(P_{C \leftarrow B})^{-1} = P_{B \leftarrow C}$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $[v]_B$: the coefficients of $v$ in the basis $B$; in $\mathbb{R}^n$, $[v]_B = B^{-1} v$.
- $P_{C \leftarrow B}$ has columns $[b_i]_C$; $[v]_C = P_{C \leftarrow B} [v]_B$; in $\mathbb{R}^n$, $P_{C \leftarrow B} = C^{-1} B$.
- $P_{B \leftarrow C} = (P_{C \leftarrow B})^{-1}$; change-of-basis matrices compose along a chain.
- Coordinates turn every $n$-dimensional space into $\mathbb{R}^n$.
</div>
