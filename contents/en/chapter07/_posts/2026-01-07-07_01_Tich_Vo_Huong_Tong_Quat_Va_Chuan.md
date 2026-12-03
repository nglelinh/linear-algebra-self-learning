---
layout: post
title: "General Inner Products and Norms"
chapter: '07'
order: 1
owner: Nguyen Le Linh
lang: en
categories:
- chapter07
lesson_type: required
excerpt: "Abstract inner products, and the norm and distance they induce, in ℝⁿ and in function spaces."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- check whether a form $\langle \cdot, \cdot \rangle$ is an inner product using the axioms;
- compute norms and distances for a given inner product, including weighted and integral inner products;
- write an inner product on $\mathbb{R}^n$ in the form $u^T M v$.

</div>

## A motivating example

A shop records two quantities per product: price (millions of dong) and mass (kg). Products $u = (2, 10)$ and $v = (3, 10)$ are at Euclidean distance $\lVert u - v \rVert = 1$. If mass is recorded in grams instead, the same products become $(2, 10000)$ and $(3, 10000)$ and the distance is still 1; but two products differing by 1 kg now have distance 1000 instead of 1. "Distance" depends on how we weigh the components.

A general inner product lets us choose that weighting while keeping the basic geometric properties. It also lets us measure "angles" and "lengths" of objects that are not arrows, such as functions.

## Definition

<div class="textbook-definition" markdown="1">
**Definition 1 (Inner product).** Let $V$ be a real vector space. An *inner product* on $V$ assigns to each pair $u, v \in V$ a real number $\langle u, v \rangle$ such that for all $u, v, w \in V$ and $c \in \mathbb{R}$:

1. *symmetry*: $\langle u, v \rangle = \langle v, u \rangle$;
2. *linearity in the first argument*: $\langle u + w, v \rangle = \langle u, v \rangle + \langle w, v \rangle$ and $\langle cu, v \rangle = c\langle u, v \rangle$;
3. *positive definiteness*: $\langle v, v \rangle \ge 0$, and $\langle v, v \rangle = 0$ only when $v = 0$.

A space $V$ with an inner product is an *inner product space*.
</div>

Symmetry plus linearity in the first argument give linearity in the second as well. The usual dot product $u \cdot v = u_1 v_1 + \dots + u_n v_n$ on $\mathbb{R}^n$ (Chapter 01) satisfies all three axioms.

<div class="textbook-definition" markdown="1">
**Definition 2 (Norm and distance).** In an inner product space, the *norm* (length) of $v$ is $\lVert v \rVert = \sqrt{\langle v, v \rangle}$, and the *distance* between $u$ and $v$ is $d(u, v) = \lVert u - v \rVert$. A vector of norm 1 is a *unit vector*.
</div>

The norm satisfies $\lVert cv \rVert = \lvert c \rvert\, \lVert v \rVert$, and $\lVert v \rVert = 0$ only when $v = 0$. The triangle inequality $\lVert u + v \rVert \le \lVert u \rVert + \lVert v \rVert$ needs Cauchy–Schwarz and is proved in Lesson 07-02.

## Inner products on $\mathbb{R}^n$ of the form $u^T M v$

<div class="textbook-example" markdown="1">
**Example 1 (weighted inner product).** For numbers $w_1, \dots, w_n > 0$,

$$
\langle u, v \rangle = w_1 u_1 v_1 + \dots + w_n u_n v_n
$$

is an inner product on $\mathbb{R}^n$: symmetry and linearity are clear, and $\langle v, v \rangle = \sum w_i v_i^2 \ge 0$, with equality only when every $v_i = 0$. The weight $w_i$ says how much component $i$ "matters", just as in the motivating example.
</div>

More generally, for a symmetric $n \times n$ matrix $M$, set $\langle u, v \rangle_M = u^T M v$. Symmetry and linearity always hold; axiom 3 holds exactly when $v^T M v > 0$ for every $v \ne 0$. Such a matrix is called *positive definite* and is studied in Chapter 10.

<div class="textbook-example" markdown="1">
**Example 2.** On $\mathbb{R}^2$, consider

$$
\langle u, v \rangle = 2u_1 v_1 + u_1 v_2 + u_2 v_1 + u_2 v_2 = u^T \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix} v.
$$

