---
layout: post
title: "Vector spaces: definition and examples"
chapter: '05'
order: 1
lang: en
categories:
- chapter05
lesson_type: required
excerpt: "The eight axioms of a vector space, checked on ℝⁿ, matrices, polynomials and functions; the first consequences."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state the definition of a vector space with its eight axioms and two closure conditions;
- check the axioms on familiar examples: $\mathbb{R}^n$, matrices, polynomials, functions;
- identify which closure condition or axiom fails in a counterexample;
- prove first consequences from the axioms, such as uniqueness of $0$, $0 \cdot v = 0$, and $(-1)v = -v$.

</div>

## 1. Opening Problem

In Chapter 1 a vector was an ordered list of numbers $(x_1, \dots, x_n) \in \mathbb{R}^n$. Now consider two quadratic polynomials

$$
p(x) = 1 + 2x, \qquad q(x) = 3 - x + x^2,
$$

or two $480 \times 640$ grayscale images represented as matrices $A, B \in M_{480 \times 640}$. We can still add polynomials ($p + q = 4 + x + x^2$) and scale them ($2p = 2 + 4x$); likewise, we can add and scale matrices, audio signals, and continuous functions.

**Question:** What is the minimal set of rules on addition and scalar multiplication that allows the entire machinery of linear algebra—linear combinations, independence, basis, and dimension—to work identically for $\mathbb{R}^n$, polynomials, matrices, and functions?

## 2. Intuition and Exploration

If we record the coefficients of $1, x, x^2$ in order, then $p(x) = 1 + 2x + 0x^2$ corresponds to $(1, 2, 0)$ and $q(x) = 3 - x + x^2$ corresponds to $(3, -1, 1)$. Under this correspondence:

- Adding $p + q$ is entrywise addition: $(1, 2, 0) + (3, -1, 1) = (4, 1, 1)$.
- Scaling $2p$ is entrywise scaling: $2(1, 2, 0) = (2, 4, 0)$.

More generally, every argument we used in earlier chapters for linear combinations, span, or linear independence never needed to know whether a "vector" looked like an arrow or a table of numbers; it relied only on two operations $u + v$ and $cv$ obeying eight familiar algebraic laws. Rather than re-proving every theorem separately for $\mathbb{R}^n$, matrices, polynomials, and functions, we extract those eight rules into a single abstract definition: a *vector space*.

### Interactive Exploration

{% include interactive-frame.html path="interactives/chapter01/vecto_2d.html?mode=add&lang=en" title="Interactive: the two operations of the vector space ℝ²" description="Addition and scalar multiplication always stay inside ℝ²; try the u + v and k·u tabs." height="620px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Vector space).** A *vector space* (over $\mathbb{R}$) is a nonempty set $V$ equipped with two operations, addition $u + v \in V$ and scalar multiplication $c\,v \in V$ (for $u, v \in V$, $c \in \mathbb{R}$), satisfying these eight axioms for all $u, v, w \in V$ and all $a, b \in \mathbb{R}$:

1. $u + v = v + u$ (commutativity);
2. $(u + v) + w = u + (v + w)$ (associativity);
3. there is an element $0 \in V$ with $v + 0 = v$ (zero vector);
4. for each $v \in V$ there is $-v \in V$ with $v + (-v) = 0$ (additive inverse);
5. $1 \cdot v = v$;
6. $a(bv) = (ab)v$;
7. $a(u + v) = au + av$;
8. $(a + b)v = av + bv$.

The elements of $V$ are called *vectors*.
</div>

The requirement "$u + v \in V$ and $cv \in V$" is called *closure*: adding two vectors in $V$ or scaling by a real number never leaves $V$. When testing whether a set is a vector space, closure and the presence of a zero vector are the most common points of failure.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (First consequences).** In every vector space $V$:

1. the zero vector is unique, and each $v \in V$ has a unique additive inverse;
2. $0 \cdot v = 0$ for every $v \in V$;
3. $c \cdot 0 = 0$ for every $c \in \mathbb{R}$;
4. $(-1) v = -v$ for every $v \in V$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) If $0$ and $0'$ are both zero vectors, then $0 = 0 + 0' = 0'$ (by axioms 3 and 1). If $w$ and $w'$ are both additive inverses of $v$, then

