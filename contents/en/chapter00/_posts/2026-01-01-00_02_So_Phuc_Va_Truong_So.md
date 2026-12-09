---
layout: post
title: "Complex Numbers and Fields"
chapter: '00'
order: 2
lang: en
categories:
- chapter00
lesson_type: required
excerpt: "Complex numbers in algebraic and polar form; fields through the examples ℝ, ℂ and 𝔽₂."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- add, multiply and divide complex numbers in the form $a + bi$, and compute conjugates and moduli;
- convert a complex number to polar form and use de Moivre's formula to compute powers and roots;
- state the definition of a field and check that $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$, $\mathbb{F}_2$ are fields.

</div>

## 1. Opening Problem

The matrix of the $90^\circ$ rotation of the plane is

$$
A = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}.
$$

No nonzero real vector keeps its direction under $A$: every vector is rotated away. In Chapter 09 this means $A$ has no real eigenvalues; its characteristic equation is $\lambda^2 + 1 = 0$.

**Question:** Why does $\lambda^2 + 1 = 0$ have no solution in $\mathbb{R}$, and how does extending our number system to $\mathbb{C}$ help us understand rotations and general linear algebra?

Over the complex numbers, $\lambda^2 + 1 = 0$ has two roots $\lambda = \pm i$. Complex numbers let us talk about the "eigenvalues" of a rotation, and multiplying by $i$ is exactly a $90^\circ$ rotation.

## 2. Intuition and Exploration

### The Complex Plane and Geometric Meaning

The complex number $a + bi$ corresponds to the point $(a, b)$ in the *complex plane* (Argand plane). Complex addition is vector addition in $\mathbb{R}^2$; $\bar z = a - bi$ is the reflection of $z$ in the real axis; $|z| = \sqrt{a^2 + b^2}$ is the length of the vector.

In polar form $z = r(\cos\theta + i\sin\theta) = r e^{i\theta}$, multiplying by $w = s e^{i\beta}$ *rotates* the complex plane by $\beta$ and *scales* it by $s$. Multiplying by $i = e^{i\pi/2}$ is a $90^\circ$ rotation, matching the opening problem.

### Interactive: Complex Numbers in the Plane

{% include interactive-frame.html path="interactives/chapter00/so_phuc.html?lang=en" title="Interactive: complex numbers in the plane" description="Drag z₁, z₂ to see addition, multiplication (moduli multiply, angles add), division, conjugate and powers." height="640px" %}

### Short Video: Multiplying by a Complex Number Rotates and Scales the Plane

{% include reel.html src="complex-rotation.mp4" caption="Multiplying by i turns the plane 90°, by 1 + i turns it 45° and stretches it by √2; lengths multiply, angles add. Silent version; on-screen text in Vietnamese." %}

### Complex Numbers as Matrices

Multiplication by $z = a + bi$ is the map $\mathbb{R}^2 \to \mathbb{R}^2$ sending $(x, y)$ to $(ax - by,\ bx + ay)$. This map is linear, with matrix

$$
M_z = \begin{bmatrix} a & -b \\ b & a \end{bmatrix} = r \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}.
$$

We have $M_{zw} = M_z M_w$ and $M_{z + w} = M_z + M_w$: complex numbers "are" rotation–scaling matrices. For $z = i$ we get exactly the matrix $A$ from the opening problem.

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Complex number).** A *complex number* is an expression $z = a + bi$ with $a, b \in \mathbb{R}$ and $i^2 = -1$. The number $a = \operatorname{Re} z$ is the *real part* and $b = \operatorname{Im} z$ the *imaginary part*. The set of complex numbers is $\mathbb{C}$. Addition and multiplication:

$$
(a + bi) + (c + di) = (a + c) + (b + d)i, \qquad (a + bi)(c + di) = (ac - bd) + (ad + bc)i.
$$

The *conjugate* of $z = a + bi$ is $\bar z = a - bi$, and the *modulus* of $z$ is $|z| = \sqrt{a^2 + b^2}$.
</div>

