---
layout: post
title: "Linear combinations and span"
chapter: '01'
order: 4
owner: Nguyen Le Linh
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "Linear combinations, the span of a set of vectors, and how to test whether a vector lies in a span."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- write a vector as a linear combination of given vectors, or show that this is impossible;
- describe geometrically the span of one, two or three vectors in $\mathbb{R}^2$ and $\mathbb{R}^3$;
- prove that a span is closed under addition and scalar multiplication.

</div>

## A motivating example

A farm has two kinds of feed. Each kg of feed A contains 20 g of protein and 5 g of fat; each kg of feed B contains 10 g of protein and 10 g of fat. How many kg of each should be mixed to supply exactly 50 g of protein and 25 g of fat?

Call the amounts $a$ and $b$. We need

$$
a\,(20, 5) + b\,(10, 10) = (50, 25).
$$

From $20a + 10b = 50$ and $5a + 10b = 25$, subtracting gives $15a = 25$, so $a = b = 5/3$. The left-hand side is a *linear combination* of the two feed vectors. The question "which rations can be mixed" is a question about their *span*.

## Linear combinations

<div class="textbook-definition" markdown="1">
**Definition 1 (Linear combination).** Let $v_1, \dots, v_k \in \mathbb{R}^n$. A *linear combination* of them is a vector of the form

$$
c_1 v_1 + c_2 v_2 + \cdots + c_k v_k, \qquad c_1, \dots, c_k \in \mathbb{R}.
$$

The numbers $c_i$ are the *coefficients* of the combination.
</div>

Picture: each $v_i$ is a kind of step. A linear combination is a route: $c_1$ steps of kind 1, $c_2$ steps of kind 2, ... A negative coefficient means walking backwards, a non-integer coefficient means part of a step.

## Span

<div class="textbook-definition" markdown="1">
**Definition 2 (Span).** The *span* of $v_1, \dots, v_k$ is the set of all their linear combinations:

$$
\operatorname{span}\{v_1, \dots, v_k\} = \{\, c_1 v_1 + \cdots + c_k v_k : c_i \in \mathbb{R} \,\}.
$$

By convention $\operatorname{span}\varnothing = \{0\}$. If $\operatorname{span}\{v_1, \dots, v_k\} = \mathbb{R}^n$ we say the set *spans* $\mathbb{R}^n$.
</div>

### Pictures in $\mathbb{R}^2$ and $\mathbb{R}^3$

- The span of one vector $v \ne 0$ is the line through the origin containing $v$. The span of $0$ is just $\{0\}$.
- The span of two non-parallel vectors in $\mathbb{R}^3$ is the plane through the origin containing them. If the two vectors are parallel, the span is only a line.
- The span of three vectors in $\mathbb{R}^3$ is all of $\mathbb{R}^3$ if they do not lie in one plane through the origin.

A span always contains the origin $0$ (take all coefficients 0). So the line $x = (1, 0) + t(0, 1)$ is not the span of anything: it misses the origin.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (A span is closed under both operations).** Let $S = \operatorname{span}\{v_1, \dots, v_k\}$. If $x, y \in S$ and $c \in \mathbb{R}$, then $x + y \in S$ and $c\,x \in S$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Write $x = \sum a_i v_i$ and $y = \sum b_i v_i$. By Theorem 1 of Lesson 1.1, $x + y = \sum (a_i + b_i) v_i$ and $c\,x = \sum (c a_i) v_i$. Both are linear combinations of $v_1, \dots, v_k$, so both lie in $S$.
</div>

A subset of $\mathbb{R}^n$ that contains $0$ and is closed under both operations is a *subspace*. Chapter 05 studies this notion in depth.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (A redundant vector does not enlarge the span).** If $w \in \operatorname{span}\{v_1, \dots, v_k\}$ then

$$
\operatorname{span}\{v_1, \dots, v_k, w\} = \operatorname{span}\{v_1, \dots, v_k\}.
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The right-hand set is contained in the left-hand set: take the coefficient of $w$ to be 0. Conversely, write $w = \sum a_i v_i$. A combination $\sum c_i v_i + c\,w = \sum (c_i + c\,a_i) v_i$ lies in the right-hand set.
</div>

## Testing membership in a span

The question "$b \in \operatorname{span}\{v_1, \dots, v_k\}$?" is the same as asking: does the system $c_1 v_1 + \cdots + c_k v_k = b$ (unknowns $c_1, \dots, c_k$) have a solution? Chapter 02 gives a general algorithm; for small examples we solve directly.

<div class="textbook-example" markdown="1">
**Example 1.** Let $v_1 = (1, 0, 1)$, $v_2 = (0, 1, 1)$. Is $b = (2, 3, 5)$ in their span?

The system $c_1 v_1 + c_2 v_2 = b$ reads $c_1 = 2$, $c_2 = 3$, $c_1 + c_2 = 5$. The first two equations give $c_1 = 2$, $c_2 = 3$, and the third holds: $2 + 3 = 5$. So $b = 2v_1 + 3v_2$.

For $b' = (2, 3, 4)$ the first two equations still force $c_1 = 2$, $c_2 = 3$, but $2 + 3 \ne 4$. So $b' \notin \operatorname{span}\{v_1, v_2\}$.

