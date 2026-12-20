---
layout: post
title: "Homomorphisms, Isomorphisms, and Kernels"
chapter: '15'
order: 2
lang: en
categories:
- chapter15
lesson_type: optional
excerpt: "Structure-preserving maps between groups in direct parallel with linear maps: kernels, images, isomorphisms, and det: GL_n(ℝ) → ℝˣ."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- verify whether a map between groups is a **homomorphism** or an **isomorphism**;
- compute the **kernel** $\ker \varphi$ and **image** $\operatorname{im} \varphi$ and prove they are subgroups;
- recognize the parallel between group homomorphisms and linear maps from Chapter 6;
- work with classic examples such as $\det: GL_n(\mathbb{R}) \to \mathbb{R}^\times$ and $\theta \mapsto R(\theta) \in SO(2)$.

</div>

## 1. Opening Problem

In Lesson 15.1, the group of integer translations $T = \{ T_k : k \in \mathbb{Z} \}$ under composition behaved identically to $(\mathbb{Z}, +)$. Likewise, 2D rotation matrices

$$R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix} \in SO(2)$$

multiply simply by adding angles: $R(\theta_1)R(\theta_2) = R(\theta_1 + \theta_2)$.

**Question:** When do two groups dressed in different notation (matrices, angles, real numbers, rigid motions) have the exact same **algebraic structure**?

## 2. Intuition and Exploration

In Linear Algebra, a **linear map** $T: V \to W$ preserves addition and scalar multiplication: $T(u + v) = T(u) + T(v)$. In Group Theory, there is only one operation, so structure preservation is even simpler: $\varphi(ab) = \varphi(a)\varphi(b)$.

The same picture carries over:

- If a homomorphism is **bijective** (an isomorphism), the two groups are identical copies of one abstract structure.
- If it fails to be injective, everything crushed onto the identity forms the **kernel** $\ker \varphi$ — directly analogous to $\ker T$ (the solution set of $Tx = 0$).

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Homomorphism and Isomorphism).** Let $(G, \cdot)$ and $(H, \ast)$ be groups. A map $\varphi : G \to H$ is a **group homomorphism** if

$$\varphi(a \cdot b) = \varphi(a) \ast \varphi(b) \qquad \forall a, b \in G.$$

If $\varphi$ is bijective, it is called an **isomorphism**, and we write $G \cong H$.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Kernel and Image).** For a homomorphism $\varphi : G \to H$:

$$\ker \varphi = \{ g \in G : \varphi(g) = e_H \}, \qquad \operatorname{im} \varphi = \{ \varphi(g) : g \in G \}.$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Basic Properties).** If $\varphi : G \to H$ is a group homomorphism, then:

1. $\varphi(e_G) = e_H$ and $\varphi(g^{-1}) = \varphi(g)^{-1}$ for all $g \in G$.
2. $\ker \varphi \le G$ and $\operatorname{im} \varphi \le H$.
3. $\varphi$ is injective if and only if $\ker \varphi = \{ e_G \}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) $\varphi(e_G) = \varphi(e_G e_G) = \varphi(e_G)\varphi(e_G)$; multiplying by $\varphi(e_G)^{-1}$ gives $e_H = \varphi(e_G)$. Also $\varphi(g)\varphi(g^{-1}) = \varphi(gg^{-1}) = e_H$, so $\varphi(g^{-1}) = \varphi(g)^{-1}$.

(2) If $a, b \in \ker \varphi$, then $\varphi(ab^{-1}) = \varphi(a)\varphi(b)^{-1} = e_H$, so $ab^{-1} \in \ker \varphi$. The same subgroup test shows $\operatorname{im} \varphi \le H$.

(3) If $\varphi$ is injective, $\varphi(g) = e_H = \varphi(e_G)$ forces $g = e_G$. Conversely, if $\ker \varphi = \{e_G\}$ and $\varphi(a) = \varphi(b)$, then $\varphi(ab^{-1}) = e_H$, so $ab^{-1} = e_G$, hence $a = b$.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Determinant as a homomorphism).** Consider $\det : GL_n(\mathbb{R}) \to (\mathbb{R}^\times, \cdot)$. Since $\det(AB) = \det(A)\det(B)$, this is a surjective homomorphism with kernel