$$
w = w + 0 = w + (v + w') = (w + v) + w' = 0 + w' = w'.
$$

(2) By axiom 8, $0 \cdot v = (0 + 0) v = 0 \cdot v + 0 \cdot v$. Adding $-(0 \cdot v)$ to both sides and using axioms 2, 3, and 4 gives $0 = 0 \cdot v$.

(3) Similarly, $c \cdot 0 = c(0 + 0) = c \cdot 0 + c \cdot 0$ by axiom 7; adding $-(c \cdot 0)$ to both sides yields $0 = c \cdot 0$.

(4) We have $v + (-1)v = 1 \cdot v + (-1) v = (1 - 1) v = 0 \cdot v = 0$, so $(-1)v$ is an additive inverse of $v$, and by (1) it must equal $-v$.
</div>

These identities look obvious in $\mathbb{R}^n$, but in spaces with nonstandard operations they carry real content: in Example 3 below, $0 \odot x = x^0 = 1$ really is the "zero vector" of $V$.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Four familiar spaces).**

- $\mathbb{R}^n$ with entrywise addition and scaling. The eight axioms follow directly from the properties of real numbers (Lesson 1.1).
- $M_{m \times n}$, the $m \times n$ matrices, with matrix addition and scaling (Lesson 3.1). The zero vector is the zero matrix $O_{m \times n}$.
- $P_n$, the polynomials of degree at most $n$ (together with the zero polynomial). Sums and scalar multiples of polynomials of degree $\le n$ still have degree $\le n$, so both operations are closed.
- $F(\mathbb{R})$, all functions $f : \mathbb{R} \to \mathbb{R}$, with $(f + g)(x) = f(x) + g(x)$ and $(cf)(x) = c f(x)$. The zero vector is the constant function $0$. Each axiom is checked pointwise at $x$, reducing to real arithmetic.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Counterexamples).**

- Polynomials of degree *exactly* $2$ do not form a vector space: $(x^2 + 1) + (-x^2) = 1$ has degree $0$. Addition is not closed, and the zero polynomial is missing.
- The half-plane $H = \{(x, y) : x \ge 0\}$ is closed under addition but not under scaling: $(-1)(1, 0) = (-1, 0) \notin H$. Axiom 4 also fails because $(1, 0)$ has no additive inverse in $H$.
- The line $x + y = 1$ in $\mathbb{R}^2$ does not contain $(0, 0)$, so axiom 3 fails under the usual operations.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Unusual operations that still form a vector space).** Let $V = \{x \in \mathbb{R} : x > 0\}$ with "addition" $x \oplus y = xy$ and "scaling" $c \odot x = x^c$. Checking the key properties:

- Closure: for $x, y > 0$ and $c \in \mathbb{R}$, both $xy > 0$ and $x^c > 0$ lie in $V$.
- Zero vector is $1$: $x \oplus 1 = x \cdot 1 = x$.
- Additive inverse of $x$ is $1/x$: $x \oplus (1/x) = x \cdot (1/x) = 1$.
- Axiom 8: $(a + b) \odot x = x^{a+b} = x^a x^b = (a \odot x) \oplus (b \odot x)$.

All eight axioms hold, so $V$ is a vector space. The underlying reason: $\ln$ turns $\oplus$ into ordinary addition and $\odot$ into ordinary multiplication, so $V$ is "the same as" $\mathbb{R}$ (Chapter 6 calls this an isomorphism).
</div>

## 5. Applications

In signal processing and computer vision, vector spaces allow a single mathematical toolkit to handle diverse data types:

- **Digital audio:** One second of audio sampled 44,100 times is a vector in $\mathbb{R}^{44100}$. Mixing two tracks is vector addition; adjusting the volume is scalar multiplication.
- **Digital images:** A $640 \times 480$ grayscale image is an element of $M_{480 \times 640}$. A cross-fade between two images $A$ and $B$ is the linear combination $(1 - t) A + t B$ as $t$ runs from $0$ to $1$. Because $M_{480 \times 640}$ is a vector space, all tools from later chapters—bases, projections, and factorizations—apply immediately, such as image compression via SVD in Chapter 11.

## 6. Exercises and Extensions

### 5-Tier Exercise System

**Tier 1 — Recognition & Quick Check.** Is the set $W = \{(x, y) \in \mathbb{R}^2 : y = x^2\}$ with the usual addition and scalar multiplication on $\mathbb{R}^2$ a vector space? If not, identify a violated condition.

