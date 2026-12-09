---
layout: post
title: "Linear independence"
chapter: '01'
order: 5
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "Linearly independent and dependent sets, how to test them, their geometric meaning and uniqueness of coefficients."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- test whether a set of vectors is linearly independent or dependent by solving a homogeneous system;
- for a dependent set, find an explicit dependence relation and express one vector through the others;
- explain linear independence geometrically in $\mathbb{R}^2$, $\mathbb{R}^3$;
- use the uniqueness of coefficients in a linear combination.

</div>

## 1. Opening Problem

The three vectors $v_1 = (1, 2, 3)$, $v_2 = (4, 5, 6)$, $v_3 = (7, 8, 9)$ look "different". But

$$
v_1 - 2v_2 + v_3 = (1 - 8 + 7,\ 2 - 10 + 8,\ 3 - 12 + 9) = (0, 0, 0).
$$

**Question:** Why do these three distinct vectors fail to span all of $\mathbb{R}^3$, and how can we systematically detect when one vector in a set is "redundant" given the others?

From the equation above, $v_3 = 2v_2 - v_1$: the third vector adds no new direction. The three vectors lie in one plane through the origin, and their span is that plane rather than all of $\mathbb{R}^3$. We say the set is *linearly dependent*.

## 2. Intuition and Exploration

### The Trivial Combination and Simple Cases

The combination with all coefficients 0 always gives $0$; we call it the *trivial* combination. Linear independence means: the trivial combination is the only way back to the origin.

- One vector $v$ is independent if and only if $v \ne 0$.
- Any set containing $0$ is dependent: $1 \cdot 0 = 0$ is a dependence relation.
- Two vectors are dependent if and only if one is a multiple of the other, i.e. they are parallel.
- Three vectors in $\mathbb{R}^3$ are dependent if and only if they lie in one plane through the origin.

### Interactive: Linear Independence and Dependence

{% include interactive-frame.html path="interactives/chapter01/to_hop_tuyen_tinh.html?mode=span&lang=en" title="Interactive: linear independence and dependence" description="Drag b onto the line of a: the grid collapses to a line and det[a b] = 0." height="640px" %}

### Short Video: When b Lines Up with a (Last Part of the Linear-Combination Reel)

{% include reel.html src="linear-combination-span.mp4" caption="From 1:18: as b is pulled onto the direction of a, the cell area drops to 0 and the span shrinks to a line. Silent version; on-screen text in Vietnamese." %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Linear independence and dependence).** Vectors $v_1, \dots, v_k \in \mathbb{R}^n$ are *linearly independent* if the equation

$$
c_1 v_1 + c_2 v_2 + \cdots + c_k v_k = 0
$$

holds only when $c_1 = c_2 = \cdots = c_k = 0$. Otherwise, if some coefficients, not all zero, make the combination equal to $0$, the set is *linearly dependent* and that equation is a *dependence relation*.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Dependent means some vector is redundant).** For $k \ge 2$, the vectors $v_1, \dots, v_k$ are linearly dependent if and only if at least one $v_j$ is a linear combination of the others.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Suppose $c_1 v_1 + \cdots + c_k v_k = 0$ with some $c_j \ne 0$. Move the other terms across and divide by $c_j$:

$$
v_j = -\frac{1}{c_j} \sum_{i \ne j} c_i v_i .
$$

Conversely, if $v_j = \sum_{i \ne j} a_i v_i$ then $\sum_{i \ne j} a_i v_i - v_j = 0$ is a dependence relation, since the coefficient of $v_j$ is $-1 \ne 0$.
</div>

Combined with Theorem 2 of Lesson 1.4: in a dependent set, removing the redundant vector $v_j$ does not change the span. An independent set is one with no redundant vector.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Unique coefficients).** The vectors $v_1, \dots, v_k$ are linearly independent if and only if every $b \in \operatorname{span}\{v_1, \dots, v_k\}$ can be written in exactly *one* way as $b = c_1 v_1 + \cdots + c_k v_k$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Suppose the set is independent and $b = \sum c_i v_i = \sum d_i v_i$. Subtracting: $\sum (c_i - d_i) v_i = 0$. By independence, $c_i - d_i = 0$ for every $i$.

Conversely, suppose every $b$ in the span has a unique representation. Take $b = 0$: the trivial combination is one representation, so it is the only one. That is exactly linear independence.
</div>

