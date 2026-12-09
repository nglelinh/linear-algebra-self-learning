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

## 1. Opening Problem

The matrix $A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$ sends the unit square (sides $e_1, e_2$) to the parallelogram with sides equal to the columns $u = (3, 1)$ and $v = (1, 2)$. What is its area?

Draw the $4 \times 3$ rectangle around it (vertices $(0,0)$, $(3,1)$, $(4,3)$, $(1,2)$). The leftover pieces are two $3 \times 1$ right triangles, two $1 \times 2$ right triangles, and two $1 \times 1$ corner squares: $3 + 2 + 2 = 7$ in total. The parallelogram therefore has area $12 - 7 = 5$. Notice that $3 \cdot 2 - 1 \cdot 1 = 5$ is exactly the determinant of $A$. Since every small square of the grid maps to a parallelogram of the same shape, $A$ multiplies the area of *every* region by $5$.

**Question:** How does a simple algebraic expression like $ad - bc$ simultaneously capture the area scaling factor and whether the transformation "flips" the plane, and how does this idea generalize to volume in 3D space?

## 2. Intuition and Exploration

To understand the geometric meaning of the determinant, picture the linear transformation $x \mapsto Ax$ acting on the entire plane (or $\mathbb{R}^3$):

- **Magnitude $\lvert \det A \rvert$ as scaling factor:** The unit square of area $1$ maps to the parallelogram spanned by the columns of $A$, which has area $\lvert \det A \rvert$. In $\mathbb{R}^3$, the unit cube of volume $1$ maps to the parallelepiped of volume $\lvert \det A \rvert$.
- **Sign of $\det A$ as orientation:** If turning from the first column $u$ to the second column $v$ through the angle less than $180^\circ$ is counterclockwise (just like from $e_1$ to $e_2$), then $\det A > 0$: the map preserves orientation. If that turn is clockwise, then $\det A < 0$: the shape is flipped like a mirror image. In $\mathbb{R}^3$, $\det A > 0$ corresponds to $(u, v, w)$ forming a right-handed triple.
- **Degenerate case $\det A = 0$:** When two columns are parallel (or three columns are coplanar), the parallelogram collapses to a line segment (or the box flattens to a plane), area/volume becomes $0$, and $A$ is not invertible.

Drag the column vectors in the interactive widget and watch the short video below to observe area scaling and orientation flips directly:

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=det&lang=en" title="Interactive: the determinant scales area" description="Drag the columns of A: the unit square becomes a parallelogram of area ∣det A∣; the letter F flips when det A < 0." height="640px" %}

{% include reel.html src="determinant-area.mp4" caption="The unit square becomes the parallelogram spanned by the two columns, and its signed area is det. Collinear columns give det = 0; swapping the columns flips the shape and the sign. Silent version; on-screen text in Vietnamese." %}

## 3. Formal Definitions and Main Results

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

### The sign of the determinant and invertibility

Swapping the two columns of $A$ changes the sign: $\begin{vmatrix} 1 & 3 \\ 2 & 1 \end{vmatrix} = -5$, reflecting the reversed orientation of the parallelogram. When $\det A = 0$, the columns are parallel and $A$ squashes the whole plane onto a line (or the origin). This matches Lesson 3.3: $A$ is invertible if and only if $\det A \ne 0$.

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

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1.** For $B = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 3 \\ 2 & 0 & 1 \end{bmatrix}$:

$$
\det B = 1(1 \cdot 1 - 3 \cdot 0) - 2(0 \cdot 1 - 3 \cdot 2) + 0 = 1 + 12 = 13 .
$$

The map $x \mapsto Bx$ sends the unit cube to a parallelepiped of volume $13$ and keeps orientation.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (coplanar vectors).** The vectors $(1, 2, 3)$, $(4, 5, 6)$, $(7, 8, 9)$ from Lesson 1.5 give

$$
\begin{vmatrix} 1 & 4 & 7 \\ 2 & 5 & 8 \\ 3 & 6 & 9 \end{vmatrix} = 1(45 - 48) - 4(18 - 24) + 7(12 - 15) = -3 + 24 - 21 = 0 .
$$

The box is flat, with volume $0$: the three vectors lie in one plane through the origin, so they are linearly dependent.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (area of a triangle).** Take the triangle with vertices $P = (1, 1)$, $Q = (4, 2)$, $R = (2, 5)$. The edges from $P$ are $Q - P = (3, 1)$ and $R - P = (1, 4)$. The triangle is half a parallelogram, so

$$
S = \frac{1}{2} \left\lvert \begin{vmatrix} 3 & 1 \\ 1 & 4 \end{vmatrix} \right\rvert = \frac{1}{2} \cdot 11 = 5.5 .
$$

The determinant is positive, so going $P \to Q \to R$ is counterclockwise.
</div>

## 5. Applications

- **Polygon areas (shoelace formula):** Cutting a polygon into triangles that share a vertex $P$ and adding their signed areas gives the *shoelace formula*, which computes any polygon's area from the coordinates of its vertices. Mapping and GIS software use it to compute land-parcel areas.
- **Orientation tests in computational geometry and 3D graphics:** The sign of a $2 \times 2$ determinant is the fundamental test to check whether a point $R$ lies to the left or right of the directed path $P \to Q$. Convex hull algorithms, segment-intersection tests, and back-face culling in 3D graphics (discarding faces pointing away from the camera) all rely directly on this sign.

