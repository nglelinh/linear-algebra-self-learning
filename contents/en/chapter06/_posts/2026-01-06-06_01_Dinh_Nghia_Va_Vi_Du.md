---
layout: post
title: "Linear maps: definition and examples"
chapter: '06'
order: 1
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

## 1. Opening Problem

Rotating the plane by $90^\circ$ about the origin sends $(x, y)$ to $(-y, x)$. Rotating a sum of two vectors is the same as rotating each and adding: the parallelogram spanned by $u, v$ rotates as a whole, so its diagonal $u + v$ goes with it. Doubling a vector and then rotating is the same as rotating and then doubling. After the rotation the coordinate grid is still a grid: parallel, evenly spaced lines stay parallel and evenly spaced.

By contrast, $f(x, y) = (x^2, y)$ bends the grid: the vertical lines $x = 1$ and $x = 2$ go to $x = 1$ and $x = 4$, no longer evenly spaced.

**Question:** What algebraic conditions capture this "keeps the grid straight, parallel, and evenly spaced" property so that we can immediately distinguish linear maps from nonlinear ones and determine an entire map from just a few sample vectors?

## 2. Intuition and Exploration

For a transformation $T$ to preserve the grid structure of a vector space, it must respect the two operations that build the grid: vector addition (the parallelogram law) and scalar multiplication (proportional scaling). When $T(u + v) = T(u) + T(v)$ and $T(cv) = c\,T(v)$, every line through the origin maps to a line (or collapses to the origin), every parallelogram maps to a parallelogram, and evenly spaced ticks along any axis remain evenly spaced after the transformation.

Conversely, if $T$ shifts the origin ($T(0) \ne 0$) or warps scale (like $x \mapsto x^2$), additivity or homogeneity breaks immediately. Test this directly on the coordinate grid below:

{% include interactive-frame.html path="interactives/chapter06/tuyen_tinh_hay_khong.html?lang=en" title="Interactive: linear and nonlinear maps" description="Pick T, drag u and v to test T(u + v) = T(u) + T(v); see the Jacobian of a nonlinear map." height="660px" %}

## 3. Formal Definitions and Main Results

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

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Determined by the images of a basis).** Let $\{b_1, \dots, b_n\}$ be a basis of $V$ and $w_1, \dots, w_n$ any vectors of $W$. There is exactly one linear map $T : V \to W$ with $T(b_i) = w_i$ for all $i$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** *Uniqueness:* each $v = \sum c_i b_i$, so by Theorem 1 we must have $T(v) = \sum c_i w_i$. *Existence:* define $T(v) = \sum c_i w_i$ with $(c_i) = [v]_B$. Since $[u + v]_B = [u]_B + [v]_B$ and $[cv]_B = c[v]_B$ (Lesson 5.6), $T$ is linear, and $T(b_i) = w_i$ because $[b_i]_B = e_i$.
</div>

## 4. Worked Examples and Computation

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

<div class="textbook-example" markdown="1">
**Example 3 (computing $T(v)$ from basis images).** A linear map $T : \mathbb{R}^2 \to \mathbb{R}^3$ has $T(1, 1) = (2, 0, 1)$ and $T(1, -1) = (0, 2, 1)$. Find $T(5, 1)$.

By Lesson 5.6, $(5, 1) = 3(1, 1) + 2(1, -1)$. So

$$
T(5, 1) = 3(2, 0, 1) + 2(0, 2, 1) = (6, 4, 5) .
$$

Just two image vectors determine $T$ on the whole plane.
</div>

## 5. Applications

A linear physical system (an RLC circuit, an elastic beam under small deflections, an audio filter) is a linear map from "input" to "output". Linearity is exactly the *superposition principle*: the response to a sum of two signals is the sum of the responses; doubling the load doubles the deflection. So an engineer only needs to measure the response to a few basic signals (a basis, such as sine waves or unit impulses) to know the response to every signal, just as in Theorem 2. When the system is pushed too far (a beam bends a lot, a speaker distorts), linearity is lost; one then approximates the system near an operating point by its Jacobian matrix (Calculus course).

## 6. Exercises and Extensions

