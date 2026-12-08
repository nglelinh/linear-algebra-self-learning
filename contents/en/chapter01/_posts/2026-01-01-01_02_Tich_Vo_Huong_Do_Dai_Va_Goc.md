---
layout: post
title: "Dot product, length and angle"
chapter: '01'
order: 2
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "The dot product gives length, angle and a test for perpendicularity; the Cauchy–Schwarz and triangle inequalities."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- compute the dot product, the length of a vector and the angle between two vectors in $\mathbb{R}^n$;
- test whether two vectors are perpendicular using the dot product;
- state and prove the Cauchy–Schwarz inequality and the triangle inequality;
- use cosine similarity to compare two data samples.

</div>

## A motivating example

On grid paper the vectors $a = (3, 4)$ and $b = (4, -3)$ look perpendicular. How can we check without a protractor?

Compute $3 \cdot 4 + 4 \cdot (-3) = 12 - 12 = 0$. That $0$ is the sign of perpendicularity. The sum "multiply matching components and add" is called the dot product. From it we get length, angle, and a perpendicularity test that works even in $\mathbb{R}^{100}$, where nobody can draw a picture.

## Dot product and length

<div class="textbook-definition" markdown="1">
**Definition 1 (Dot product).** The dot product of $x = (x_1, \dots, x_n)$ and $y = (y_1, \dots, y_n)$ is the real number

$$
x \cdot y = x_1 y_1 + x_2 y_2 + \cdots + x_n y_n .
$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Properties of the dot product).** For all $x, y, z \in \mathbb{R}^n$ and real $c$:

1. $x \cdot y = y \cdot x$ (symmetry);
2. $(x + y) \cdot z = x \cdot z + y \cdot z$ and $(c\,x) \cdot y = c\,(x \cdot y)$ (linearity);
3. $x \cdot x \ge 0$, and $x \cdot x = 0$ if and only if $x = 0$ (positive definiteness).
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Properties 1 and 2 follow directly from the definition and the commutative and distributive laws for real numbers. For property 3: $x \cdot x = x_1^2 + \cdots + x_n^2$ is a sum of squares, hence non-negative, and it is 0 only when every $x_i = 0$.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Length, unit vector, distance).** The *length* (or *norm*) of $x$ is

$$
\lVert x \rVert = \sqrt{x \cdot x} = \sqrt{x_1^2 + \cdots + x_n^2}.
$$

A vector of length 1 is a *unit vector*. For $x \ne 0$, the vector $x / \lVert x \rVert$ is the unit vector in the direction of $x$. The *distance* between points $x, y$ is $\lVert x - y \rVert$.
</div>

For $n = 2$ the length formula is Pythagoras' theorem: the arrow $(x_1, x_2)$ is the hypotenuse of a right triangle with legs $\lvert x_1 \rvert$ and $\lvert x_2 \rvert$. For $n = 3$ we apply Pythagoras twice.

From the definition, $\lVert c\,x \rVert = \lvert c \rvert\, \lVert x \rVert$: scaling a vector by $c$ scales its length by $\lvert c \rvert$.

## The Cauchy–Schwarz inequality

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Cauchy–Schwarz).** For all $x, y \in \mathbb{R}^n$,

$$
\lvert x \cdot y \rvert \le \lVert x \rVert\, \lVert y \rVert .
$$

Equality holds if and only if one vector is a multiple of the other.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $y = 0$ both sides are 0. Assume $y \ne 0$. For every real $t$, by Theorem 1,

$$
0 \le \lVert x - t y \rVert^2 = (x - ty)\cdot(x - ty) = \lVert x \rVert^2 - 2t\,(x \cdot y) + t^2 \lVert y \rVert^2 .
$$

The right-hand side is a quadratic in $t$ with positive leading coefficient that is never negative. So its discriminant is not positive: $4 (x \cdot y)^2 - 4 \lVert x \rVert^2 \lVert y \rVert^2 \le 0$. Taking square roots gives the inequality.

Equality holds when the discriminant is 0, that is, when some $t$ makes $\lVert x - ty \rVert = 0$, meaning $x = t y$.
</div>

<div class="textbook-theorem" markdown="1">
**Corollary 1 (Triangle inequality).** For all $x, y \in \mathbb{R}^n$, $\lVert x + y \rVert \le \lVert x \rVert + \lVert y \rVert$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $\lVert x + y \rVert^2 = \lVert x \rVert^2 + 2\, x\cdot y + \lVert y \rVert^2 \le \lVert x \rVert^2 + 2 \lVert x \rVert \lVert y \rVert + \lVert y \rVert^2 = (\lVert x \rVert + \lVert y \rVert)^2$, where the $\le$ step uses Cauchy–Schwarz. Take square roots (both sides are non-negative).
</div>