## 6. Exercises and Extensions

### Tier 1: Concept Check

**Question 1.** If the two columns of a $2 \times 2$ matrix are scalar multiples of each other, what is its determinant and what happens geometrically?

<details markdown="1">
<summary>Answer & Hint</summary>

The determinant is $0$. Geometrically, the parallelogram spanned by the two columns collapses onto a line segment, so its area is $0$.

</details>

**Question 2.** A linear map $x \mapsto Ax$ in $\mathbb{R}^2$ has $\det A = -4$. How do the area and orientation of a square of area $3$ change under this map?

<details markdown="1">
<summary>Answer & Hint</summary>

The new area is $3 \cdot \lvert -4 \rvert = 12$. Because $\det A < 0$, orientation is reversed (the square is flipped).

</details>

### Tier 2: Computational Practice

**Question 3.** Compute $\begin{vmatrix} -2 & 7 \\ 3 & 4 \end{vmatrix}$ and $\begin{vmatrix} 1 & 0 & 2 \\ -1 & 3 & 1 \\ 2 & 4 & 0 \end{vmatrix}$.

<details markdown="1">
<summary>Answer & Hint</summary>

- $\begin{vmatrix} -2 & 7 \\ 3 & 4 \end{vmatrix} = (-2)(4) - 7(3) = -8 - 21 = -29$.
- $\begin{vmatrix} 1 & 0 & 2 \\ -1 & 3 & 1 \\ 2 & 4 & 0 \end{vmatrix} = 1(0 - 4) - 0 + 2(-4 - 6) = -4 - 20 = -24$.

</details>

**Question 4.** Find the volume of the parallelepiped spanned by $u = (2, 1, 0)$, $v = (1, 3, -1)$, $w = (0, 2, 1)$.

<details markdown="1">
<summary>Answer & Hint</summary>

$$\det \begin{bmatrix} 2 & 1 & 0 \\ 1 & 3 & 2 \\ 0 & -1 & 1 \end{bmatrix} = 2(3 + 2) - 1(1 - 0) + 0 = 10 - 1 = 9.$$
The volume is $9$.

</details>

### Tier 3: Application & Modeling

**Question 5.** A quadrilateral land parcel has vertices in counterclockwise order: $A(0,0)$, $B(6,1)$, $C(5,5)$, $D(1,4)$ (in meters). Use determinants to find its area.

<details markdown="1">
<summary>Answer & Hint</summary>

Split into $\triangle ABC$ and $\triangle ACD$:
$S_{\triangle ABC} = \frac{1}{2}\begin{vmatrix} 6 & 5 \\ 1 & 5 \end{vmatrix} = \frac{1}{2}(30 - 5) = 12.5$,
$S_{\triangle ACD} = \frac{1}{2}\begin{vmatrix} 5 & 1 \\ 5 & 4 \end{vmatrix} = \frac{1}{2}(20 - 5) = 7.5$.
Total area is $12.5 + 7.5 = 20\ \text{m}^2$.

</details>

### Tier 4: Proof & Reasoning

**Question 6.** Let $u, v \in \mathbb{R}^2$ be nonzero vectors. Prove that $\det([u\ v]) = 0$ if and only if there exists a real scalar $k$ such that $u = kv$ or $v = ku$.

<details markdown="1">
<summary>Answer & Hint</summary>

By Theorem 1, $\lvert \det([u\ v]) \rvert = \lVert u \rVert \lVert v \rVert \sin\theta$. Since $\lVert u \rVert, \lVert v \rVert > 0$, the determinant is $0$ if and only if $\sin\theta = 0$, meaning $\theta = 0$ or $\pi$, so $u$ and $v$ are parallel (scalar multiples of each other).

</details>

### Tier 5: Extension & Exploration

**Question 7.** Write a Python function to compute the signed area of an $n$-vertex simple polygon $(x_0, y_0), \dots, (x_{n-1}, y_{n-1})$ using the shoelace formula $S = \frac{1}{2} \sum_{i=0}^{n-1} \begin{vmatrix} x_i & x_{i+1} \\ y_i & y_{i+1} \end{vmatrix}$ (with $(x_n, y_n) = (x_0, y_0)$). Explain why $S$ is negative when vertices are listed clockwise and prove the formula for convex polygons.

---

**Additional Practice.**

**Exercise 1 (basic).** Compute $\begin{vmatrix} 2 & -3 \\ 4 & 5 \end{vmatrix}$ and $\begin{vmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 10 \end{vmatrix}$.

<details>
<summary>Answer</summary>

$10 + 12 = 22$. The $3 \times 3$ determinant is $1(50 - 48) - 2(40 - 42) + 3(32 - 35) = 2 + 4 - 9 = -3$.

</details>

**Exercise 2 (basic).** Find the area of the triangle with vertices $(0, 0)$, $(5, 1)$, $(2, 4)$.

<details>
<summary>Answer</summary>

$\frac{1}{2} \lvert 5 \cdot 4 - 1 \cdot 2 \rvert = 9$.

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
- $\text{Area}(\triangle ABC) = \frac{1}{2} \left\lvert \begin{vmatrix} 4 & 3 \\ 0 & 3 \end{vmatrix} \right\rvert = 6$.
- $\text{Area}(\triangle ACD) = \frac{1}{2} \left\lvert \begin{vmatrix} 3 & 1 \\ 3 & 2 \end{vmatrix} \right\rvert = 1.5$.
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