**Tier 1 — Recognition & Direct Computation**

1. Check whether $T : \mathbb{R}^3 \to \mathbb{R}^2$ defined by $T(x, y, z) = (3x - y, 2z + x)$ is linear, and compute $T(2, -1, 4)$.
2. Suppose $T : \mathbb{R}^2 \to \mathbb{R}^2$ is linear with $T(1, 0) = (2, -3)$ and $T(0, 1) = (1, 4)$. Compute $T(-3, 2)$.

<details markdown="1">
<summary>Answer</summary>

1. $T$ is linear since $T(x, y, z) = \begin{bmatrix} 3 & -1 & 0 \\ 1 & 0 & 2 \end{bmatrix} \begin{bmatrix} x \\ y \\ z \end{bmatrix}$. $T(2, -1, 4) = (7, 10)$.
2. $T(-3, 2) = -3T(1, 0) + 2T(0, 1) = (-6 + 2,\, 9 + 8) = (-4, 17)$.

</details>

**Tier 2 — Conceptual Understanding & Explanation**

3. Explain why $T(x, y) = (x, |y|)$ satisfies $T(0, 0) = (0, 0)$ and $T(c(x, y)) = c\,T(x, y)$ for all $c \ge 0$, yet is not a linear map.

<details markdown="1">
<summary>Answer</summary>

For $c = -1$ and $v = (0, 1)$, $T(-v) = T(0, -1) = (0, 1) \ne -T(0, 1) = (0, -1)$. Moreover, $T((0, 1) + (0, -1)) = (0, 0) \ne T(0, 1) + T(0, -1) = (0, 2)$.

</details>

**Tier 3 — Application & Connection**

4. Let $T : P_2 \to \mathbb{R}^2$ be linear with $T(1) = (1, 2)$, $T(x) = (0, -1)$, and $T(x^2) = (3, 1)$. Compute $T(4 - 2x + x^2)$ and find a nonzero polynomial $p \in P_2$ such that $T(p) = (0, 0)$.

<details markdown="1">
<summary>Answer</summary>

$T(4 - 2x + x^2) = 4(1, 2) - 2(0, -1) + (3, 1) = (7, 11)$. Setting $p = a + bx + cx^2$, $T(p) = (a + 3c, 2a - b + c) = (0, 0)$. Taking $c = 1$ gives $a = -3, b = -5$, so $p(x) = -3 - 5x + x^2$.

</details>

**Tier 4 — Proof & Analysis**

5. Let $T : V \to W$ be a linear map. Prove that if $S \subseteq V$ is a subspace of $V$, then the image $T(S) = \{T(s) : s \in S\}$ is a subspace of $W$.

<details markdown="1">
<summary>Answer & Hint</summary>

$0_V \in S \implies 0_W = T(0_V) \in T(S)$. For any $w_1, w_2 \in T(S)$ and $a, b \in \mathbb{R}$, there exist $s_1, s_2 \in S$ with $w_1 = T(s_1)$, $w_2 = T(s_2)$. Then $aw_1 + bw_2 = aT(s_1) + bT(s_2) = T(as_1 + bs_2) \in T(S)$ because $as_1 + bs_2 \in S$.

</details>

**Tier 5 — Challenge & Extension**

6. Does the set $\mathcal{L}(\mathbb{R}^2, \mathbb{R}^3)$ of all linear maps from $\mathbb{R}^2$ to $\mathbb{R}^3$ form a vector space under pointwise addition $(T + S)(v) = T(v) + S(v)$ and scalar multiplication $(cT)(v) = c\,T(v)$? If so, conjecture its dimension and construct a basis.

**Additional Practice.**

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

**Exercise 6 (basic).** Which of the following maps are linear? (a) $T(x, y) = (x + 2y,\ 3x - y)$; (b) $S(x, y) = (xy,\ x + y)$; (c) $R : M_{2 \times 2} \to M_{2 \times 2}$ defined by $R(A) = A + A^T$.

<details markdown="1">
<summary>Answer</summary>

(a) Linear. (b) Not linear: $S(2, 2) = (4, 4) \ne 2S(1, 1) = (2, 4)$. (c) Linear: $(cA + B) + (cA + B)^T = c(A + A^T) + (B + B^T)$.

