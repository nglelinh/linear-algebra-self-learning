---
layout: post
title: "Homogeneous Coordinates and Translations"
chapter: '12'
order: 1
lang: en
categories:
- chapter12
lesson_type: required
excerpt: "Add a third coordinate equal to 1 so that a translation becomes a 3×3 matrix product, then combine translations with rotations and scalings in a single matrix."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- explain why a translation is not a linear map of $\mathbb{R}^2$;
- write translations, rotations and scalings as $3 \times 3$ matrices in homogeneous coordinates;
- compose transformations, such as a rotation about an arbitrary point, and distinguish points ($w = 1$) from direction vectors ($w = 0$).

</div>

## 1. Opening Problem

In a 2D game, a character must be **rotated** $90^\circ$ about its center and then **moved** $3$ units to the right. The rotation is a $2 \times 2$ matrix product (Lesson 06-02). But the translation $x \mapsto x + t$ is not: it sends $0$ to $t \neq 0$, whereas every linear map fixes the origin. If we want every transformation to be a matrix product — so we can chain, store, and execute them uniformly on a GPU — we need a new representation.

**Question:** How can we turn a nonlinear translation in $\mathbb{R}^2$ into a matrix product while still distinguishing a point's position from a vector's direction?

## 2. Intuition and Exploration

The key idea is to embed the plane $\mathbb{R}^2$ into 3D space $\mathbb{R}^3$ at height $W = 1$. Each point $(x, y) \in \mathbb{R}^2$ corresponds to $(x, y, 1)$ on the plane $W = 1$. A linear **shear** of $\mathbb{R}^3$ leaves the $W = 1$ coordinate unchanged while adding $t_x \cdot W$ to $x$ and $t_y \cdot W$ to $y$ — restricted to $W = 1$, this acts identically to the translation $(x, y) \mapsto (x + t_x, y + t_y)$.

By contrast, a **direction vector** (the difference of two points) lies parallel to $W = 0$, so its third coordinate is $0$. Because $0 \cdot t_x = 0$, the $3 \times 3$ shear automatically ignores direction vectors: translating an arrow changes neither its direction nor its length.

{% include interactive-frame.html path="interactives/chapter12/dong_nhat_2d.html?mode=one&lang=en" title="Interactive: translation as a 3 × 3 matrix" description="Drag translation, angle and scale and see the homogeneous matrix M." height="640px" %}

### Short video: Translation becomes linear when you add a dimension

{% include reel.html src="homogeneous-lift.mp4" caption="Point (x; y) ↔ (x; y; 1): place the image plane at W = 1. T(3; 0) is a linear shear of R³. Rotate 90° about c = (2; 1): T(c) R T(−c). Order matters: rotate then translate sends (1; 0) to (3; 1); translate then rotate sends it to (0; 4). Silent version; on-screen text in Vietnamese." %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Homogeneous coordinates).** The point $(x, y) \in \mathbb{R}^2$ has canonical **homogeneous coordinates** $(x, y, 1)$. More generally, $(X, Y, W)$ with $W \neq 0$ represents the point $(X/W, Y/W)$. A direction vector (a difference of two points) has homogeneous coordinates $(x, y, 0)$.
</div>

Translation by $t = (t_x, t_y)$ is now a matrix product:

$$
T(t) = \begin{bmatrix} 1 & 0 & t_x \\ 0 & 1 & t_y \\ 0 & 0 & 1 \end{bmatrix}, \qquad T(t)\begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = \begin{bmatrix} x + t_x \\ y + t_y \\ 1 \end{bmatrix}.
$$

Every $2 \times 2$ linear map $M$ (rotation, scaling, shear, reflection) embeds as a block matrix:

$$
\begin{bmatrix} M & 0 \\ 0^T & 1 \end{bmatrix}, \qquad\text{e.g.}\quad R(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix},\quad S(s_x, s_y) = \begin{bmatrix} s_x & 0 & 0 \\ 0 & s_y & 0 \\ 0 & 0 & 1 \end{bmatrix}.
$$

<div class="textbook-definition" markdown="1">
**Definition 2 (Affine transformation).** A transformation $x \mapsto Mx + t$ on $\mathbb{R}^2$ is called an **affine transformation**. In homogeneous coordinates, it is represented by the $3 \times 3$ matrix

$$
A = \begin{bmatrix} M & t \\ 0^T & 1 \end{bmatrix}.
$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Closure and point vs. vector action).**
1. The product of two affine matrices is an affine matrix:
   $$\begin{bmatrix} M_1 & t_1 \\ 0^T & 1 \end{bmatrix}\begin{bmatrix} M_2 & t_2 \\ 0^T & 1 \end{bmatrix} = \begin{bmatrix} M_1M_2 & M_1t_2 + t_1 \\ 0^T & 1 \end{bmatrix}.$$
