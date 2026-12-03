---
layout: post
title: "Vector spaces: definition and examples"
chapter: '05'
order: 1
owner: Nguyen Le Linh
lang: en
categories:
- chapter05
lesson_type: required
excerpt: "The eight axioms of a vector space, checked on ℝⁿ, matrices, polynomials and functions; the first consequences."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state the definition of a vector space with its eight axioms;
- check the axioms on familiar examples: $\mathbb{R}^n$, matrices, polynomials, functions;
- point out which axiom fails in a counterexample;
- prove simple consequences such as $0 \cdot v = 0$ and $(-1)v = -v$.

</div>

## A motivating example

In Chapter 1 a vector was a list of numbers $(x_1, \dots, x_n)$. Now look at two polynomials $p(x) = 1 + 2x$ and $q(x) = 3 - x + x^2$. We can add them: $p + q = 4 + x + x^2$. We can multiply by a number: $2p = 2 + 4x$. And the rules are exactly those for vectors in $\mathbb{R}^3$: recording the coefficients of $1, x, x^2$ gives $p \leftrightarrow (1, 2, 0)$, $q \leftrightarrow (3, -1, 1)$, and adding polynomials is adding entries.

Everything we learned about linear combinations, independence and span uses only these two operations and a few rules. So we make the rules into a definition, and it then applies to polynomials, matrices, functions, signals and images.

## Definition

<div class="textbook-definition" markdown="1">
**Definition 1 (Vector space).** A *vector space* (over $\mathbb{R}$) is a set $V$ with two operations, addition $u + v \in V$ and scalar multiplication $c\,v \in V$ (for $u, v \in V$, $c \in \mathbb{R}$), satisfying these eight axioms for all $u, v, w \in V$ and all $a, b \in \mathbb{R}$:

1. $u + v = v + u$;
2. $(u + v) + w = u + (v + w)$;
3. there is an element $0 \in V$ with $v + 0 = v$;
4. for each $v$ there is $-v \in V$ with $v + (-v) = 0$;
5. $1 \cdot v = v$;
6. $a(bv) = (ab)v$;
7. $a(u + v) = au + av$;
8. $(a + b)v = av + bv$.

The elements of $V$ are called *vectors*.
</div>

The condition "$u + v \in V$ and $cv \in V$" is called *closure*: adding or scaling never takes us outside $V$. This is usually the part that needs checking.

## Examples

<div class="textbook-example" markdown="1">
**Example 1 (four familiar spaces).**

- $\mathbb{R}^n$ with entrywise addition and scaling. The eight axioms follow from properties of real numbers (Lesson 1.1).
- $M_{m \times n}$, the $m \times n$ matrices, with matrix addition and scaling (Lesson 3.1). The zero vector is the zero matrix.
- $P_n$, the polynomials of degree at most $n$. The sum of two polynomials of degree $\le n$ still has degree $\le n$, so addition is closed.
- $F(\mathbb{R})$, all functions $f : \mathbb{R} \to \mathbb{R}$, with $(f + g)(x) = f(x) + g(x)$ and $(cf)(x) = c f(x)$. The zero vector is the constant function 0. Each axiom is checked at each point $x$, which again reduces to real numbers.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (counterexamples).**

- Polynomials of degree *exactly* 2 do not form a vector space: $(x^2 + 1) + (-x^2) = 1$ has degree 0. Addition is not closed, and the zero polynomial is missing.
- The half-plane $H = \{(x, y) : x \ge 0\}$ is closed under addition but not under scaling: $(-1)(1, 0) = (-1, 0) \notin H$. Axiom 4 fails: $(1, 0)$ has no negative in $H$.
- The line $x + y = 1$ does not contain $(0, 0)$, so it has no zero vector (with the usual operations).
</div>

<div class="textbook-example" markdown="1">
**Example 3 (strange operations that still work).** Let $V = \{x \in \mathbb{R} : x > 0\}$ with "addition" $x \oplus y = xy$ and "scaling" $c \odot x = x^c$. Check some axioms:

- The zero vector is the number $1$: $x \oplus 1 = x$.
- The negative of $x$ is $1/x$: $x \oplus (1/x) = 1$.
- Axiom 8: $(a + b) \odot x = x^{a+b} = x^a x^b = (a \odot x) \oplus (b \odot x)$.

All eight axioms hold, so $V$ is a vector space. The underlying reason: $\ln$ turns $\oplus$ into ordinary addition and $\odot$ into ordinary multiplication, so $V$ is "the same as" $\mathbb{R}$ (Chapter 6 calls this an isomorphism).
</div>

