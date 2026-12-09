---
layout: post
title: "Sets, Maps and Relations"
chapter: '00'
order: 1
lang: en
categories:
- chapter00
lesson_type: required
excerpt: "Set notation, injections, surjections, bijections and equivalence relations used throughout the course."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- read and write sets in roster and set-builder notation, using $\in$, $\subseteq$, $\cup$, $\cap$, $\times$ correctly;
- check whether a map is injective, surjective or bijective;
- recognize an equivalence relation and describe its equivalence classes.

</div>

## 1. Opening Problem

A system assigns ID numbers to students. Each student gets exactly one ID: this is a *map* from the set of students to the set of IDs. In linear algebra, solving a system $Ax = b$ works the exact same way: each input vector $x$ is sent to an output vector $Ax$.

**Question:** How can we tell whether two different students share an ID, whether every ID is used by someone, and when we can uniquely recover a student from their ID?

- If no two students share an ID, the map is *injective*.
- If every ID is used by someone, the map is *surjective*.
- When both hold, each ID leads back to exactly one student: the map has an *inverse*.

In linear algebra, the questions "does $Ax = b$ have a solution, and is it unique?" are exactly these two questions for the map $x \mapsto Ax$.

## 2. Intuition and Exploration

To build the foundational language of linear algebra, we start with two intuitive ideas: grouping objects into *sets*, and connecting elements from one set to another via *maps*.

### Sets and Cartesian Products

A *set* is a collection of objects, called its *elements*. Write $x \in S$ if $x$ is an element of $S$, and $x \notin S$ otherwise. There are two ways to describe a set:

- by listing: $S = \{1, 2, 3\}$;
- by a property: $S = \{x \in \mathbb{Z} : 1 \le x \le 3\}$, read "the set of integers $x$ such that $1 \le x \le 3$".

Number sets used in the course: $\mathbb{N} = \{0, 1, 2, \dots\}$, $\mathbb{Z}$ (integers), $\mathbb{Q}$ (rationals), $\mathbb{R}$ (reals), $\mathbb{C}$ (complex numbers, Lesson 00-02).

The Cartesian product $A \times B$ is where $\mathbb{R}^n$ comes from: $\mathbb{R}^2 = \mathbb{R} \times \mathbb{R}$ is the set of pairs $(x_1, x_2)$, and $\mathbb{R}^n$ is the set of $n$-tuples of real numbers.

### Visualizing Maps and Equivalence Relations

We can picture a map $f : X \to Y$ as an arrow diagram sending each element of the domain $X$ to exactly one element of the codomain $Y$. In terms of equations: $f$ is injective when $f(x) = y$ has *at most* one solution for every $y$; surjective when it has *at least* one solution for every $y$; bijective when it has *exactly* one.

### Interactive: Arrow Diagram of a Map