<details markdown="1">
<summary>Answer</summary>

No. $W$ is not closed under addition: $(1, 1) \in W$ and $(-1, 1) \in W$, yet $(1, 1) + (-1, 1) = (0, 2) \notin W$ (since $2 \ne 0^2$). It also fails scalar closure since $2(1, 1) = (2, 2) \notin W$.

</details>

**Tier 2 — Computation & Core Technique.** In the polynomial space $P_2$, let $p(x) = 2 - x + 3x^2$ and $q(x) = -1 + 4x - x^2$. Compute $3p - 2q$ and find $r(x) \in P_2$ such that $p(x) + 2r(x) = q(x)$.

<details markdown="1">
<summary>Answer & Hint</summary>

- $3p(x) - 2q(x) = (6 - 3x + 9x^2) - (-2 + 8x - 2x^2) = 8 - 11x + 11x^2$.
- $r(x) = \tfrac{1}{2}(q(x) - p(x)) = \tfrac{1}{2}(-3 + 5x - 4x^2) = -\tfrac{3}{2} + \tfrac{5}{2}x - 2x^2$.

</details>

**Tier 3 — Analysis & Conceptual Connection.** In Example 3, with $V = (0, +\infty)$, $x \oplus y = xy$, and $c \odot x = x^c$, solve the vector equation $(2 \odot x) \oplus 3 = 12$ in $V$, and compare this with taking $\ln$ of both sides.

<details markdown="1">
<summary>Answer & Hint</summary>

By definition of the operations in $V$, $(2 \odot x) \oplus 3 = 3x^2 = 12 \implies x^2 = 4 \implies x = 2$ (since $x > 0$). Taking $\ln$ of both sides gives $2\ln x + \ln 3 = \ln 12$, so $\ln x = \tfrac{1}{2}\ln 4 = \ln 2$, which mirrors solving the ordinary linear equation $2u + b = c$ in $\mathbb{R}$.

</details>

**Tier 4 — Proof & Rigorous Reasoning.** Prove the cancellation law for addition in any vector space $V$: if $u + w = v + w$, then $u = v$. Cite each axiom you use.

<details markdown="1">
<summary>Answer & Hint</summary>

By axiom 4, there exists $-w \in V$ such that $w + (-w) = 0$. Add $-w$ on the right to both sides of $u + w = v + w$:
$$
(u + w) + (-w) = (v + w) + (-w).
$$
By axiom 2 (associativity), $u + (w + (-w)) = v + (w + (-w))$, which simplifies to $u + 0 = v + 0$. Finally, axiom 3 (zero vector) gives $u = v$.

</details>

**Tier 5 — Exploration & Extension (Open-Ended).** Design an addition $\oplus$ and scalar multiplication $\odot$ on $V = (-1, 1)$ that turn $V$ into a real vector space by transporting the operations of $\mathbb{R}$ through the bijection $\tanh : \mathbb{R} \to (-1, 1)$. Write an explicit formula for $x \oplus y$ (hint: use the addition formula for $\tanh$) and identify the "zero vector" of this space.

---

**Additional Practice.**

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

**Exercise 6 (basic).** Which of the following are vector spaces with the usual operations? (a) $\{(x, y) \in \mathbb{R}^2 : x + 2y = 0\}$; (b) $\{p \in P_3 : p(1) = 0\}$; (c) $\{p \in P_3 : p(1) = 1\}$.

<details markdown="1">
<summary>Answer</summary>

(a) Yes: closed under addition and scalar multiplication, and contains $(0, 0)$. (b) Yes: if $p(1) = q(1) = 0$, then $(p + q)(1) = 0$ and $(cp)(1) = 0$. (c) No: it does not contain the zero polynomial (since $0(1) = 0 \ne 1$).

</details>

**Exercise 7 (basic).** In $M_{2 \times 2}$, let $A = \begin{bmatrix} 1 & -2 \\ 3 & 0 \end{bmatrix}$ and $B = \begin{bmatrix} 0 & 4 \\ -1 & 2 \end{bmatrix}$. Compute $2A - 3B$ and find $X \in M_{2 \times 2}$ such that $2A + X = B$.

<details markdown="1">
<summary>Answer</summary>

