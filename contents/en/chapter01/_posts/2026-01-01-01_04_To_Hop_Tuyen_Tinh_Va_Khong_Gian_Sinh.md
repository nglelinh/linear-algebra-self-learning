---
layout: post
title: "Linear combinations and span"
chapter: '01'
order: 4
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

## 1. Opening Problem

A farm has two kinds of feed. Each kg of feed A contains 20 g of protein and 5 g of fat; each kg of feed B contains 10 g of protein and 10 g of fat.

**Question:** How many kg of each should be mixed to supply exactly 50 g of protein and 25 g of fat, and more generally, what is the full set of rations that can be produced from these two feeds?

Call the amounts $a$ and $b$. We need

$$
a\,(20, 5) + b\,(10, 10) = (50, 25).
$$

From $20a + 10b = 50$ and $5a + 10b = 25$, subtracting gives $15a = 25$, so $a = b = 5/3$. The left-hand side is a *linear combination* of the two feed vectors. The question "which rations can be mixed" is a question about their *span*.

## 2. Intuition and Exploration

### Steps and Pictures in $\mathbb{R}^2$ and $\mathbb{R}^3$

Picture each $v_i$ as a kind of step. A linear combination is a route: $c_1$ steps of kind 1, $c_2$ steps of kind 2, ... A negative coefficient means walking backwards, a non-integer coefficient means part of a step.

- The span of one vector $v \ne 0$ is the line through the origin containing $v$. The span of $0$ is just $\{0\}$.
- The span of two non-parallel vectors in $\mathbb{R}^3$ is the plane through the origin containing them. If the two vectors are parallel, the span is only a line.
- The span of three vectors in $\mathbb{R}^3$ is all of $\mathbb{R}^3$ if they do not lie in one plane through the origin.

A span always contains the origin $0$ (take all coefficients 0). So the line $x = (1, 0) + t(0, 1)$ is not the span of anything: it misses the origin.

### Interactive: Linear Combinations and Span

{% include interactive-frame.html path="interactives/chapter01/to_hop_tuyen_tinh.html?mode=span&lang=en" title="Interactive: linear combinations and span" description="Drag a, b and the coefficients c₁, c₂; press the sweep button to see span{a, b}." height="640px" %}

### Short Video: Linear Combinations Fill the Plane

{% include reel.html src="linear-combination-span.mp4" caption="Scale a, add d · b: the lattice built from a and b fills the plane; when b is pulled onto the direction of a the lattice collapses to a line. Silent version; on-screen text in Vietnamese." %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Linear combination).** Let $v_1, \dots, v_k \in \mathbb{R}^n$. A *linear combination* of them is a vector of the form

$$
c_1 v_1 + c_2 v_2 + \cdots + c_k v_k, \qquad c_1, \dots, c_k \in \mathbb{R}.
$$

The numbers $c_i$ are the *coefficients* of the combination.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Span).** The *span* of $v_1, \dots, v_k$ is the set of all their linear combinations:

$$
\operatorname{span}\{v_1, \dots, v_k\} = \{\, c_1 v_1 + \cdots + c_k v_k : c_i \in \mathbb{R} \,\}.
$$

By convention $\operatorname{span}\varnothing = \{0\}$. If $\operatorname{span}\{v_1, \dots, v_k\} = \mathbb{R}^n$ we say the set *spans* $\mathbb{R}^n$.
</div>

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

## 4. Worked Examples and Computation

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

## 5. Applications

Back to the opening problem. The vectors $(20, 5)$ and $(10, 10)$ are not parallel, so their span is all of $\mathbb{R}^2$: every (protein, fat) pair can be reached *if negative coefficients are allowed*. In practice amounts cannot be negative, so only the rations in the wedge between the two vectors are possible, i.e. combinations with $a, b \ge 0$. For example the ration $(10, 20)$ requires $a = -2/3 < 0$ and cannot be mixed. The set of combinations with non-negative coefficients is called a *cone*; it is the main object of linear programming in the Optimization course.

The same idea appears in colour mixing (a screen mixes red, green, blue with non-negative intensities), in chemistry (balancing reaction equations), and in machine learning (a linear layer of a neural network computes linear combinations of features).

## 6. Exercises and Extensions

**Tier 1: Computational.**

1. Is $b = (4, -1, 7)$ a linear combination of $v_1 = (1, 0, 2)$ and $v_2 = (2, -1, 3)$? If so, find the coefficients.
2. Let $u = (1, 3)$ and $v = (-2, 1)$. Find scalars $c_1, c_2$ such that $c_1 u + c_2 v = (5, 8)$.

