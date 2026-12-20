---
layout: post
title: "Group Actions, Orbits, and Stabilizers"
chapter: '15'
order: 3
lang: en
categories:
- chapter15
lesson_type: optional
excerpt: "How a group acts on a set: orbits partition X, stabilizers Stab(x) are subgroups of G, and matrix similarity as a conjugation action."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- verify the two axioms of a **group action** $G \curvearrowright X$;
- compute the **orbit** $\operatorname{Orb}(x)$ and **stabilizer** $\operatorname{Stab}(x)$ for actions on the number line, polygons, and matrix spaces;
- prove that orbits **partition** $X$ and that $\operatorname{Stab}(x) \le G$.

</div>

## 1. Opening Problem

Return to integer translations $T_k(x) = x + k$. If we only allow **even translations** $H = \{ T_{2k} : k \in \mathbb{Z} \}$, then starting from $0$ we can only reach even integers $\{\dots, -2, 0, 2, 4, \dots\}$, and starting from $1$ we can only reach odd integers $\{\dots, -1, 1, 3, 5, \dots\}$. The integer line $\mathbb{Z}$ splits into two disjoint "orbits"!

The same question appears in Linear Algebra: when $GL_n(\mathbb{R})$ acts on $M_n(\mathbb{R})$ by **similarity** (conjugation) $A \mapsto PAP^{-1}$, what is the orbit of a matrix?

**Question:** How do we formally capture both "where a point can go" and "which transformations leave that point fixed"?

## 2. Intuition and Exploration

Instead of studying a group $G$ in isolation, we let $G$ **act** on a set of objects $X$ (square vertices, points on a number line, vectors in $\mathbb{R}^n$, $n \times n$ matrices).

Two complementary notions organize every action:

- **Orbit** $\operatorname{Orb}(x)$: every point that $x$ can be moved to by elements of $G$.
- **Stabilizer** $\operatorname{Stab}(x)$: every transformation in $G$ that leaves $x$ unchanged.

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Group Action).** A **(left) group action** of $G$ on a set $X$ is a map $G \times X \to X$, written $(g, x) \mapsto g \cdot x$, satisfying:

1. **Identity:** $e \cdot x = x$ for all $x \in X$.
2. **Compatibility:** $(gh) \cdot x = g \cdot (h \cdot x)$ for all $g, h \in G$ and $x \in X$.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Orbit and Stabilizer).** For each $x \in X$:

$$\operatorname{Orb}(x) = \{ g \cdot x : g \in G \} \subseteq X, \qquad \operatorname{Stab}(x) = \{ g \in G : g \cdot x = x \} \subseteq G.$$

The action is **transitive** if it has a single orbit ($\operatorname{Orb}(x) = X$).
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Fundamental Properties).** For every group action $G \curvearrowright X$:

1. For each $x \in X$, $\operatorname{Stab}(x)$ is a **subgroup** of $G$.
2. The relation $x \sim y \iff \exists g \in G : g \cdot x = y$ is an equivalence relation, so the orbits are pairwise disjoint and **partition** $X$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) Since $e \cdot x = x$, $e \in \operatorname{Stab}(x)$. If $g, h \in \operatorname{Stab}(x)$, then $h^{-1} \cdot x = h^{-1} \cdot (h \cdot x) = x$, so $(gh^{-1}) \cdot x = g \cdot (h^{-1} \cdot x) = x$. Hence $\operatorname{Stab}(x) \le G$.

(2) Reflexive: $e \cdot x = x$. Symmetric: $g \cdot x = y \implies g^{-1} \cdot y = x$. Transitive: $g \cdot x = y$ and $h \cdot y = z \implies (hg) \cdot x = z$. The equivalence class of $x$ is exactly $\operatorname{Orb}(x)$.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 ($D_4$ acting on the 4 vertices of a square).** Let $D_4$ act on the vertex set $X = \{1, 2, 3, 4\}$.

