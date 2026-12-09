---
layout: post
title: "The Cauchy–Schwarz Inequality and Angles"
chapter: '07'
order: 2
lang: en
categories:
- chapter07
lesson_type: required
excerpt: "Prove |⟨u, v⟩| ≤ ‖u‖‖v‖, derive the triangle inequality, and define angles in any inner product space."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- state and prove the Cauchy–Schwarz inequality, including the equality condition;
- derive the triangle inequality for norms and distances;
- define and compute the angle between two vectors or two functions, and apply cosine similarity.

</div>

## 1. Opening Problem

In $\mathbb{R}^2$ we know $u \cdot v = \lVert u \rVert \lVert v \rVert \cos\theta$ (Chapter 01), so $\lvert u \cdot v \rvert \le \lVert u \rVert \lVert v \rVert$ holds automatically because $\lvert \cos\theta \rvert \le 1$. But for the integral inner product $\langle f, g \rangle = \int_0^1 f(x)g(x)\,dx$ on continuous functions, "the angle between two functions" has no meaning yet. Without an angle defined first, how do we know the ratio $\dfrac{\langle f, g \rangle}{\lVert f \rVert \lVert g \rVert}$ always lies in $[-1, 1]$ so that taking $\arccos$ is valid?

**Question:** How can we prove $\lvert \langle u, v \rangle \rvert \le \lVert u \rVert \lVert v \rVert$ solely from the three inner product axioms, so that we can define angles and establish the triangle inequality in every inner product space?

## 2. Intuition and Exploration

To bridge geometry and algebra, consider the difference vector $u - tv$ as $t$ varies over $\mathbb{R}$. Geometrically, $tv$ traces the line through $v$, and the distance from the tip of $u$ to that line is minimized when $u - tv$ is perpendicular to $v$. Since the squared length $\lVert u - tv \rVert^2$ is nonnegative for all $t$, this quadratic in $t$ cannot cross the horizontal axis at two distinct points—its discriminant must be $\le 0$. That non-positive discriminant condition is precisely the Cauchy–Schwarz inequality!

Once Cauchy–Schwarz is in place, the ratio $\dfrac{\langle u, v \rangle}{\lVert u \rVert \lVert v \rVert}$ is guaranteed to lie in $[-1, 1]$ regardless of whether the space is $\mathbb{R}^{100}$, a space of polynomials, or $C[a, b]$. This allows us to define an angle $\theta \in [0, \pi]$, extend Pythagoras' theorem to abstract objects, and prove that the straight path is always the shortest (the triangle inequality).

### Interactive Exploration

{% include interactive-frame.html path="interactives/chapter01/vecto_2d.html?mode=cs&lang=en" title="Interactive: the Cauchy–Schwarz inequality" description="The ratio ∣u·v∣ / (‖u‖‖v‖) never exceeds 1, and equals 1 exactly when u, v are parallel." height="620px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Cauchy–Schwarz).** In every inner product space, for all $u, v$:

$$
\lvert \langle u, v \rangle \rvert \le \lVert u \rVert\, \lVert v \rVert.
$$

Equality holds if and only if $u$ and $v$ are linearly dependent.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $v = 0$ both sides are $0$ and $u, v$ are linearly dependent. Assume $v \ne 0$. For every $t \in \mathbb{R}$,

$$
0 \le \lVert u - tv \rVert^2 = \lVert u \rVert^2 - 2t\langle u, v \rangle + t^2 \lVert v \rVert^2.
$$

Choosing $t = \langle u, v \rangle / \lVert v \rVert^2$ (the minimizer of the right side) gives

$$
0 \le \lVert u \rVert^2 - \frac{\langle u, v \rangle^2}{\lVert v \rVert^2},
$$

that is, $\langle u, v \rangle^2 \le \lVert u \rVert^2 \lVert v \rVert^2$. Equality holds exactly when $\lVert u - tv \rVert = 0$, i.e. $u = tv$.
</div>

The value $t = \langle u, v \rangle / \lVert v \rVert^2$ in the proof is no accident: $tv$ is the projection of $u$ onto the line through $v$ (Lesson 07-04), and the inequality simply states that "the remainder $u - tv$ has nonnegative length".

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Triangle inequality).** For all $u, v$: $\lVert u + v \rVert \le \lVert u \rVert + \lVert v \rVert$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** By Cauchy–Schwarz,

