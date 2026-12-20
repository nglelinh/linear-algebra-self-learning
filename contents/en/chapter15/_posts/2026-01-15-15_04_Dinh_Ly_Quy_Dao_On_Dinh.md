---
layout: post
title: "The Orbit–Stabilizer Theorem"
chapter: '15'
order: 4
lang: en
categories:
- chapter15
lesson_type: optional
excerpt: "The centerpiece theorem of Group Theory: |G| = |Orb(x)| · |Stab(x)|, proved via left cosets, applied to polyhedral rotation groups, and linked to rank–nullity."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- state and prove the **Orbit–Stabilizer Theorem** via the bijection $G/\operatorname{Stab}(x) \xrightarrow{\sim} \operatorname{Orb}(x)$;
- apply $\lvert G \rvert = \lvert \operatorname{Orb}(x) \rvert \cdot \lvert \operatorname{Stab}(x) \rvert$ to count rotational symmetries of regular polyhedra (tetrahedron, cube, dodecahedron);
- connect the balance "orbit size × stabilizer size = group size" to the **Rank–Nullity Theorem** ($\dim V = \dim \operatorname{im} T + \dim \ker T$) in Linear Algebra.

</div>

## 1. Opening Problem

Hold a cube (or a die) in your hand. How many **3D rotations** map the cube back onto itself?

Counting axes by hand makes it easy to double-count or miss one. Instead, pick a single face $F$: it can be rotated to any of the **6 faces**, and once $F$ is held fixed on top, there are exactly **4 rotations** ($0^\circ, 90^\circ, 180^\circ, 270^\circ$) around the axis through the center of $F$.

**Question:** Must the total number of rotations be exactly $6 \times 4 = 24$? Does this rule hold for every group action?

## 2. Intuition and Exploration

Think of it as a conservation law for symmetry:

- The more freely a point $x$ can move (large orbit $\operatorname{Orb}(x)$), the **fewer** symmetries keep it fixed (small stabilizer $\operatorname{Stab}(x)$).
- Conversely, a very special fixed point (like the center of a circle) has a tiny orbit and a huge stabilizer.

Their product is always constant and equals the size of $G$! In Linear Algebra, you already met this exact principle as the **Rank–Nullity Theorem**:

$$\dim(\operatorname{im} T) + \dim(\ker T) = \dim V.$$

Addition of dimensions plays the exact same role as multiplication of finite cardinalities: **bigger image (orbit) forces smaller kernel (stabilizer)**, and vice versa.

> *Inspiration video:* [Orbit–Stabilizer Theorem Explained: Group Theory and Symmetries](https://web.facebook.com/reel/2066974390817142) (number-line translations, geometric symmetries, and the link between orbit size and stabilizer size).

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Left Cosets and Index).** For a subgroup $H \le G$ and an element $g \in G$, the set

$$gH = \{ gh : h \in H \}$$

is the **left coset** of $H$ containing $g$. The set of all left cosets is denoted $G/H$, and its cardinality $[G : H] = \lvert G/H \rvert$ is the **index** of $H$ in $G$.
</div>

<div class="textbook-lemma" markdown="1">
**Lemma 1 (Lagrange's Theorem).** If $G$ is finite and $H \le G$, then all left cosets of $H$ have the same size $\lvert H \rvert$ and partition $G$, so

$$\lvert G \rvert = [G : H] \cdot \lvert H \rvert.$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Orbit–Stabilizer Theorem).** Let a group $G$ act on a set $X$, and let $x \in X$. There is a **bijection**

$$\Phi : G / \operatorname{Stab}(x) \longrightarrow \operatorname{Orb}(x), \qquad g\operatorname{Stab}(x) \longmapsto g \cdot x.$$

In particular, if $G$ is finite, then

$$\lvert G \rvert = \lvert \operatorname{Orb}(x) \rvert \cdot \lvert \operatorname{Stab}(x) \rvert.$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Set $H = \operatorname{Stab}(x)$. We check well-definedness and injectivity simultaneously:

$$g_1 H = g_2 H \iff g_2^{-1} g_1 \in H = \operatorname{Stab}(x) \iff (g_2^{-1} g_1) \cdot x = x \iff g_1 \cdot x = g_2 \cdot x.$$

The forward implication ($\Rightarrow$) shows that $\Phi$ is **well-defined** (independent of coset representative). The reverse implication ($\Leftarrow$) shows that $\Phi$ is **injective**.

Every $y \in \operatorname{Orb}(x)$ has the form $y = g \cdot x = \Phi(gH)$ for some $g \in G$, so $\Phi$ is **surjective**.

Hence $\Phi$ is a bijection and $\lvert \operatorname{Orb}(x) \rvert = [G : H]$. When $G$ is finite, Lagrange's Theorem yields

$$\lvert G \rvert = [G : H] \cdot \lvert H \rvert = \lvert \operatorname{Orb}(x) \rvert \cdot \lvert \operatorname{Stab}(x) \rvert.$$
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Rotational symmetries of a cube).** Let $G \le SO(3)$ be the group of all 3D rotations fixing a cube.