<details markdown="1">
<summary>Answers & Hints (Tier 1)</summary>

1. Solve $c_1(1, 0, 2) + c_2(2, -1, 3) = (4, -1, 7)$: the second component gives $-c_2 = -1 \implies c_2 = 1$; the first gives $c_1 + 2(1) = 4 \implies c_1 = 2$. Check the third: $2(2) + 1(3) = 7$ (matches). So $b = 2v_1 + v_2$.
2. Solve $c_1 - 2c_2 = 5$ and $3c_1 + c_2 = 8 \implies c_2 = 8 - 3c_1$. Substituting into the first gives $c_1 - 2(8 - 3c_1) = 5 \implies 7c_1 = 21 \implies c_1 = 3$, and thus $c_2 = -1$.

</details>

**Tier 2: Conceptual.**

3. Can the line $L = \{(1, 2) + t(3, -1) : t \in \mathbb{R}\}$ be $\operatorname{span}(S)$ for some set $S$? Why or why not?
4. If $v_1, v_2 \in \mathbb{R}^3$ satisfy that $\operatorname{span}\{v_1, v_2\}$ is only a line through the origin, what must be true about $v_1$ and $v_2$?

<details markdown="1">
<summary>Answers & Hints (Tier 2)</summary>

3. **No.** Every $\operatorname{span}(S)$ must contain the zero vector $(0, 0)$. The line $L$ misses $(0, 0)$ (since $1 + 3t = 0 \implies t = -1/3$, giving $2 - t = 7/3 \ne 0$).
4. One of the two vectors must be a scalar multiple of the other (they are parallel, or at least one of them is $0$).

</details>

**Tier 3: Analytical & Proofs.**

5. Let $u, v, w \in \mathbb{R}^n$. Prove that $\operatorname{span}\{u, v, w\} = \operatorname{span}\{u, u + v, u + v + w\}$.
6. Suppose $S_1 \subseteq S_2 \subseteq \mathbb{R}^n$. Prove that $\operatorname{span}(S_1) \subseteq \operatorname{span}(S_2)$.

<details markdown="1">
<summary>Answers & Hints (Tier 3)</summary>

5. Each of $u$, $u+v$, $u+v+w$ is a linear combination of $\{u, v, w\}$, so $\operatorname{span}\{u, u+v, u+v+w\} \subseteq \operatorname{span}\{u, v, w\}$. Conversely, $u = u$, $v = (u+v) - u$, and $w = (u+v+w) - (u+v)$ all lie in $\operatorname{span}\{u, u+v, u+v+w\}$, giving the reverse inclusion.
6. Any $x \in \operatorname{span}(S_1)$ is a linear combination of finitely many elements of $S_1$. Since $S_1 \subseteq S_2$, those same elements belong to $S_2$, so $x \in \operatorname{span}(S_2)$.

</details>

**Tier 4: Comparative & Critical Thinking.**

7. A student claims: *"If two vectors $u, v \in \mathbb{R}^3$ are both nonzero and non-parallel, and $w \in \mathbb{R}^3$ is also nonzero, then $\operatorname{span}\{u, v, w\}$ must be all of $\mathbb{R}^3$."* Is this claim true or false? If false, provide a counterexample and state the correct condition.

<details markdown="1">
<summary>Answers & Hints (Tier 4)</summary>

**False.** If $w$ already lies in the plane $\operatorname{span}\{u, v\}$ (for example, $u = (1, 0, 0)$, $v = (0, 1, 0)$, $w = (1, 1, 0)$), then by Theorem 2, $\operatorname{span}\{u, v, w\} = \operatorname{span}\{u, v\}$ is still just the plane $z = 0$, not all of $\mathbb{R}^3$. The correct condition is $w \notin \operatorname{span}\{u, v\}$.

</details>

**Tier 5: Exploratory.**

8. In computer graphics, a triangle has vertices $A, B, C \in \mathbb{R}^3$. What geometric shape is formed by all combinations $c_1 A + c_2 B + c_3 C$ with $c_1, c_2, c_3 \ge 0$ and $c_1 + c_2 + c_3 = 1$ (*barycentric coordinates* / *convex combinations*)? Why does the condition $c_1 + c_2 + c_3 = 1$ appear when moving from a span (anchored at the origin $O$) to the geometry of points?

**Additional Practice.**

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

**Exercise 6 (basic).** Express $b = (5, 1)$ as a linear combination of $v_1 = (2, -1)$ and $v_2 = (1, 2)$.

<details markdown="1">
<summary>Answer & Hint</summary>

