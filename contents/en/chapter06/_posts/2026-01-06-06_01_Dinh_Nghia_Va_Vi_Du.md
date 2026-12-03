---
layout: post
title: "Linear maps: definition and examples"
chapter: '06'
order: 1
owner: Nguyen Le Linh
lang: en
categories:
- chapter06
lesson_type: required
excerpt: "Maps that preserve addition and scaling; linear and nonlinear examples; a linear map is determined by the images of a basis."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state the definition of a linear map and check whether a map is linear;
- give examples of linear maps on $\mathbb{R}^n$, polynomials and matrices, and nonlinear examples;
- use $T(0) = 0$ to rule out non-linear maps quickly;
- compute $T(v)$ from the images of basis vectors.

</div>

## A motivating example

Rotating the plane by $90^\circ$ about the origin sends $(x, y)$ to $(-y, x)$. Rotating a sum of two vectors is the same as rotating each and adding: the parallelogram spanned by $u, v$ rotates as a whole, so its diagonal $u + v$ goes with it. Doubling a vector and then rotating is the same as rotating and then doubling. After the rotation the coordinate grid is still a grid: parallel, evenly spaced lines stay parallel and evenly spaced.

By contrast, $f(x, y) = (x^2, y)$ bends the grid: the vertical lines $x = 1$ and $x = 2$ go to $x = 1$ and $x = 4$, no longer evenly spaced. This lesson turns the "keeps the grid" property into a definition.

## Definition

<div class="textbook-definition" markdown="1">
**Definition 1 (Linear map).** Let $V, W$ be vector spaces. A map $T : V \to W$ is *linear* if for all $u, v \in V$ and all $c \in \mathbb{R}$:

1. $T(u + v) = T(u) + T(v)$;
2. $T(cv) = c\,T(v)$.

When $V = W$, $T$ is also called a *linear operator* (or linear transformation) on $V$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $T$ is linear, then $T(0) = 0$, $T(-v) = -T(v)$, and

$$
T(c_1 v_1 + \dots + c_k v_k) = c_1 T(v_1) + \dots + c_k T(v_k) .
$$

Conversely, if $T(au + bv) = aT(u) + bT(v)$ for all $a, b, u, v$, then $T$ is linear.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $T(0) = T(0 \cdot 0) = 0 \cdot T(0) = 0$ (Lesson 5.1). $T(-v) = T((-1)v) = -T(v)$. The identity for $k$ vectors follows by induction: $T(\sum_{i<k} c_i v_i + c_k v_k) = T(\sum_{i<k} c_i v_i) + c_k T(v_k)$. Conversely, $a = b = 1$ gives condition 1 and $b = 0$ gives condition 2.
</div>

"A linear map sends linear combinations to linear combinations with the same coefficients" is the shortest way to remember it.

## Examples

<div class="textbook-example" markdown="1">
**Example 1 (linear).**

- Every $m \times n$ matrix $A$ gives a map $T(x) = Ax$ from $\mathbb{R}^n$ to $\mathbb{R}^m$: $A(u + v) = Au + Av$, $A(cv) = cAv$ (Lesson 3.1).
- Differentiation $D : P_3 \to P_2$, $D(p) = p'$.
- Integration $I : P_2 \to \mathbb{R}$, $I(p) = \int_0^1 p(x)\,dx$.
- The trace $\operatorname{tr} : M_{n \times n} \to \mathbb{R}$ and the transpose $A \mapsto A^T$ on $M_{m \times n}$.
- Evaluation $p \mapsto p(2)$ from $P_n$ to $\mathbb{R}$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (not linear).**

- The translation $T(x, y) = (x + 1, y)$: $T(0, 0) = (1, 0) \ne 0$. Ruled out at once.
- $f(x, y) = (x^2, y)$: $f(0) = 0$ but $f(2 \cdot (1, 0)) = (4, 0) \ne 2 f(1, 0) = (2, 0)$.
- $g(x, y) = (xy, x)$: $g(1, 1) + g(1, 1) = (2, 2)$ but $g(2, 2) = (4, 2)$.
- The determinant $\det : M_{2 \times 2} \to \mathbb{R}$: $\det(2I) = 4 \ne 2 \det I$. The determinant is linear in each row (Lesson 4.2) but not in the whole matrix.

The condition $T(0) = 0$ is necessary but not sufficient: $f$ and $g$ both fix the origin.
</div>

## Determined by the images of a basis