Theorem 2 is why we want independent sets: the coefficients $c_i$ then act as "coordinates" of $b$, like $(x, y)$ in the plane. Chapter 05 calls an independent set that spans the whole space a *basis*.

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Too many vectors are dependent).** Any set of more than $n$ vectors in $\mathbb{R}^n$ is linearly dependent.
</div>

<div class="textbook-proof" markdown="1">
**Proof (for $n = 2$).** Let $u, v, w \in \mathbb{R}^2$. If $u, v$ are parallel the set is already dependent. Otherwise, as in Example 2 of Lesson 1.4, $u, v$ span $\mathbb{R}^2$, so $w$ is a combination of $u, v$ and by Theorem 1 the set is dependent. For general $n$, the equation $\sum c_i v_i = 0$ is a homogeneous system of $n$ equations in $k > n$ unknowns; Lesson 2.5 proves such a system always has a nonzero solution.
</div>

## 4. Worked Examples and Computation

To test $v_1, \dots, v_k$: write the system $c_1 v_1 + \cdots + c_k v_k = 0$ component by component and solve it. If the only solution is $c = 0$ the set is independent; a nonzero solution is a dependence relation.

<div class="textbook-example" markdown="1">
**Example 1.** Test $v_1 = (1, 0, 2)$, $v_2 = (0, 1, 1)$, $v_3 = (1, 1, 4)$.

The system $c_1 v_1 + c_2 v_2 + c_3 v_3 = 0$ is

$$
c_1 + c_3 = 0, \qquad c_2 + c_3 = 0, \qquad 2c_1 + c_2 + 4c_3 = 0.
$$

The first two give $c_1 = c_2 = -c_3$. Substituting in the third: $-2c_3 - c_3 + 4c_3 = c_3 = 0$. So $c_1 = c_2 = c_3 = 0$ and the set is independent. The three arrows do not lie in one plane, so they span $\mathbb{R}^3$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** Change $v_3$ to $(1, 1, 3)$. Now the third equation gives $-2c_3 - c_3 + 3c_3 = 0$, true for every $c_3$. Take $c_3 = 1$: $c_1 = c_2 = -1$, so $-v_1 - v_2 + v_3 = 0$, i.e. $v_3 = v_1 + v_2$. The three vectors lie in the plane spanned by $v_1, v_2$, which has normal $v_1 \times v_2 = (-2, -1, 1)$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (with a parameter).** Find $t$ such that $(1, 1, 0)$, $(1, 0, 1)$, $(0, 1, t)$ are dependent.

System: $c_1 + c_2 = 0$, $c_1 + c_3 = 0$, $c_2 + t c_3 = 0$. The first two give $c_2 = c_3 = -c_1$. The third: $-c_1 - t c_1 = -(1 + t) c_1 = 0$. A solution with $c_1 \ne 0$ exists if and only if $t = -1$. Then $(1, 1, 0) - (1, 0, 1) - (0, 1, -1) = 0$.
</div>

## 5. Applications

A housing data table has columns: area in m², area in square feet, number of rooms, price. The second column is $10.764$ times the first. These two columns are vectors in $\mathbb{R}^m$ ($m$ houses) and are linearly dependent.

If a linear regression model uses both columns, by Theorem 2 their coefficients are no longer unique: raising the m² coefficient by $10.764$ and lowering the square-feet coefficient by $1$ gives exactly the same predictions. Software reports a "singular" matrix, or returns huge coefficients of opposite signs that mean nothing. This is called *multicollinearity*. The simplest fix is to drop the redundant column, just as Theorem 1 suggests.

## 6. Exercises and Extensions

**Tier 1: Computational.**

1. Determine whether $v_1 = (1, 2, -1)$, $v_2 = (2, 1, 3)$, $v_3 = (4, 5, 1)$ are linearly independent or dependent. If dependent, give an explicit dependence relation.
2. Find the value of $k$ for which $(3, k)$ and $(-6, 4)$ are linearly dependent in $\mathbb{R}^2$.

<details markdown="1">
<summary>Answers & Hints (Tier 1)</summary>

1. Solving $c_1(1, 2, -1) + c_2(2, 1, 3) + c_3(4, 5, 1) = (0, 0, 0)$ shows $v_3 = 2v_1 + v_2$, so $2v_1 + v_2 - v_3 = 0$. The set is **linearly dependent**.
2. For the two vectors to be parallel, $(-6, 4) = -2(3, k) \implies 4 = -2k \implies k = -2$.