Solve $c_1(2, -1) + c_2(1, 2) = (5, 1)$: $2c_1 + c_2 = 5$ and $-c_1 + 2c_2 = 1$. Multiplying the second by $2$ and adding to the first yields $5c_2 = 7 \implies c_2 = \tfrac75$, and then $c_1 = \tfrac95$. Thus $b = \tfrac95 v_1 + \tfrac75 v_2$.

</details>

**Exercise 7 (basic).** Let $v_1 = (1, 0, 1)$, $v_2 = (0, 1, 1)$, $v_3 = (1, 1, 2)$. Is $\operatorname{span}\{v_1, v_2, v_3\}$ a line, a plane, or all of $\mathbb{R}^3$?

<details markdown="1">
<summary>Answer & Hint</summary>

Notice $v_3 = v_1 + v_2$, so $v_3$ is redundant and $\operatorname{span}\{v_1, v_2, v_3\} = \operatorname{span}\{v_1, v_2\}$. Since $v_1, v_2$ are not collinear, the span is a **plane** through the origin (given by $x + y - z = 0$).

</details>

**Exercise 8 (applied).** Two foods $F_1, F_2$ supply (protein, carbs) per serving as $(3, 2)$ and $(1, 4)$ grams. Can we combine nonnegative amounts of $F_1$ and $F_2$ to get exactly $(7, 14)$ grams?

<details markdown="1">
<summary>Answer & Hint</summary>

Solve $x_1(3, 2) + x_2(1, 4) = (7, 14)$: $3x_1 + x_2 = 7$ and $x_1 + 2x_2 = 7$. Subtracting gives $2x_1 - x_2 = 0 \implies x_2 = 2x_1 \implies 5x_1 = 7 \implies x_1 = 1.4 \ge 0$, $x_2 = 2.8 \ge 0$. Yes: $1.4$ servings of $F_1$ and $2.8$ servings of $F_2$.

</details>

**Exercise 9 (applied).** Find a condition on $b_1, b_2, b_3$ for $b = (b_1, b_2, b_3)$ to lie in $\operatorname{span}\{(1, 2, -1), (2, 1, 1)\}$.

<details markdown="1">
<summary>Answer & Hint</summary>

Both spanning vectors are orthogonal to $n = (1, 2, -1) \times (2, 1, 1) = (3, -3, -3)$, parallel to $(1, -1, -1)$. Thus $b$ is in the span if and only if $b \cdot (1, -1, -1) = 0$, i.e., $b_1 - b_2 - b_3 = 0$.

</details>

**Exercise 10 (applied).** Prove that for any finite set $S = \{v_1, \dots, v_k\} \subseteq \mathbb{R}^n$, $\operatorname{span}(S)$ contains $0$ and is closed under vector addition and scalar multiplication.

<details markdown="1">
<summary>Answer & Hint</summary>

- Setting all coefficients to $0$ gives $0 = 0v_1 + \dots + 0v_k \in \operatorname{span}(S)$.
- If $u = \sum c_i v_i$ and $w = \sum d_i v_i$, then $u + w = \sum (c_i + d_i) v_i \in \operatorname{span}(S)$.
- For any $\alpha \in \mathbb{R}$, $\alpha u = \sum (\alpha c_i) v_i \in \operatorname{span}(S)$.

</details>

**Exercise 11 (advanced).** Let $u, v, w \in \mathbb{R}^n$. If $w \notin \operatorname{span}\{u, v\}$ but $w \in \operatorname{span}\{u, v, z\}$, prove that $z \in \operatorname{span}\{u, v, w\}$.

<details markdown="1">
<summary>Answer & Hint</summary>

Since $w \in \operatorname{span}\{u, v, z\}$, there exist $a, b, c \in \mathbb{R}$ such that $w = au + bv + cz$. If $c = 0$, then $w = au + bv \in \operatorname{span}\{u, v\}$, contradicting the assumption. Thus $c \ne 0$, and therefore:
$$z = \frac{1}{c}w - \frac{a}{c}u - \frac{b}{c}v \in \operatorname{span}\{u, v, w\}.$$

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Linear combination: $c_1 v_1 + \cdots + c_k v_k$. The span is the set of all such combinations.
- A span contains $0$ and is closed under addition and scaling; in $\mathbb{R}^3$ it is $\{0\}$, a line, a plane through the origin, or all of $\mathbb{R}^3$.
- $b \in \operatorname{span}\{v_i\}$ if and only if the system $\sum c_i v_i = b$ has a solution.
- Adding a vector already in the span does not enlarge it.
</div>
