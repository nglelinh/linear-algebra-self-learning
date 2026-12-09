---
layout: post
title: "Lines and planes"
chapter: '01'
order: 3
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "Parametric and general equations of lines and planes; normal vectors and the distance from a point to a plane."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- write parametric equations of a line or a plane from a point and direction vectors;
- write the general equation of a plane from a point and a normal vector;
- convert between the two forms;
- find where a line meets a plane and the distance from a point to a plane.

</div>

## 1. Opening Problem

In a 3D game the camera sits at the origin and looks in direction $d = (1, 1, 1)$. Ahead is a flat wall through the three points $(1, 0, 0)$, $(0, 2, 0)$, $(0, 0, 3)$.

**Question:** How can we describe both the line of sight and the wall using vectors so that we can find exactly where the ray hits the wall and compute the distance from any point to the wall?

We need two things: a description of the line of sight with one parameter $t$ (walk $t$ steps along $d$), and a description of the wall by an equation. This lesson builds both with vectors and solves the problem in Example 3.

## 2. Intuition and Exploration

### Visualizing Parameters and Normals

- **Lines:** stand at $p$ and walk $t$ steps in direction $d$: $x = p + t\,d$. For $t > 0$ you go forward, for $t < 0$ backward, for $t = 0$ you stay at $p$. A line has many parametric equations: replacing $p$ by another point of $L$, or $d$ by a nonzero multiple of $d$, gives the same line. The line through two points $p, q$ has direction $q - p$: $x = p + t(q - p)$; as $t$ runs from 0 to 1, $x$ traverses the segment $pq$.
- **Planes:** stick a normal needle $n$ upright at $p$. The plane consists of all directions from $p$ that are perpendicular to the needle ($n \cdot (x - p) = 0$).

### Interactive: Lines and Planes in ℝ³

{% include interactive-frame.html path="interactives/chapter01/duong_mat_3d.html?lang=en" title="Interactive: lines and planes in ℝ³" description="Change p, d, n, c; drag to orbit; see the intersection point." height="700px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Line).** Let $p \in \mathbb{R}^n$ be a point and $d \ne 0$ a vector. The *line* through $p$ with direction vector $d$ is the set

$$
L = \{\, p + t\,d : t \in \mathbb{R} \,\}.
$$

The equation $x = p + t\,d$ is a *parametric equation* of $L$.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Plane through a point with a given normal).** Let $p \in \mathbb{R}^3$ and $n = (a, b, c) \ne 0$. The plane through $p$ with *normal vector* $n$ is the set of points $x$ such that $x - p$ is perpendicular to $n$:

$$
n \cdot (x - p) = 0 \quad\Longleftrightarrow\quad a x_1 + b x_2 + c x_3 = d, \ \text{ where } d = n \cdot p.
$$
</div>

<div class="textbook-definition" markdown="1">
**Definition 3 (Parametric plane).** Let $p$ be a point and $u, v$ two non-parallel vectors. The set

$$
\{\, p + s\,u + t\,v : s, t \in \mathbb{R} \,\}
$$

is the plane through $p$ containing the directions $u, v$.
</div>

To pass from the parametric form to the general form we need a vector perpendicular to both $u$ and $v$.

<div class="textbook-definition" markdown="1">
**Definition 4 (Cross product).** For $u = (u_1, u_2, u_3)$ and $v = (v_1, v_2, v_3)$,

$$
u \times v = (u_2 v_3 - u_3 v_2,\ \ u_3 v_1 - u_1 v_3,\ \ u_1 v_2 - u_2 v_1).
$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** $u \times v$ is perpendicular to both $u$ and $v$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Direct computation:

$$
u \cdot (u \times v) = u_1(u_2 v_3 - u_3 v_2) + u_2(u_3 v_1 - u_1 v_3) + u_3(u_1 v_2 - u_2 v_1) = 0,
$$

since the six terms cancel in pairs. The same works for $v \cdot (u \times v)$.
</div>

In Chapter 04 we will see that the length of $u \times v$ is the area of the parallelogram built on $u, v$, and that $u \times v = 0$ exactly when $u, v$ are parallel.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Distance from a point to a plane).** The distance from a point $q$ to the plane $n \cdot x = d$ is

