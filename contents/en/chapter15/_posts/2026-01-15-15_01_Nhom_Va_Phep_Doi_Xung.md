---
layout: post
title: "Groups and Symmetries"
chapter: '15'
order: 1
lang: en
categories:
- chapter15
lesson_type: optional
excerpt: "From translations on the number line and symmetries of a square to the group axioms, subgroups, and the matrix groups GL_n, SL_n, O(n), and SO(n)."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- verify whether a set with a binary operation forms a **group** using the group axioms;
- distinguish abelian and non-abelian groups through number-line translations and polygon symmetries;
- identify and prove that the classical matrix sets ($GL_n(\mathbb{R})$, $SL_n(\mathbb{R})$, $O(n)$, $SO(n)$) are groups and subgroups;
- compute the order of elements and small finite groups such as $\mathbb{Z}/n\mathbb{Z}$ and $D_4$.

</div>

## 1. Opening Problem

On the integer number line $\mathbb{Z}$, consider the translations $T_k(x) = x + k$. Performing $T_1$ (translation by $+1$) followed by $T_2$ (translation by $+2$) produces $T_3$ (translation by $+3$). There is a do-nothing move $T_0$ and an undo move $T_{-k}$.

Now consider the symmetries of a square (4 rotations by $0^\circ, 90^\circ, 180^\circ, 270^\circ$ and 4 reflections). If you apply a $90^\circ$ rotation ($r$) and then a vertical reflection ($s$), do you get the same result as applying $s$ first and then $r$?

**Question:** What core mathematical structure do these two very different systems — number-line translations and symmetries of a square — share?

## 2. Intuition and Exploration

Linear Algebra studies vector spaces and matrices; **Group Theory** studies **the structure of symmetries** — how invertible transformations relate to one another and compose.

On the number line, the order of translations does not matter: $(x + 1) + 2 = (x + 2) + 1$, so $T_1 \circ T_2 = T_2 \circ T_1$. In planar geometry and matrix multiplication, however, **order matters**: for a square, $r \circ s \ne s \circ r$. Even so, both systems share the same four essentials: **closure**, **associativity**, an **identity**, and **inverses**.

Every invertible $n \times n$ matrix is a linear symmetry of $\mathbb{R}^n$: it maps the space to itself without losing information. Matrix groups therefore form the most natural bridge between Linear Algebra and Abstract Algebra.

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Group).** A **group** is a pair $(G, \cdot)$ consisting of a nonempty set $G$ and a binary operation $\cdot : G \times G \to G$ satisfying:

1. **Associativity:** $(a \cdot b) \cdot c = a \cdot (b \cdot c)$ for all $a, b, c \in G$.
2. **Identity:** there exists $e \in G$ such that $e \cdot a = a \cdot e = a$ for all $a \in G$.
3. **Inverses:** for each $a \in G$, there exists $a^{-1} \in G$ such that $a \cdot a^{-1} = a^{-1} \cdot a = e$.

If in addition $a \cdot b = b \cdot a$ for all $a, b \in G$, then $G$ is called **abelian** (commutative). The cardinality $\lvert G \rvert$ is called the **order** of $G$.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Subgroup).** A nonempty subset $H \subseteq G$ is a **subgroup** of $G$ (written $H \le G$) if $H$ forms a group under the operation inherited from $G$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (One-Step Subgroup Test).** A nonempty subset $H \subseteq G$ is a subgroup of $G$ if and only if $a \cdot b^{-1} \in H$ for all $a, b \in H$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $H \le G$, then $b^{-1} \in H$ and closure gives $a b^{-1} \in H$. Conversely, pick $x \in H$; then $e = x x^{-1} \in H$. For any $b \in H$, $b^{-1} = e b^{-1} \in H$. For any $a, b \in H$, $ab = a(b^{-1})^{-1} \in H$. Associativity is inherited from $G$.
</div>

<div class="textbook-statement" markdown="1">
**Key fact (Classical matrix groups).** For $n \ge 1$ under matrix multiplication:

- **General linear group:** $GL_n(\mathbb{R}) = \{ A \in M_n(\mathbb{R}) : \det A \ne 0 \}$.
- **Special linear group:** $SL_n(\mathbb{R}) = \{ A \in GL_n(\mathbb{R}) : \det A = 1 \} \le GL_n(\mathbb{R})$.
- **Orthogonal group:** $O(n) = \{ Q \in GL_n(\mathbb{R}) : Q^T Q = I_n \} \le GL_n(\mathbb{R})$ (length- and angle-preserving maps).
- **Special orthogonal group:** $SO(n) = \{ Q \in O(n) : \det Q = 1 \} \le O(n)$ (pure rotations).
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Translations on the number line).** The set $T = \{ T_k : k \in \mathbb{Z} \}$ with $T_k(x) = x + k$ under composition is an infinite abelian group, since $T_m \circ T_k = T_{m+k}$, the identity is $T_0$, and the inverse is $T_{-k}$. Restricting to even translations $\{ T_{2k} : k \in \mathbb{Z} \}$ gives a proper subgroup.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (The dihedral group $D_4$ — symmetries of a square).** Let $r$ be the $90^\circ$ counterclockwise rotation and $s$ the reflection across the vertical axis. As matrices in $O(2)$:

$$R = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \qquad S = \begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}.$$

Direct multiplication gives:

$$RS = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix}, \qquad SR = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}.$$

Thus $RS \ne SR$ ($D_4$ is non-abelian), $R^4 = S^2 = I_2$, and $SR = R^{-1}S = R^3 S$. In total, $\lvert D_4 \rvert = 8$: $\{ I, R, R^2, R^3, S, RS, R^2S, R^3S \}$.
</div>

## 5. Applications

- **Computer Graphics and Robotics:** 3D rotations form $SO(3)$, guaranteeing that every sequence of rotations is again a rotation with an explicit inverse.
- **Physics and Crystallography:** Symmetries preserving a crystal lattice form point groups (subgroups of $O(3)$) that determine optical and electrical properties.
- **Cryptography:** The multiplicative group $(\mathbb{Z}/p\mathbb{Z})^\times$ and elliptic-curve groups underpin RSA and ECC.

## 6. Exercises and Extensions

### Tier 1: Computational

1. In $D_4$ (Example 2), compute $(RS)^2$ and determine whether $RS$ is a rotation or a reflection.

<details markdown="1">
<summary>Answer</summary>

$$RS = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix} \implies (RS)^2 = I_2.$$

Since $\det(RS) = -1$, $RS$ is a reflection (across the line $y = -x$).
</details>

2. Find the inverse of $3$ in the additive group $(\mathbb{Z}/7\mathbb{Z}, +)$ and in the multiplicative group $((\mathbb{Z}/7\mathbb{Z})^\times, \cdot)$.

<details markdown="1">
<summary>Answer</summary>

In $(\mathbb{Z}/7\mathbb{Z}, +)$, the inverse of $3$ is $4$ ($3 + 4 \equiv 0 \pmod 7$).
In $((\mathbb{Z}/7\mathbb{Z})^\times, \cdot)$, the inverse of $3$ is $5$ ($3 \cdot 5 = 15 \equiv 1 \pmod 7$).
</details>

### Tier 2: Conceptual

3. Does $M_n(\mathbb{R})$ form a group under matrix **multiplication**? Why or why not?

<details markdown="1">
<summary>Answer</summary>

No. Although multiplication is associative with identity $I_n$, singular matrices ($\det A = 0$) have no inverses. Removing them leaves $GL_n(\mathbb{R})$.
</details>

### Tier 3: Analytical & Proofs

4. Use Theorem 1 to prove that $SL_n(\mathbb{R})$ is a subgroup of $GL_n(\mathbb{R})$.

<details markdown="1">
<summary>Answer</summary>

$SL_n(\mathbb{R})$ is nonempty since $I_n \in SL_n(\mathbb{R})$ ($\det I_n = 1$). For $A, B \in SL_n(\mathbb{R})$,

$$\det(AB^{-1}) = \det(A)(\det B)^{-1} = 1 \cdot 1^{-1} = 1,$$

so $AB^{-1} \in SL_n(\mathbb{R})$. By Theorem 1, $SL_n(\mathbb{R}) \le GL_n(\mathbb{R})$.
</details>

### Tier 4: Comparative & Critical Thinking

5. A single reflection $S \in O(2)$ generates the subgroup $\{I_2, S\}$. Does the set of all four reflections $\{S, RS, R^2S, R^3S\}$ in $D_4$ form a subgroup?

<details markdown="1">
<summary>Answer</summary>

No. It lacks the identity $I_2$, and the product of two reflections is a rotation (e.g., $S(RS) = R^3$), so it is not closed.
</details>

### Tier 5: Exploratory

6. Describe the symmetry group of an equilateral triangle ($D_3$) and the rotational symmetry group of a cube. How many rotations fix a cube, and how can they be represented as signed permutation matrices in $SO(3)$?

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- A **group** $(G, \cdot)$ satisfies associativity, identity $e$, and inverses $a^{-1}$ under a closed binary operation.
- Number-line translations $T_k(x) = x + k$ form an abelian group; the symmetries of a square $D_4$ form a non-abelian group of order $8$.
- In Linear Algebra, $SO(n) \le O(n) \le GL_n(\mathbb{R})$ and $SL_n(\mathbb{R}) \le GL_n(\mathbb{R})$ are foundational matrix groups.

</div>