$$
\lVert u + v \rVert^2 = \lVert u \rVert^2 + 2\langle u, v \rangle + \lVert v \rVert^2 \le \lVert u \rVert^2 + 2\lVert u \rVert \lVert v \rVert + \lVert v \rVert^2 = (\lVert u \rVert + \lVert v \rVert)^2.
$$

Taking square roots (both sides are nonnegative) yields the inequality.
</div>

For distances: $d(u, w) \le d(u, v) + d(v, w)$. The straight path is the shortest, in every inner product space.

<div class="textbook-definition" markdown="1">
**Definition 1 (Angle, orthogonality).** For $u, v \ne 0$, Cauchy–Schwarz gives $-1 \le \dfrac{\langle u, v \rangle}{\lVert u \rVert \lVert v \rVert} \le 1$. The *angle* between $u$ and $v$ is the number $\theta \in [0, \pi]$ with

$$
\cos\theta = \frac{\langle u, v \rangle}{\lVert u \rVert\, \lVert v \rVert}.
$$

Vectors $u, v$ (possibly zero) are *orthogonal*, written $u \perp v$, if $\langle u, v \rangle = 0$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Pythagoras).** $u \perp v$ if and only if $\lVert u + v \rVert^2 = \lVert u \rVert^2 + \lVert v \rVert^2$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Expand $\lVert u + v \rVert^2 = \lVert u \rVert^2 + 2\langle u, v \rangle + \lVert v \rVert^2$. The identity $\lVert u + v \rVert^2 = \lVert u \rVert^2 + \lVert v \rVert^2$ is equivalent to $2\langle u, v \rangle = 0$, i.e. $u \perp v$.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (finite sums and integrals).** For the dot product on $\mathbb{R}^n$, Cauchy–Schwarz reads

$$
(u_1 v_1 + \dots + u_n v_n)^2 \le (u_1^2 + \dots + u_n^2)(v_1^2 + \dots + v_n^2).
$$

For the integral inner product on $C[a, b]$ it reads

$$
\left( \int_a^b f(x)g(x)\,dx \right)^2 \le \int_a^b f(x)^2\,dx \cdot \int_a^b g(x)^2\,dx.
$$

One proof gives both inequalities, although one is about finite sums and the other about integrals.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (angles in $\mathbb{R}^3$ and function spaces).**

- The angle between $u = (1, 0, 1)$ and $v = (0, 1, 1)$ in $\mathbb{R}^3$: $u \cdot v = 1$, $\lVert u \rVert = \lVert v \rVert = \sqrt{2}$, so $\cos\theta = 1/2$ and $\theta = \pi/3$.
- The angle between $f(x) = 1$ and $g(x) = x$ in $C[0, 1]$: by Lesson 07-01, $\langle 1, x \rangle = \tfrac{1}{2}$, $\lVert 1 \rVert = 1$, $\lVert x \rVert = 1/\sqrt{3}$. So $\cos\theta = \tfrac{1}{2} \cdot \sqrt{3} = \tfrac{\sqrt{3}}{2}$ and $\theta = \pi/6$.
- On $C[-\pi, \pi]$, $\langle \sin x, \cos x \rangle = \int_{-\pi}^{\pi} \sin x \cos x\, dx = 0$: these functions are orthogonal. This is the basis of Fourier series.
</div>

## 5. Applications

In text search and natural language processing, each document is represented by a word-count vector $d \in \mathbb{R}^N$, where $N$ is the vocabulary size. Two documents on the same topic have vectors pointing in "the same direction", even if one is ten times longer. So they are compared by *cosine similarity* $\cos\theta = \dfrac{d_1 \cdot d_2}{\lVert d_1 \rVert \lVert d_2 \rVert}$ rather than Euclidean distance: scaling a vector by a positive constant does not change the cosine. Modern semantic search systems and attention mechanisms in Transformers rely on this exact measure for neural-network embedding vectors.

