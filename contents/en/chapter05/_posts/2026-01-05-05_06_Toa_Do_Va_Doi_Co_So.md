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
- apply coordinates in polynomial spaces and frame transformations.

</div>

## 1. Opening Problem

Take the point $v = (5, 1)$ in the plane. On the standard grid $\{e_1, e_2\}$ we walk $5$ steps along $e_1$ and $1$ step along $e_2$. Now draw a new grid using $b_1 = (1, 1)$ and $b_2 = (1, -1)$ (rotated by $45^\circ$ and stretched). To reach the same point $v$ on the new grid we solve $c_1 (1, 1) + c_2 (1, -1) = (5, 1)$: $c_1 + c_2 = 5$, $c_1 - c_2 = 1$, giving $c_1 = 3$, $c_2 = 2$. The point itself does not move; only its address changes from $(5, 1)$ to $(3, 2)$.

**Question:** How can we represent the conversion between any two bases $B$ and $C$ of an $n$-dimensional space $V$ as a single matrix multiplication, and does the coordinate map $v \mapsto [v]_B$ allow us to translate every abstract $n$-dimensional space into $\mathbb{R}^n$?

## 2. Intuition and Exploration

Once we fix an ordered basis $B = \{b_1, \dots, b_n\}$ for $V$, every vector $v \in V$ has a unique list of coefficients $(c_1, \dots, c_n) \in \mathbb{R}^n$ such that $v = c_1 b_1 + \dots + c_n b_n$. This list—the **coordinate vector** $[v]_B$—turns addition, scaling, and linear-independence checks in $V$ (whether $V$ consists of polynomials or matrices) into the exact same operations on column vectors in $\mathbb{R}^n$.

To switch from basis $B$ to basis $C$, we only need to know the coordinates $[b_j]_C$ of each old basis vector in the new basis. By linearity, the new coordinates $[v]_C$ of any vector $v$ are simply the linear combination of the columns $[b_j]_C$ weighted by $[v]_B$—that is, the matrix product $[v]_C = P_{C \leftarrow B} [v]_B$.

### Interactive Exploration

{% include interactive-frame.html path="interactives/chapter01/to_hop_tuyen_tinh.html?mode=coords&lang=en" title="Interactive: coordinates and change of basis in ℝ²" description="Drag b₁ = a, b₂ = b and the point w; read the standard and the new coordinates." height="640px" %}

### Short video: One point, two sets of coordinates

{% include reel.html src="change-of-basis.mp4" caption="The point x stays put: in e₁, e₂ it is (3; 3), in b₁, b₂ it is (2; 1). Drag the basis vectors and only the coordinates change; x = B [x]_B and [x]_B = B⁻¹ x. Silent version; on-screen text in Vietnamese." %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Coordinates).** Let $B = \{b_1, \dots, b_n\}$ be an ordered basis of $V$. For $v = c_1 b_1 + \dots + c_n b_n$ (a unique representation by Lesson 5.3), the vector

$$
[v]_B = (c_1, \dots, c_n) \in \mathbb{R}^n
$$

is the *coordinate vector* of $v$ in the basis $B$.
</div>

In $\mathbb{R}^n$, let $B$ also denote the matrix with columns $b_1, \dots, b_n$. Then $v = B[v]_B$, so $[v]_B = B^{-1} v$. The matrix $B$ is invertible because its columns form a basis.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Preservation of linear structure).** The map $v \mapsto [v]_B$ preserves the vector operations:

$$
[u + v]_B = [u]_B + [v]_B, \qquad [cv]_B = c[v]_B.
$$

The family $v_1, \dots, v_k$ is linearly independent in $V$ if and only if $[v_1]_B, \dots, [v_k]_B$ are linearly independent in $\mathbb{R}^n$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $u = \sum a_i b_i$ and $v = \sum c_i b_i$, then $u + v = \sum (a_i + c_i) b_i$ and $cv = \sum (c c_i) b_i$; by uniqueness these are $[u + v]_B$ and $[cv]_B$. Hence $\sum x_j v_j = 0 \iff \sum x_j [v_j]_B = [0]_B = 0$, so the two families satisfy the exact same linear relations.
</div>

Theorem 1 lets us translate any question about an $n$-dimensional space (polynomials, matrices) into $\mathbb{R}^n$ and solve it by Gaussian elimination.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Change-of-basis matrix).** Let $B = \{b_1, \dots, b_n\}$ and $C$ be bases of $V$. Set

