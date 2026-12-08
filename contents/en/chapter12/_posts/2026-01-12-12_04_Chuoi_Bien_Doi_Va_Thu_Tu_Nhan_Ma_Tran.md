---
layout: post
title: "Transformation Chains and the Order of Matrix Products"
chapter: '12'
order: 4
lang: en
categories:
- chapter12
lesson_type: required
excerpt: "Chain model, view and projection matrices as P·V·M in the right order; the view matrix is the inverse of the camera pose; column versus row vector conventions; transforming normals."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- order the model matrix as $M = TRS$ and the chain $PVM$ from object coordinates to the screen;
- build the view matrix $V$ as the inverse of the camera pose, using $(AB)^{-1} = B^{-1}A^{-1}$;
- switch between the column-vector and row-vector conventions, and transform normals with $(M^{-1})^T$.

</div>

## A motivating example

A programmer wants to scale a chair by $2$, rotate it $90^\circ$ about the vertical axis, and place it at $(3, 0, 0)$ in a room. Writing `M = S * R * T` makes the chair float in a strange place, twice as far away as intended. The bug is not in any single matrix but in the **order of multiplication**. This is the most common bug in graphics programming.

## The model matrix: $M = TRS$

With the **column-vector** convention ($p' = Mp$), the transformation applied first goes on the right. The standard order for an object is: scale about the object's origin, then rotate about the object's origin, then move it to its place in the world:

$$
M = T\,R\,S.
$$

<div class="textbook-example" markdown="1">
**Example 1.** $S = $ scaling by $2$, $R = R_z(90^\circ)$, $T = $ translation by $(3, 0, 0)$, applied to the object point $p = (1, 0, 0)$.

- Correct, $TRSp$: $S$ gives $(2, 0, 0)$, $R$ gives $(0, 2, 0)$, $T$ gives $(3, 2, 0)$.
- Wrong, $SRTp$: $T$ gives $(4, 0, 0)$, $R$ gives $(0, 4, 0)$, $S$ gives $(0, 8, 0)$: the position itself gets scaled and rotated.

The $4 \times 4$ matrix of $TRS$:

$$
M = \begin{bmatrix} 0 & -2 & 0 & 3 \\ 2 & 0 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}.
$$

The upper-left $3 \times 3$ block is $RS$; the last column is the object's position.
</div>

## The model–view–projection chain

The path of a vertex from the object's data to the screen:

$$
p_{\text{screen}} \sim P\,V\,M\,p_{\text{object}}.
$$

- $M$ (model): object coordinates $\to$ world coordinates.
- $V$ (view): world coordinates $\to$ camera coordinates (camera at the origin, looking along the conventional axis).
- $P$ (projection): camera coordinates $\to$ image coordinates, followed by the perspective divide (Lesson 12-03).

Reading right to left follows the order of execution. The GPU precomputes the product $PVM$ once per object and multiplies it with millions of vertices.

## The view matrix is the inverse of the camera pose

If the camera is placed in the world by a rotation $R_c$ and then moved to position $c$, so its pose is $C = T(c)R_c$, the view matrix must "undo" that placement:

$$
V = C^{-1} = (T(c)R_c)^{-1} = R_c^{-1}T(c)^{-1} = R_c^T\,T(-c).
$$

The order reverses by the rule $(AB)^{-1} = B^{-1}A^{-1}$ (Lesson 03-04): first move the world so the camera sits at the origin, then rotate back.

<div class="textbook-example" markdown="1">
**Example 2.** A camera at $c = (0, 0, -5)$ with no rotation ($R_c = I$), looking along the positive $z$ axis. Then $V = T(0, 0, 5)$. The world point $(3, 2, 0)$ from Example 1 has camera coordinates $(3, 2, 5)$ and, with focal length $f = 1$, projects to $(0.6, 0.4)$ on the screen.
</div>

## Column vectors or row vectors

Some libraries (old DirectX, much older literature) write points as **row vectors** multiplied on the right: $p'^T = p^TM^T$. Transposing both sides of $p' = TRSp$:

$$
p'^T = p^T\,S^T\,R^T\,T^T.
$$

The reading order becomes left to right in order of execution, and every matrix is transposed (the translation sits in the last row instead of the last column). Both conventions give the same geometry; bugs come from mixing them. One more trap: OpenGL stores matrices in column-major order in memory, so an array of 16 numbers can look transposed when printed.

## Transforming normals

Surface normals (used for lighting) do **not** transform like points when $M$ contains non-uniform scaling.

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If tangent vectors transform by $A$ (the invertible $3 \times 3$ block of $M$), then normals must transform by $(A^{-1})^T$ to stay perpendicular.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $n^Tt = 0$ for every tangent $t$, then with $n' = (A^{-1})^Tn$ and $t' = At$: $n'^Tt' = n^TA^{-1}At = n^Tt = 0$.
</div>