</details>

**Exercise 7 (basic).** Consider $T : P_2 \to P_2$ defined by $T(p)(x) = p(x + 1) - p(x)$. Verify that $T$ is linear and compute $T(1)$, $T(x)$, and $T(x^2)$.

<details markdown="1">
<summary>Answer</summary>

$T(ap + bq)(x) = (ap + bq)(x + 1) - (ap + bq)(x) = aT(p)(x) + bT(q)(x)$, so $T$ is linear. Also $T(1) = 0$, $T(x) = (x + 1) - x = 1$, and $T(x^2) = (x + 1)^2 - x^2 = 2x + 1$.

</details>

**Exercise 8 (applied).** A linear map $T : \mathbb{R}^3 \to \mathbb{R}^2$ satisfies $T(1, 0, 1) = (2, -1)$, $T(0, 1, 1) = (1, 3)$, and $T(0, 0, 1) = (0, 2)$. Find $T(x, y, z)$.

<details markdown="1">
<summary>Answer</summary>

Since $e_3 = (0, 0, 1)$, $e_1 = (1, 0, 1) - e_3$, and $e_2 = (0, 1, 1) - e_3$, we have $T(e_3) = (0, 2)$, $T(e_1) = (2, -3)$, and $T(e_2) = (1, 1)$. Thus $T(x, y, z) = x(2, -3) + y(1, 1) + z(0, 2) = (2x + y,\ -3x + y + 2z)$.

</details>

**Exercise 9 (applied).** In a linear circuit (superposition principle), input $u_1$ produces output $y_1 = (2, 4, -2)$ and input $u_2$ produces $y_2 = (-1, 3, 5)$. What output does $3u_1 - 2u_2$ produce? Why does a rectifier $y = \max(u, 0)$ violate superposition?

<details markdown="1">
<summary>Answer</summary>

By linearity, the output is $3y_1 - 2y_2 = (6 + 2,\ 12 - 6,\ -6 - 10) = (8, 6, -16)$. A rectifier fails homogeneity for negative scalars: for $u = 1$, $\max(-u, 0) = 0 \ne -\max(u, 0) = -1$.

</details>

**Exercise 10 (applied).** Let $T : \mathbb{R}^n \to \mathbb{R}$ be a linear functional. Prove that there exists a unique vector $a \in \mathbb{R}^n$ such that $T(x) = a \cdot x$ for all $x \in \mathbb{R}^n$.

<details markdown="1">
<summary>Answer</summary>

Set $a_i = T(e_i)$ and $a = (a_1, \dots, a_n)$. For any $x = \sum_{i=1}^n x_i e_i$, linearity gives $T(x) = \sum_{i=1}^n x_i T(e_i) = \sum_{i=1}^n a_i x_i = a \cdot x$. If $a \cdot x = a' \cdot x$ for all $x$, testing $x = e_i$ shows $a_i = a'_i$, so $a$ is unique.

</details>

**Exercise 11 (advanced).** Prove that a map $T : V \to W$ is linear if and only if $T(cu + v) = cT(u) + T(v)$ for all $u, v \in V$ and all scalars $c \in \mathbb{R}$.

<details markdown="1">
<summary>Answer</summary>

The forward direction is immediate: $T(cu + v) = T(cu) + T(v) = cT(u) + T(v)$. Conversely, setting $c = 1$ gives additivity $T(u + v) = T(u) + T(v)$. Setting $c = 0, u = v = \mathbf{0}$ gives $T(\mathbf{0}) = T(\mathbf{0}) + T(\mathbf{0})$, so $T(\mathbf{0}) = \mathbf{0}$; then setting $v = \mathbf{0}$ yields $T(cu) = cT(u)$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $T$ is linear when $T(au + bv) = aT(u) + bT(v)$; then $T(0) = 0$.
- Examples: $x \mapsto Ax$, differentiation, integration, trace, transpose. Non-examples: translation, squaring, the determinant.
- A linear map is uniquely determined by the images of a basis, and those images can be chosen freely.
</div>