$2A - 3B = \begin{bmatrix} 2 & -4 \\ 6 & 0 \end{bmatrix} - \begin{bmatrix} 0 & 12 \\ -3 & 6 \end{bmatrix} = \begin{bmatrix} 2 & -16 \\ 9 & -6 \end{bmatrix}$, and $X = B - 2A = \begin{bmatrix} -2 & 8 \\ -7 & 2 \end{bmatrix}$.

</details>

**Exercise 8 (applied).** On $\mathbb{R}^2$, define addition $(x_1, y_1) \oplus (x_2, y_2) = (x_1 + x_2 + 1,\ y_1 + y_2 - 2)$ and scaling $c \odot (x, y) = (cx + c - 1,\ cy - 2c + 2)$. Find the zero vector $\mathbf{0}_\oplus$, the additive inverse of $(3, -1)$, and verify that $0 \odot (3, -1) = \mathbf{0}_\oplus$.

<details markdown="1">
<summary>Answer</summary>

Setting $(x, y) \oplus (e_1, e_2) = (x, y)$ gives $e_1 + 1 = 0$ and $e_2 - 2 = 0$, so $\mathbf{0}_\oplus = (-1, 2)$. The inverse of $(3, -1)$ satisfies $(3 + x' + 1,\ -1 + y' - 2) = (-1, 2)$, giving $(-5, 5)$. Check: $0 \odot (3, -1) = (-1, 2) = \mathbf{0}_\oplus$.

</details>

**Exercise 9 (applied).** Two $2 \times 2$ grayscale images $I_1 = \begin{bmatrix} 40 & 100 \\ 60 & 180 \end{bmatrix}$ and $I_2 = \begin{bmatrix} 120 & 80 \\ 200 & 60 \end{bmatrix}$ are blended via $I = 0.25 I_1 + 0.75 I_2$ in $\mathbb{R}^{2 \times 2}$. Compute $I$, and explain why matrices with entries restricted to $[0, 255]$ do not form a vector space while $\mathbb{R}^{2 \times 2}$ does.

<details markdown="1">
<summary>Answer</summary>

$I = \begin{bmatrix} 10 & 25 \\ 15 & 45 \end{bmatrix} + \begin{bmatrix} 90 & 60 \\ 150 & 45 \end{bmatrix} = \begin{bmatrix} 100 & 85 \\ 165 & 90 \end{bmatrix}$. Matrices restricted to $[0, 255]$ are not closed under negative or large scalar multiplication (e.g., $2I_1$ exceeds $255$, $-I_1$ is negative), so image processing embeds images into $\mathbb{R}^{2 \times 2}$ and clips only at the end.

</details>

**Exercise 10 (advanced).** Using only the eight vector space axioms (and the real-number identity $1 + (-1) = 0$), prove that $(-1)v = -v$ for every $v \in V$.

<details markdown="1">
<summary>Answer</summary>

$v + (-1)v = 1 \cdot v + (-1)v = (1 + (-1))v = 0 \cdot v = \mathbf{0}$ (using axioms 5, 8 and the consequence $0 \cdot v = \mathbf{0}$). By uniqueness of the additive inverse of $v$, $(-1)v = -v$.

</details>

**Exercise 11 (advanced).** Suppose $V$ is a real vector space containing at least one nonzero vector $v \ne \mathbf{0}$. Prove that $V$ must contain infinitely many distinct vectors.

<details markdown="1">
<summary>Answer</summary>

Consider $\{cv : c \in \mathbb{R}\} \subseteq V$. If $c_1 v = c_2 v$ with $c_1 \ne c_2$, then $(c_1 - c_2)v = \mathbf{0}$. Multiplying by $(c_1 - c_2)^{-1}$ yields $v = \mathbf{0}$, a contradiction. Thus all $cv$ for $c \in \mathbb{R}$ are distinct, so $V$ is infinite.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- A vector space is a nonempty set with addition and real scalar multiplication that is closed under both operations and satisfies eight axioms.
- Standard examples include $\mathbb{R}^n$, $M_{m \times n}$, $P_n$, and $F(\mathbb{R})$; counterexamples typically fail closure or lack a zero vector.
- From the eight axioms follow the uniqueness of $0$ and $-v$, as well as $0 \cdot v = 0$, $c \cdot 0 = 0$, and $(-1)v = -v$.
</div>
