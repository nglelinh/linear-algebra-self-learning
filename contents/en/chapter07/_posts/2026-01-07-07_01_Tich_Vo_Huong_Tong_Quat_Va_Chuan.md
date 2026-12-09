---
layout: post
title: "General Inner Products and Norms"
chapter: '07'
order: 1
lang: en
categories:
- chapter07
lesson_type: required
excerpt: "Abstract inner products, and the norm and distance they induce, in ℝⁿ and in function spaces."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- check whether a form $\langle \cdot, \cdot \rangle$ is an inner product using the three axioms;
- compute norms and distances for a given inner product, including weighted and integral inner products;
- write an inner product on $\mathbb{R}^n$ in the form $u^T M v$;
- test whether a norm comes from an inner product using the parallelogram law.

</div>

## 1. Opening Problem

A shop records two quantities per product: price (millions of dong) and mass (kg). Products $u = (2, 10)$ and $v = (3, 10)$ are at Euclidean distance $\lVert u - v \rVert = 1$. If mass is recorded in grams instead, the same products become $(2, 10000)$ and $(3, 10000)$ and the distance between them is still $1$; but two products with the same price differing by $1\text{ kg}$ now have Euclidean distance $1000$ instead of $1$. Clearly, "distance" depends on units and how we weigh the components.

**Question:** How can we define a general notion of length, angle, and distance that allows custom weighting—and even applies to functions or matrices—while keeping all our familiar geometric properties?

## 2. Intuition and Exploration

The standard dot product $u \cdot v = u_1 v_1 + \dots + u_n v_n$ in $\mathbb{R}^n$ is the engine behind length ($\lVert v \rVert = \sqrt{v \cdot v}$), distance ($\lVert u - v \rVert$), and perpendicularity ($u \cdot v = 0$). To generalize this to any real vector space $V$, we drop the rigid coordinate formula and keep the **three core algebraic properties** of $u \cdot v$: symmetry, linearity, and positive definiteness.

When we replace the Euclidean dot product with a weighted inner product or a symmetric positive definite matrix ($\langle u, v \rangle = u^T M v$), the unit circle $\lVert v \rVert = 1$ stretches into an ellipse, and vectors that were perpendicular in the Euclidean sense may no longer be perpendicular—instead, we obtain a geometry tailored to the scale of the data. Likewise, on the space $C[a, b]$ of continuous functions, replacing a finite sum with an integral $\int_a^b f(x)g(x)\,dx$ lets us measure the "length" of a function and the "root mean square distance" between two functions.

### Interactive Exploration

{% include interactive-frame.html path="interactives/chapter01/vecto_2d.html?mode=dot&lang=en" title="Interactive: inner product, norm and angle" description="Drag u and v: u·v, ‖u‖, cos θ and the projection update live." height="620px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Inner product).** Let $V$ be a real vector space. An *inner product* on $V$ assigns to each pair $u, v \in V$ a real number $\langle u, v \rangle$ such that for all $u, v, w \in V$ and $c \in \mathbb{R}$:

1. *symmetry*: $\langle u, v \rangle = \langle v, u \rangle$;
2. *linearity in the first argument*: $\langle u + w, v \rangle = \langle u, v \rangle + \langle w, v \rangle$ and $\langle cu, v \rangle = c\langle u, v \rangle$;
3. *positive definiteness*: $\langle v, v \rangle \ge 0$, and $\langle v, v \rangle = 0$ only when $v = 0$.

A space $V$ with an inner product is an *inner product space*.
</div>

Symmetry plus linearity in the first argument give linearity in the second argument as well: $\langle u, v + w \rangle = \langle u, v \rangle + \langle u, w \rangle$ and $\langle u, cv \rangle = c\langle u, v \rangle$. The usual dot product $u \cdot v = u_1 v_1 + \dots + u_n v_n$ on $\mathbb{R}^n$ (Chapter 01) satisfies all three axioms.

<div class="textbook-definition" markdown="1">
**Definition 2 (Norm and distance).** In an inner product space, the *norm* (length) of $v$ is $\lVert v \rVert = \sqrt{\langle v, v \rangle}$, and the *distance* between $u$ and $v$ is $d(u, v) = \lVert u - v \rVert$. A vector of norm $1$ is a *unit vector*.
</div>

The norm satisfies $\lVert cv \rVert = \lvert c \rvert\, \lVert v \rVert$, and $\lVert v \rVert = 0$ only when $v = 0$. The triangle inequality $\lVert u + v \rVert \le \lVert u \rVert + \lVert v \rVert$ needs Cauchy–Schwarz and is proved in Lesson 07-02.

On $\mathbb{R}^n$, for a symmetric $n \times n$ matrix $M$, set $\langle u, v \rangle_M = u^T M v$. Symmetry and linearity always hold; axiom 3 holds exactly when $v^T M v > 0$ for every $v \ne 0$. Such a matrix is called *positive definite* and is studied in Chapter 10.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Parallelogram law).** In every inner product space,