2. On a direction vector $v = (x, y, 0)^T$, $A$ acts as $Av = (Mx, 0)^T$ (unaffected by $t$). On a point $p = (x, y, 1)^T$, $Ap = (Mx + t, 1)^T$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Direct block multiplication gives last row $0^T M_2 + 1 \cdot 0^T = 0^T$ and bottom-right entry $0^T t_2 + 1 \cdot 1 = 1$, with upper-left block $M_1M_2$ and upper-right column $M_1t_2 + t_1$. For $v = (x, y, 0)^T$, the last column multiplies by $0$, so $t$ vanishes and only $Mx$ remains.
</div>

Since every transformation is now a matrix, composing transformations is **matrix multiplication**, and the transformation applied **first** goes on the **right**. This is why graphics libraries distinguish `vec4(p, 1.0)` for points from `vec4(d, 0.0)` for directions (normals, velocities).

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Rotation about a point).** To rotate $90^\circ$ counterclockwise about $c = (2, 1)$: translate $c$ to the origin, rotate about the origin, and translate back:

$$
T(c)\,R(90^\circ)\,T(-c) = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 & -2 \\ 0 & 1 & -1 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} 0 & -1 & 3 \\ 1 & 0 & -1 \\ 0 & 0 & 1 \end{bmatrix}.
$$

Check: $(2, 1, 1)^T \mapsto (-1 + 3, 2 - 1, 1)^T = (2, 1, 1)^T$, so the center stays fixed; $(3, 1, 1)^T \mapsto (2, 2, 1)^T$: the point to the right of the center moves directly above it, a counterclockwise rotation.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Order matters).** With $R = R(90^\circ)$ and $T = T(3, 0)$, take $p = (1, 0)$.
- $TRp$: rotating first gives $(0, 1)$, then translating gives $(3, 1)$.
- $RTp$: translating first gives $(4, 0)$, then rotating gives $(0, 4)$.

The results differ because translations and rotations do not commute: $TR \neq RT$.
</div>

## 5. Applications

**Scene graphs in games and CAD.** A graphics scene is usually organized as a tree: the world contains a car, the car contains wheels, and the wheels contain bolts. Each node stores a $3 \times 3$ matrix ($4 \times 4$ in 3D) describing its placement relative to its parent. The world position of a bolt is the product of the matrices from the root down to it:

$$
M_{\text{bolt in world}} = M_{\text{world}}\,M_{\text{car}}\,M_{\text{wheel}}\,M_{\text{bolt}}.
$$

When the car moves, only $M_{\text{car}}$ needs to be updated and every child part follows automatically. Without homogeneous coordinates, this clean hierarchical organization could not be done purely by matrix multiplication.

## 6. Exercises and Extensions

### Tier 1: Computational
**Problem 1.1.** Write the $3 \times 3$ homogeneous matrix for translation by $t = (-4, 5)$, and compute its action on the point $p = (2, 1)$ and the direction vector $v = (2, 1, 0)^T$.

<details markdown="1">
<summary>Answer</summary>

$$T(-4, 5) = \begin{bmatrix} 1 & 0 & -4 \\ 0 & 1 & 5 \\ 0 & 0 & 1 \end{bmatrix}.$$
The point $(2, 1, 1)^T$ maps to $(-2, 6, 1)^T$, i.e., $(-2, 6)$. The direction vector $(2, 1, 0)^T$ stays $(2, 1, 0)^T$.

</details>

### Tier 2: Conceptual
**Problem 2.1.** A point in homogeneous coordinates is given as $(6, -9, 3)^T$. What point in $\mathbb{R}^2$ does it represent? If we multiply all three entries by $-2$ to get $(-12, 18, -6)^T$, does the represented point in $\mathbb{R}^2$ change?

<details markdown="1">
<summary>Answer</summary>

Dividing by $W = 3$ gives $(6/3, -9/3) = (2, -3)$. Scaling by $-2$ gives $(-12/(-6), 18/(-6)) = (2, -3)$ — unchanged. Any nonzero scalar multiple of $(X, Y, W)$ represents the same point in $\mathbb{R}^2$.

</details>

### Tier 3: Analytical & Proofs
**Problem 3.1.** Prove that every affine matrix $A = \begin{bmatrix} M & t \\ 0^T & 1 \end{bmatrix}$ with invertible $M$ is invertible, with inverse $\begin{bmatrix} M^{-1} & -M^{-1}t \\ 0^T & 1 \end{bmatrix}$.