</details>

**Tier 2: Conceptual.**

3. Suppose $\{v_1, v_2, v_3\}$ is linearly independent in $\mathbb{R}^4$. Are $\{v_1, v_2\}$ and $\{v_1, v_2, v_3, 0\}$ linearly independent? Briefly explain.
4. Why can a set of $5$ vectors in $\mathbb{R}^4$ *never* be linearly independent, no matter how cleverly the vectors are chosen?

<details markdown="1">
<summary>Answers & Hints (Tier 2)</summary>

3. $\{v_1, v_2\}$ is **linearly independent** (any subset of an independent set is independent: $c_1 v_1 + c_2 v_2 = 0 \implies c_1 v_1 + c_2 v_2 + 0 v_3 = 0 \implies c_1 = c_2 = 0$). On the other hand, $\{v_1, v_2, v_3, 0\}$ is **linearly dependent** because it contains $0$ ($0\cdot v_1 + 0\cdot v_2 + 0\cdot v_3 + 1\cdot 0 = 0$).
4. By Theorem 3, any set of more than $n$ vectors in $\mathbb{R}^n$ is linearly dependent (here $5 > 4$). The homogeneous system $c_1 v_1 + \dots + c_5 v_5 = 0$ has $4$ equations in $5$ unknowns, so it always has at least one free variable and a nonzero solution.

</details>

**Tier 3: Analytical & Proofs.**

5. Prove that if $\{u, v\}$ is linearly independent in $\mathbb{R}^n$ and $w \notin \operatorname{span}\{u, v\}$, then $\{u, v, w\}$ is also linearly independent.
6. Let $v_1, v_2, v_3 \in \mathbb{R}^n$ be nonzero vectors that are pairwise orthogonal ($v_i \cdot v_j = 0$ for $i \ne j$). Prove that $\{v_1, v_2, v_3\}$ is linearly independent. *(Hint: take the dot product of $c_1 v_1 + c_2 v_2 + c_3 v_3 = 0$ with each $v_i$.)*

<details markdown="1">
<summary>Answers & Hints (Tier 3)</summary>

5. Suppose $a u + b v + c w = 0$. If $c \ne 0$, then $w = -\tfrac{a}{c}u - \tfrac{b}{c}v \in \operatorname{span}\{u, v\}$, contradicting the hypothesis. Hence $c = 0$, leaving $au + bv = 0$; by independence of $\{u, v\}$, $a = b = 0$.
6. Taking the dot product of $c_1 v_1 + c_2 v_2 + c_3 v_3 = 0$ with $v_1$ gives $c_1(v_1 \cdot v_1) = 0 \implies c_1 \lVert v_1 \rVert^2 = 0$ (since $v_2 \cdot v_1 = v_3 \cdot v_1 = 0$). As $v_1 \ne 0$, $c_1 = 0$. Similarly $c_2 = c_3 = 0$.

</details>

**Tier 4: Comparative & Critical Thinking.**

7. A student claims: *"If $v_1, v_2, v_3$ are pairwise non-parallel (meaning no one is a scalar multiple of another), then $\{v_1, v_2, v_3\}$ must be linearly independent."* Is this claim true or false? Explain geometrically in $\mathbb{R}^3$ and give a counterexample.

<details markdown="1">
<summary>Answers & Hints (Tier 4)</summary>

**False.** Pairwise independence does not guarantee joint independence! In $\mathbb{R}^3$, any three pairwise non-parallel vectors lying in a single plane through the origin are dependent—for example, $v_1 = (1, 0, 0)$, $v_2 = (0, 1, 0)$, $v_3 = (1, 1, 0)$. No two are scalar multiples of each other, yet $v_1 + v_2 - v_3 = 0$.

</details>

**Tier 5: Exploratory.**

8. Consider the three functions $f_1(x) = 1$, $f_2(x) = \cos^2 x$, $f_3(x) = \sin^2 x$ on $\mathbb{R}$. Applying the same definition $c_1 f_1(x) + c_2 f_2(x) + c_3 f_3(x) = 0$ for all $x \in \mathbb{R}$, test whether these three functions are linearly independent or dependent. What about $1, \sin x, \cos x$? (This idea leads directly to *function spaces* in Chapter 05.)

**Additional Practice.**

**Exercise 1 (basic).** Are $(2, -1)$, $(-6, 3)$ independent? What about $(1, 2, 0)$, $(0, 0, 0)$, $(3, 1, 1)$?