## 6. Exercises and Extensions

**Tier 1 (Concept Check).** Let $u = (2, -1, 2)$ and $v = (1, 4, 1)$ in $\mathbb{R}^3$. Compute $\cos\theta$ between $u$ and $v$, and state whether $\theta$ is acute, right, or obtuse.

<details markdown="1">
<summary>Answer</summary>

$u \cdot v = 2(1) + (-1)(4) + 2(1) = 0$. Hence $\cos\theta = 0$ and $\theta = 90^\circ$ (a right angle).

</details>

**Tier 2 (Core Computation).** Verify the Cauchy–Schwarz inequality for $u = (1, 2, -2)$ and $v = (3, 0, 4)$, then compute $\cos\theta$ and $\lVert u + v \rVert$.

<details markdown="1">
<summary>Answer</summary>

$\lvert u \cdot v \rvert = \lvert 3 + 0 - 8 \rvert = 5$, while $\lVert u \rVert = \sqrt{1 + 4 + 4} = 3$ and $\lVert v \rVert = \sqrt{9 + 0 + 16} = 5$. Indeed $5 \le 3 \cdot 5 = 15$. We get $\cos\theta = -\frac{5}{15} = -\frac{1}{3}$, and $\lVert u + v \rVert = \lVert (4, 2, 2) \rVert = \sqrt{16 + 4 + 4} = 2\sqrt{6} \le 3 + 5 = 8$.

</details>

**Tier 3 (Application & Synthesis).** Use the Cauchy–Schwarz inequality in $\mathbb{R}^3$ to find the maximum value of $S = 2x + 3y + 6z$ subject to $x^2 + y^2 + z^2 = 4$. At which point $(x, y, z)$ is this maximum attained?

<details markdown="1">
<summary>Answer</summary>

Set $a = (2, 3, 6)$ and $b = (x, y, z)$. By Cauchy–Schwarz, $\lvert S \rvert = \lvert a \cdot b \rvert \le \lVert a \rVert \lVert b \rVert = \sqrt{4 + 9 + 36}\cdot \sqrt{4} = 7 \cdot 2 = 14$. The maximum $S = 14$ is attained when $b = c a$ with $c > 0$, giving $(x, y, z) = \frac{2}{7}(2, 3, 6) = \left(\frac{4}{7}, \frac{6}{7}, \frac{12}{7}\right)$.

</details>

**Tier 4 (Proof & Critical Thinking).** Prove that in any inner product space, equality in the triangle inequality $\lVert u + v \rVert = \lVert u \rVert + \lVert v \rVert$ (for nonzero $u, v$) holds if and only if $u = cv$ for some real $c > 0$.

<details markdown="1">
<summary>Answer</summary>

From the proof of Theorem 2, equality $\lVert u + v \rVert = \lVert u \rVert + \lVert v \rVert$ is equivalent to $\langle u, v \rangle = \lVert u \rVert \lVert v \rVert$ (without absolute value). By Theorem 1, $\lvert \langle u, v \rangle \rvert = \lVert u \rVert \lVert v \rVert$ holds if and only if $u = cv$ for some $c \in \mathbb{R}$. Substituting $u = cv$ gives $\langle cv, v \rangle = c\lVert v \rVert^2$ and $\lVert cv \rVert \lVert v \rVert = \lvert c \rvert \lVert v \rVert^2$. Thus $c = \lvert c \rvert$, and since $u \ne 0$, $c > 0$.

</details>

**Tier 5 (Challenge / Extension).** Let $A, B \in \mathbb{R}^{m \times n}$ carry the Frobenius inner product $\langle A, B \rangle = \operatorname{tr}(A^T B)$. Write out the Cauchy–Schwarz inequality for this pair of matrices, and prove that $\operatorname{tr}(A)^2 \le n \operatorname{tr}(A^T A)$ for every $n \times n$ square matrix $A$. When does equality hold?

**Additional Practice.**