$$\ker(\det) = \{ A \in GL_n(\mathbb{R}) : \det A = 1 \} = SL_n(\mathbb{R}).$$

Restricting to $O(n)$ gives $\det : O(n) \to \{+1, -1\}$ with kernel $SO(n)$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Angle-to-rotation map).** The map $\varphi : (\mathbb{R}, +) \to SO(2)$ defined by

$$\varphi(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$$

is a surjective homomorphism since $\varphi(\theta_1 + \theta_2) = \varphi(\theta_1)\varphi(\theta_2)$. Its kernel is

$$\ker \varphi = \{ 2\pi k : k \in \mathbb{Z} \} = 2\pi\mathbb{Z}.$$
</div>

## 5. Applications

- **Orientation testing in 3D graphics:** The homomorphism $\det : O(3) \to \{+1, -1\}$ immediately tells whether an orthogonal transform preserves handedness (pure rotation) or reverses it (reflection).
- **Fourier analysis:** The homomorphism $t \mapsto e^{i\omega t}$ turns time shifts (addition) into phase rotations (multiplication), enabling spectral analysis.

## 6. Exercises and Extensions

### Tier 1: Computational

1. Find $\ker \varphi$ and $\operatorname{im} \varphi$ for $\varphi : (\mathbb{Z}, +) \to (\mathbb{Z}/6\mathbb{Z}, +)$, $\varphi(k) = k \bmod 6$.

<details markdown="1">
<summary>Answer</summary>

$\ker \varphi = 6\mathbb{Z}$ (all multiples of $6$) and $\operatorname{im} \varphi = \mathbb{Z}/6\mathbb{Z}$ (surjective).
</details>

### Tier 2: Conceptual

2. Why is $\exp : (\mathbb{R}, +) \to (\mathbb{R}_{>0}, \cdot)$, $x \mapsto e^x$, a group isomorphism?

<details markdown="1">
<summary>Answer</summary>

Because $e^{x+y} = e^x e^y$ (homomorphism) and it has the two-sided inverse $\ln : \mathbb{R}_{>0} \to \mathbb{R}$ (bijection).
</details>

### Tier 3: Analytical & Proofs

3. Prove that if $\varphi : G \to H$ is a group homomorphism and $\operatorname{im} \varphi$ is non-abelian, then $G$ is non-abelian.

<details markdown="1">
<summary>Answer</summary>

Suppose for contradiction that $G$ is abelian. For any $x = \varphi(a)$ and $y = \varphi(b)$ in $\operatorname{im} \varphi$, $xy = \varphi(ab) = \varphi(ba) = yx$, a contradiction.
</details>

### Tier 4: Comparative & Critical Thinking

4. Compare the injectivity criterion for group homomorphisms ($\ker \varphi = \{e\}$) with that for linear maps ($\ker T = \{0\}$). Is there any conceptual difference?

<details markdown="1">
<summary>Answer</summary>

None at all. Every vector space is first an abelian group under addition with identity $0$, so the linear-map criterion is literally a special case of Theorem 1(3).
</details>

### Tier 5: Exploratory

5. Find all group homomorphisms from $(\mathbb{Z}/4\mathbb{Z}, +)$ to $(\mathbb{Z}/6\mathbb{Z}, +)$. How many exist?

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- A group homomorphism $\varphi(ab) = \varphi(a)\varphi(b)$ preserves the group operation; an isomorphism ($G \cong H$) is a bijective homomorphism.
- $\ker \varphi \le G$ and $\operatorname{im} \varphi \le H$ always; $\varphi$ is injective iff $\ker \varphi = \{e_G\}$.
- Key Linear Algebra bridges: $\det : GL_n(\mathbb{R}) \to \mathbb{R}^\times$ ($\ker = SL_n$) and $\theta \mapsto R(\theta) \in SO(2)$ ($\ker = 2\pi\mathbb{Z}$).

</div>
