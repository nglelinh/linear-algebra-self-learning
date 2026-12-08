---
layout: post
title: "2×2 and 3×3 determinants as area and volume"
chapter: '04'
order: 1
lang: en
categories:
- chapter04
lesson_type: required
excerpt: "det A is the signed area (volume) scaling factor of x ↦ Ax; the 2×2 and 3×3 formulas and the scalar triple product."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- compute $2 \times 2$ and $3 \times 3$ determinants;
- explain $\lvert \det A \rvert$ as the area of the parallelogram (volume of the parallelepiped) spanned by the columns of $A$;
- explain the sign of the determinant through orientation: whether the shape is flipped;
- use determinants to find the area of a triangle and to test whether three vectors are coplanar.

</div>

## A motivating example

The matrix $A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$ sends the unit square (sides $e_1, e_2$) to the parallelogram with sides equal to the columns $(3, 1)$ and $(1, 2)$. What is its area?

Draw the $4 \times 3$ rectangle around it (vertices $(0,0)$, $(3,1)$, $(4,3)$, $(1,2)$). The leftover pieces are two $3 \times 1$ right triangles, two $1 \times 2$ right triangles and two $1 \times 1$ corner squares: $3 + 2 + 2 = 7$ in total. The parallelogram has area $12 - 7 = 5$. The number $3 \cdot 2 - 1 \cdot 1 = 5$ is exactly the determinant of $A$. Since every small square of the grid goes to a parallelogram of the same shape, $A$ multiplies the area of *every* region by 5.

## The 2×2 determinant

<div class="textbook-definition" markdown="1">
**Definition 1 (2×2 determinant).** For $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$,

$$
\det A = \begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc .
$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Area).** The parallelogram spanned by the columns $u = (a, c)$ and $v = (b, d)$ of $A$ has area $\lvert \det A \rvert$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Area is base times height: $\lVert u \rVert \cdot \lVert v \rVert \sin\theta$, where $\theta$ is the angle between $u$ and $v$. Square it and use $\sin^2\theta = 1 - \cos^2\theta$ with $u \cdot v = \lVert u \rVert \lVert v \rVert \cos\theta$:

$$
S^2 = \lVert u \rVert^2 \lVert v \rVert^2 - (u \cdot v)^2 = (a^2 + c^2)(b^2 + d^2) - (ab + cd)^2 .
$$

Expanding, the terms $a^2b^2$ and $c^2d^2$ cancel, leaving $a^2 d^2 + b^2 c^2 - 2abcd = (ad - bc)^2$. So $S = \lvert ad - bc \rvert$.
</div>

### The sign of the determinant

The sign records *orientation*. If turning from $u$ to $v$ through the angle less than $180^\circ$ is counterclockwise (as from $e_1$ to $e_2$), then $\det A > 0$: the map keeps orientation. If it is clockwise, $\det A < 0$: the picture is flipped like a mirror image. Swapping the two columns changes the sign: $\begin{vmatrix} 1 & 3 \\ 2 & 1 \end{vmatrix} = -5$.

When $\det A = 0$ the columns are parallel, the parallelogram collapses to a segment, and $A$ squashes the whole plane onto a line. This matches Lesson 3.3: $A$ is invertible exactly when $\det A \ne 0$.

## The 3×3 determinant

<div class="textbook-definition" markdown="1">
**Definition 2 (3×3 determinant).** For a $3 \times 3$ matrix $A = [a_{ij}]$,

$$
\det A = a_{11}(a_{22}a_{33} - a_{23}a_{32}) - a_{12}(a_{21}a_{33} - a_{23}a_{31}) + a_{13}(a_{21}a_{32} - a_{22}a_{31}) .
$$
</div>

Expanded, this has six terms: three products along "down" diagonals with a plus sign and three along "up" diagonals with a minus sign (the rule of Sarrus). Sarrus' rule only works for $3 \times 3$; Lesson 4.3 gives the general method.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Volume and the triple product).** Let $u, v, w$ be the columns of $A$. Then

$$
\det A = u \cdot (v \times w),
$$

and $\lvert \det A \rvert$ is the volume of the parallelepiped spanned by $u, v, w$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Write $v \times w$ by Definition 4 of Lesson 1.3 and dot it with $u = (a_{11}, a_{21}, a_{31})$; comparing with the expansion of $\det A$ (regrouped by the first column) shows the two expressions agree. For the volume: the base is the parallelogram spanned by $v, w$, with area $\lVert v \times w \rVert$ (taken as known here; we meet it again in Lesson 4.5). The vector $v \times w$ is perpendicular to the base, so the height is the length of the projection of $u$ onto that direction, namely $\lvert u \cdot (v \times w) \rvert / \lVert v \times w \rVert$. Base times height gives $\lvert u \cdot (v \times w) \rvert$.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** $B = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 3 \\ 2 & 0 & 1 \end{bmatrix}$:

$$
\det B = 1(1 \cdot 1 - 3 \cdot 0) - 2(0 \cdot 1 - 3 \cdot 2) + 0 = 1 + 12 = 13 .
$$

The map $x \mapsto Bx$ sends the unit cube to a parallelepiped of volume 13 and keeps orientation.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (coplanar vectors).** The vectors $(1, 2, 3)$, $(4, 5, 6)$, $(7, 8, 9)$ from Lesson 1.5 give

$$
\begin{vmatrix} 1 & 4 & 7 \\ 2 & 5 & 8 \\ 3 & 6 & 9 \end{vmatrix} = 1(45 - 48) - 4(18 - 24) + 7(12 - 15) = -3 + 24 - 21 = 0 .
$$

The box is flat, with volume 0: the three vectors lie in one plane through the origin, so they are linearly dependent.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (area of a triangle).** Take the triangle with vertices $P = (1, 1)$, $Q = (4, 2)$, $R = (2, 5)$. The edges from $P$ are $Q - P = (3, 1)$ and $R - P = (1, 4)$. The triangle is half a parallelogram, so

$$
S = \tfrac12 \left\lvert \begin{vmatrix} 3 & 1 \\ 1 & 4 \end{vmatrix} \right\rvert = \tfrac12 \cdot 11 = 5.5 .
$$

The determinant is positive, so going $P \to Q \to R$ is counterclockwise.
</div>

## Application: polygon areas and orientation tests in graphics

Cutting a polygon into triangles that share a vertex $P$ and adding their signed areas gives the *shoelace formula*, which computes a polygon's area from the coordinates of its vertices. Mapping software uses it to compute land-parcel areas.

The sign of a $2 \times 2$ determinant is the basic test in computational geometry: is the point $R$ to the left or to the right of the path $P \to Q$? Convex hull algorithms, segment-intersection tests and back-face culling in 3D graphics (dropping faces that point away from the camera) all rely on this sign.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=det&lang=en" title="Interactive: the determinant scales area" description="Drag the columns of A: the unit square becomes a parallelogram of area ∣det A∣; the letter F flips when det A < 0." height="640px" %}

### Short video: The determinant is the area scaling factor

{% include reel.html src="determinant-area.mp4" caption="The unit square becomes the parallelogram spanned by the two columns, and its signed area is det. Collinear columns give det = 0; swapping the columns flips the shape and the sign. Silent version; on-screen text in Vietnamese." %}

## Exercises