$$
\lVert u + v \rVert^2 + \lVert u - v \rVert^2 = 2\lVert u \rVert^2 + 2\lVert v \rVert^2.
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Expand by linearity: $\lVert u \pm v \rVert^2 = \langle u \pm v, u \pm v \rangle = \lVert u \rVert^2 \pm 2\langle u, v \rangle + \lVert v \rVert^2$. Adding the two identities cancels the terms $\pm 2\langle u, v \rangle$.
</div>

A key consequence is the *polarization identity*: the inner product can be recovered from the norm via $\langle u, v \rangle = \tfrac{1}{4}\left(\lVert u + v \rVert^2 - \lVert u - v \rVert^2\right)$. The "max" norm $\max_i \lvert v_i \rvert$ fails the parallelogram law (try $u = e_1$, $v = e_2$), so it does not come from any inner product.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (weighted inner product).** For numbers $w_1, \dots, w_n > 0$,

$$
\langle u, v \rangle = w_1 u_1 v_1 + \dots + w_n u_n v_n
$$

is an inner product on $\mathbb{R}^n$: symmetry and linearity are clear, and $\langle v, v \rangle = \sum w_i v_i^2 \ge 0$, with equality only when every $v_i = 0$. The weight $w_i$ says how much component $i$ "matters", resolving the units problem in the opening problem.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (matrix form $u^T M v$).** On $\mathbb{R}^2$, consider

$$
\langle u, v \rangle = 2u_1 v_1 + u_1 v_2 + u_2 v_1 + u_2 v_2 = u^T \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix} v.
$$

Then $\langle v, v \rangle = 2v_1^2 + 2v_1 v_2 + v_2^2 = v_1^2 + (v_1 + v_2)^2$, which is $\ge 0$ and equals $0$ only when $v_1 = 0$ and $v_1 + v_2 = 0$, i.e. $v = 0$. So this is an inner product. Under it, $\lVert e_1 \rVert = \sqrt{2}$, $\lVert e_2 \rVert = 1$ and $\langle e_1, e_2 \rangle = 1 \ne 0$: the standard basis vectors are no longer perpendicular.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (not inner products).** The formula $\langle u, v \rangle = u_1 v_1 - u_2 v_2$ is symmetric and linear, but $\langle e_2, e_2 \rangle = -1 < 0$, violating axiom 3. Nor is $\langle u, v \rangle = u_1 v_1$: $\langle e_2, e_2 \rangle = 0$ although $e_2 \ne 0$.
</div>

<div class="textbook-example" markdown="1">
**Example 4 (function spaces).** On the space $C[a, b]$ of continuous functions on $[a, b]$, set

$$
\langle f, g \rangle = \int_a^b f(x)\, g(x)\, dx.
$$

Symmetry and linearity follow from properties of the integral. For axiom 3: $\langle f, f \rangle = \int_a^b f(x)^2\, dx \ge 0$, and if a continuous $f$ is nonzero at some point, then $f^2 > 0$ on a small interval around it, so the integral is positive. This is an inner product.

On $[0, 1]$: $\langle 1, x \rangle = \int_0^1 x\, dx = \tfrac{1}{2}$, $\lVert x \rVert^2 = \int_0^1 x^2\, dx = \tfrac{1}{3}$, and the distance between $f(x) = 1$ and $g(x) = x$ is