$$
P_{C \leftarrow B} = \big[\, [b_1]_C \ \ [b_2]_C \ \ \cdots \ \ [b_n]_C \,\big] .
$$

Then $[v]_C = P_{C \leftarrow B}\, [v]_B$ for every $v \in V$. The matrix $P_{C \leftarrow B}$ is invertible and $(P_{C \leftarrow B})^{-1} = P_{B \leftarrow C}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $[v]_B = (c_1, \dots, c_n)$, then $v = \sum c_i b_i$, so by Theorem 1, $[v]_C = \sum c_i [b_i]_C = P_{C \leftarrow B} [v]_B$. Applying this twice gives $[v]_B = P_{B \leftarrow C} P_{C \leftarrow B} [v]_B$ for all $v \in V$. Since $[v]_B$ ranges over all of $\mathbb{R}^n$, we must have $P_{B \leftarrow C} P_{C \leftarrow B} = I_n$ (and likewise in the other order).
</div>

In $\mathbb{R}^n$: $v = B[v]_B = C[v]_C$, so $P_{C \leftarrow B} = C^{-1} B$. A helpful rule: the columns of $P_{C \leftarrow B}$ are the *old basis vectors $B$ written in the new basis $C$*.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Change of basis in $\mathbb{R}^2$).** Let $B = \{(1, 1), (1, -1)\}$ and $C = \{(1, 0), (1, 1)\}$. Write the vectors of $B$ in terms of $C$: $(1, 1) = 0 \cdot (1, 0) + 1 \cdot (1, 1)$ and $(1, -1) = 2(1, 0) - 1(1, 1)$. Thus

$$
P_{C \leftarrow B} = \begin{bmatrix} 0 & 2 \\ 1 & -1 \end{bmatrix} .
$$

For $v = (5, 1)$, we have $[v]_B = (3, 2)$, hence $[v]_C = (0 \cdot 3 + 2 \cdot 2,\ 3 - 2) = (4, 1)$. Check: $4(1, 0) + 1(1, 1) = (5, 1)$. Conversely, $P_{B \leftarrow C} = \begin{bmatrix} 1/2 & 1 \\ 1/2 & 0 \end{bmatrix}$, and multiplying by $(4, 1)$ recovers $(3, 2)$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Orthonormal basis).** The vectors $u_1 = \tfrac{1}{\sqrt2}(1, 1)$ and $u_2 = \tfrac{1}{\sqrt2}(-1, 1)$ form the standard basis rotated by $45^\circ$. The matrix $Q = [u_1\ u_2]$ satisfies $Q^{-1} = Q^T$ (Lesson 4.5, Example 2), so $[v]_U = Q^T v = (u_1 \cdot v, u_2 \cdot v)$: coordinates are just dot products. For $v = (2, 0)$, we get $[v]_U = (\sqrt2, -\sqrt2)$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Coordinates in a polynomial space).** In $P_2$, find the coordinates of $p(x) = 3 + 2x + x^2$ in the basis $\{1,\ x - 1,\ (x - 1)^2\}$. Taylor expansion at $x = 1$ gives $p(1) = 6$, $p'(1) = 4$, and $p''(1)/2 = 1$, so $p = 6 + 4(x - 1) + (x - 1)^2$ and the coordinates are $(6, 4, 1)$. Check: $6 + 4x - 4 + x^2 - 2x + 1 = 3 + 2x + x^2$.
</div>

## 5. Applications

Change of basis appears constantly in robotics and computer graphics:

- **Robot arms:** Each joint of a robot arm carries its own coordinate frame. A camera observes an object at $[v]_{\text{camera}}$; to steer the gripper, the controller multiplies by a change-of-basis matrix (plus a translation) to convert to $[v]_{\text{base}}$.
- **3D graphics and image compression:** In 3D graphics, each object has local coordinates; the model and view matrices convert them to world coordinates and then to camera coordinates. In JPEG compression, converting RGB to YCbCr (luminance and two chrominance channels) is a change of basis in $\mathbb{R}^3$ that isolates color detail the human eye barely notices so it can be compressed more aggressively.

## 6. Exercises and Extensions

### 5-Tier Exercise System

**Tier 1 — Recognition & Quick Check.** If $E$ is the standard basis of $\mathbb{R}^n$ and $B = \{b_1, \dots, b_n\}$ is another basis, what are the columns of the change-of-basis matrix $P_{E \leftarrow B}$?

<details markdown="1">
<summary>Answer</summary>