<details markdown="1">
<summary>Answer</summary>

Multiplying directly:
$$\begin{bmatrix} M & t \\ 0^T & 1 \end{bmatrix}\begin{bmatrix} M^{-1} & -M^{-1}t \\ 0^T & 1 \end{bmatrix} = \begin{bmatrix} MM^{-1} & -MM^{-1}t + t \\ 0^T & 1 \end{bmatrix} = \begin{bmatrix} I & 0 \\ 0^T & 1 \end{bmatrix} = I_3.$$
Multiplying in the reverse order also yields $I_3$, proving the formula gives $A^{-1}$.

</details>

### Tier 4: Comparative & Critical Thinking
**Problem 4.1.** A student wants to scale a figure by $3$ about the center $c = (1, 2)$ and writes $S(3, 3)T(-1, -2)$ (forgetting the leftmost $T(1, 2)$). Explain the geometric error of this matrix on the center $c$ itself.

<details markdown="1">
<summary>Answer</summary>

Without the outer $T(1, 2)$, the center $c = (1, 2)$ is shifted to $(0, 0)$ by $T(-1, -2)$ and then fixed at $(0, 0)$ by $S(3, 3)$ instead of returning to $(1, 2)$. Thus the figure is scaled about the origin after shifting, rather than keeping $c$ fixed.

</details>

### Tier 5: Exploratory
**Problem 5.1.** Try representing a **1D perspective projection** from the $(x, z)$ plane onto the line $z = 1$ using a $2 \times 2$ matrix on homogeneous coordinates $(x, z)^T$ followed by division by the second entry. What happens to points with $z = 0$?

---

**Additional Practice.** The exercises below reinforce building homogeneous matrices, finding inverses, and composing affine transformations.

**Exercise 1.** Write the $3 \times 3$ matrix of the **clockwise** $90^\circ$ rotation about $(2, 1)$, and check the image of $(3, 1)$.

<details>
<summary>Answer</summary>

$T(2, 1)R(-90^\circ)T(-2, -1) = \begin{bmatrix} 0 & 1 & 1 \\ -1 & 0 & 3 \\ 0 & 0 & 1 \end{bmatrix}$. $(3, 1) \mapsto (1 + 1, -3 + 3) = (2, 0)$: the point to the right of the center moves below it.

</details>

**Exercise 2.** Write the matrix of scaling by $2$ about the point $(1, 1)$ (so $(1, 1)$ stays fixed).

<details>
<summary>Answer</summary>

$T(1, 1)S(2, 2)T(-1, -1) = \begin{bmatrix} 2 & 0 & -1 \\ 0 & 2 & -1 \\ 0 & 0 & 1 \end{bmatrix}$. Check: $(1, 1) \mapsto (1, 1)$, $(2, 1) \mapsto (3, 1)$.

</details>

**Exercise 3.** Find the inverse of $\begin{bmatrix} M & t \\ 0^T & 1 \end{bmatrix}$ when $M$ is invertible.

<details>
<summary>Answer</summary>

$\begin{bmatrix} M^{-1} & -M^{-1}t \\ 0^T & 1 \end{bmatrix}$: from $y = Mx + t$ we get $x = M^{-1}y - M^{-1}t$. For a rotation $M$, $M^{-1} = M^T$.

</details>

**Exercise 4.** Prove that the product of two affine matrices $\begin{bmatrix} M_1 & t_1 \\ 0^T & 1 \end{bmatrix}\begin{bmatrix} M_2 & t_2 \\ 0^T & 1 \end{bmatrix}$ is affine, and write it out.

<details>
<summary>Answer</summary>

Block multiplication: $\begin{bmatrix} M_1M_2 & M_1t_2 + t_1 \\ 0^T & 1 \end{bmatrix}$. The last row is still $(0, 0, 1)$, so the product is affine.

</details>

**Exercise 5.** Write the $3 \times 3$ homogeneous matrix for translating by $(3, -2)$ followed by rotating $90^\circ$ counterclockwise about the origin. Find the image of $(1, 4)$ under this composition.

<details markdown="1">
<summary>Answer</summary>

Translation goes on the right and rotation on the left:
$$M = R(90^\circ)T(3, -2) = \begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 & 3 \\ 0 & 1 & -2 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} 0 & -1 & 2 \\ 1 & 0 & 3 \\ 0 & 0 & 1 \end{bmatrix}.$$
Applying this to $(1, 4, 1)^T$ gives $(-2, 4, 1)^T$, i.e., the point $(-2, 4)$.