<div class="textbook-theorem" markdown="1">
**Theorem 2.** Let $\{b_1, \dots, b_n\}$ be a basis of $V$ and $w_1, \dots, w_n$ any vectors of $W$. There is exactly one linear map $T : V \to W$ with $T(b_i) = w_i$ for all $i$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** *Uniqueness:* each $v = \sum c_i b_i$, so by Theorem 1 we must have $T(v) = \sum c_i w_i$. *Existence:* define $T(v) = \sum c_i w_i$ with $(c_i) = [v]_B$. Since $[u + v]_B = [u]_B + [v]_B$ and $[cv]_B = c[v]_B$ (Lesson 5.6), $T$ is linear, and $T(b_i) = w_i$ because $[b_i]_B = e_i$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** A linear map $T : \mathbb{R}^2 \to \mathbb{R}^3$ has $T(1, 1) = (2, 0, 1)$ and $T(1, -1) = (0, 2, 1)$. Find $T(5, 1)$.

By Lesson 5.6, $(5, 1) = 3(1, 1) + 2(1, -1)$. So

$$
T(5, 1) = 3(2, 0, 1) + 2(0, 2, 1) = (6, 4, 5) .
$$

Just two image vectors determine $T$ on the whole plane.
</div>

## Application: the superposition principle

A linear physical system (an RLC circuit, an elastic beam under small deflections, an audio filter) is a linear map from "input" to "output". Linearity is exactly the *superposition principle*: the response to a sum of two signals is the sum of the responses; doubling the load doubles the deflection. So an engineer only needs to measure the response to a few basic signals (a basis, such as sine waves or unit impulses) to know the response to every signal, just as in Theorem 2. When the system is pushed too far (a beam bends a lot, a speaker distorts), linearity is lost; one then approximates the system near an operating point by its Jacobian matrix (Calculus course).

## Interactive (Minh hoạ)

<!-- TODO(Minh hoạ): embed interactive_math/linear-algebra/nonlinear_transformations.html (nonlinear maps and the local Jacobian) for lesson 1, to contrast linear and nonlinear maps, after copying it into interactives/chapter06/ and localising it; check that it does not load polyfill.io (PLAN.md, Chapter 06). -->

The interactive for this lesson is in preparation.

## Exercises

**Exercise 1 (basic).** Which maps are linear? (a) $T(x, y) = (2x - y, 3y)$; (b) $T(x, y) = (x, y + 2)$; (c) $T(x, y) = (\lvert x \rvert, y)$; (d) $T(x, y, z) = x + y + z$.

<details>
<summary>Answer</summary>

(a) Yes. (b) No, $T(0) \ne 0$. (c) No: $T(-1, 0) = (1, 0) \ne -T(1, 0)$. (d) Yes.

</details>

**Exercise 2 (basic).** Prove that $T(p) = p(0) + p'(0)$ is a linear map from $P_2$ to $\mathbb{R}$.

<details>
<summary>Answer</summary>

$(ap + bq)(0) = ap(0) + bq(0)$ and $(ap + bq)'(0) = ap'(0) + bq'(0)$; add them.

</details>

**Exercise 3 (applied).** $T : \mathbb{R}^2 \to \mathbb{R}^2$ is linear with $T(1, 2) = (3, 1)$, $T(0, 1) = (1, 1)$. Find $T(1, 0)$ and $T(x, y)$.

<details>
<summary>Answer</summary>

$(1, 0) = (1, 2) - 2(0, 1)$, so $T(1, 0) = (1, -1)$. $T(x, y) = xT(1,0) + yT(0,1) = (x + y,\ -x + y)$.

</details>

**Exercise 4 (applied).** Is there a linear map $T : \mathbb{R}^2 \to \mathbb{R}^2$ with $T(1, 1) = (1, 0)$ and $T(2, 2) = (0, 1)$?

<details>
<summary>Answer</summary>

No: we would need $T(2, 2) = 2T(1, 1) = (2, 0)$. Theorem 2 requires the $b_i$ to be a basis.

</details>

**Exercise 5 (advanced).** Prove: if $T$ is linear and $v_1, \dots, v_k$ are dependent, then $T(v_1), \dots, T(v_k)$ are dependent. Is the converse true?

<details>
<summary>Answer</summary>

Apply $T$ to a nontrivial relation $\sum c_i v_i = 0$ to get $\sum c_i T(v_i) = 0$. The converse is false: for $T = 0$ the image of every family is dependent.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $T$ is linear when $T(au + bv) = aT(u) + bT(v)$; then $T(0) = 0$.
- Examples: $x \mapsto Ax$, differentiation, integration, trace, transpose. Non-examples: translation, squaring, the determinant.
- A linear map is uniquely determined by the images of a basis, and those images can be chosen freely.
</div>