$$
\operatorname{dist} = \frac{\lvert n \cdot q - d \rvert}{\lVert n \rVert}.
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The line through $q$ in direction $n$ is $x = q + t\,n$. It meets the plane when $n \cdot q + t \lVert n \rVert^2 = d$, i.e. $t_0 = (d - n\cdot q)/\lVert n \rVert^2$. The meeting point $h = q + t_0 n$ is the foot of the perpendicular. For any other point $x$ of the plane, $x - h$ is perpendicular to $n$, so by Pythagoras $\lVert x - q \rVert^2 = \lVert x - h \rVert^2 + \lVert h - q \rVert^2 \ge \lVert h - q \rVert^2$. Hence the distance is $\lVert h - q \rVert = \lvert t_0 \rvert\, \lVert n \rVert = \lvert n\cdot q - d \rvert / \lVert n \rVert$.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1.** The line $2x + 3y = 6$ in $\mathbb{R}^2$. Setting $x = 0$ gives the point $(0, 2)$; setting $y = 0$ gives $(3, 0)$. A direction vector is $(3, 0) - (0, 2) = (3, -2)$, so

$$
(x, y) = (0, 2) + t\,(3, -2).
$$

Note $(2, 3) \cdot (3, -2) = 0$: the coefficient vector $(2, 3)$ is perpendicular to the line.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (plane through three points).** Take $A = (1, 0, 0)$, $B = (0, 2, 0)$, $C = (0, 0, 3)$. Two vectors in the plane are $B - A = (-1, 2, 0)$ and $C - A = (-1, 0, 3)$. A normal is

$$
n = (B - A) \times (C - A) = (2 \cdot 3 - 0,\ 0 - (-1)\cdot 3,\ 0 - 2 \cdot (-1)) = (6, 3, 2).
$$

With $d = n \cdot A = 6$ the plane is $6x + 3y + 2z = 6$. Check: $B$ gives $6$ and $C$ gives $6$. This plane meets the three axes at $x = 1$, $y = 2$, $z = 3$, exactly the given points.
</div>

### From the general form to the parametric form

For $2x - y + z = 4$: choose two unknowns as parameters, say $x = s$, $y = t$. Then $z = 4 - 2s + t$, so

$$
(x, y, z) = (0, 0, 4) + s\,(1, 0, -2) + t\,(0, 1, 1).
$$

Check: both direction vectors are perpendicular to the normal $(2, -1, 1)$. This trick of "taking free unknowns as parameters" is exactly how we write the general solution of a linear system in Chapter 02.

<div class="textbook-example" markdown="1">
**Example 3 (line of sight hits the wall).** Back to the opening problem. The line of sight is $x = t\,(1, 1, 1)$ with $t \ge 0$. Substitute into $6x + 3y + 2z = 6$: $11 t = 6$, so $t = 6/11$ and the hit point is $\left(\tfrac{6}{11}, \tfrac{6}{11}, \tfrac{6}{11}\right)$. Since $t > 0$, the wall is in front of the camera.
</div>

<div class="textbook-example" markdown="1">
**Example 4.** The distance from $q = (1, 1, 1)$ to $6x + 3y + 2z = 6$ is $\dfrac{\lvert 6 + 3 + 2 - 6 \rvert}{\sqrt{36 + 9 + 4}} = \dfrac57$.
</div>

## 5. Applications

Rendering software based on *ray tracing* shoots a ray $x = c + t\,d$ from the camera through each pixel. For each plane $n \cdot x = k$ in the scene it solves

$$
t = \frac{k - n \cdot c}{n \cdot d}.
$$

If $n \cdot d = 0$ the ray is parallel to the plane and misses it. If $t < 0$ the plane is behind the camera. Among the remaining $t > 0$, the smallest belongs to the nearest object, the one we see. A Full HD image needs about two million such computations per plane, each only a few dot products. Chapter 12 returns to graphics.

## 6. Exercises and Extensions

**Tier 1: Computational.**

1. Write a parametric equation of the line through $P = (2, -1, 4)$ and $Q = (5, 1, -2)$, then find where it meets the plane $z = 0$.
2. Find the distance from $A = (1, -2, 3)$ to the plane $x - 2y + 2z = 5$.

<details markdown="1">
<summary>Answers & Hints (Tier 1)</summary>

1. Direction $Q - P = (3, 2, -6)$, so $x(t) = (2, -1, 4) + t(3, 2, -6)$. Setting $z = 4 - 6t = 0 \implies t = \tfrac23$ gives the intersection $\left(4, \tfrac13, 0\right)$.
2. $d = \dfrac{\lvert 1(1) - 2(-2) + 2(3) - 5 \rvert}{\sqrt{1^2 + (-2)^2 + 2^2}} = \dfrac{\lvert 1 + 4 + 6 - 5 \rvert}{3} = \dfrac{6}{3} = 2$.

</details>

**Tier 2: Conceptual.**

3. Do the two parametric equations $x = (1, 2, 3) + t(2, -4, 6)$ and $x = (3, -2, 9) + s(-1, 2, -3)$ represent the same line in $\mathbb{R}^3$? Explain.
4. What is special about the general equation of a plane passing through the origin $(0, 0, 0)$? What is the constant $d$ in that case?