$$
\lVert 1 - x \rVert = \sqrt{\int_0^1 (1 - x)^2\, dx} = \frac{1}{\sqrt{3}}.
$$

This distance measures the "root mean square" discrepancy between the functions, unlike the maximum discrepancy $\max \lvert f - g \rvert = 1$.
</div>

## 5. Applications

In statistics and machine learning, when features have different standard deviations and are correlated, Euclidean distance misjudges how "unusual" a data point is. The *Mahalanobis distance* uses the inner product $\langle u, v \rangle = u^T \Sigma^{-1} v$, where $\Sigma$ is the covariance matrix. When the features are independent, $\Sigma$ is diagonal and this becomes the weighted inner product with $w_i = 1/\sigma_i^2$: each component is measured in units of its own standard deviation, which resolves the units problem of the opening problem.

## 6. Exercises and Extensions

**Tier 1 (Concept Check).** Let $u = (1, -2)$ and $v = (3, 1)$ in $\mathbb{R}^2$ with the weighted inner product $\langle u, v \rangle = 2u_1 v_1 + 5u_2 v_2$. Compute $\langle u, v \rangle$ and $\lVert u \rVert$.

<details markdown="1">
<summary>Answer</summary>

$\langle u, v \rangle = 2(1)(3) + 5(-2)(1) = 6 - 10 = -4$. $\lVert u \rVert = \sqrt{2(1)^2 + 5(-2)^2} = \sqrt{22}$.

</details>

**Tier 2 (Core Computation).** Verify that $\langle u, v \rangle = u_1 v_1 + 2u_1 v_2 + 2u_2 v_1 + 5u_2 v_2$ defines an inner product on $\mathbb{R}^2$, and compute the distance $d((1, 0), (0, 1))$ under this inner product.

<details markdown="1">
<summary>Answer</summary>

This form is $u^T M v$ with symmetric $M = \begin{bmatrix} 1 & 2 \\ 2 & 5 \end{bmatrix}$. We have $\langle v, v \rangle = v_1^2 + 4v_1 v_2 + 5v_2^2 = (v_1 + 2v_2)^2 + v_2^2 \ge 0$, equal to $0$ only when $v_2 = 0$ and $v_1 + 2v_2 = 0$, i.e. $v = 0$. So it is an inner product. For $w = (1, 0) - (0, 1) = (1, -1)$: $d = \lVert w \rVert = \sqrt{(1 - 2)^2 + (-1)^2} = \sqrt{2}$.

</details>

**Tier 3 (Application & Synthesis).** On the space $P_1$ of polynomials of degree $\le 1$, use the inner product $\langle p, q \rangle = \int_0^1 p(x) q(x)\, dx$. Find all real values $c$ for which $p(x) = x - c$ is orthogonal to $q(x) = 1$, and compute the distance between $1$ and $x$ on $[0, 1]$.

<details markdown="1">
<summary>Answer</summary>

$\langle x - c, 1 \rangle = \int_0^1 (x - c)\,dx = \tfrac{1}{2} - c = 0 \implies c = \tfrac{1}{2}$. The distance is $d(1, x) = \sqrt{\int_0^1 (1 - x)^2\,dx} = \frac{1}{\sqrt{3}}$.

</details>

**Tier 4 (Proof & Critical Thinking).** Prove that in any real inner product space $V$, the induced norm satisfies homogeneity: $\lVert cv \rVert = \lvert c \rvert\, \lVert v \rVert$ for all $c \in \mathbb{R}$ and $v \in V$.

<details markdown="1">
<summary>Answer</summary>

By linearity in both arguments, $\lVert cv \rVert^2 = \langle cv, cv \rangle = c\langle v, cv \rangle = c^2 \langle v, v \rangle = c^2 \lVert v \rVert^2$. Taking square roots (with $\sqrt{c^2} = \lvert c \rvert$) gives $\lVert cv \rVert = \lvert c \rvert\, \lVert v \rVert$.

</details>