No need to memorize the product formula: expand as a polynomial in $i$ and replace $i^2$ by $-1$. Since $z \bar z = a^2 + b^2 = |z|^2$, for $z \ne 0$:

$$
\frac{1}{z} = \frac{\bar z}{|z|^2}.
$$

Every $z \ne 0$ can be written as

$$
z = r(\cos\theta + i \sin\theta) = r e^{i\theta}, \qquad r = |z|,
$$

where $\theta$ is the angle from the positive real axis to $z$, called the *argument* of $z$ (defined up to multiples of $2\pi$). The notation $e^{i\theta} = \cos\theta + i\sin\theta$ is *Euler's formula*.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Multiplication in polar form).** If $z = r e^{i\alpha}$ and $w = s e^{i\beta}$, then $zw = rs\, e^{i(\alpha + \beta)}$. Consequence (de Moivre's formula): $z^n = r^n e^{in\alpha}$ for every integer $n$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Multiply directly:
$(\cos\alpha + i\sin\alpha)(\cos\beta + i\sin\beta) = (\cos\alpha\cos\beta - \sin\alpha\sin\beta) + i(\sin\alpha\cos\beta + \cos\alpha\sin\beta)$,
and by the angle-addition formulas the right side equals $\cos(\alpha + \beta) + i\sin(\alpha + \beta)$. De Moivre's formula follows by induction on $n$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Fundamental theorem of algebra).** Every polynomial of degree $n \ge 1$ with complex coefficients has exactly $n$ complex roots, counted with multiplicity.
</div>

We accept this theorem without proof (it needs complex analysis). It guarantees that every $n \times n$ matrix has exactly $n$ complex eigenvalues counted with multiplicity (Chapter 09).

When solving systems by Gaussian elimination (Chapter 02) we only use addition, subtraction, multiplication and division by nonzero numbers. Any number system with these four operations and the familiar rules will do.

<div class="textbook-definition" markdown="1">
**Definition 2 (Field).** A *field* is a set $\mathbb{F}$ with two operations $+$ and $\cdot$ such that, for all $a, b, c \in \mathbb{F}$:

1. $+$ and $\cdot$ are commutative and associative, and $a(b + c) = ab + ac$;
2. there is an element $0$ with $a + 0 = a$, and each $a$ has a negative $-a$ with $a + (-a) = 0$;
3. there is an element $1 \ne 0$ with $a \cdot 1 = a$, and each $a \ne 0$ has an inverse $a^{-1}$ with $a a^{-1} = 1$.
</div>

In this course, numbers are real unless stated otherwise. Most theorems in Chapters 01 to 06 hold word for word over any field; we will say so when we need $\mathbb{C}$ (complex eigenvalues, Chapter 09) or the order and square roots of $\mathbb{R}$ (lengths and angles, Chapter 07).

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1.** With $z = 2 + 3i$, $w = 1 - i$:

- $z + w = 3 + 2i$;
- $zw = 2 - 2i + 3i - 3i^2 = 5 + i$;
- $\dfrac{z}{w} = \dfrac{(2 + 3i)(1 + i)}{(1 - i)(1 + i)} = \dfrac{2 + 2i + 3i - 3}{2} = -\dfrac{1}{2} + \dfrac{5}{2} i$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (powers).** Compute $(1 + i)^{10}$. Since $1 + i = \sqrt{2}\, e^{i\pi/4}$,

$$
(1 + i)^{10} = (\sqrt{2})^{10} e^{i \cdot 10\pi/4} = 32\, e^{i 5\pi/2} = 32\, e^{i\pi/2} = 32 i.
$$
</div>

<div class="textbook-example" markdown="1">
**Example 3 ($n$th roots).** Solve $z^3 = 8i$. Write $8i = 8 e^{i\pi/2}$ and $z = r e^{i\theta}$. From $r^3 e^{3i\theta} = 8 e^{i\pi/2}$ we get $r = 2$ and $3\theta = \pi/2 + 2k\pi$, so $\theta = \pi/6 + 2k\pi/3$ for $k = 0, 1, 2$. The three roots are