</details>

**Exercise 6.** Write the $3 \times 3$ homogeneous matrix for reflecting across the line $y = x + 1$ (translate by $(0, -1)$, reflect across $y = x$, translate back by $(0, 1)$), and test it on $(0, 1)$ and $(1, 0)$.

<details markdown="1">
<summary>Answer</summary>

$$M = T(0, 1)\begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}T(0, -1) = \begin{bmatrix} 0 & 1 & -1 \\ 1 & 0 & 1 \\ 0 & 0 & 1 \end{bmatrix}.$$
Check: $(0, 1) \mapsto (0, 1)$ (on the mirror line), and $(1, 0) \mapsto (-1, 2)$.

</details>

**Exercise 7.** Find the $3 \times 3$ affine matrix that maps the unit square $[0, 1]^2$ (vertices $(0, 0), (1, 0), (0, 1), (1, 1)$) to the parallelogram with vertices $(1, 2)$, $(3, 2)$, $(2, 5)$, $(4, 5)$.

<details markdown="1">
<summary>Answer</summary>

$(0, 0) \mapsto (1, 2)$ gives $t = (1, 2)^T$. The two edges from $(1, 2)$ are $(3, 2) - (1, 2) = (2, 0)^T$ and $(2, 5) - (1, 2) = (1, 3)^T$, which form the columns of $M$. Thus the matrix is
$$\begin{bmatrix} 2 & 1 & 1 \\ 0 & 3 & 2 \\ 0 & 0 & 1 \end{bmatrix}.$$
Check: $(1, 1) \mapsto (2+1+1,\, 0+3+2) = (4, 5)$.

</details>

**Exercise 8.** Consider the $2$D shear $S_k = \begin{bmatrix} 1 & k & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$ and translation $T(a, b)$. When does $S_k T(a, b) = T(a, b) S_k$?

<details markdown="1">
<summary>Answer</summary>

$S_k T(a, b) = \begin{bmatrix} 1 & k & a + kb \\ 0 & 1 & b \\ 0 & 0 & 1 \end{bmatrix}$, whereas $T(a, b) S_k = \begin{bmatrix} 1 & k & a \\ 0 & 1 & b \\ 0 & 0 & 1 \end{bmatrix}$. They are equal if and only if $kb = 0$, i.e., $k = 0$ (no shear) or $b = 0$ (translation parallel to the shear direction).

</details>

**Exercise 9.** In homogeneous coordinates, contrast how an affine matrix $\begin{bmatrix} M & t \\ 0^T & 1 \end{bmatrix}$ acts on a **point** $p = (x, y, 1)^T$ versus a **direction vector** $v = (dx, dy, 0)^T$. Verify that the difference of two points $p_2 - p_1$ transforms as a direction vector.

<details markdown="1">
<summary>Answer</summary>

A point $p$ maps to $(Mx + t, 1)^T$ (translated by $t$), while a direction vector $v$ maps to $(Mv, 0)^T$ (unaffected by $t$). For two points $p_1, p_2$, $p_2 - p_1 = (x_2 - x_1, y_2 - y_1, 0)^T$ has third coordinate $0$, and $(Mx_2 + t) - (Mx_1 + t) = M(x_2 - x_1)$, independent of $t$.

</details>

**Exercise 10 (advanced).** Find the fixed point $c$ of the $2$D affine transformation $y = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}x + \begin{bmatrix} 2 \\ 4 \end{bmatrix}$, and rewrite the transformation as a rotation around $c$.

<details markdown="1">
<summary>Answer</summary>

Solving $c = Mc + t \iff (I - M)c = t$:
$$\begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix}c = \begin{bmatrix} 2 \\ 4 \end{bmatrix} \implies c = \begin{bmatrix} -1 \\ 3 \end{bmatrix}.$$
Hence $y - c = M(x - c)$, which is a $90^\circ$ counterclockwise rotation around $c = (-1, 3)$, i.e., $T(-1, 3)R(90^\circ)T(1, -3)$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Point $(x, y) \leftrightarrow (x, y, 1)$; direction vector $\leftrightarrow (x, y, 0)$.
- Translation $T(t) = \begin{bmatrix} I & t \\ 0^T & 1 \end{bmatrix}$ is a linear shear in 3D; the affine map $x \mapsto Mx + t$ is $\begin{bmatrix} M & t \\ 0^T & 1 \end{bmatrix}$.
- Composition is matrix multiplication, with the first transformation on the right; rotation about $c$ is $T(c)RT(-c)$.
- Translations and rotations do not commute.
</div>