**Tier 5 (Challenge / Extension).** Consider the $L^p$ norm on $\mathbb{R}^2$ defined by $\lVert v \rVert_p = (\lvert v_1 \rvert^p + \lvert v_2 \rvert^p)^{1/p}$ for $1 \le p < \infty$. By testing $u = (1, 0)$ and $v = (0, 1)$ in the parallelogram law, determine which values of $p$ can come from an inner product. What happens to the unit ball of $\lVert v \rVert_p$ as $p \to \infty$?

**Additional Practice.**

**Exercise 1.** With the inner product of Example 2, compute $\lVert (1, 1) \rVert$ and $\langle (1, 0), (1, -2) \rangle$.

<details>
<summary>Answer</summary>

$\langle (1,1), (1,1) \rangle = 2 + 1 + 1 + 1 = 5$, so $\lVert (1, 1) \rVert = \sqrt{5}$. $\langle (1,0), (1,-2) \rangle = 2 \cdot 1 \cdot 1 + 1 \cdot (-2) + 0 + 0 = 0$: these two vectors are perpendicular for the new inner product.

</details>

**Exercise 2.** For which $k$ is $\langle u, v \rangle = u_1 v_1 + k u_2 v_2$ an inner product on $\mathbb{R}^2$?

<details>
<summary>Answer</summary>

For $k > 0$. If $k \le 0$ then $\langle e_2, e_2 \rangle = k \le 0$ although $e_2 \ne 0$.

</details>

**Exercise 3.** In $C[0, 1]$ with the integral inner product, compute $\lVert x^2 \rVert$ and $\langle x, x^2 \rangle$.

<details>
<summary>Answer</summary>

$\lVert x^2 \rVert^2 = \int_0^1 x^4\, dx = \tfrac{1}{5}$, so $\lVert x^2 \rVert = 1/\sqrt{5}$. $\langle x, x^2 \rangle = \int_0^1 x^3\, dx = \tfrac{1}{4}$.

</details>

**Exercise 4.** Check that $\langle A, B \rangle = \operatorname{tr}(A^T B)$ is an inner product on the space of $m \times n$ matrices, and that its norm is $\sqrt{\sum_{i,j} a_{ij}^2}$.

<details>
<summary>Answer</summary>

$\operatorname{tr}(A^T B) = \sum_{i,j} a_{ij} b_{ij}$, which is the dot product after stacking the entries into one long vector of length $mn$. So the axioms hold, and $\langle A, A \rangle = \sum a_{ij}^2$. This norm is the Frobenius norm.

</details>

**Exercise 5 (advanced).** Prove that the norm $\lVert v \rVert_1 = \lvert v_1 \rvert + \lvert v_2 \rvert$ on $\mathbb{R}^2$ does not come from any inner product.

<details>
<summary>Answer</summary>

With $u = e_1$, $v = e_2$: $\lVert u + v \rVert_1^2 + \lVert u - v \rVert_1^2 = 4 + 4 = 8$, while $2\lVert u \rVert_1^2 + 2\lVert v \rVert_1^2 = 4$. The parallelogram law fails, so by Theorem 1 no inner product produces this norm.

</details>

**Exercise 6 (basic).** On $\mathbb{R}^2$, consider the inner product $\langle u, v \rangle = 3u_1 v_1 + 2u_2 v_2$. Compute $\langle (2, -1), (1, 3) \rangle$, $\lVert (2, -1) \rVert$, and the distance $d((2, -1), (1, 3))$.

<details markdown="1">
<summary>Answer</summary>

$\langle (2, -1), (1, 3) \rangle = 3(2)(1) + 2(-1)(3) = 0$ (orthogonal). $\lVert (2, -1) \rVert = \sqrt{3(4) + 2(1)} = \sqrt{14}$. The difference is $(1, -4)$, so $d = \sqrt{3(1) + 2(16)} = \sqrt{35}$.

</details>

**Exercise 7 (basic).** For which values of $c \in \mathbb{R}$ does $M = \begin{bmatrix} 2 & c \\ c & 5 \end{bmatrix}$ define a valid inner product $\langle u, v \rangle = u^T M v$ on $\mathbb{R}^2$?