$$
z_0 = 2e^{i\pi/6} = \sqrt{3} + i, \qquad z_1 = 2e^{i5\pi/6} = -\sqrt{3} + i, \qquad z_2 = 2e^{i3\pi/2} = -2i.
$$

They are the vertices of an equilateral triangle inscribed in the circle of radius 2.
</div>

<div class="textbook-example" markdown="1">
**Example 4.**

- $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$ are fields. In $\mathbb{C}$ the inverse of $z \ne 0$ is $\bar z / |z|^2$.
- $\mathbb{Z}$ is not a field: $2$ has no inverse in $\mathbb{Z}$.
- $\mathbb{F}_2 = \{0, 1\}$ with addition and multiplication modulo 2 ($1 + 1 = 0$) is a field. These are the even and odd classes of Lesson 00-01.
</div>

The tables of $\mathbb{F}_2$: $0 + 0 = 0$, $0 + 1 = 1$, $1 + 1 = 0$; $0 \cdot 0 = 0 \cdot 1 = 0$, $1 \cdot 1 = 1$. In $\mathbb{F}_2$, $-1 = 1$, so subtraction is the same as addition.

<div class="textbook-example" markdown="1">
**Example 5 (same system, different field).** Consider

$$
x + y = 1, \qquad y + z = 1, \qquad x + z = 1.
$$

Over $\mathbb{R}$, adding the three equations gives $2(x + y + z) = 3$, and the system has the unique solution $x = y = z = 1/2$. Over $\mathbb{F}_2$, adding the three equations gives $2(x + y + z) = 0$ on the left and $1 + 1 + 1 = 1$ on the right, so $0 = 1$: the system is inconsistent. The answer depends on the field.
</div>

## 5. Applications

Digital data is a string of bits, that is, a vector over $\mathbb{F}_2$. The Hamming $(7, 4)$ code sends 4 data bits with 3 check bits, so that every codeword $c$ satisfies $Hc = 0$ for a $3 \times 7$ matrix $H$ over $\mathbb{F}_2$. If the channel flips one bit, the receiver computes $Hc'$, and the result tells which bit was flipped. The whole computation is linear algebra over the finite field $\mathbb{F}_2$.

In signal processing and 2D graphics, complex numbers (and their corresponding rotation–scaling matrices $M_z$) provide a compact way to represent rotations, scalings, and harmonic oscillations.

## 6. Exercises and Extensions

**Tier 1: Computational.**

1. Let $z = 4 - 3i$ and $w = -1 + 2i$. Compute $z + w$, $zw$, $|z|$, and $\dfrac{z}{w}$.
2. Write $z = 1 + i$ in polar form $r e^{i\theta}$, then compute $z^8$.

<details markdown="1">
<summary>Answers & Hints (Tier 1)</summary>

1. $z + w = 3 - i$; $zw = -4 + 8i + 3i - 6i^2 = 2 + 11i$; $|z| = \sqrt{4^2 + (-3)^2} = 5$; $\dfrac{z}{w} = \dfrac{(4 - 3i)(-1 - 2i)}{1 + 4} = \dfrac{-10 - 5i}{5} = -2 - i$.
2. $z = \sqrt{2} e^{i\pi/4}$, so $z^8 = (\sqrt{2})^8 e^{i 8\pi/4} = 16 e^{2\pi i} = 16$.

</details>

**Tier 2: Conceptual.**

3. Describe geometrically on the complex plane the transformation $z \mapsto i\bar{z}$. Is it a rotation, a reflection, or a combination of both?
4. In the field $\mathbb{F}_3 = \{0, 1, 2\}$ (addition and multiplication modulo $3$), find the negatives $-1$, $-2$ and the multiplicative inverses $1^{-1}$, $2^{-1}$.

<details markdown="1">
<summary>Answers & Hints (Tier 2)</summary>

