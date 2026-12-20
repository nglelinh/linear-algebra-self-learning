---
layout: post
title: "Normal Subgroups, Quotient Groups, and Burnside's Lemma"
chapter: '15'
order: 5
lang: en
categories:
- chapter15
lesson_type: optional
excerpt: "Building quotient groups G/N, the First Isomorphism Theorem (G/ker φ ≅ im φ), and Burnside's orbit-counting lemma from Orbit–Stabilizer."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- check whether a subgroup $N \le G$ is **normal** ($N \trianglelefteq G$) and construct the **quotient group** $G/N$;
- state and apply the **First Isomorphism Theorem** $G/\ker \varphi \cong \operatorname{im} \varphi$ (parallel to $V/\ker T \cong \operatorname{im} T$);
- prove **Burnside's Lemma** directly from the Orbit–Stabilizer Theorem and use it to count colorings up to symmetry.

</div>

## 1. Opening Problem

Suppose you color the 4 vertices of a square bead frame either black or white. There are $2^4 = 16$ raw colorings, but many represent the **same pattern** after rotating the square.

**Question:** How many genuinely distinct patterns exist under the rotation group $C_4 = \{ I, r, r^2, r^3 \}$? And when does the set of cosets $G/N$ itself form a group?

## 2. Intuition and Exploration

In a vector space, any subspace $W \subseteq V$ yields a quotient space $V/W$ because vector addition is always commutative. In a general group $G$, making $(aN)(bN) = (ab)N$ well-defined requires $gNg^{-1} = N$ for all $g \in G$ — that is, $N$ must be a **normal subgroup**.

Meanwhile, to count distinct patterns (the **orbits** of a group action $G \curvearrowright X$), **Burnside's Lemma** gives a remarkably clean recipe: **the number of orbits equals the average number of fixed points** across all $g \in G$.

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Normal Subgroup and Quotient Group).** A subgroup $N \le G$ is **normal** (written $N \trianglelefteq G$) if

$$gNg^{-1} = N \qquad \forall g \in G.$$

Then the set of cosets $G/N = \{ gN : g \in G \}$ forms a group under $(aN)(bN) = (ab)N$, called the **quotient group** of $G$ by $N$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (First Isomorphism Theorem).** For every group homomorphism $\varphi : G \to H$, the kernel $\ker \varphi$ is a normal subgroup of $G$, and

$$G / \ker \varphi \cong \operatorname{im} \varphi.$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Burnside's Lemma).** Let a finite group $G$ act on a finite set $X$. For each $g \in G$, let $\operatorname{Fix}(g) = \{ x \in X : g \cdot x = x \}$. Then the number of distinct orbits $\lvert X/G \rvert$ is

$$\lvert X/G \rvert = \frac{1}{\lvert G \rvert} \sum_{g \in G} \lvert \operatorname{Fix}(g) \rvert.$$
</div>

<div class="textbook-proof" markdown="1">
**Proof (Theorem 2).** Double-count the set of pairs $(g, x) \in G \times X$ satisfying $g \cdot x = x$:

$$\sum_{g \in G} \lvert \operatorname{Fix}(g) \rvert = \sum_{x \in X} \lvert \operatorname{Stab}(x) \rvert.$$

Group the sum on the right by orbits $\mathcal{O} \in X/G$. For every $x \in \mathcal{O}$, the Orbit–Stabilizer Theorem gives $\lvert \operatorname{Stab}(x) \rvert = \lvert G \rvert / \lvert \mathcal{O} \rvert$, so

$$\sum_{x \in \mathcal{O}} \lvert \operatorname{Stab}(x) \rvert = \sum_{x \in \mathcal{O}} \frac{\lvert G \rvert}{\lvert \mathcal{O} \rvert} = \lvert G \rvert.$$

Summing over all $\lvert X/G \rvert$ orbits gives $\lvert X/G \rvert \cdot \lvert G \rvert$. Dividing by $\lvert G \rvert$ completes the proof.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Quotients of matrix groups).** Applying the First Isomorphism Theorem to $\det : GL_n(\mathbb{R}) \to \mathbb{R}^\times$:

$$GL_n(\mathbb{R}) / SL_n(\mathbb{R}) \cong \mathbb{R}^\times, \qquad O(n) / SO(n) \cong \{+1, -1\}.$$

And from $\varphi : (\mathbb{R}, +) \to SO(2)$, $\varphi(\theta) = R(\theta)$:

$$\mathbb{R} / 2\pi\mathbb{Z} \cong SO(2).$$
</div>