Geometry: the span is a plane through the origin. Its normal is $v_1 \times v_2 = (-1, -1, 1)$, i.e. the plane $z = x + y$. The point $(2, 3, 5)$ lies on it, while $(2, 3, 4)$ is one unit below it.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** Show that $u = (1, 2)$ and $w = (3, 1)$ span $\mathbb{R}^2$.

For arbitrary $b = (b_1, b_2)$ solve $c_1 + 3c_2 = b_1$, $2c_1 + c_2 = b_2$. Doubling the first equation and subtracting the second gives $5 c_2 = 2b_1 - b_2$. Thus

$$
c_2 = \frac{2b_1 - b_2}{5}, \qquad c_1 = b_1 - 3c_2 = \frac{3b_2 - b_1}{5}.
$$

The system always has a solution, so every $b$ is in the span. For $b = (7, 4)$ we recover $c_1 = 1$, $c_2 = 2$ from Lesson 1.1. Geometry: the two families of lines parallel to $u$ and $w$ form a slanted grid that covers the whole plane.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** What is the span of $(1, 2)$ and $(2, 4)$? Since $(2, 4) = 2(1, 2)$, by Theorem 2 the span is just the line $\{t(1, 2)\}$, i.e. the line $y = 2x$. The point $(1, 0)$ cannot be reached.
</div>

## Application: rations and mixtures

Back to the opening example. The vectors $(20, 5)$ and $(10, 10)$ are not parallel, so their span is all of $\mathbb{R}^2$: every (protein, fat) pair can be reached *if negative coefficients are allowed*. In practice amounts cannot be negative, so only the rations in the wedge between the two vectors are possible, i.e. combinations with $a, b \ge 0$. For example the ration $(10, 20)$ requires $a = -2/3 < 0$ and cannot be mixed. The set of combinations with non-negative coefficients is called a *cone*; it is the main object of linear programming in the Optimization course.

The same idea appears in colour mixing (a screen mixes red, green, blue with non-negative intensities), in chemistry (balancing reaction equations), and in machine learning (a linear layer of a neural network computes linear combinations of features).

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter01/to_hop_tuyen_tinh.html?mode=span" title="Interactive: linear combinations and span" description="Drag a, b and the coefficients c₁, c₂; press the sweep button to see span{a, b} (Vietnamese UI)." height="640px" %}

### Short video: Linear combinations fill the plane

{% include reel.html src="linear-combination-span.mp4" caption="Scale a, add d · b: the lattice built from a and b fills the plane; when b is pulled onto the direction of a the lattice collapses to a line. Silent version; on-screen text in Vietnamese." %}

## Exercises

**Exercise 1 (basic).** Is $(1, 2, 3)$ in $\operatorname{span}\{(1, 1, 0), (0, 1, 1)\}$?

<details>
<summary>Answer</summary>

The system $c_1 = 1$, $c_1 + c_2 = 2$, $c_2 = 3$ is inconsistent ($c_2 = 1$ and $c_2 = 3$). No.

</details>

**Exercise 2 (basic).** Find $h$ such that $(1, h, 5) \in \operatorname{span}\{(1, 2, 1), (0, 1, 1)\}$.

<details>
<summary>Answer</summary>

The first component gives $c_1 = 1$; the last gives $1 + c_2 = 5$, $c_2 = 4$; the middle gives $h = 2 + 4 = 6$.

</details>

**Exercise 3 (applied).** Describe $\operatorname{span}\{(1, 0, 2), (0, 1, -1)\}$ by one plane equation.

<details>
<summary>Answer</summary>

Normal $(1, 0, 2) \times (0, 1, -1) = (-2, 1, 1)$. Plane through the origin: $-2x + y + z = 0$, i.e. $z = 2x - y$.

</details>

**Exercise 4 (applied).** Prove $\operatorname{span}\{u, w\} = \operatorname{span}\{u + w, u - w\}$ for all $u, w \in \mathbb{R}^n$.

<details>
<summary>Answer</summary>

$u + w$ and $u - w$ lie in the left span, so (Theorem 1) the right span is inside the left span. Conversely, $u = \tfrac12[(u+w) + (u-w)]$ and $w = \tfrac12[(u+w) - (u-w)]$ lie in the right span.

</details>

**Exercise 5 (advanced / programming).** In NumPy use `np.linalg.lstsq(A, b)` where `A` has columns $(1,0,1)$, $(0,1,1)$ and $b = (2,3,5)$, then $b = (2,3,4)$. Look at the residual. What does a zero residual tell you?

<details>
<summary>Answer</summary>

For $b = (2,3,5)$ the residual is 0 and the solution is $(2, 3)$: $b$ is in the span. For $b = (2,3,4)$ the residual is positive: $b$ is not in the span, and the function returns the combination closest to $b$. This is the least-squares problem of Chapter 08.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Linear combination: $c_1 v_1 + \cdots + c_k v_k$. The span is the set of all such combinations.
- A span contains $0$ and is closed under addition and scaling; in $\mathbb{R}^3$ it is $\{0\}$, a line, a plane through the origin, or all of $\mathbb{R}^3$.
- $b \in \operatorname{span}\{v_i\}$ if and only if the system $\sum c_i v_i = b$ has a solution.
- Adding a vector already in the span does not enlarge it.
</div>