{% include interactive-frame.html path="interactives/chapter00/anh_xa.html?lang=en" title="Interactive: arrow diagram of a map" description="Connect elements of A to B and see whether the map is injective, surjective or bijective." height="620px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Set operations).** Let $A$, $B$ be sets.

- $A \subseteq B$ ($A$ is a *subset* of $B$) if every element of $A$ belongs to $B$. Two sets are equal when $A \subseteq B$ and $B \subseteq A$.
- *Union*: $A \cup B = \{x : x \in A \text{ or } x \in B\}$.
- *Intersection*: $A \cap B = \{x : x \in A \text{ and } x \in B\}$.
- *Difference*: $A \setminus B = \{x \in A : x \notin B\}$.
- *Cartesian product*: $A \times B = \{(a, b) : a \in A,\ b \in B\}$, the set of ordered pairs.

The set with no elements is the *empty set*, written $\varnothing$.
</div>

To prove $A = B$, the standard method is to prove both inclusions $A \subseteq B$ and $B \subseteq A$: take an arbitrary $x$ in one set and show it lies in the other. We will do this many times, for example when proving two subspaces are equal in Chapter 05.

<div class="textbook-definition" markdown="1">
**Definition 2 (Map).** A *map* (or *function*) $f : X \to Y$ assigns to each element $x \in X$ exactly one element $f(x) \in Y$. The set $X$ is the *domain* and $Y$ is the *codomain*. The *image* of $f$ is

$$
f(X) = \{f(x) : x \in X\} \subseteq Y.
$$

For $y \in Y$, the *preimage* of $y$ is $f^{-1}(y) = \{x \in X : f(x) = y\}$.
</div>

<div class="textbook-definition" markdown="1">
**Definition 3 (Injective, surjective, bijective).** A map $f : X \to Y$ is

- *injective* if $f(x_1) = f(x_2)$ implies $x_1 = x_2$ (different elements have different images);
- *surjective* if for every $y \in Y$ there is $x \in X$ with $f(x) = y$ (that is, $f(X) = Y$);
- *bijective* if it is both injective and surjective.
</div>

<div class="textbook-definition" markdown="1">
**Definition 4 (Composition and inverse).** For $f : X \to Y$ and $g : Y \to Z$, the *composition* $g \circ f : X \to Z$ is $(g \circ f)(x) = g(f(x))$. The *identity map* on $X$ is $\mathrm{id}_X(x) = x$. A map $g : Y \to X$ is an *inverse* of $f$ if $g \circ f = \mathrm{id}_X$ and $f \circ g = \mathrm{id}_Y$; then we write $g = f^{-1}$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** A map $f : X \to Y$ has an inverse if and only if $f$ is bijective. The inverse, if it exists, is unique.
</div>

<div class="textbook-proof" markdown="1">
**Proof (sketch).** If $f$ is bijective, each $y$ has exactly one $x$ with $f(x) = y$; set $g(y) = x$, so $g \circ f = \mathrm{id}_X$ and $f \circ g = \mathrm{id}_Y$. Conversely, if $g$ exists: $f(x_1) = f(x_2)$ gives $x_1 = g(f(x_1)) = g(f(x_2)) = x_2$, so $f$ is injective; every $y$ satisfies $f(g(y)) = y$, so $f$ is surjective. If $g$ and $g'$ are both inverses, then $g = g \circ (f \circ g') = (g \circ f) \circ g' = g'$.
</div>

In Chapter 03, a square matrix $A$ is invertible exactly when $x \mapsto Ax$ is a bijection from $\mathbb{R}^n$ to $\mathbb{R}^n$; in Chapter 06, injectivity corresponds to a kernel equal to $\{0\}$ and surjectivity to an image equal to the whole codomain.

<div class="textbook-definition" markdown="1">
**Definition 5 (Equivalence relation).** A *relation* $\sim$ on a set $X$ says, for each pair of elements, whether they are "related". The relation $\sim$ is an *equivalence relation* if for all $x, y, z \in X$:

1. *reflexive*: $x \sim x$;
2. *symmetric*: $x \sim y$ implies $y \sim x$;
3. *transitive*: $x \sim y$ and $y \sim z$ imply $x \sim z$.

The *equivalence class* of $x$ is $[x] = \{y \in X : y \sim x\}$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2.** The equivalence classes of an equivalence relation on $X$ cover $X$, and any two classes are either equal or disjoint.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Each $x$ lies in $[x]$ since $x \sim x$. Suppose $z \in [x] \cap [y]$. Then $z \sim x$ and $z \sim y$, so $x \sim y$ (symmetry, then transitivity). For $w \in [x]$ we get $w \sim x \sim y$, so $w \in [y]$; hence $[x] \subseteq [y]$, and likewise $[y] \subseteq [x]$.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1.** The solution set of $x^2 < 4$ in $\mathbb{R}$ is

$$
\{x \in \mathbb{R} : x^2 < 4\} = \{x \in \mathbb{R} : -2 < x < 2\} = (-2, 2).
$$

With $A = \{1, 2, 3\}$ and $B = \{2, 3, 4\}$: $A \cup B = \{1, 2, 3, 4\}$, $A \cap B = \{2, 3\}$, $A \setminus B = \{1\}$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.**

- $f : \mathbb{R} \to \mathbb{R}$, $f(x) = x^2$ is neither injective ($f(-1) = f(1)$) nor surjective (no $x$ has $f(x) = -1$).
- $g : \mathbb{R} \to [0, \infty)$, $g(x) = x^2$ is surjective but not injective. Same formula, different codomain, different properties.
- $h : \mathbb{R} \to \mathbb{R}$, $h(x) = 2x + 1$ is bijective: $2x + 1 = y$ has exactly one solution $x = (y - 1)/2$.
- $p : \mathbb{R}^2 \to \mathbb{R}$, $p(x_1, x_2) = x_1$ is surjective but not injective: all points on a vertical line have the same image.
</div>

