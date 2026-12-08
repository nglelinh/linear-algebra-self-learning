---
layout: post
title: "Geometric transformations in ℝ² and ℝ³"
chapter: '06'
order: 6
lang: en
categories:
- chapter06
lesson_type: required
excerpt: "Matrices of rotations, reflections, scalings, shears and projections in the plane and in space; homogeneous coordinates for translations."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- write the matrices of rotations, reflections in a line, scalings, shears and projections in $\mathbb{R}^2$;
- write the matrices of rotations about coordinate axes and of projection and reflection in a plane in $\mathbb{R}^3$;
- recognise the type of transformation from its determinant and from $A^2$;
- use homogeneous coordinates to represent translations by matrices.

</div>

## A motivating example

In Lesson 6.2, "rotate by $60^\circ$ then reflect in $y = x$" had matrix $\begin{bmatrix} \sqrt3/2 & 1/2 \\ 1/2 & -\sqrt3/2 \end{bmatrix}$ with determinant $-1$. It keeps lengths and flips the picture. Is it a reflection in some line? This lesson gives the general formula for reflection in the line at angle $\theta$ to the $x$-axis, and we will see that the answer is yes, with $\theta = 15^\circ$.

## In the plane

Each matrix below is found by asking where $e_1$ and $e_2$ go (Lesson 6.2).

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Basic transformations of $\mathbb{R}^2$).**

1. Rotation by $\theta$:

   $$
   R_\theta = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}, \qquad \det R_\theta = 1
   $$

2. Reflection in the line through the origin at angle $\theta$ to the $x$-axis:

   $$
   H_\theta = \begin{bmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{bmatrix}, \qquad \det H_\theta = -1
   $$

3. Scaling along the axes:

   $$
   \begin{bmatrix} a & 0 \\ 0 & b \end{bmatrix}, \qquad \det = ab
   $$

4. Horizontal shear by $k$:

   $$
   \begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}, \qquad \det = 1
   $$

5. Orthogonal projection onto the line along a unit vector $u$:

   $$
   uu^T, \qquad \det = 0
   $$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Rotation: $e_1 \mapsto (\cos\theta, \sin\theta)$ and $e_2$ goes to the next perpendicular vector $(-\sin\theta, \cos\theta)$. Projection: the projection of $x$ onto the direction $u$ is $(u \cdot x) u = u(u^T x) = (uu^T) x$ (Lesson 1.2). Reflection: the mirror point is $x' = 2p - x$ with $p = uu^T x$ the projection, so $H = 2uu^T - I$. With $u = (\cos\theta, \sin\theta)$:

$$
2uu^T - I = \begin{bmatrix} 2\cos^2\theta - 1 & 2\sin\theta\cos\theta \\ 2\sin\theta\cos\theta & 2\sin^2\theta - 1 \end{bmatrix} = \begin{bmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{bmatrix} .
$$

Scaling and shear: read off the images of $e_1, e_2$.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** Answering the motivating example: we need $\cos 2\theta = \tfrac{\sqrt3}{2}$, $\sin 2\theta = \tfrac12$, i.e. $2\theta = 30^\circ$. So "rotate by $60^\circ$ then reflect in $y = x$" is reflection in the line at $15^\circ$ to the $x$-axis. More generally, $H_\beta H_\alpha = R_{2(\beta - \alpha)}$: two reflections give a rotation (Exercise 4), and $H_\beta R_\alpha$ is again a reflection.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** Projection onto the line $y = 2x$: $u = \tfrac{1}{\sqrt5}(1, 2)$, $uu^T = \tfrac15 \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$, matching Example 2 of Lesson 6.5. Reflection: $2uu^T - I = \tfrac15 \begin{bmatrix} -3 & 4 \\ 4 & 3 \end{bmatrix}$, matching Example 3 of Lesson 6.5. The two methods (formula and change of basis) agree.
</div>

Quick recognition: a projection has $A^2 = A$ (projecting twice is projecting once); a reflection has $A^2 = I$; rotations and reflections have $A^TA = I$ (they keep lengths), told apart by the sign of the determinant.

## In space

<div class="textbook-example" markdown="1">
**Example 3 (rotation about the $z$-axis).** Rotation by $\theta$ about the $z$-axis fixes $e_3$ and rotates the $xy$-plane:

$$
R_z(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix} .
$$

Rotations about the $x$- or $y$-axis are written the same way, with the $2 \times 2$ block in the other two coordinates.
</div>

For a plane through the origin with unit normal $n$, the part of $x$ along $n$ is $(nn^T)x$. Removing it gives the projection onto the plane, $I - nn^T$; removing it twice gives the reflection, $I - 2nn^T$.

<div class="textbook-example" markdown="1">
**Example 4.** For the plane $x + y + z = 0$, $n = \tfrac{1}{\sqrt3}(1, 1, 1)$ and $nn^T = \tfrac13 J$, where $J$ is the all-ones matrix:

$$
\text{Projection: } I - \tfrac13 J = \frac13 \begin{bmatrix} 2 & -1 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 2 \end{bmatrix}, \qquad \text{Reflection: } I - \tfrac23 J = \frac13 \begin{bmatrix} 1 & -2 & -2 \\ -2 & 1 & -2 \\ -2 & -2 & 1 \end{bmatrix} .
$$

Check: the projection sends $(1, 1, 1)$ to 0 and keeps $(1, -1, 0)$. Its rank is 2: the image is the plane, the kernel is the normal line.
</div>

## Application: homogeneous coordinates in graphics

A translation $x \mapsto x + t$ is not linear (Lesson 6.1), yet computer graphics needs it constantly. The trick: write the point $(x, y)$ as $(x, y, 1)$ in $\mathbb{R}^3$. Then

$$
\begin{bmatrix} 1 & 0 & t_1 \\ 0 & 1 & t_2 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = \begin{bmatrix} x + t_1 \\ y + t_2 \\ 1 \end{bmatrix} .
$$

Translating $(2, 5)$ by $(3, -1)$ gives $(5, 4)$. Now rotations, scalings and translations are all $3 \times 3$ matrices, composed by multiplication. In 3D one uses $4 \times 4$ matrices the same way; this is the basis of every graphics engine (Chapter 12).

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=map&lang=en" title="Interactive: geometric transformations" description="Pick a sample matrix and drag t from 0 to 1 to see rotation, reflection, shear, projection and scaling." height="660px" %}

### Short video: Rotation, reflection, shear, projection through the basis images

{% include reel.html src="basis-images-columns.mp4" caption="The geometric maps start at 0:30: a 30° rotation gives columns (cos 30°; sin 30°) and (−sin 30°; cos 30°), the reflection across y = x swaps e₁ and e₂, the shear sends e₂ to (1; 1), and the projection onto the x-axis squashes e₂ to 0. Silent version; on-screen text in Vietnamese." %}

## Exercises

**Exercise 1 (basic).** Write the matrix of rotating by $60^\circ$ then reflecting in $y = x$, and find its kernel and image.

<details>
<summary>Answer</summary>

$\begin{bmatrix} \sqrt3/2 & 1/2 \\ 1/2 & -\sqrt3/2 \end{bmatrix}$ (reflection in the line at $15^\circ$). Kernel $\{0\}$, image $\mathbb{R}^2$.

</details>

**Exercise 2 (basic).** Write the matrix of rotation by $90^\circ$ about the $x$-axis in $\mathbb{R}^3$ and find the image of $(1, 2, 3)$.

<details>
<summary>Answer</summary>

$\begin{bmatrix} 1 & 0 & 0 \\ 0 & 0 & -1 \\ 0 & 1 & 0 \end{bmatrix}$; image $(1, -3, 2)$.

</details>

**Exercise 3 (applied).** Find the matrix of orthogonal projection onto the plane $x + y + z = 0$ and check $A^2 = A$.

<details>
<summary>Answer</summary>

$\tfrac13 \begin{bmatrix} 2 & -1 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 2 \end{bmatrix}$ (Example 4). $(I - nn^T)^2 = I - 2nn^T + n(n^Tn)n^T = I - nn^T$ since $n^Tn = 1$.

</details>

**Exercise 4 (applied).** Prove $H_\beta H_\alpha = R_{2(\beta - \alpha)}$. Give a geometric example.

<details>
<summary>Answer</summary>

Multiply the matrices and use the addition formulas: the $(1, 1)$ entry is $\cos 2\beta \cos 2\alpha + \sin 2\beta \sin 2\alpha = \cos 2(\beta - \alpha)$, and similarly for the others. Reflecting in the $x$-axis and then in the line $y = x$ is rotation by $90^\circ$.

</details>

**Exercise 5 (programming).** Write a Python function returning the $3 \times 3$ homogeneous matrix of "rotate by $\theta$ about the point $c$" (translate $c$ to the origin, rotate, translate back). Check that $c$ stays fixed.

<details>
<summary>Answer</summary>

$M = T(c)\, R(\theta)\, T(-c)$, where $T(c)$ is the translation matrix. $M(c_1, c_2, 1) = (c_1, c_2, 1)$ because $T(-c)$ moves $c$ to the origin and the rotation fixes the origin.

</details>

## Chapter 6 Problem Set (10 Problems)

1. Verify $T(x, y) = (x + y, x - 2y, 3y)$ is linear and write its standard matrix.
2. Is $T(x, y) = (x + 1, 2y)$ linear? Why or why not?
3. Find $\ker(T)$ and $\text{im}(T)$ for $T(x, y, z) = (x, y, 0)$.
4. Write the matrix of a $90^\circ$ counterclockwise rotation in $\mathbb{R}^2$.
5. Write the matrix of reflection across the line $y = x$ in $\mathbb{R}^2$.
6. For $D(p) = p'$ on $\mathcal{P}_2$, write its matrix in $\{1, x, x^2\}$ and find $\ker(D), \text{im}(D)$.
7. Compute $P^{-1} A P$ for $A = \begin{pmatrix} 1 & 2 \\ 0 & 3 \end{pmatrix}$ and $P = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$.
8. Prove similar matrices have the same trace and determinant.
9. Write the horizontal shear matrix mapping $(1, 0) \mapsto (1, 0)$ and $(0, 1) \mapsto (k, 1)$.
10. If $T: V \to W$ is linear with $\dim V = \dim W < \infty$, prove $T$ is injective iff it is surjective.

<details markdown="1">
<summary>Answers & Hints (Chapter 6)</summary>

1. $\begin{pmatrix} 1 & 1 \\ 1 & -2 \\ 0 & 3 \end{pmatrix}$.
2. No, $T(0, 0) \ne (0, 0)$.
3. $\ker(T) = \text{span}\{(0,0,1)\}$, $\text{im}(T) = xy$-plane.
4. $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$.
5. $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$.
6. $\begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{pmatrix}$; $\ker = \text{constants}$, $\text{im} = \mathcal{P}_1$.
7. $\begin{pmatrix} 1 & 4 \\ 0 & 3 \end{pmatrix}$.
8. $\text{tr}(P^{-1}AP) = \text{tr}(A)$ by cyclic property of trace.
9. $\begin{pmatrix} 1 & k \\ 0 & 1 \end{pmatrix}$.
10. Immediate from Rank–Nullity.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\mathbb{R}^2$: rotation $R_\theta$ ($\det 1$), reflection $H_\theta = 2uu^T - I$ ($\det -1$), scaling, shear ($\det 1$), projection $uu^T$ ($\det 0$).
- $\mathbb{R}^3$: rotation about a coordinate axis is a $2 \times 2$ block plus a 1; projection and reflection in a plane: $I - nn^T$, $I - 2nn^T$.
- Projection: $A^2 = A$; reflection: $A^2 = I$; rotations and reflections keep lengths.
- Homogeneous coordinates turn translations into matrix multiplication.
</div>