3. Taking the conjugate $\bar{z}$ reflects across the real axis, and multiplying by $i$ rotates counterclockwise by $90^\circ$. For $z = x + iy$, $i\bar{z} = i(x - iy) = y + ix$, swapping $(x, y) \mapsto (y, x)$: this is a reflection across the line $y = x$.
4. In $\mathbb{F}_3$: $-1 = 2$, $-2 = 1$ (since $1 + 2 \equiv 0 \pmod 3$). Multiplicative inverses: $1^{-1} = 1$, $2^{-1} = 2$ (since $2 \cdot 2 = 4 \equiv 1 \pmod 3$).

</details>

**Tier 3: Analytical & Proofs.**

5. Prove that for all $z, w \in \mathbb{C}$, $|z + w|^2 + |z - w|^2 = 2(|z|^2 + |w|^2)$ (the parallelogram law).
6. Prove that if $z_0 \in \mathbb{C}$ is a root of a polynomial with real coefficients $P(z) = a_n z^n + \dots + a_1 z + a_0$, then its complex conjugate $\overline{z_0}$ is also a root of $P(z)$.

<details markdown="1">
<summary>Answers & Hints (Tier 3)</summary>

5. Use $|u|^2 = u\bar{u}$: $|z+w|^2 + |z-w|^2 = (z+w)(\bar{z}+\bar{w}) + (z-w)(\bar{z}-\bar{w}) = 2z\bar{z} + 2w\bar{w} = 2(|z|^2 + |w|^2)$.
6. Take conjugates of both sides of $P(z_0) = 0$ using $\overline{u+v} = \bar{u}+\bar{v}$, $\overline{uv} = \bar{u}\bar{v}$, and $\overline{a_k} = a_k$ (since $a_k \in \mathbb{R}$): $P(\overline{z_0}) = \overline{P(z_0)} = 0$.

</details>

**Tier 4: Comparative & Critical Thinking.**

7. Can we define an ordering $\le$ on $\mathbb{C}$ satisfying all the familiar inequality rules of $\mathbb{R}$ (if $a \le b$ then $a + c \le b + c$; if $0 \le a, b$ then $0 \le ab$; and for every $z \in \mathbb{C}$ either $0 \le z$ or $0 \le -z$)? Explain why or why not.

<details markdown="1">
<summary>Answers & Hints (Tier 4)</summary>

**No.** If such an ordering existed, then for any $z \ne 0$, either $0 < z$ or $0 < -z$, so $z^2 > 0$ in either case. This would give $1 = 1^2 > 0$ and $-1 = i^2 > 0$, implying $0 = 1 + (-1) > 0$, a contradiction. Hence $\mathbb{C}$ is a field, but cannot be made into an ordered field.

</details>

**Tier 5: Exploratory.**

8. The matrix $M_z = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$ represents the complex number $z = a + bi$. Check which complex number corresponds to the transpose $M_z^T$, and how the determinant $\det(M_z)$ relates to the modulus $|z|$. From this, predict the formula for $M_z^{-1}$ when $z \ne 0$.

**Additional Practice.**

**Exercise 1.** Compute $(3 - 2i)(1 + 4i)$ and $\dfrac{3 - 2i}{1 + 4i}$.

<details>
<summary>Answer</summary>

$(3 - 2i)(1 + 4i) = 3 + 12i - 2i - 8i^2 = 11 + 10i$.
$\dfrac{3 - 2i}{1 + 4i} = \dfrac{(3 - 2i)(1 - 4i)}{17} = \dfrac{3 - 12i - 2i + 8i^2}{17} = \dfrac{-5 - 14i}{17}$.

</details>

**Exercise 2.** Write $z = -1 + \sqrt{3}\, i$ in polar form, then compute $z^6$.

<details>
<summary>Answer</summary>

$|z| = 2$, $\theta = 2\pi/3$, so $z = 2e^{i2\pi/3}$ and $z^6 = 64\, e^{i4\pi} = 64$.

</details>

**Exercise 3.** Solve $z^4 = -16$ in $\mathbb{C}$.