<details markdown="1">
<summary>Answer</summary>

$M$ is already symmetric. For $u^T M u = 2u_1^2 + 2c u_1 u_2 + 5u_2^2 > 0$ for all $u \ne 0$, we need $\det M = 10 - c^2 > 0$, i.e., $-\sqrt{10} < c < \sqrt{10}$.

</details>

**Exercise 8 (applied).** On $P_2$, define $\langle p, q \rangle = p(-1)q(-1) + p(0)q(0) + p(1)q(1)$. Verify positive-definiteness and compute $\lVert x^2 \rVert$.

<details markdown="1">
<summary>Answer</summary>

Clearly $\langle p, p \rangle = p(-1)^2 + p(0)^2 + p(1)^2 \ge 0$. If $\langle p, p \rangle = 0$, then $p(-1) = p(0) = p(1) = 0$; since $p$ has degree $\le 2$ with $3$ distinct roots, $p \equiv 0$. For $p(x) = x^2$, $\lVert x^2 \rVert^2 = (-1)^4 + 0^4 + 1^4 = 2$, so $\lVert x^2 \rVert = \sqrt{2}$.

</details>

**Exercise 9 (applied).** In a Mahalanobis distance setting with $\Sigma^{-1} = \begin{bmatrix} 4 & 0 \\ 0 & 1 \end{bmatrix}$, compare $x = (1, 0)$ and $y = (0, 2)$ relative to the origin $(0, 0)$. Which has larger Euclidean norm, and how do their Mahalanobis norms $\sqrt{z^T \Sigma^{-1} z}$ compare?

<details markdown="1">
<summary>Answer</summary>

Euclidean norms: $\lVert x \rVert_2 = 1 < \lVert y \rVert_2 = 2$. Mahalanobis norms: $\sqrt{x^T \Sigma^{-1} x} = \sqrt{4 \cdot 1^2} = 2$ and $\sqrt{y^T \Sigma^{-1} y} = \sqrt{1 \cdot 2^2} = 2$: they are equal, because the second direction has $4$ times the variance, making a deviation of $2$ along it equivalent to $1$ along the first.

</details>

**Exercise 10 (applied).** On $C[0, 1]$, use the weighted inner product $\langle f, g \rangle = \int_0^1 (1 + x) f(x) g(x)\,dx$ to compute $\langle 1, x \rangle$ and $\lVert 1 \rVert$.

<details markdown="1">
<summary>Answer</summary>

$\langle 1, x \rangle = \int_0^1 (x + x^2)\,dx = \frac{1}{2} + \frac{1}{3} = \frac{5}{6}$. Also $\lVert 1 \rVert^2 = \int_0^1 (1 + x)\,dx = \frac{3}{2}$, so $\lVert 1 \rVert = \sqrt{\frac{3}{2}}$.

</details>

**Exercise 11 (advanced).** Prove the polarization identity in any real inner product space: $\langle u, v \rangle = \frac{1}{4}\left(\lVert u + v \rVert^2 - \lVert u - v \rVert^2\right)$.

<details markdown="1">
<summary>Answer</summary>

Expand $\lVert u + v \rVert^2 = \lVert u \rVert^2 + 2\langle u, v \rangle + \lVert v \rVert^2$ and $\lVert u - v \rVert^2 = \lVert u \rVert^2 - 2\langle u, v \rangle + \lVert v \rVert^2$. Subtracting gives $4\langle u, v \rangle$, and dividing by $4$ yields the identity.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Inner product: symmetric, linear, positive definite. Norm $\lVert v \rVert = \sqrt{\langle v, v \rangle}$, distance $\lVert u - v \rVert$.
- On $\mathbb{R}^n$: $\langle u, v \rangle = u^T M v$ with $M$ symmetric positive definite; weighted inner products are a special case.
- On continuous functions: $\langle f, g \rangle = \int_a^b f(x) g(x)\, dx$.
- A norm coming from an inner product satisfies the parallelogram law $\lVert u + v \rVert^2 + \lVert u - v \rVert^2 = 2\lVert u \rVert^2 + 2\lVert v \rVert^2$.
</div>