## First consequences

<div class="textbook-theorem" markdown="1">
**Theorem 1.** In every vector space $V$:

1. the zero vector is unique, and each $v$ has exactly one negative;
2. $0 \cdot v = 0$ for every $v$;
3. $c \cdot 0 = 0$ for every $c$;
4. $(-1) v = -v$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) If $0$ and $0'$ are both zero vectors, then $0 = 0 + 0' = 0'$. If $w$ and $w'$ are both negatives of $v$, then $w = w + (v + w') = (w + v) + w' = w'$.

(2) By axiom 8, $0 \cdot v = (0 + 0) v = 0 \cdot v + 0 \cdot v$. Adding $-(0 \cdot v)$ to both sides gives $0 = 0 \cdot v$.

(3) Similarly, $c \cdot 0 = c(0 + 0) = c \cdot 0 + c \cdot 0$ by axiom 7.

(4) $v + (-1)v = 1 \cdot v + (-1) v = (1 - 1) v = 0 \cdot v = 0$, so $(-1)v$ is a negative of $v$, and by (1) it is $-v$.
</div>

These look obvious, but in Example 3 they have content: $0 \odot x = x^0 = 1$ is indeed the "zero vector" of $V$.

## Application: signals and images are vectors

One second of audio sampled 44,100 times is a vector in $\mathbb{R}^{44100}$. Mixing two tracks is adding vectors; changing the volume is scaling. A $640 \times 480$ grayscale image is an element of $M_{480 \times 640}$; a cross-fade between two images is the combination $(1 - t) A + t B$ as $t$ goes from 0 to 1. Because these are vector spaces, all the tools of later chapters (bases, projections, factorisations) apply at once, for example image compression by SVD in Chapter 11.

## Interactive (Minh hoạ)

<!-- TODO(Minh hoạ): use the "Vector Space Axioms" part of interactive_math/linear-algebra/vector_illustration.html as a reference for lesson 1 (PLAN.md, Chapter 05); if embedded, copy it into interactives/chapter05/, localise it and check that it does not load polyfill.io. -->

The interactive for this lesson is in preparation.

## Exercises

**Exercise 1 (basic).** Which of these are vector spaces with the usual operations? (a) $\{(x, y, z) : z = 0\}$; (b) $\{(x, y) : xy \ge 0\}$; (c) the $2 \times 2$ matrices with trace 0.

<details>
<summary>Answer</summary>

(a) Yes. (b) No: $(1, 0) + (0, -1) = (1, -1)$ has $xy < 0$. (c) Yes: the trace of a sum is the sum of the traces, and the trace of $cA$ is $c$ times the trace.

</details>

**Exercise 2 (basic).** In $F(\mathbb{R})$, which function is $-f$? Do the continuous functions form a vector space?

<details>
<summary>Answer</summary>

$(-f)(x) = -f(x)$. Yes: sums and multiples of continuous functions are continuous, and the zero function is continuous.

</details>

**Exercise 3 (applied).** Check all eight axioms for Example 3.

<details>
<summary>Answer</summary>

For instance, axiom 6: $a \odot (b \odot x) = (x^b)^a = x^{ab}$; axiom 7: $a \odot (x \oplus y) = (xy)^a = x^a y^a$; axiom 5: $x^1 = x$. Axioms 1 and 2 are commutativity and associativity of multiplication of positive numbers.

</details>

**Exercise 4 (applied).** On $\mathbb{R}^2$ use the usual addition but $c \odot (x, y) = (cx, 0)$. Which axiom fails?

<details>
<summary>Answer</summary>

Axiom 5: $1 \odot (x, y) = (x, 0) \ne (x, y)$ when $y \ne 0$. The other axioms still hold, so axiom 5 is not redundant.

</details>

**Exercise 5 (advanced).** Prove: if $cv = 0$ then $c = 0$ or $v = 0$.

<details>
<summary>Answer</summary>

If $c \ne 0$, multiply by $1/c$: $v = 1 \cdot v = (\tfrac1c c) v = \tfrac1c (cv) = \tfrac1c \cdot 0 = 0$, using axioms 5, 6 and Theorem 1(3).

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- A vector space is a set with addition and scaling that is closed and satisfies eight axioms.
- Examples: $\mathbb{R}^n$, $M_{m \times n}$, $P_n$, $F(\mathbb{R})$; counterexamples usually fail closure or lack a zero vector.
- From the axioms: the zero vector and negatives are unique, $0 \cdot v = 0$, $(-1)v = -v$.
</div>
