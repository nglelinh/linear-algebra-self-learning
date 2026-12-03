---
layout: post
title: "Orthogonal Sets and Orthogonal Complements"
chapter: '07'
order: 3
owner: Nguyen Le Linh
lang: en
categories:
- chapter07
lesson_type: required
excerpt: "Orthogonal sets are always independent and give coordinates by inner products; orthogonal complements and the four fundamental subspaces."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- prove that an orthogonal set of nonzero vectors is linearly independent;
- find coordinates in an orthogonal basis by inner products, without solving a system;
- find the orthogonal complement $W^\perp$ of a subspace and use $(\operatorname{Row} A)^\perp = \operatorname{Null} A$.

</div>

## A motivating example

Write $x = (3, 1, 2)$ in the basis $u_1 = (1, 1, 0)$, $u_2 = (1, -1, 0)$, $u_3 = (0, 0, 1)$. The Chapter 05 method is to solve a $3 \times 3$ system. But these vectors are pairwise perpendicular, and there is a much faster way: dot both sides of $x = c_1 u_1 + c_2 u_2 + c_3 u_3$ with $u_1$. Every term containing $u_2$ or $u_3$ vanishes:

$$
x \cdot u_1 = c_1\, u_1 \cdot u_1 \quad\Longrightarrow\quad c_1 = \frac{4}{2} = 2.
$$

Likewise $c_2 = 2/2 = 1$ and $c_3 = 2/1 = 2$. Check: $2(1,1,0) + (1,-1,0) + 2(0,0,1) = (3,1,2)$.

## Orthogonal sets

<div class="textbook-definition" markdown="1">
**Definition 1 (Orthogonal, orthonormal).** A set of vectors $u_1, \dots, u_k$ is *orthogonal* if $\langle u_i, u_j \rangle = 0$ for all $i \ne j$. It is *orthonormal* if in addition every $\lVert u_i \rVert = 1$. A basis that is an orthogonal (orthonormal) set is an *orthogonal* (*orthonormal*) *basis*.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** An orthogonal set of nonzero vectors is linearly independent.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Suppose $c_1 u_1 + \dots + c_k u_k = 0$. Take the inner product with $u_j$: every term $c_i \langle u_i, u_j \rangle$ with $i \ne j$ is $0$, leaving $c_j \lVert u_j \rVert^2 = 0$. Since $u_j \ne 0$, $c_j = 0$, for every $j$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Coordinates in an orthogonal basis).** If $u_1, \dots, u_n$ is an orthogonal basis of $V$, then for every $x \in V$,

$$
x = \sum_{i=1}^n \frac{\langle x, u_i \rangle}{\langle u_i, u_i \rangle}\, u_i.
$$

If the basis is orthonormal, $x = \sum_i \langle x, u_i \rangle\, u_i$ and $\lVert x \rVert^2 = \sum_i \langle x, u_i \rangle^2$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Write $x = \sum c_i u_i$ and take the inner product with $u_j$ as in the motivating example: $\langle x, u_j \rangle = c_j \langle u_j, u_j \rangle$. For an orthonormal basis, Pythagoras applied to the orthogonal vectors $c_i u_i$ gives $\lVert x \rVert^2 = \sum c_i^2$.
</div>

In an orthonormal basis, "finding coordinates" is just $n$ inner products, and lengths are computed as in ordinary $\mathbb{R}^n$. That is why we want orthonormal bases; Lesson 07-05 shows how to build one from any basis.

## Orthogonal complements

<div class="textbook-definition" markdown="1">
**Definition 2 (Orthogonal complement).** Let $W$ be a subspace of an inner product space $V$. The *orthogonal complement* of $W$ is

$$
W^\perp = \{v \in V : \langle v, w \rangle = 0 \text{ for all } w \in W\}.
$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3.** Let $W$ be a subspace of $V$.

1. $W^\perp$ is a subspace of $V$, and $W \cap W^\perp = \{0\}$.
2. If $W = \operatorname{span}\{w_1, \dots, w_k\}$, then $v \in W^\perp$ if and only if $\langle v, w_i \rangle = 0$ for all $i$.
3. If $V$ is finite-dimensional, $\dim W + \dim W^\perp = \dim V$ and $(W^\perp)^\perp = W$.
</div>

<div class="textbook-proof" markdown="1">
**Proof (sketch).** (1) The inner product is linear in $v$, so $W^\perp$ is closed under addition and scaling. If $v \in W \cap W^\perp$ then $\langle v, v \rangle = 0$, so $v = 0$. (2) Every $w \in W$ is a combination of the $w_i$, and the inner product is linear. (3) In $\mathbb{R}^n$, put the $w_i$ as rows of a matrix $A$; by (2), $W^\perp = \operatorname{Null} A$, and rank–nullity gives $\dim W^\perp = n - \operatorname{rank} A = n - \dim W$. The general case reduces to $\mathbb{R}^n$ via an orthonormal basis (Lesson 07-05). Finally $W \subseteq (W^\perp)^\perp$ and both have the same dimension.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 4 (The four fundamental subspaces).** For an $m \times n$ matrix $A$:

$$
(\operatorname{Row} A)^\perp = \operatorname{Null} A \ \text{ in } \mathbb{R}^n, \qquad (\operatorname{Col} A)^\perp = \operatorname{Null} A^T \ \text{ in } \mathbb{R}^m.
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $Ax = 0$ means that the dot product of $x$ with every row of $A$ is $0$, i.e. $x \perp \operatorname{Row} A$ by Theorem 3(2). Applying this to $A^T$, whose rows are the columns of $A$, gives the second identity.
</div>