<div class="textbook-example" markdown="1">
**Example 3.**

- On $\mathbb{Z}$, let $a \sim b$ if $a - b$ is divisible by 2. There are two classes: even and odd numbers. This is the basis of the field $\mathbb{F}_2$ in Lesson 00-02.
- On $m \times n$ matrices, let $A \sim B$ if $A$ can be turned into $B$ by elementary row operations. This is an equivalence relation (each operation can be undone), and each class contains exactly one reduced row echelon matrix (Chapter 02).
- In Chapter 06, "similarity" $B = P^{-1} A P$ is an equivalence relation on square matrices.
</div>

## 5. Applications

An equivalence relation is the mathematical way of saying "treat these as the same". When solving $Ax = b$, we replace the system by a simpler equivalent one through elementary row operations; all systems in one class have the same solution set.

Likewise, when studying linear maps and geometric transformations, we classify square matrices by similarity $B = P^{-1}AP$ and pick the simplest representative in each class (such as a diagonal matrix in Chapter 09). The idea "choose a good representative for each class", together with the language of injections, surjections, and bijections, runs through the whole course.

## 6. Exercises and Extensions

**Tier 1: Computational.**

1. Let $A = \{x \in \mathbb{Z} : -1 \le x \le 3\}$ and $B = \{0, 2, 4, 6\}$. List the elements of $A$, and find $A \cup B$, $A \cap B$, and $A \setminus B$.
2. Let $f : \mathbb{R} \to \mathbb{R}$ be given by $f(x) = 3x - 4$. Compute $f(2)$, find $f^{-1}(5)$, and give the formula for the inverse map $f^{-1}(y)$.

<details markdown="1">
<summary>Answers & Hints (Tier 1)</summary>

1. $A = \{-1, 0, 1, 2, 3\}$; $A \cup B = \{-1, 0, 1, 2, 3, 4, 6\}$; $A \cap B = \{0, 2\}$; $A \setminus B = \{-1, 1, 3\}$.
2. $f(2) = 2$; solving $3x - 4 = 5$ gives $f^{-1}(5) = \{3\}$; $f^{-1}(y) = \dfrac{y + 4}{3}$.

</details>

**Tier 2: Conceptual.**

3. Give an example of a map $f : \{1, 2, 3\} \to \{a, b\}$ that is surjective but not injective. Can there exist an injective map from $\{1, 2, 3\}$ into $\{a, b\}$? Why or why not?
4. On the set of all lines in the plane $\mathbb{R}^2$, is the relation "parallel or equal" an equivalence relation? What about the relation "perpendicular"?

<details markdown="1">
<summary>Answers & Hints (Tier 2)</summary>

3. Example: $f(1) = a$, $f(2) = a$, $f(3) = b$ is surjective but not injective. No injective map can exist from a 3-element set to a 2-element set (by the pigeonhole principle).
4. "Parallel or equal" is an equivalence relation (reflexive, symmetric, transitive). "Perpendicular" is **not** an equivalence relation because it fails reflexivity (a line is not perpendicular to itself) and transitivity ($d_1 \perp d_2$ and $d_2 \perp d_3$ imply $d_1 \parallel d_3$).

</details>

**Tier 3: Analytical & Proofs.**

5. Prove that if $f : X \to Y$ and $g : Y \to Z$ are both surjective, then the composition $g \circ f : X \to Z$ is also surjective.
6. Let $f : X \to Y$ be a map and $A, B \subseteq X$ be subsets. Prove that $f(A \cup B) = f(A) \cup f(B)$.

<details markdown="1">
<summary>Answers & Hints (Tier 3)</summary>

5. Take any $z \in Z$. Since $g$ is surjective, there is $y \in Y$ with $g(y) = z$. Since $f$ is surjective, there is $x \in X$ with $f(x) = y$. Then $(g \circ f)(x) = g(f(x)) = g(y) = z$, so $g \circ f$ is surjective.
6. For any $y \in Y$: $y \in f(A \cup B) \iff \exists x \in A \cup B,\, f(x) = y \iff (\exists x \in A,\, f(x) = y) \text{ or } (\exists x \in B,\, f(x) = y) \iff y \in f(A) \cup f(B)$.