Example: with $A = \operatorname{diag}(2, 1, 1)$, the plane $x + y = 0$ has normal $n = (1, 1, 0)$ and tangent $t = (1, -1, 0)$. After the transformation, $t' = (2, -1, 0)$. Transforming the normal "like a point" gives $An = (2, 1, 0)$ and $(2, 1, 0) \cdot (2, -1, 0) = 3 \neq 0$: wrong. But $(A^{-1})^Tn = (\tfrac12, 1, 0)$ gives the dot product $1 - 1 = 0$. For a rotation, $(R^{-1})^T = R$, so there is no difference.

## Application: the vertex shader

In every 3D engine (Unity, Unreal, three.js), the program that runs on the GPU for each vertex (the vertex shader) is essentially two lines: `gl_Position = P * V * M * vec4(pos, 1.0);` and `normal = normalMatrix * n;`, where `normalMatrix` is $((VM)_{3 \times 3}^{-1})^T$. All of Chapter 12 lives in those two lines.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter12/dong_nhat_2d.html?mode=order&lang=en" title="Interactive: T·R differs from R·T" description="The same rotation and translation in two orders give two different results." height="640px" %}

## Exercises

**Exercise 1.** Write the $3 \times 3$ matrix (2D, homogeneous coordinates) of the chain: scale by $3$, rotate $90^\circ$, move to $(1, 2)$. What is the image of $(1, 1)$?

<details>
<summary>Answer</summary>

$TRS = \begin{bmatrix} 0 & -3 & 1 \\ 3 & 0 & 2 \\ 0 & 0 & 1 \end{bmatrix}$. $(1, 1) \mapsto (-3 + 1, 3 + 2) = (-2, 5)$.

</details>

**Exercise 2.** A camera is placed by $R_c = R_y(180^\circ)$ and then moved to $c = (0, 0, 5)$ (standing at $z = 5$ looking toward the origin). Write $V$ and compute the camera coordinates of the world origin.

<details>
<summary>Answer</summary>

$V = R_c^TT(-c) = R_y(180^\circ)T(0, 0, -5)$ (since $R_y(180^\circ)^T = R_y(180^\circ)$). The origin: $T(0, 0, -5)$ gives $(0, 0, -5)$, then $R_y(180^\circ)$ gives $(0, 0, 5)$: the origin is $5$ units in front of the camera along its viewing axis.

</details>

**Exercise 3.** In the row-vector convention, rewrite $p' = PVMp$.

<details>
<summary>Answer</summary>

$p'^T = p^TM^TV^TP^T$: read left to right in order of execution.

</details>

**Exercise 4.** For $A = \operatorname{diag}(1, 3, 1)$, compute the transformed normal of the plane with normal $n = (0, 1, 1)$, and check it against the tangent $t = (0, 1, -1)$.

<details>
<summary>Answer</summary>

$n' = (A^{-1})^Tn = (0, \tfrac13, 1)$, $t' = At = (0, 3, -1)$, and $n' \cdot t' = 1 - 1 = 0$.

</details>

## Chapter 12 Problem Set (10 Problems)

1. Write the $3\times 3$ 2D homogeneous translation matrix for $(\Delta x, \Delta y) = (4, -3)$.
2. Rotate $(1, 0)$ by $90^\circ$ about the origin, then translate by $(2, 1)$.
3. Reverse the order in Problem 2 and compare results.
4. Express a rotation by $\theta$ about an arbitrary pivot $(c_x, c_y)$ as a product of three $3\times 3$ matrices.
5. Write the $4\times 4$ rotation matrix about the $z$-axis by angle $\theta$.
6. Apply $T(0, 0, -5) R_y(\pi/2)$ to $(1, 0, 0, 1)^T$.
7. Write a $4\times 4$ perspective projection matrix before homogeneous division.
8. Verify $R_z(\alpha) R_z(\beta) = R_z(\alpha + \beta)$.
9. Why do direction vectors use homogeneous coordinate $w = 0$ instead of $w = 1$?
10. Find the inverse of $T(a, b, c)$.

<details markdown="1">
<summary>Answers & Hints (Chapter 12)</summary>

1. $\begin{pmatrix} 1 & 0 & 4 \\ 0 & 1 & -3 \\ 0 & 0 & 1 \end{pmatrix}$.
2. $(2, 2)$.
3. $(-1, 3)$.
4. $T(c_x, c_y) R(\theta) T(-c_x, -c_y)$.
5. Block diagonal with $R_2(\theta)$ and $I_2$.
6. $(0, 0, -6, 1)^T$.
7. Put $1/d$ in the $(4, 3)$ entry so $w = z/d$.
8. Angle addition identities.
9. So translations leave direction vectors unchanged.
10. $T(-a, -b, -c)$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Column vectors: the first transformation goes on the right; the model matrix is $M = TRS$.
- The chain to the screen: $p \sim PVMp_{\text{object}}$.
- The view matrix is $V = (T(c)R_c)^{-1} = R_c^TT(-c)$.
- Row vectors: $p'^T = p^TM^TV^TP^T$, with every matrix transposed.
- Normals transform by $(A^{-1})^T$.
</div>