<details markdown="1">
<summary>Answers & Hints (Tier 2)</summary>

3. **Yes.** Their direction vectors $(2, -4, 6) = -2(-1, 2, -3)$ are parallel, and $(3, -2, 9)$ lies on the first line (at $t = 1$).
4. The constant term is $d = n \cdot 0 = 0$, so the equation is homogeneous: $ax + by + cz = 0$.

</details>

**Tier 3: Analytical & Proofs.**

5. Prove antisymmetry of the cross product: for all $u, v \in \mathbb{R}^3$, $u \times v = -(v \times u)$, and deduce that $u \times u = 0$.
6. Let $L : x = p + t\,d$ be a line and $\Pi : n \cdot x = k$ be a plane. Prove that $L$ is either parallel to or contained in $\Pi$ if and only if $n \cdot d = 0$.

<details markdown="1">
<summary>Answers & Hints (Tier 3)</summary>

5. Swapping $u$ and $v$ in $u \times v = (u_2 v_3 - u_3 v_2, u_3 v_1 - u_1 v_3, u_1 v_2 - u_2 v_1)$ negates every component, so $v \times u = -(u \times v)$. Setting $v = u$ gives $u \times u = -(u \times u) \implies u \times u = 0$.
6. Substituting $x = p + t\,d$ into $n \cdot x = k$ gives $t(n \cdot d) = k - n \cdot p$. This equation fails to have a unique solution (no solution when $n \cdot p \ne k$, infinitely many when $n \cdot p = k$) if and only if $n \cdot d = 0$.

</details>

**Tier 4: Comparative & Critical Thinking.**

7. To find the distance from a point $q$ to a line $L : x = p + t\,d$ in $\mathbb{R}^3$, a student tries to find "the normal vector $n$ of the line $L$" and use $\lvert n \cdot q - k \rvert / \lVert n \rVert$. Why does this approach break down in $\mathbb{R}^3$ even though it works in $\mathbb{R}^2$?

<details markdown="1">
<summary>Answers & Hints (Tier 4)</summary>

In $\mathbb{R}^2$, a line has a unique perpendicular direction (a unique normal vector $n$ up to scaling). In $\mathbb{R}^3$, however, there is an entire *plane* of directions perpendicular to $L$, so a line in $\mathbb{R}^3$ is not defined by a single normal equation. Instead, in $\mathbb{R}^3$ we compute the distance from $q$ to $L$ by projecting $q - p$ onto $d$ (or using $\lVert (q - p) \times d \rVert / \lVert d \rVert$).

</details>

**Tier 5: Exploratory.**

8. A *hyperplane* in $\mathbb{R}^n$ is defined generally by $n \cdot x = d$ with $n \in \mathbb{R}^n \setminus \{0\}$. In $\mathbb{R}^4$, how many free parameters (degrees of freedom) does a hyperplane have? Does the point-to-plane distance formula $\lvert n \cdot q - d \rvert / \lVert n \rVert$ still hold in $\mathbb{R}^n$? Verify this using the proof of Theorem 2.

**Additional Practice.**

**Exercise 1 (basic).** Find the plane through $(1, 1, 1)$, $(2, 0, 1)$, $(0, 1, 3)$.

<details>
<summary>Answer</summary>

Two vectors $(1, -1, 0)$ and $(-1, 0, 2)$, cross product $(-2, -2, -1)$. Changing sign gives the normal $(2, 2, 1)$, and the plane is $2x + 2y + z = 5$.

</details>

**Exercise 2 (basic).** Write a parametric equation of the line through $(1, 0, 2)$ and $(3, 1, 0)$. Find where it meets the plane $x + y + z = 7$.

<details>
<summary>Answer</summary>

$x = (1, 0, 2) + t(2, 1, -2)$. Substituting: $3 + t = 7$, $t = 4$, point $(9, 4, -6)$.

</details>

**Exercise 3 (applied).** Find a parametric equation for the intersection line of the planes $x + y + z = 1$ and $x - y + 2z = 3$.

<details>
<summary>Answer</summary>

The direction is perpendicular to both normals: $(1, 1, 1) \times (1, -1, 2) = (3, -1, -2)$. Setting $z = 0$: $x + y = 1$, $x - y = 3$, so $(2, -1, 0)$ is on the line. Hence $x = (2, -1, 0) + t(3, -1, -2)$.

</details>

**Exercise 4 (applied).** Find the distance between the parallel planes $x + 2y + 2z = 3$ and $x + 2y + 2z = 12$.

<details>
<summary>Answer</summary>

Take the point $(3, 0, 0)$ on the first plane. Its distance to the second is $\lvert 3 - 12 \rvert / 3 = 3$.

</details>

**Exercise 5 (advanced).** Prove that if $p$ and $q$ lie on the plane $n \cdot x = d$, then the whole line through $p, q$ lies in that plane.