**Exercise 1 (basic).** Compute $\begin{vmatrix} 2 & -3 \\ 4 & 5 \end{vmatrix}$ and $\begin{vmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 10 \end{vmatrix}$.

<details>
<summary>Answer</summary>

$10 + 12 = 22$. The $3 \times 3$ determinant is $1(50 - 48) - 2(40 - 42) + 3(32 - 35) = 2 + 4 - 9 = -3$.

</details>

**Exercise 2 (basic).** Find the area of the triangle with vertices $(0, 0)$, $(5, 1)$, $(2, 4)$.

<details>
<summary>Answer</summary>

$\tfrac12 \lvert 5 \cdot 4 - 1 \cdot 2 \rvert = 9$.

</details>

**Exercise 3 (applied).** Find $t$ such that $(1, 1, 0)$, $(1, 0, 1)$, $(0, 1, t)$ are coplanar. Compare with Example 3 of Lesson 1.5.

<details>
<summary>Answer</summary>

The determinant is $-1 - t$, which is 0 when $t = -1$, matching Lesson 1.5.

</details>

**Exercise 4 (applied).** What are the determinants of the rotation by $\theta$ and of the reflection in the $x$-axis? Explain geometrically.

<details>
<summary>Answer</summary>

Rotation: $\cos^2\theta + \sin^2\theta = 1$, keeping area and orientation. Reflection $\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$: $-1$, keeping area but flipping the picture.

</details>

**Exercise 5 (advanced).** Prove that $(x_1, y_1)$, $(x_2, y_2)$, $(x_3, y_3)$ are collinear if and only if $\begin{vmatrix} 1 & x_1 & y_1 \\ 1 & x_2 & y_2 \\ 1 & x_3 & y_3 \end{vmatrix} = 0$.

<details>
<summary>Answer</summary>

Expanding (or subtracting row 1 from the other rows) gives $(x_2 - x_1)(y_3 - y_1) - (x_3 - x_1)(y_2 - y_1)$, twice the signed area of the triangle. The triangle is degenerate exactly when the points are collinear.

</details>

**Exercise 6 (basic).** Compute $\begin{vmatrix} 3 & 5 \\ -2 & 4 \end{vmatrix}$ and $\begin{vmatrix} 2 & 1 & 0 \\ -1 & 3 & 2 \\ 4 & 0 & 1 \end{vmatrix}$.

<details markdown="1">
<summary>Answer & Hint</summary>

- $\begin{vmatrix} 3 & 5 \\ -2 & 4 \end{vmatrix} = 12 - (-10) = 22$.
- $\begin{vmatrix} 2 & 1 & 0 \\ -1 & 3 & 2 \\ 4 & 0 & 1 \end{vmatrix} = 2(3) - 1(-1 - 8) + 0 = 15$.

</details>

**Exercise 7 (basic).** Find the area of the parallelogram spanned by $u = (3, 1)$ and $v = (-1, 4)$ in $\mathbb{R}^2$.

<details markdown="1">
<summary>Answer & Hint</summary>

Area is $\lvert \det([u\ v]) \rvert = \left\lvert \begin{vmatrix} 3 & -1 \\ 1 & 4 \end{vmatrix} \right\rvert = \lvert 12 - (-1) \rvert = 13$.

</details>

**Exercise 8 (applied).** Find the volume of the parallelepiped spanned by $u = (1, 2, 0)$, $v = (0, 1, 3)$, $w = (2, 0, 1)$ in $\mathbb{R}^3$. Is $(u, v, w)$ right-handed or left-handed?

<details markdown="1">
<summary>Answer & Hint</summary>

$$\det \begin{bmatrix} 1 & 0 & 2 \\ 2 & 1 & 0 \\ 0 & 3 & 1 \end{bmatrix} = 1(1) + 2(6) = 13.$$
The volume is $13$, and since $\det > 0$, $(u, v, w)$ is right-handed.

</details>

**Exercise 9 (applied).** Compute the area of the quadrilateral $ABCD$ with vertices in counterclockwise order: $A(0, 0)$, $B(4, 0)$, $C(3, 3)$, $D(1, 2)$.

<details markdown="1">
<summary>Answer & Hint</summary>

Split into triangles $ABC$ and $ACD$:
- $\text{Area}(\triangle ABC) = \tfrac12 \left\lvert \begin{vmatrix} 4 & 3 \\ 0 & 3 \end{vmatrix} \right\rvert = 6$.
- $\text{Area}(\triangle ACD) = \tfrac12 \left\lvert \begin{vmatrix} 3 & 1 \\ 3 & 2 \end{vmatrix} \right\rvert = 1.5$.
Total area is $6 + 1.5 = 7.5$.

</details>

**Exercise 10 (applied).** In 2D graphics, to test whether $P = (x, y)$ lies to the left or right of the directed segment from $A(1, 1)$ to $B(4, 3)$, we check the sign of $\det([B - A\ \ P - A])$. Which side is $P = (2, 3)$ on?

<details markdown="1">
<summary>Answer & Hint</summary>

$B - A = (3, 2)$ and $P - A = (1, 2)$, so $\begin{vmatrix} 3 & 1 \\ 2 & 2 \end{vmatrix} = 4 > 0$. Since it is positive, $P$ lies to the **left** of the directed ray $AB$.

</details>

**Exercise 11 (advanced).** A $2 \times 2$ linear transformation $A$ has $\det A = -3$. What is the new area of a polygon of area $10$ under $x \mapsto Ax$, and how does its orientation change?

<details markdown="1">
<summary>Answer & Hint</summary>

Area scales by $\lvert \det A \rvert = 3$, giving $10 \times 3 = 30$. Because $\det A < 0$, orientation is reversed (counterclockwise vertices become clockwise).

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\det \begin{bmatrix} a & b \\ c & d \end{bmatrix} = ad - bc$; the $3 \times 3$ formula has six terms, and $\det[u\ v\ w] = u \cdot (v \times w)$.
- $\lvert \det A \rvert$ is the area (volume) spanned by the columns, and the area scaling factor of $x \mapsto Ax$.
- The sign tells whether the map keeps or flips orientation; $\det A = 0$ when the columns are linearly dependent.
</div>