</details>

**Tier 4: Comparative & Critical Thinking.**

7. A student claims: *"The identity $f(A \cap B) = f(A) \cap f(B)$ holds for all subsets $A, B \subseteq X$ and every map $f : X \to Y$."* Is this claim true or false? If false, provide a counterexample and state which property of $f$ guarantees the equality always holds.

<details markdown="1">
<summary>Answers & Hints (Tier 4)</summary>

The claim is **false**. For instance, take $f : \mathbb{R} \to \mathbb{R}$, $f(x) = x^2$, with $A = \{-1\}$ and $B = \{1\}$. Then $A \cap B = \varnothing$, so $f(A \cap B) = \varnothing$, whereas $f(A) \cap f(B) = \{1\} \cap \{1\} = \{1\} \ne \varnothing$. The equality $f(A \cap B) = f(A) \cap f(B)$ holds for all $A, B \subseteq X$ if and only if $f$ is **injective**.

</details>

**Tier 5: Exploratory.**

8. Define a relation $\sim$ on $\mathbb{R}^2 \setminus \{(0, 0)\}$ by $(x_1, y_1) \sim (x_2, y_2)$ if there exists a nonzero real number $\lambda \ne 0$ such that $(x_2, y_2) = (\lambda x_1, \lambda y_1)$. Prove that $\sim$ is an equivalence relation and describe its equivalence classes geometrically (this forms the *real projective line* $\mathbb{RP}^1$, widely used in computer graphics and geometry).

**Additional Practice.**

**Exercise 1.** Write the real solution set of $|x - 1| \le 3$ in set-builder notation and as an interval.

<details>
<summary>Answer</summary>

$\{x \in \mathbb{R} : |x - 1| \le 3\} = \{x \in \mathbb{R} : -2 \le x \le 4\} = [-2, 4]$.

</details>

**Exercise 2.** With $A = \{1, 2\}$, $B = \{a, b, c\}$, list $A \times B$. How many elements does it have?

<details>
<summary>Answer</summary>

$\{(1,a), (1,b), (1,c), (2,a), (2,b), (2,c)\}$, with $2 \cdot 3 = 6$ elements.

</details>

**Exercise 3.** Which of these maps are injective, surjective, bijective?
(a) $f : \mathbb{R} \to \mathbb{R}$, $f(x) = x^3$.
(b) $g : \mathbb{R}^2 \to \mathbb{R}^2$, $g(x_1, x_2) = (x_1 + x_2,\ x_1 - x_2)$.
(c) $h : \mathbb{R} \to \mathbb{R}^2$, $h(t) = (t, 2t)$.

<details>
<summary>Answer</summary>

(a) Bijective: $x^3 = y$ has exactly one real solution $x = \sqrt[3]{y}$.
(b) Bijective: the system $x_1 + x_2 = y_1$, $x_1 - x_2 = y_2$ has exactly one solution $x_1 = (y_1 + y_2)/2$, $x_2 = (y_1 - y_2)/2$.
(c) Injective but not surjective: the image is only the line $y_2 = 2 y_1$, which does not contain $(1, 0)$.

</details>

**Exercise 4.** Prove: if $f : X \to Y$ and $g : Y \to Z$ are injective, then $g \circ f$ is injective.

<details>
<summary>Answer</summary>

If $g(f(x_1)) = g(f(x_2))$ then $f(x_1) = f(x_2)$ because $g$ is injective, and then $x_1 = x_2$ because $f$ is injective.

</details>

**Exercise 5 (advanced).** On $\mathbb{R}^2$, let $u \sim v$ if $u - v$ lies on the line $L = \{t(1, 1) : t \in \mathbb{R}\}$. Prove that $\sim$ is an equivalence relation and describe its classes geometrically.

<details>
<summary>Answer</summary>

Reflexive: $u - u = 0 \in L$. Symmetric: if $u - v = t(1,1)$ then $v - u = (-t)(1,1)$. Transitive: $(u - v) + (v - w) = (t + s)(1,1)$. The class of $u$ is $u + L$, the line through $u$ parallel to $L$. The classes are the lines parallel to $L$; this is a first example of a "quotient space".

</details>