**Exercise 1.** Compute the angle between $(1, 2, 2)$ and $(2, -1, 2)$, and between $(1, 1)$ and $(1, -1)$ for the inner product of Example 2 in Lesson 07-01.

<details>
<summary>Answer</summary>

$(1,2,2) \cdot (2,-1,2) = 2 - 2 + 4 = 4$ and both norms are $3$, so $\cos\theta = 4/9$, $\theta \approx 63.6^\circ$. With $M = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$: $\langle (1,1), (1,-1) \rangle = 2 - 1 + 1 - 1 = 1$, $\lVert (1,1) \rVert = \sqrt{5}$, $\lVert (1,-1) \rVert^2 = 2 - 1 - 1 + 1 = 1$. So $\cos\theta = 1/\sqrt{5}$, $\theta \approx 63.4^\circ$, not $90^\circ$ as with the dot product.

</details>

**Exercise 2.** Prove the Cauchy–Schwarz inequality for $\langle f, g \rangle = \int_0^1 f g$, then use it to show $\left(\int_0^1 f\right)^2 \le \int_0^1 f^2$ for every continuous $f$.

<details>
<summary>Answer</summary>

The proof of Theorem 1 uses only the axioms, so it applies verbatim: consider $0 \le \int_0^1 (f - tg)^2$ and choose $t = \int fg / \int g^2$. With $g = 1$: $\left(\int_0^1 f \cdot 1\right)^2 \le \int_0^1 f^2 \cdot \int_0^1 1 = \int_0^1 f^2$.

</details>

**Exercise 3.** For $a, b, c > 0$, prove $(a + b + c)\left(\tfrac{1}{a} + \tfrac{1}{b} + \tfrac{1}{c}\right) \ge 9$.

<details>
<summary>Answer</summary>

Apply Cauchy–Schwarz to $u = (\sqrt{a}, \sqrt{b}, \sqrt{c})$ and $v = (1/\sqrt{a}, 1/\sqrt{b}, 1/\sqrt{c})$: $(u \cdot v)^2 = 9 \le \lVert u \rVert^2 \lVert v \rVert^2$, which is the claim. Equality when $a = b = c$.

</details>

**Exercise 4.** Prove: if $u \perp v$ then $\lVert u - v \rVert = \lVert u + v \rVert$. Explain with a rectangle.

<details>
<summary>Answer</summary>

$\lVert u \pm v \rVert^2 = \lVert u \rVert^2 \pm 2\langle u, v \rangle + \lVert v \rVert^2 = \lVert u \rVert^2 + \lVert v \rVert^2$. The parallelogram on perpendicular $u, v$ is a rectangle, and the diagonals $u + v$, $u - v$ of a rectangle are equal.

</details>

**Exercise 5 (advanced).** Prove $\lvert \lVert u \rVert - \lVert v \rVert \rvert \le \lVert u - v \rVert$.

<details>
<summary>Answer</summary>

The triangle inequality for $u = (u - v) + v$ gives $\lVert u \rVert - \lVert v \rVert \le \lVert u - v \rVert$. Swapping $u$ and $v$ gives $\lVert v \rVert - \lVert u \rVert \le \lVert u - v \rVert$.

</details>

**Exercise 6 (basic).** Find the angle $\theta$ between $u = (1, -2, 2)$ and $v = (2, 2, -1)$ in $\mathbb{R}^3$ with the standard dot product.

<details markdown="1">
<summary>Answer</summary>

$u \cdot v = 2 - 4 - 2 = -4$, $\lVert u \rVert = 3$, and $\lVert v \rVert = 3$. Hence $\cos\theta = -\frac{4}{9}$, so $\theta = \arccos(-4/9) \approx 116.4^\circ$.

</details>

**Exercise 7 (basic).** In $C[0, 1]$ with $\langle f, g \rangle = \int_0^1 f(x)g(x)\,dx$, find $\cos\theta$ between $f(x) = 1$ and $g(x) = x$.

<details markdown="1">
<summary>Answer</summary>