Theorem 4 completes the picture of Lesson 05-04: not only is $\dim \operatorname{Row} A + \dim \operatorname{Null} A = n$, the two subspaces are *perpendicular* and together fill $\mathbb{R}^n$.

<div class="textbook-example" markdown="1">
**Example 1.** Let $W = \operatorname{span}\{(1, 1, 1)\}$ in $\mathbb{R}^3$. Then $W^\perp = \{x : x_1 + x_2 + x_3 = 0\}$, a plane through the origin with basis $(1, -1, 0)$, $(1, 0, -1)$. And $\dim W + \dim W^\perp = 1 + 2 = 3$.

Let $A = \begin{bmatrix} 1 & 2 & 0 & 1 \\ 2 & 4 & 1 & 3 \\ 3 & 6 & 1 & 4 \end{bmatrix}$ (Lesson 05-04). Its left null space is $\operatorname{Null} A^T = \operatorname{span}\{(-1, -1, 1)\}$. Indeed, column 1 is $(1, 2, 3)$ and $-1 - 2 + 3 = 0$; column 3 is $(0, 1, 1)$ and $0 - 1 + 1 = 0$. So $(-1, -1, 1) \perp \operatorname{Col} A$, and $Ax = b$ is solvable if and only if $-b_1 - b_2 + b_3 = 0$.
</div>

## Application: solvability conditions

Theorem 4 gives a test for solvability of $Ax = b$: $b \in \operatorname{Col} A$ if and only if $b \perp \operatorname{Null} A^T$, i.e. $y^T b = 0$ for every $y$ with $A^T y = 0$. In an electrical network (Lesson 05-05), $\operatorname{Null} A^T$ corresponds to closed loops, and this condition is Kirchhoff's voltage law: the voltage drops around each loop sum to $0$. This is a simple form of the *Fredholm alternative*.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter07/hinh_chieu_3d.html?mode=line" title="Interactive: the orthogonal complement W⊥" description="Orbit the view: if W is a line then W⊥ is the perpendicular plane, and vice versa (Vietnamese UI)." height="720px" %}

## Exercises

**Exercise 1.** Check that $u_1 = (1, 2, 2)$, $u_2 = (2, 1, -2)$, $u_3 = (2, -2, 1)$ are pairwise orthogonal, and write $x = (9, 0, 9)$ in this basis.

<details>
<summary>Answer</summary>

$u_1 \cdot u_2 = 2 + 2 - 4 = 0$, $u_1 \cdot u_3 = 2 - 4 + 2 = 0$, $u_2 \cdot u_3 = 4 - 2 - 2 = 0$, and every $\lVert u_i \rVert^2 = 9$. Coefficients: $c_1 = 27/9 = 3$, $c_2 = 0/9 = 0$, $c_3 = 27/9 = 3$. So $x = 3u_1 + 3u_3$.

</details>

**Exercise 2.** Find a basis of $W^\perp$ for $W = \operatorname{span}\{(1, 0, 1, 0), (0, 1, 0, 1)\}$ in $\mathbb{R}^4$.

<details>
<summary>Answer</summary>

$W^\perp$ is the solution set of $x_1 + x_3 = 0$, $x_2 + x_4 = 0$: basis $(-1, 0, 1, 0)$, $(0, -1, 0, 1)$. Dimensions $2 + 2 = 4$.

</details>

**Exercise 3.** Prove: if $W_1 \subseteq W_2$ then $W_2^\perp \subseteq W_1^\perp$.

<details>
<summary>Answer</summary>

If $v$ is orthogonal to every vector of $W_2$, it is orthogonal to every vector of the smaller set $W_1$.

</details>

**Exercise 4.** In $C[-\pi, \pi]$ with $\langle f, g \rangle = \int_{-\pi}^{\pi} fg$, check that $1, \cos x, \sin x$ are pairwise orthogonal and compute their norms.

<details>
<summary>Answer</summary>

$\int_{-\pi}^{\pi} \cos x\, dx = \int_{-\pi}^{\pi} \sin x\, dx = 0$, and $\int_{-\pi}^{\pi} \sin x \cos x\, dx = \tfrac{1}{2}\int_{-\pi}^{\pi} \sin 2x\, dx = 0$. Norms: $\lVert 1 \rVert = \sqrt{2\pi}$, $\lVert \cos x \rVert = \lVert \sin x \rVert = \sqrt{\pi}$.

</details>

**Exercise 5 (advanced).** Let $A$ be $m \times n$. Prove $\operatorname{Null}(A^T A) = \operatorname{Null} A$, and deduce $\operatorname{rank}(A^T A) = \operatorname{rank} A$.

<details>
<summary>Answer</summary>

If $Ax = 0$ then $A^T A x = 0$. Conversely, if $A^T A x = 0$ then $0 = x^T A^T A x = \lVert Ax \rVert^2$, so $Ax = 0$. Both matrices have $n$ columns and the same null space, so by rank–nullity they have the same rank. This is used in Chapter 08.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- An orthogonal set of nonzero vectors is linearly independent.
- In an orthogonal basis: $x = \sum_i \dfrac{\langle x, u_i \rangle}{\langle u_i, u_i \rangle} u_i$; in an orthonormal basis the coefficients are $\langle x, u_i \rangle$.
- $W^\perp$ is a subspace, $\dim W + \dim W^\perp = \dim V$, $(W^\perp)^\perp = W$.
- $(\operatorname{Row} A)^\perp = \operatorname{Null} A$ and $(\operatorname{Col} A)^\perp = \operatorname{Null} A^T$.
</div>