Then $\langle v, v \rangle = 2v_1^2 + 2v_1 v_2 + v_2^2 = v_1^2 + (v_1 + v_2)^2$, which is $\ge 0$ and equals $0$ only when $v_1 = 0$ and $v_1 + v_2 = 0$, i.e. $v = 0$. So this is an inner product. Under it, $\lVert e_1 \rVert = \sqrt{2}$, $\lVert e_2 \rVert = 1$ and $\langle e_1, e_2 \rangle = 1 \ne 0$: the standard basis vectors are no longer perpendicular.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (not inner products).** The formula $\langle u, v \rangle = u_1 v_1 - u_2 v_2$ is symmetric and linear, but $\langle e_2, e_2 \rangle = -1 < 0$, violating axiom 3. Nor is $\langle u, v \rangle = u_1 v_1$: $\langle e_2, e_2 \rangle = 0$ although $e_2 \ne 0$.
</div>

## Inner products on function spaces

<div class="textbook-example" markdown="1">
**Example 4.** On the space $C[a, b]$ of continuous functions on $[a, b]$, set

$$
\langle f, g \rangle = \int_a^b f(x)\, g(x)\, dx.
$$

Symmetry and linearity follow from properties of the integral. For axiom 3: $\langle f, f \rangle = \int_a^b f(x)^2\, dx \ge 0$, and if a continuous $f$ is nonzero at some point, then $f^2 > 0$ on a small interval around it, so the integral is positive. This is an inner product.

On $[0, 1]$: $\langle 1, x \rangle = \int_0^1 x\, dx = \tfrac{1}{2}$, $\lVert x \rVert^2 = \int_0^1 x^2\, dx = \tfrac{1}{3}$, and the distance between $f(x) = 1$ and $g(x) = x$ is

$$
\lVert 1 - x \rVert = \sqrt{\int_0^1 (1 - x)^2\, dx} = \frac{1}{\sqrt{3}}.
$$
</div>

This distance measures the "root mean square" discrepancy between the functions, unlike the maximum discrepancy $\max \lvert f - g \rvert = 1$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Parallelogram law).** In every inner product space,

$$
\lVert u + v \rVert^2 + \lVert u - v \rVert^2 = 2\lVert u \rVert^2 + 2\lVert v \rVert^2.
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Expand by linearity: $\lVert u \pm v \rVert^2 = \langle u \pm v, u \pm v \rangle = \lVert u \rVert^2 \pm 2\langle u, v \rangle + \lVert v \rVert^2$. Adding the two identities cancels the terms $\pm 2\langle u, v \rangle$.
</div>

Consequently the inner product can be recovered from the norm via $\langle u, v \rangle = \tfrac{1}{4}\left(\lVert u + v \rVert^2 - \lVert u - v \rVert^2\right)$. The "max" norm $\max_i \lvert v_i \rvert$ fails the parallelogram law (try $u = e_1$, $v = e_2$), so it does not come from any inner product.

## Application: Mahalanobis distance

In statistics, when features have different standard deviations and are correlated, Euclidean distance misjudges how "unusual" a point is. The Mahalanobis distance uses the inner product $\langle u, v \rangle = u^T \Sigma^{-1} v$, where $\Sigma$ is the covariance matrix. When the features are independent it is the weighted inner product with $w_i = 1/\sigma_i^2$: each component is measured in units of its own standard deviation, which resolves the units problem of the motivating example.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter01/vecto_2d.html?mode=dot" title="Interactive: inner product, norm and angle" description="Drag u and v: u·v, ‖u‖, cos θ and the projection update live (Vietnamese UI)." height="620px" %}

## Exercises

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

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Inner product: symmetric, linear, positive definite. Norm $\lVert v \rVert = \sqrt{\langle v, v \rangle}$, distance $\lVert u - v \rVert$.
- On $\mathbb{R}^n$: $\langle u, v \rangle = u^T M v$ with $M$ symmetric positive definite; weighted inner products are a special case.
- On continuous functions: $\langle f, g \rangle = \int_a^b f g$.
- A norm coming from an inner product satisfies the parallelogram law.
</div>