- **By faces ($6$ faces):** Any face can rotate to any other, so $\lvert \operatorname{Orb}(F) \rvert = 6$. Fixing a face leaves $4$ rotations about its center: $\lvert \operatorname{Stab}(F) \rvert = 4$. Thus $\lvert G \rvert = 6 \cdot 4 = 24$.
- **Check by vertices ($8$ vertices):** $\lvert \operatorname{Orb}(v) \rvert = 8$; fixing $v$ leaves $3$ rotations about the main diagonal through $v$: $\lvert \operatorname{Stab}(v) \rvert = 3$. Check: $8 \cdot 3 = 24$!
- **Check by edges ($12$ edges):** $\lvert \operatorname{Orb}(e) \rvert = 12$; fixing an edge leaves $2$ rotations ($0^\circ$ and $180^\circ$ about the axis through opposite edge midpoints): $\lvert \operatorname{Stab}(e) \rvert = 2$. Check: $12 \cdot 2 = 24$!
</div>

<div class="textbook-example" markdown="1">
**Example 2 ($SO(3)$ acting on the unit sphere $S^2$).** Let $SO(3)$ act on $S^2 \subset \mathbb{R}^3$ by rotations. Pick the north pole $N = (0, 0, 1)$:

- Any point on $S^2$ can be reached from $N$: $\operatorname{Orb}(N) = S^2$.
- Rotations fixing $N$ are precisely rotations about the $z$-axis, forming a copy of $SO(2)$.

Thus $SO(3)/SO(2)$ is in bijection with the unit sphere $S^2$!
</div>

## 5. Applications

- **Chemistry and Molecular Symmetry:** Counting rotational symmetries of tetrahedral ($CH_4$, $12$), octahedral ($SF_6$, $24$), and icosahedral molecules or viruses ($60$).
- **Combinatorics and Coding:** Directly yields Burnside's Lemma for counting necklaces, chemical isomers, and equivalence classes (Lesson 15.5).
- **Equivariant Deep Learning:** Homogeneous spaces $G/H$ power spherical convolutions on $S^2 \cong SO(3)/SO(2)$ for 3D vision and climate modeling.

## 6. Exercises and Extensions

### Tier 1: Computational

1. Compute the order of the 3D rotational symmetry group of a **regular tetrahedron** using Orbit–Stabilizer in two ways: choosing a vertex, and checking with an edge.

<details markdown="1">
<summary>Answer</summary>

- By vertex: $4$ vertices in the orbit, $3$ rotations fixing a vertex ($0^\circ, 120^\circ, 240^\circ$) $\implies \lvert G \rvert = 4 \cdot 3 = 12$.
- By edge: $6$ edges in the orbit, $2$ rotations fixing an edge ($0^\circ, 180^\circ$ about the axis joining opposite edge midpoints) $\implies \lvert G \rvert = 6 \cdot 2 = 12$.
</details>

2. Compute the order of the 3D rotational symmetry group of a **regular dodecahedron** (12 pentagonal faces).

<details markdown="1">
<summary>Answer</summary>

Pick one pentagonal face $F$: $\lvert \operatorname{Orb}(F) \rvert = 12$ and $\lvert \operatorname{Stab}(F) \rvert = 5$. Thus $\lvert G \rvert = 12 \cdot 5 = 60$.
</details>

### Tier 2: Conceptual

3. If a finite group $G$ acts **transitively** on a set $X$, how are $\lvert X \rvert$, $\lvert G \rvert$, and $\lvert \operatorname{Stab}(x) \rvert$ related?

<details markdown="1">
<summary>Answer</summary>

Since $\operatorname{Orb}(x) = X$ for all $x \in X$, Orbit–Stabilizer gives $\lvert G \rvert = \lvert X \rvert \cdot \lvert \operatorname{Stab}(x) \rvert$, so $\lvert X \rvert$ must divide $\lvert G \rvert$.
</details>

### Tier 3: Analytical & Proofs

4. Use Lagrange's Theorem to prove that a group of prime order $p$ has only two subgroups: $\{e\}$ and $G$.

<details markdown="1">
<summary>Answer</summary>

For any $H \le G$, $\lvert H \rvert$ divides $\lvert G \rvert = p$. Since $p$ is prime, $\lvert H \rvert = 1$ ($H = \{e\}$) or $\lvert H \rvert = p$ ($H = G$).
</details>

### Tier 4: Comparative & Critical Thinking

5. Compare the **Orbit–Stabilizer Theorem** with the **Rank–Nullity Theorem** from Chapter 6.

<details markdown="1">
<summary>Answer</summary>

- Total object: $G$ ($\lvert G \rvert$) $\leftrightarrow$ $V$ ($\dim V$).
- Reachable part: $\operatorname{Orb}(x) \cong G/\operatorname{Stab}(x)$ $\leftrightarrow$ $\operatorname{im} T \cong V/\ker T$.
- Fixed / annihilated part: $\operatorname{Stab}(x)$ $\leftrightarrow$ $\ker T$.
- Balance equation: $\lvert G \rvert = \lvert \operatorname{Orb}(x) \rvert \cdot \lvert \operatorname{Stab}(x) \rvert$ $\leftrightarrow$ $\dim V = \dim \operatorname{im} T + \dim \ker T$.
</details>

### Tier 5: Exploratory

6. Consider the **full** symmetry group (rotations and reflections) of the cube in $O(3)$. Use Orbit–Stabilizer to compute its order and determine the index of the rotation subgroup inside it.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **Orbit–Stabilizer Theorem:** there is a bijection $G/\operatorname{Stab}(x) \xrightarrow{\sim} \operatorname{Orb}(x)$.
- For finite $G$: $\lvert G \rvert = \lvert \operatorname{Orb}(x) \rvert \cdot \lvert \operatorname{Stab}(x) \rvert$.
- Immediate payoffs: rotational group orders are $12$ (tetrahedron), $24$ (cube), and $60$ (dodecahedron); geometrically, $S^2 \cong SO(3)/SO(2)$.

</div>