Because the coordinate vector of $b_j$ in the standard basis $E$ is simply $b_j$ itself, the columns of $P_{E \leftarrow B}$ are $b_1, \dots, b_n$ (so $P_{E \leftarrow B} = B$).

</details>

**Tier 2 — Computation & Core Technique.** In $\mathbb{R}^2$, let $B = \{(1, 2), (2, 3)\}$ and $C = \{(1, 0), (1, 1)\}$. Find $P_{C \leftarrow B}$ and compute $[v]_C$ given $[v]_B = (2, -1)$.

<details markdown="1">
<summary>Answer & Hint</summary>

Express $B$ in terms of $C$:
- $(1, 2) = -1(1, 0) + 2(1, 1) \implies [(1, 2)]_C = (-1, 2)$.
- $(2, 3) = -1(1, 0) + 3(1, 1) \implies [(2, 3)]_C = (-1, 3)$.
Thus $P_{C \leftarrow B} = \begin{bmatrix} -1 & -1 \\ 2 & 3 \end{bmatrix}$. For $[v]_B = (2, -1)$, we obtain $[v]_C = P_{C \leftarrow B} \begin{bmatrix} 2 \\ -1 \end{bmatrix} = \begin{bmatrix} -1 \\ 1 \end{bmatrix}$.

</details>

**Tier 3 — Analysis & Conceptual Connection.** In $P_2$, consider $p_1(x) = 1 + x$, $p_2(x) = x + x^2$, and $p_3(x) = 1 + 2x + x^2$. Use Theorem 1 to translate the problem into $\mathbb{R}^3$ and determine whether $\{p_1, p_2, p_3\}$ is a basis of $P_2$.

<details markdown="1">
<summary>Answer & Hint</summary>

In the standard basis $E = \{1, x, x^2\}$ of $P_2$, the coordinate vectors are $[p_1]_E = (1, 1, 0)$, $[p_2]_E = (0, 1, 1)$, and $[p_3]_E = (1, 2, 1)$. Since $[p_1]_E + [p_2]_E = (1, 2, 1) = [p_3]_E$, the coordinate vectors are linearly dependent in $\mathbb{R}^3$. By Theorem 1, $\{p_1, p_2, p_3\}$ is linearly dependent in $P_2$ and hence not a basis.

</details>

**Tier 4 — Proof & Rigorous Reasoning.** Let $B$ be a basis of an $n$-dimensional vector space $V$, and let $W$ be a subspace of $V$. Prove that the image of $W$ under the coordinate map, $[W]_B = \{[w]_B : w \in W\}$, is a subspace of $\mathbb{R}^n$ of the same dimension as $W$.

<details markdown="1">
<summary>Answer & Hint</summary>

Since $[0]_B = 0 \in [W]_B$ and by Theorem 1 we have $a[u]_B + b[v]_B = [au + bv]_B \in [W]_B$ for all $u, v \in W$, $[W]_B$ is a subspace of $\mathbb{R}^n$. Furthermore, if $\{w_1, \dots, w_k\}$ is a basis of $W$, then by Theorem 1 the vectors $\{[w_1]_B, \dots, [w_k]_B\}$ are linearly independent in $\mathbb{R}^n$ and span $[W]_B$ (any $w = \sum c_i w_i$ maps to $[w]_B = \sum c_i [w_i]_B$). Hence $\dim [W]_B = k = \dim W$.

</details>

**Tier 5 — Exploration & Extension (Open-Ended).** In $\mathbb{R}^3$, consider the linear transformation $T$ that rotates every vector around the $z$-axis by an angle $\theta$. If we change from the standard basis $E$ to a new orthonormal basis $B = \{b_1, b_2, b_3\}$ where $b_1, b_2$ lie in the $xy$-plane and $b_3 = e_3$, how does the matrix of $T$ transform under $P_{B \leftarrow E} A P_{E \leftarrow B}$? What happens if $b_3$ is no longer aligned with $e_3$?

---

**Additional Practice.**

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
- $P_{C \leftarrow B}$ has columns $[b_i]_C$ and satisfies $[v]_C = P_{C \leftarrow B} [v]_B$; in $\mathbb{R}^n$, $P_{C \leftarrow B} = C^{-1} B$.
- $P_{B \leftarrow C} = (P_{C \leftarrow B})^{-1}$, and change-of-basis matrices compose along a chain: $P_{D \leftarrow B} = P_{D \leftarrow C} P_{C \leftarrow B}$.
- The coordinate map preserves addition, scaling, and linear independence, turning every $n$-dimensional space into $\mathbb{R}^n$.
</div>