$\langle 1, x \rangle = \int_0^1 x\,dx = \frac{1}{2}$, $\lVert 1 \rVert = 1$, and $\lVert x \rVert = \sqrt{\int_0^1 x^2\,dx} = \frac{1}{\sqrt{3}}$. Thus $\cos\theta = \frac{1/2}{1 \cdot 1/\sqrt{3}} = \frac{\sqrt{3}}{2}$, giving an angle of $30^\circ$.

</details>

**Exercise 8 (applied).** Two documents have term-frequency vectors $d_1 = (3, 1, 0, 2)$ and $d_2 = (6, 2, 0, 4)$, while a third has $d_3 = (0, 1, 4, 0)$. Compute the cosine similarity between $(d_1, d_2)$ and between $(d_1, d_3)$, and explain why document length does not affect cosine similarity.

<details markdown="1">
<summary>Answer</summary>

Since $d_2 = 2d_1$, $\cos(d_1, d_2) = 1$ (identical word proportions). For $d_1$ and $d_3$: $d_1 \cdot d_3 = 1$, $\lVert d_1 \rVert = \sqrt{14}$, $\lVert d_3 \rVert = \sqrt{17}$, so $\cos(d_1, d_3) = \frac{1}{\sqrt{238}} \approx 0.065$. Dividing by $\lVert d_i \rVert \lVert d_j \rVert$ cancels any positive scaling of a document vector.

</details>

**Exercise 9 (applied).** Using Cauchy–Schwarz, prove that for any real numbers $x_1, \dots, x_n$, $\left(\sum_{i=1}^n x_i\right)^2 \le n \sum_{i=1}^n x_i^2$. When does equality hold?

<details markdown="1">
<summary>Answer</summary>

Apply Cauchy–Schwarz to $u = (x_1, \dots, x_n)$ and $v = (1, \dots, 1)$ in $\mathbb{R}^n$: $(u \cdot v)^2 \le \lVert u \rVert^2 \lVert v \rVert^2$, which is $\left(\sum x_i\right)^2 \le n \sum x_i^2$. Equality holds when $u$ is a scalar multiple of $v$, i.e., $x_1 = x_2 = \dots = x_n$.

</details>

**Exercise 10 (applied).** Verify the triangle inequality $\lVert u + v \rVert \le \lVert u \rVert + \lVert v \rVert$ for $u = (3, 4)$ and $v = (5, -12)$. In general, when does equality hold?

<details markdown="1">
<summary>Answer</summary>

$u + v = (8, -8)$ has $\lVert u + v \rVert = 8\sqrt{2} \approx 11.31$, while $\lVert u \rVert + \lVert v \rVert = 5 + 13 = 18$, so $8\sqrt{2} < 18$. Equality holds in general when $u = 0$, $v = 0$, or $u = cv$ with $c > 0$ (same direction).

</details>

**Exercise 11 (advanced).** Let $u, v$ be vectors in an inner product space $V$. Prove the Pythagorean theorem: $\lVert u + v \rVert^2 = \lVert u \rVert^2 + \lVert v \rVert^2$ if and only if $u \perp v$.

<details markdown="1">
<summary>Answer</summary>

Expanding gives $\lVert u + v \rVert^2 = \langle u + v, u + v \rangle = \lVert u \rVert^2 + 2\langle u, v \rangle + \lVert v \rVert^2$. Thus $\lVert u + v \rVert^2 = \lVert u \rVert^2 + \lVert v \rVert^2 \iff 2\langle u, v \rangle = 0 \iff u \perp v$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Cauchy–Schwarz: $\lvert \langle u, v \rangle \rvert \le \lVert u \rVert \lVert v \rVert$, with equality when $u, v$ are linearly dependent; proved from $\lVert u - tv \rVert^2 \ge 0$.
- Consequence: the triangle inequality $\lVert u + v \rVert \le \lVert u \rVert + \lVert v \rVert$.
- Angle: $\cos\theta = \langle u, v \rangle / (\lVert u \rVert \lVert v \rVert)$; orthogonal when $\langle u, v \rangle = 0$; Pythagoras holds if and only if $u \perp v$.
- Cosine similarity compares directions and ignores lengths.
</div>