Geometrically: in the triangle with sides $x$ and $y$, the third side $x + y$ is no longer than the other two together. The straight path is the shortest.

## Angle and perpendicularity

By Cauchy–Schwarz, for $x, y \ne 0$ we have $-1 \le \dfrac{x \cdot y}{\lVert x \rVert \lVert y \rVert} \le 1$, so the following definition makes sense.

<div class="textbook-definition" markdown="1">
**Definition 3 (Angle, perpendicular).** The angle $\theta \in [0, \pi]$ between nonzero vectors $x, y$ is given by

$$
\cos\theta = \frac{x \cdot y}{\lVert x \rVert\, \lVert y \rVert}.
$$

Vectors $x, y$ are *perpendicular* (or *orthogonal*), written $x \perp y$, if $x \cdot y = 0$.
</div>

In $\mathbb{R}^2$ and $\mathbb{R}^3$ this agrees with the angle measured by a protractor, by the law of cosines: the triangle with sides $x, y$ has third side $x - y$, and

$$
\lVert x - y \rVert^2 = \lVert x \rVert^2 + \lVert y \rVert^2 - 2\, x\cdot y ,
$$

which compared with $c^2 = a^2 + b^2 - 2ab\cos\theta$ gives exactly $x \cdot y = \lVert x \rVert \lVert y \rVert \cos\theta$.

The sign of the dot product tells the kind of angle at once: positive means acute, zero means right, negative means obtuse. One picture to keep in mind: $x \cdot y$ equals the length of $x$ times the signed length of the *shadow* of $y$ on the line through $x$.

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Pythagoras).** $x \perp y$ if and only if $\lVert x + y \rVert^2 = \lVert x \rVert^2 + \lVert y \rVert^2$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Expand $\lVert x + y \rVert^2 = \lVert x \rVert^2 + 2\,x \cdot y + \lVert y \rVert^2$. The claimed identity is equivalent to $x \cdot y = 0$.
</div>

## Worked examples

<div class="textbook-example" markdown="1">
**Example 1.** Let $u = (1, 2, 2)$, $v = (2, 0, 1)$. Then

$$
u \cdot v = 2 + 0 + 2 = 4, \quad \lVert u \rVert = \sqrt{1 + 4 + 4} = 3, \quad \lVert v \rVert = \sqrt{5}.
$$

So $\cos\theta = \dfrac{4}{3\sqrt5} \approx 0.596$ and $\theta \approx 53.4^\circ$. The dot product is positive, so the angle is acute, as computed. The unit vector in the direction of $u$ is $\tfrac13 (1, 2, 2)$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** Find all vectors in $\mathbb{R}^2$ perpendicular to $a = (1, 2)$.

The condition $x_1 + 2x_2 = 0$ gives $x_1 = -2x_2$, so $x = t(-2, 1)$ for arbitrary $t$. This set is a line through the origin. The plane has exactly one direction perpendicular to $a$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** The distance between $P = (1, 1, 0)$ and $Q = (3, 0, 2)$ is $\lVert Q - P \rVert = \lVert (2, -1, 2) \rVert = \sqrt{4 + 1 + 4} = 3$.
</div>

## Application: cosine similarity

A document can be represented by a word-count vector. Pick four keywords: "matrix", "vector", "cat", "determinant". Three documents give three vectors:

$$
d_1 = (2, 1, 0, 1), \quad d_2 = (1, 1, 1, 0), \quad d_3 = (0, 0, 3, 1).
$$

*Cosine similarity* is $\cos\theta$ between two vectors. It does not depend on document length, only on the proportions of words:

- $\cos(d_1, d_2) = \dfrac{3}{\sqrt6 \cdot \sqrt3} \approx 0.71$;
- $\cos(d_1, d_3) = \dfrac{1}{\sqrt6 \cdot \sqrt{10}} \approx 0.13$;
- $\cos(d_2, d_3) = \dfrac{3}{\sqrt3 \cdot \sqrt{10}} \approx 0.55$.

Documents 1 and 2 are closest (both about algebra), while documents 1 and 3 are nearly "perpendicular". Search engines and language models use exactly this measure on vectors with hundreds of components; attention in Transformers also starts with dot products.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter01/vecto_2d.html?mode=dot&lang=en" title="Interactive: dot product, angle and projection" description="Drag u and v to see u·v, cos θ and the projection of u onto v." height="620px" %}

### Short video: The dot product is a shadow

{% include reel.html src="dot-product-shadow.mp4" caption="A light perpendicular to a makes b cast a shadow on a: a · b = |a| × shadow. Past 90° the shadow flips and a · b turns negative. Silent version; on-screen text in Vietnamese." %}