<details>
<summary>Answer</summary>

The first set is dependent: $(-6, 3) = -3(2, -1)$. The second is dependent because it contains $0$.

</details>

**Exercise 2 (basic).** Check that $(1, 2, 1)$, $(2, 1, 0)$, $(1, -1, 2)$ are linearly independent.

<details>
<summary>Answer</summary>

The system $c_1 + 2c_2 + c_3 = 0$, $2c_1 + c_2 - c_3 = 0$, $c_1 + 2c_3 = 0$ has only the zero solution: the third equation gives $c_1 = -2c_3$; the first gives $c_2 = c_3/2$; the second gives $-4c_3 + c_3/2 - c_3 = -\tfrac92 c_3 = 0$. Independent.

</details>

**Exercise 3 (applied).** Find $a$ such that $(1, a, 1)$, $(a, 1, 1)$, $(1, 1, a)$ are dependent.

<details>
<summary>Answer</summary>

$a = 1$ (the three vectors coincide) or $a = -2$ (then the three vectors add up to $0$). Chapter 04 gives a quick method with determinants: $\det = -(a - 1)^2(a + 2)$.

</details>

**Exercise 4 (applied).** Let $u, v, w$ be independent. Prove that $u + v$, $v + w$, $w + u$ are independent.

<details>
<summary>Answer</summary>

If $a(u+v) + b(v+w) + c(w+u) = 0$ then $(a + c)u + (a + b)v + (b + c)w = 0$. By independence of $u, v, w$: $a + c = a + b = b + c = 0$, hence $a = b = c = 0$.

</details>

**Exercise 5 (advanced / programming).** In NumPy build the matrix with columns $(1,2,3)$, $(4,5,6)$, $(7,8,9)$ and compute `np.linalg.matrix_rank`. Change the entry $9$ to $9.000001$ and compute again. Why must independence tests in floating point be treated with care?

<details>
<summary>Answer</summary>

The rank is 2 the first time (dependent) and 3 the second time (independent). A tiny change turns a dependent set into an independent one, so in numerical work one measures "near dependence" with singular values (Chapter 11) rather than answering yes/no.

</details>

**Chapter 1 Problem Set (10 Problems)**

1. For $u = (1, -2, 3)$ and $v = (2, 1, -1)$, compute $3u - 2v$ and $u\cdot v$.
2. Find the angle between $u = (1, 1, 0)$ and $v = (0, 1, 1)$.
3. Find $k$ so that $u = (1, k, -2)$ is orthogonal to $v = (3, 2, 1)$.
4. Write the parametric line through $A(1, 0, -1)$ with direction $d = (2, -3, 4)$.
5. Find the plane through $M(1, 2, 1)$ with normal $n = (2, -1, 3)$.
6. Determine whether $w = (5, 1, 7)$ lies in $\operatorname{span}\{(1, 2, 1), (2, -1, 3)\}$.
7. Test $\{(1, 1, 0), (0, 1, 1), (1, 0, 1)\}$ for linear independence in $\mathbb{R}^3$.
8. Find $m$ so that $(1, 2, 1)$, $(2, 1, 3)$, $(1, -1, m)$ are linearly dependent.
9. Explain why any $4$ vectors in $\mathbb{R}^3$ must be linearly dependent.
10. If $\{u, v\}$ is linearly independent, prove $\{u + v, u - v\}$ is also linearly independent.

<details markdown="1">
<summary>Answers & Hints (Chapter 1)</summary>

1. $(-1, -8, 11)$ and $-3$.
2. $60^\circ$.
3. $k = -1/2$.
4. $(1+2t, -3t, -1+4t)$.
5. $2x - y + 3z = 3$.
6. Yes: $w = 1(1,2,1) + 2(2,-1,3)$.
7. Linearly independent ($\det = 2 \ne 0$).
8. $m = 2$.
9. A $3\times 4$ homogeneous system always has at least one free variable.
10. $(a+b)u + (a-b)v = 0 \implies a+b=a-b=0 \implies a=b=0$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Linear independence: $\sum c_i v_i = 0$ forces every $c_i = 0$.
- Dependent if and only if some vector is a combination of the others; removing it leaves the span unchanged.
- Independent if and only if the coefficients of each vector in the span are unique.
- In $\mathbb{R}^n$, a set of more than $n$ vectors is always dependent.
- Test by solving the homogeneous system $\sum c_i v_i = 0$.
</div>