<details>
<summary>Answer</summary>

$-16 = 16 e^{i\pi}$, so $z = 2 e^{i(\pi/4 + k\pi/2)}$, $k = 0, 1, 2, 3$: $z = \pm\sqrt{2} \pm \sqrt{2}\, i$ (all four sign choices).

</details>

**Exercise 4.** Check that $M_z M_w = M_{zw}$ for $z = 1 + i$, $w = 2 - i$.

<details>
<summary>Answer</summary>

$zw = 2 - i + 2i - i^2 = 3 + i$. And $M_z M_w = \begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix} \begin{bmatrix} 2 & 1 \\ -1 & 2 \end{bmatrix} = \begin{bmatrix} 3 & -1 \\ 1 & 3 \end{bmatrix} = M_{3 + i}$.

</details>

**Exercise 5 (advanced).** Is $\mathbb{Z}_4 = \{0, 1, 2, 3\}$ with addition and multiplication modulo 4 a field? What about $\mathbb{Z}_5$?

<details>
<summary>Answer</summary>

$\mathbb{Z}_4$ is not a field: $2 \cdot 2 = 0$, so $2$ has no inverse (if $2a = 1$ then $0 = 2 \cdot 2a = 2$, a contradiction). $\mathbb{Z}_5$ is a field: $1^{-1} = 1$, $2^{-1} = 3$, $3^{-1} = 2$, $4^{-1} = 4$. In general, $\mathbb{Z}_p$ is a field exactly when $p$ is prime.

</details>

**Extra Practice: Complex Numbers & Fields (10 Problems)**

1. Express $\dfrac{3 + 4i}{1 - 2i}$ in the form $a + bi$.
2. Solve $z^2 + 2z + 5 = 0$ in $\mathbb{C}$.
3. Find $\lvert z\rvert$ and $\arg(z)$ for $z = -\sqrt{3} + i$.
4. Prove $\overline{z_1 z_2} = \overline{z_1}\,\overline{z_2}$ and $\lvert z_1 z_2\rvert = \lvert z_1\rvert\,\lvert z_2\rvert$.
5. Solve $z^4 + 16 = 0$ in $\mathbb{C}$.
6. Evaluate $1 + \omega + \dots + \omega^{n-1}$ where $\omega = e^{2\pi i/n}$ ($n \ge 2$).
7. Describe the locus $\lvert z - 1\rvert = \lvert z + i\rvert$ in the complex plane.
8. In the finite field $\mathbb{F}_5$, find $3^{-1}$ and solve $3x \equiv 2 \pmod 5$.
9. Show $\operatorname{Re}(z) = \dfrac{z + \bar{z}}{2}$ and $\operatorname{Im}(z) = \dfrac{z - \bar{z}}{2i}$.
10. Compute $(1 - i\sqrt{3})^6$.

<details markdown="1">
<summary>Answers & Hints</summary>

1. $-1 + 2i$.
2. $-1 \pm 2i$.
3. $2$, $5\pi/6$.
4. Expand in Cartesian or polar form.
5. $\pm\sqrt{2}(1 \pm i)$.
6. $0$.
7. Perpendicular bisector of $1$ and $-i$: $y = -x$.
8. $3^{-1} = 2$, $x = 4$.
9. Substitute $z = a + bi$.
10. $64$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $z = a + bi$, $i^2 = -1$; $\bar z = a - bi$; $|z|^2 = z\bar z$; $1/z = \bar z / |z|^2$.
- Polar form $z = re^{i\theta}$: multiplying multiplies moduli and adds angles, $z^n = r^n e^{in\theta}$; the equation $z^n = w$ has $n$ roots equally spaced on a circle.
- Multiplication by $a + bi$ is a linear map of $\mathbb{R}^2$ with matrix $\begin{bmatrix} a & -b \\ b & a \end{bmatrix}$ (rotation and scaling).
- A field is a set with four operations obeying the familiar rules: $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$, $\mathbb{F}_2$. Linear algebra works over any field.
</div>