## Exercises

**Exercise 1 (basic).** Find the angle between $(1, 1, 0)$ and $(0, 1, 1)$.

<details>
<summary>Answer</summary>

The dot product is 1 and each vector has length $\sqrt2$, so $\cos\theta = 1/2$ and $\theta = 60^\circ$.

</details>

**Exercise 2 (basic).** Find $m$ so that $(m, 2, -1)$ is perpendicular to $(3, m, 4)$.

<details>
<summary>Answer</summary>

$3m + 2m - 4 = 0$, so $m = 4/5$.

</details>

**Exercise 3 (applied).** Prove the *parallelogram law*: $\lVert x + y \rVert^2 + \lVert x - y \rVert^2 = 2\lVert x \rVert^2 + 2\lVert y \rVert^2$. Explain it with a picture.

<details>
<summary>Answer</summary>

Expand both squares: the terms $\pm 2\,x\cdot y$ cancel. Geometrically: the squares of the two diagonals of a parallelogram add up to the squares of its four sides.

</details>

**Exercise 4 (applied).** Given $\lVert x \rVert = 3$, $\lVert y \rVert = 4$, $x \cdot y = 6$, compute $\lVert 2x - y \rVert$.

<details>
<summary>Answer</summary>

$\lVert 2x - y \rVert^2 = 4 \cdot 9 - 4 \cdot 6 + 16 = 28$, so $\lVert 2x - y \rVert = 2\sqrt7$.

</details>

**Exercise 5 (advanced / programming).** Build a NumPy matrix `D` whose columns are $d_1, d_2, d_3$ from the application. Normalise each column to length 1 and compute `D.T @ D`. Explain why the diagonal entries are 1 and the other entries are cosine similarities.

<details>
<summary>Answer</summary>

Entry $(i, j)$ of `D.T @ D` is the dot product of columns $i$ and $j$. After normalising, the dot product of two unit vectors is the cosine of the angle between them; a column with itself gives $\cos 0 = 1$. The off-diagonal entries are about $0.71$, $0.13$, $0.55$.

</details>

## Extra Practice: Dot Products, Norms & Angles (10 Problems)

1. Find $\lVert u\rVert$ and the unit vector in the direction of $u = (2, -3, 6)$.
2. Compute $u\cdot v$ and $\cos\theta$ for $u = (1, 2, -1)$ and $v = (2, -1, 0)$.
3. Find $t$ so that $(t, 2, -1) \perp (1, t, 3)$.
4. Find the scalar projection of $a = (3, -4, 0)$ onto $c = (1, 2, 2)$.
5. If $\lVert u\rVert = 3, \lVert v\rVert = 4$ with angle $60^\circ$, find $\lVert u + v\rVert$ and $\lVert u - v\rVert$.
6. Prove the parallelogram law: $\lVert u + v\rVert^2 + \lVert u - v\rVert^2 = 2\lVert u\rVert^2 + 2\lVert v\rVert^2$.
7. Show that $\lVert u + v\rVert = \lVert u - v\rVert \implies u \perp v$.
8. Find a unit vector orthogonal to both $(1, 1, 0)$ and $(0, 1, 1)$.
9. State and apply Cauchy–Schwarz to prove $(\sum a_i)^2 \le n \sum a_i^2$.
10. Decompose $v = (5, 3)$ into $v_\parallel + v_\perp$ relative to $(2, 1)$.

<details markdown="1">
<summary>Answers & Hints</summary>

1. $7$; $\tfrac{1}{7}(2, -3, 6)$.
2. $0$; $\cos\theta = 0$.
3. $t = 1$.
4. $-5/3$.
5. $\sqrt{37}$ and $\sqrt{13}$.
6. Expand $(u \pm v)\cdot(u \pm v)$.
7. $4u\cdot v = 0$.
8. $\pm\tfrac{1}{\sqrt{3}}(1, -1, 1)$.
9. Take $b = (1, 1, \dots, 1)$.
10. $v_\parallel = (26/5, 13/5)$, $v_\perp = (-1/5, 2/5)$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $x \cdot y = \sum x_i y_i$; length $\lVert x \rVert = \sqrt{x \cdot x}$.
- Cauchy–Schwarz: $\lvert x \cdot y \rvert \le \lVert x \rVert \lVert y \rVert$, which implies the triangle inequality.
- $\cos\theta = \dfrac{x \cdot y}{\lVert x \rVert \lVert y \rVert}$; perpendicular if and only if $x \cdot y = 0$.
- Cosine similarity compares two data samples independently of their size.
</div>