<details>
<summary>Answer</summary>

For $x = p + t(q - p)$: $n \cdot x = n\cdot p + t(n \cdot q - n \cdot p) = d + t(d - d) = d$ for every $t$.

</details>

**Exercise 6 (basic).** Find the distance from the point $P = (2, -1, 3)$ to the plane $2x - y + 2z = 5$.

<details markdown="1">
<summary>Answer & Hint</summary>

Using $d(P, \Pi) = \dfrac{\lvert n \cdot P - d \rvert}{\lVert n \rVert}$ with $n = (2, -1, 2)$ and $d = 5$:
$$d(P, \Pi) = \frac{\lvert 2(2) - (-1) + 2(3) - 5 \rvert}{\sqrt{2^2 + (-1)^2 + 2^2}} = \frac{\lvert 4 + 1 + 6 - 5 \rvert}{3} = \frac{6}{3} = 2.$$

</details>

**Exercise 7 (basic).** Find the intersection of the line $\ell(t) = (1, 2, -1) + t(2, -1, 3)$ with the plane $x + 2y + z = 10$.

<details markdown="1">
<summary>Answer & Hint</summary>

Substitute $x = 1 + 2t$, $y = 2 - t$, $z = -1 + 3t$ into the plane equation:
$$(1 + 2t) + 2(2 - t) + (-1 + 3t) = 10 \iff 4 + 3t = 10 \iff t = 2.$$
The intersection point is $\ell(2) = (5, 0, 5)$.

</details>

**Exercise 8 (applied).** Find the acute angle between the two planes $x + y = 2$ and $y + z = 3$.

<details markdown="1">
<summary>Answer & Hint</summary>

The normal vectors are $n_1 = (1, 1, 0)$ and $n_2 = (0, 1, 1)$. Thus:
$$\cos \theta = \frac{\lvert n_1 \cdot n_2 \rvert}{\lVert n_1 \rVert \, \lVert n_2 \rVert} = \frac{1}{\sqrt{2}\sqrt{2}} = \frac{1}{2},$$
so $\theta = 60^\circ$ ($\pi/3$ radians).

</details>

**Exercise 9 (applied).** Write an equation of the plane passing through $A = (1, 0, -2)$ and perpendicular to the line $x = 2 + 3t$, $y = -1 + t$, $z = 4 - 2t$.

<details markdown="1">
<summary>Answer & Hint</summary>

The direction vector of the line $v = (3, 1, -2)$ is normal to the plane. Hence the plane is:
$$3(x - 1) + 1(y - 0) - 2(z + 2) = 0 \iff 3x + y - 2z = 7.$$

</details>

**Exercise 10 (applied).** In ray tracing, a ray starts at $O = (0, 0, 5)$ with direction $d = (1, 2, -2)$ toward the plane $z = 1$. Does the ray hit the plane? If so, find the hit point and the parameter $t$.

<details markdown="1">
<summary>Answer & Hint</summary>

The ray is $r(t) = (t, 2t, 5 - 2t)$ for $t \ge 0$. Setting $z = 1$ gives $5 - 2t = 1 \implies t = 2 > 0$. So the ray hits the plane at $(2, 4, 1)$.

</details>

**Exercise 11 (advanced).** Consider the lines $\ell_1(t) = (1, 0, 0) + t(0, 1, 1)$ and $\ell_2(s) = (0, 1, 0) + s(1, 0, 1)$. Compute the shortest distance between $\ell_1$ and $\ell_2$.

<details markdown="1">
<summary>Answer & Hint</summary>

The direction vectors are $u = (0, 1, 1)$ and $v = (1, 0, 1)$, so a common perpendicular is $n = u \times v = (1, 1, -1)$ with $\lVert n \rVert = \sqrt{3}$. Taking $P_1 = (1, 0, 0) \in \ell_1$ and $P_2 = (0, 1, 0) \in \ell_2$, we have $P_2 - P_1 = (-1, 1, 0)$ and:
$$d(\ell_1, \ell_2) = \frac{\lvert (P_2 - P_1) \cdot n \rvert}{\lVert n \rVert} = \frac{\lvert -1 + 1 + 0 \rvert}{\sqrt{3}} = 0.$$
The two lines actually intersect (at $(1, 1, 1)$ when $t = 1, s = 1$)!

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Line: $x = p + t\,d$. Parametric plane: $x = p + s\,u + t\,v$.
- General plane: $n \cdot x = d$ with normal $n$; $u \times v$ gives a normal from two directions $u, v$.
- From general to parametric form: take the free unknowns as parameters.
- Distance from $q$ to a plane: $\lvert n \cdot q - d \rvert / \lVert n \rVert$.
</div>