- From vertex $1$, rotations reach all four vertices: $\operatorname{Orb}(1) = \{1, 2, 3, 4\}$ ($\lvert \operatorname{Orb}(1) \rvert = 4$).
- Exactly two symmetries fix vertex $1$: the identity and the reflection across the diagonal through vertices $1$ and $3$. Thus $\lvert \operatorname{Stab}(1) \rvert = 2$.

Notice: $\lvert \operatorname{Orb}(1) \rvert \cdot \lvert \operatorname{Stab}(1) \rvert = 4 \cdot 2 = 8 = \lvert D_4 \rvert$!
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Similarity action on matrices).** $GL_n(\mathbb{R})$ acts on $M_n(\mathbb{R})$ by $P \cdot A = PAP^{-1}$.

- The orbit of $A$ is its **similarity class** (all matrices sharing the same eigenvalues, trace, and determinant).
- The stabilizer $\operatorname{Stab}(A) = \{ P \in GL_n(\mathbb{R}) : PA = AP \}$ consists of all invertible matrices that **commute** with $A$.
</div>

## 5. Applications

- **Matrix classification (Chapter 9):** Jordan canonical form picks a canonical representative from each similarity orbit of $GL_n(\mathbb{C}) \curvearrowright M_n(\mathbb{C})$.
- **Computer vision:** Rotation- and translation-invariant recognition treats all images in a single $SE(2)$-orbit as the same class.

## 6. Exercises and Extensions

### Tier 1: Computational

1. Let $2\mathbb{Z}$ act on $\mathbb{Z}$ by addition. Find $\operatorname{Orb}(5)$ and $\operatorname{Stab}(5)$.

<details markdown="1">
<summary>Answer</summary>

$\operatorname{Orb}(5) = \{ 5 + 2k : k \in \mathbb{Z} \}$ (all odd integers) and $\operatorname{Stab}(5) = \{0\}$.
</details>

### Tier 2: Conceptual

2. $SO(2)$ acts on $\mathbb{R}^2$ by rotations about the origin. What are the orbits, and what is $\operatorname{Stab}(0, 0)$?

<details markdown="1">
<summary>Answer</summary>

The orbit of $(0, 0)$ is just $\{(0, 0)\}$ with $\operatorname{Stab}(0, 0) = SO(2)$. Every nonzero point $p$ has the circle of radius $\lVert p \rVert$ centered at the origin as its orbit, with $\operatorname{Stab}(p) = \{I_2\}$.
</details>

### Tier 3: Analytical & Proofs

3. Prove that if $y = g \cdot x$, then the stabilizers are **conjugate**: $\operatorname{Stab}(y) = g \operatorname{Stab}(x) g^{-1}$.

<details markdown="1">
<summary>Answer</summary>

$h \in \operatorname{Stab}(y) \iff h \cdot (g \cdot x) = g \cdot x \iff (g^{-1} h g) \cdot x = x \iff g^{-1} h g \in \operatorname{Stab}(x) \iff h \in g \operatorname{Stab}(x) g^{-1}$.
</details>

### Tier 4: Comparative & Critical Thinking

4. Is the natural action $GL_n(\mathbb{R}) \curvearrowright \mathbb{R}^n$ transitive? How many orbits does it have?

<details markdown="1">
<summary>Answer</summary>

No. It has exactly 2 orbits: $\{0\}$ (fixed by every matrix) and $\mathbb{R}^n \setminus \{0\}$ (any nonzero vector can be mapped to any other by an invertible matrix).
</details>

### Tier 5: Exploratory

5. Determine the stabilizer of $M = \operatorname{diag}(1, 2)$ under the similarity action of $GL_2(\mathbb{R})$.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- A group action $G \curvearrowright X$ satisfies $e \cdot x = x$ and $(gh) \cdot x = g \cdot (h \cdot x)$.
- Orbits $\operatorname{Orb}(x)$ partition $X$; stabilizers $\operatorname{Stab}(x)$ are subgroups of $G$.
- In $D_4$, $\lvert \operatorname{Orb}(1) \rvert \cdot \lvert \operatorname{Stab}(1) \rvert = 4 \cdot 2 = 8 = \lvert D_4 \rvert$ — setting up the **Orbit–Stabilizer Theorem**.

</div>