<div class="textbook-example" markdown="1">
**Example 2 (2-coloring a square under $C_4$).** Here $\lvert X \rvert = 2^4 = 16$ and $C_4 = \{I, r, r^2, r^3\}$ ($\lvert C_4 \rvert = 4$):

- $g = I$: fixes all $16$ colorings $\implies \lvert \operatorname{Fix}(I) \rvert = 16$.
- $g = r$ ($90^\circ$ rotation): all 4 vertices must match $\implies \lvert \operatorname{Fix}(r) \rvert = 2$.
- $g = r^2$ ($180^\circ$ rotation): opposite pairs must match $\implies \lvert \operatorname{Fix}(r^2) \rvert = 2^2 = 4$.
- $g = r^3$ ($270^\circ$ rotation): same as $r \implies \lvert \operatorname{Fix}(r^3) \rvert = 2$.

By Burnside's Lemma:

$$\lvert X / C_4 \rvert = \frac{16 + 2 + 4 + 2}{4} = \frac{24}{4} = 6 \text{ distinct patterns.}$$
</div>

## 5. Applications

- **Combinatorial Chemistry:** Counting substitution isomers of benzene ($C_6H_6$) under the dihedral symmetry group $D_6$.
- **Graph Theory:** Counting non-isomorphic graphs on $n$ vertices via the action of the symmetric group $S_n$.

## 6. Exercises and Extensions

### Tier 1: Computational

1. How many distinct 2-colorings of the 4 vertices of a square exist if both **rotations and reflections** are allowed ($G = D_4$, order $8$)?

<details markdown="1">
<summary>Answer</summary>

From Example 2, the 4 rotations contribute $16 + 2 + 4 + 2 = 24$. For the 4 reflections:
- 2 reflections across midlines split the vertices into 2 pairs: $\lvert \operatorname{Fix} \rvert = 2^2 = 4$ each.
- 2 reflections across diagonals fix 2 vertices and swap the other 2: $\lvert \operatorname{Fix} \rvert = 2^3 = 8$ each.

Thus $\frac{24 + 4 + 4 + 8 + 8}{8} = \frac{48}{8} = 6$ patterns.
</details>

### Tier 2: Conceptual

2. Why is **every** subgroup of an abelian group automatically normal?

<details markdown="1">
<summary>Answer</summary>

For all $g \in G$ and $n \in N$, commutativity gives $gng^{-1} = gg^{-1}n = n \in N$, so $gNg^{-1} = N$.
</details>

### Tier 3: Analytical & Proofs

3. Prove that every subgroup $H \le G$ of index $2$ ($[G : H] = 2$) is normal.

<details markdown="1">
<summary>Answer</summary>

There are only two left cosets ($H$ and $G \setminus H$) and only two right cosets ($H$ and $G \setminus H$). If $g \in H$, $gH = H = Hg$. If $g \notin H$, $gH = G \setminus H = Hg$. Hence $gH = Hg$ for all $g \in G$, so $H \trianglelefteq G$.
</details>

### Tier 4: Comparative & Critical Thinking

4. Verify Example 2 by explicitly listing all 6 distinct 2-colorings under $C_4$ (using $1$ for black and $0$ for white).

<details markdown="1">
<summary>Answer</summary>

1. $(0,0,0,0)$ — all white.
2. $(1,0,0,0)$ — one black.
3. $(1,1,0,0)$ — two adjacent black.
4. $(1,0,1,0)$ — two opposite black.
5. $(1,1,1,0)$ — three black.
6. $(1,1,1,1)$ — all black.
</details>

### Tier 5: Exploratory

5. Use Burnside's Lemma to count the number of distinct ways to paint the 6 faces of a **cube** using 2 colors (red and blue), up to 3D rotations ($G \le SO(3)$, $\lvert G \rvert = 24$).

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- A normal subgroup $N \trianglelefteq G$ ($gNg^{-1} = N$) yields the **quotient group** $G/N$.
- **First Isomorphism Theorem:** $G/\ker \varphi \cong \operatorname{im} \varphi$ (giving $GL_n/SL_n \cong \mathbb{R}^\times$, $O(n)/SO(n) \cong \{\pm 1\}$, and $\mathbb{R}/2\pi\mathbb{Z} \cong SO(2)$).
- **Burnside's Lemma:** $\lvert X/G \rvert = \frac{1}{\lvert G \rvert} \sum_{g \in G} \lvert \operatorname{Fix}(g) \rvert$, a direct corollary of the Orbit–Stabilizer Theorem.

</div>