**Exercise 6 (basic).** Let $A = \{1, 2, 3, 4\}$ and $B = \{2, 4, 6\}$. Find $A \cup B$, $A \cap B$, $A \setminus B$, and $B \setminus A$.

<details markdown="1">
<summary>Answer & Hint</summary>

- $A \cup B = \{1, 2, 3, 4, 6\}$.
- $A \cap B = \{2, 4\}$.
- $A \setminus B = \{1, 3\}$.
- $B \setminus A = \{6\}$.

</details>

**Exercise 7 (basic).** Let $f : \mathbb{R} \to \mathbb{R}$ be defined by $f(x) = 2x - 5$. Prove that $f$ is bijective and find its inverse $f^{-1}(y)$.

<details markdown="1">
<summary>Answer & Hint</summary>

For every $y \in \mathbb{R}$, the equation $2x - 5 = y$ has the unique solution $x = \dfrac{y + 5}{2}$. Thus $f$ is both injective and surjective (hence bijective), with $f^{-1}(y) = \dfrac{y + 5}{2}$.

</details>

**Exercise 8 (applied).** Let $f : \mathbb{R} \to \mathbb{R}$, $f(x) = x^2$. Find the image $f([-1, 2])$ and the preimage $f^{-1}([1, 4])$.

<details markdown="1">
<summary>Answer & Hint</summary>

- For $x \in [-1, 2]$, the minimum of $x^2$ is $0$ (at $x = 0$) and the maximum is $4$ (at $x = 2$), so $f([-1, 2]) = [0, 4]$.
- $f^{-1}([1, 4]) = \{x \in \mathbb{R} : 1 \le x^2 \le 4\} = [-2, -1] \cup [1, 2]$.

</details>

**Exercise 9 (applied).** Prove De Morgan's law: for any subsets $A, B \subseteq X$, $(A \cup B)^c = A^c \cap B^c$.

<details markdown="1">
<summary>Answer & Hint</summary>

For any $x \in X$:
$$x \in (A \cup B)^c \iff x \notin A \cup B \iff (x \notin A \text{ and } x \notin B) \iff (x \in A^c \text{ and } x \in B^c) \iff x \in A^c \cap B^c.$$

</details>

**Exercise 10 (applied).** On $\mathbb{Z}$, define $a \equiv b \pmod 3$ if $3$ divides $a - b$. Prove this is an equivalence relation and list all distinct equivalence classes.

<details markdown="1">
<summary>Answer & Hint</summary>

- **Reflexive:** $a - a = 0 = 3 \cdot 0$.
- **Symmetric:** If $a - b = 3k$, then $b - a = 3(-k)$.
- **Transitive:** If $a - b = 3k$ and $b - c = 3m$, then $a - c = 3(k + m)$.
- There are $3$ distinct equivalence classes: $[0] = \{3k : k \in \mathbb{Z}\}$, $[1] = \{3k + 1 : k \in \mathbb{Z}\}$, and $[2] = \{3k + 2 : k \in \mathbb{Z}\}$.

</details>

**Exercise 11 (advanced).** Let $f : X \to Y$ and $g : Y \to Z$. Prove that if $g \circ f$ is surjective, then $g$ is surjective. Must $f$ also be surjective? Give a counterexample if not.

<details markdown="1">
<summary>Answer & Hint</summary>

Take any $z \in Z$. Since $g \circ f$ is surjective, there exists $x \in X$ with $g(f(x)) = z$. Setting $y = f(x) \in Y$ gives $g(y) = z$, so $g$ is surjective.
However, $f$ need **not** be surjective. Counterexample: $X = \{1\}$, $Y = \{1, 2\}$, $Z = \{0\}$, $f(1) = 1$, $g(1) = g(2) = 0$. Then $(g \circ f)(1) = 0$ is surjective, while $2 \notin \operatorname{im} f$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Sets are written by listing or as $\{x \in S : \dots\}$; prove $A = B$ by the two inclusions $A \subseteq B$, $B \subseteq A$.
- $\mathbb{R}^n$ is the Cartesian product of $n$ copies of $\mathbb{R}$.
- Injective: $f(x) = y$ has at most one solution; surjective: at least one; bijective: exactly one, which is equivalent to having an inverse.
- An equivalence relation (reflexive, symmetric, transitive) splits a set into disjoint classes.
</div>
