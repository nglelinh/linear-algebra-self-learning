---
layout: post
title: "Basis and dimension"
chapter: '05'
order: 3
lang: en
categories:
- chapter05
lesson_type: required
excerpt: "A basis is an independent spanning set; all bases have the same size, the dimension. Finding a basis from a spanning set and from a system of equations."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- check whether a family of vectors is a basis;
- explain why all bases of a space have the same number of vectors;
- find a basis and the dimension of a subspace given by a spanning set or by a homogeneous system;
- shrink a spanning set to a basis and extend an independent set to a basis.

</div>

## A motivating example

Take four vectors in $\mathbb{R}^3$:

$$
v_1 = (1, 2, 1),\quad v_2 = (2, 4, 2),\quad v_3 = (1, 0, 1),\quad v_4 = (0, 1, 0).
$$

What is their span? We see $v_2 = 2v_1$ and $v_4 = \tfrac12(v_1 - v_3)$. So $v_1, v_3$ alone already span everything, and they are not parallel. The span is a plane through the origin with normal $v_1 \times v_3 = (2, 0, -2)$, i.e. the plane $x = z$. Two of the four vectors were redundant. The pair $v_1, v_3$ is a *basis* of the plane, and the number 2 is its *dimension*.

## Bases

<div class="textbook-definition" markdown="1">
**Definition 1 (Basis).** A family $\{b_1, \dots, b_n\}$ in a vector space $V$ is a *basis* of $V$ if it is linearly independent and spans $V$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Unique representation).** $\{b_1, \dots, b_n\}$ is a basis of $V$ if and only if every $v \in V$ can be written *uniquely* as $v = c_1 b_1 + \dots + c_n b_n$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** "Can be written" is spanning. If $v = \sum c_i b_i = \sum d_i b_i$ then $\sum (c_i - d_i) b_i = 0$, and independence gives $c_i = d_i$. Conversely, if representations are always unique, then $0 = \sum 0 \cdot b_i$ is the only representation of 0, which is independence.
</div>

Examples: $\{e_1, \dots, e_n\}$ is the *standard basis* of $\mathbb{R}^n$; $\{1, x, \dots, x^n\}$ is a basis of $P_n$; the four matrices $E_{11}, E_{12}, E_{21}, E_{22}$ (a single 1, zeros elsewhere) form a basis of $M_{2 \times 2}$.

## Dimension

<div class="textbook-lemma" markdown="1">
**Lemma 1 (Exchange lemma).** If $V$ is spanned by $m$ vectors $w_1, \dots, w_m$, then every linearly independent family in $V$ has at most $m$ vectors.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Suppose $u_1, \dots, u_k \in V$ with $k > m$. Each $u_j = \sum_i a_{ij} w_i$. Form the $m \times k$ matrix $A = [a_{ij}]$. The homogeneous system $Ac = 0$ has more unknowns than equations, so it has a solution $c \ne 0$ (Lesson 2.5). Then

$$
\sum_j c_j u_j = \sum_j c_j \sum_i a_{ij} w_i = \sum_i \Big( \sum_j a_{ij} c_j \Big) w_i = \sum_i 0 \cdot w_i = 0,
$$

so $u_1, \dots, u_k$ are dependent.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2.** If $V$ has a basis of $n$ vectors, every basis of $V$ has exactly $n$ vectors. The number $n$ is the *dimension* of $V$, written $\dim V$. By convention $\dim\{0\} = 0$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Take two bases with $n$ and $k$ vectors. The second is independent and the first spans $V$, so $k \le n$ by Lemma 1. Swapping roles gives $n \le k$.
</div>

So $\dim \mathbb{R}^n = n$, $\dim P_n = n + 1$, $\dim M_{m \times n} = mn$. The space $F(\mathbb{R})$ has no finite basis: the functions $1, x, x^2, \dots$ give independent families of any size. We call it *infinite-dimensional*.

<div class="textbook-theorem" markdown="1">
**Theorem 3.** Let $\dim V = n$.

1. Every spanning set of $V$ contains a basis (remove vectors that are combinations of the others).
2. Every independent family in $V$ can be extended to a basis.
3. A family of exactly $n$ vectors is a basis if it is independent, or if it spans $V$; only one condition needs checking.
4. If $W$ is a subspace of $V$, then $\dim W \le n$, with equality exactly when $W = V$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) If a spanning set is dependent, one vector is a combination of the others (Lesson 1.5); removing it keeps the span. Repeat until independent. (2) If an independent family $S$ does not span $V$, take $v \notin \operatorname{span} S$; then $S \cup \{v\}$ is still independent (otherwise $v$ would be a combination of $S$). By Lemma 1 this stops after at most $n$ vectors. (3) An independent family of $n$ vectors: if it could be extended, there would be a basis with more than $n$ vectors, contradicting Theorem 2. A spanning family of $n$ vectors: by (1) it contains a basis, which must have $n$ vectors, so it is the family itself. (4) A basis of $W$ is independent in $V$, so it has at most $n$ vectors; if exactly $n$, by (3) it is a basis of $V$, so $W = V$.
</div>

## Finding bases in practice

<div class="textbook-example" markdown="1">
**Example 1 (from a spanning set).** For the four vectors of the motivating example, put them in columns and eliminate:

$$
\begin{bmatrix} 1 & 2 & 1 & 0 \\ 2 & 4 & 0 & 1 \\ 1 & 2 & 1 & 0 \end{bmatrix} \to \begin{bmatrix} 1 & 2 & 1 & 0 \\ 0 & 0 & -2 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix} .
$$

The pivot columns are 1 and 3. The *corresponding columns of the original matrix*, $v_1$ and $v_3$, form a basis of the span; the dimension is 2. (Lesson 5.4 explains why we take columns of the original matrix rather than of the echelon form.)
</div>

<div class="textbook-example" markdown="1">
**Example 2 (from a system).** Find a basis of $W = \{x \in \mathbb{R}^4 : x_1 + x_2 - x_3 = 0,\ x_2 + x_4 = 0\}$.

The matrix is already in echelon form, with pivots in columns 1 and 2 and free variables $x_3 = s$, $x_4 = t$. The second equation gives $x_2 = -t$, the first $x_1 = s + t$:

$$
x = s\,(1, 0, 1, 0) + t\,(1, -1, 0, 1) .
$$

These two vectors are independent (look at entries 3 and 4), so they form a basis of $W$ and $\dim W = 2$: four unknowns minus two independent equations.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (extending to a basis).** Extend $u = (1, 1, 0)$ to a basis of $\mathbb{R}^3$. Try adding $e_1$: $\{u, e_1\}$ is independent. Add $e_3$: $\det[u\ e_1\ e_3] = \begin{vmatrix} 1 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{vmatrix} = -1 \ne 0$. So $\{u, e_1, e_3\}$ is a basis; by Theorem 3(3) there is no need to check spanning.
</div>

## Application: degrees of freedom

Dimension is the number of independent parameters needed to describe an element. A symmetric $3 \times 3$ matrix has 6 free entries (3 on the diagonal, 3 above it), so the space of such matrices has dimension 6, not 9. In mechanics, the position and orientation of a rigid body take 6 numbers; in image processing, an affine map of the plane has 6 parameters. When an algorithm must "fit a model", the dimension tells how many independent equations (measurements) are needed at minimum.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter01/to_hop_tuyen_tinh.html?mode=coords&lang=en" title="Interactive: a basis gives unique coordinates" description="Drag a, b, w: when {a, b} is a basis, w has exactly one pair of coordinates; when a, b are parallel it does not." height="640px" %}

## Exercises

**Exercise 1 (basic).** Find a basis and the dimension of the solutions of $x_1 - 2x_2 + x_3 - x_4 = 0$ in $\mathbb{R}^4$.

<details>
<summary>Answer</summary>

$x_1 = 2x_2 - x_3 + x_4$: basis $(2, 1, 0, 0)$, $(-1, 0, 1, 0)$, $(1, 0, 0, 1)$; dimension 3.

</details>

**Exercise 2 (basic).** Is $\{1 + x,\ 1 - x,\ x^2\}$ a basis of $P_2$?

<details>
<summary>Answer</summary>

Yes. Three vectors in a 3-dimensional space; they are independent since $a(1 + x) + b(1 - x) + cx^2 = 0$ gives $a + b = 0$, $a - b = 0$, $c = 0$.

</details>

**Exercise 3 (applied).** Find the dimension of the space of symmetric $3 \times 3$ matrices and of the space of skew-symmetric $3 \times 3$ matrices.

<details>
<summary>Answer</summary>

6 and 3. The sum $6 + 3 = 9 = \dim M_{3 \times 3}$ matches the splitting $A = \tfrac12(A + A^T) + \tfrac12(A - A^T)$ of Lesson 3.5.

</details>

**Exercise 4 (applied).** Prove $\dim(U + W) = \dim U + \dim W - \dim(U \cap W)$ (hint: start from a basis of $U \cap W$).

<details>
<summary>Answer</summary>

Take a basis $z_1, \dots, z_k$ of $U \cap W$, extend it to bases $z, u_1, \dots, u_p$ of $U$ and $z, w_1, \dots, w_q$ of $W$. The family $z, u, w$ spans $U + W$. If $\sum a z + \sum b u + \sum c w = 0$, then $\sum c w = -(\sum a z + \sum b u) \in U \cap W$, so it is a combination of the $z$'s; independence of $z, w$ gives $c = 0$, then independence of $z, u$ gives $a = b = 0$. So $\dim(U + W) = k + p + q$.

</details>

**Exercise 5 (programming).** Use `sympy.Matrix(...).columnspace()` and `.nullspace()` to check Examples 1 and 2.

<details>
<summary>Answer</summary>

`columnspace()` returns $v_1, v_3$; `nullspace()` of $\begin{bmatrix} 1 & 1 & -1 & 0 \\ 0 & 1 & 0 & 1 \end{bmatrix}$ returns $(1, 0, 1, 0)$ and $(1, -1, 0, 1)$.

</details>

**Exercise 6 (basic).** Do $v_1 = (1, 2, -1)$, $v_2 = (2, 5, 0)$, and $v_3 = (0, 1, 2)$ form a basis of $\mathbb{R}^3$?

<details markdown="1">
<summary>Answer</summary>

No. Row-reducing $[v_1\ v_2\ v_3] = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 5 & 1 \\ -1 & 0 & 2 \end{bmatrix}$ produces proportional rows $(0, 1, 1)$ and $(0, 2, 2)$, so the determinant is $0$ and the vectors are linearly dependent ($2v_1 - v_2 + v_3 = 0$).

</details>

**Exercise 7 (basic).** Find a basis and the dimension of $W = \operatorname{span}\{(1, 1, 0, 1), (2, 0, 1, -1), (0, 2, -1, 3), (1, -1, 1, -2)\}$.

<details markdown="1">
<summary>Answer</summary>

Note that $v_3 = 2v_1 - v_2$ and $v_4 = v_2 - v_1$, while $v_1, v_2$ are clearly not proportional. Thus $\dim W = 2$, and $\{(1, 1, 0, 1), (2, 0, 1, -1)\}$ is a basis.

</details>

**Exercise 8 (applied).** Extend the linearly independent set $\{(1, 1, 0, 0), (0, 1, 1, 0)\}$ to a basis of $\mathbb{R}^4$.

<details markdown="1">
<summary>Answer</summary>

Adjoin $e_3 = (0, 0, 1, 0)$ and $e_4 = (0, 0, 0, 1)$. The matrix $\begin{bmatrix} 1 & 0 & 0 & 0 \\ 1 & 1 & 0 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$ is lower triangular with $1$'s on the diagonal, so the four vectors are linearly independent and form a basis of $\mathbb{R}^4$.

</details>

**Exercise 9 (applied).** Find the dimension and a basis of the subspace $W = \{A \in M_{2 \times 2} : \operatorname{tr}(A) = 0 \text{ and } A = A^T\}$.

<details markdown="1">
<summary>Answer</summary>

Writing $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$, symmetry gives $b = c$ and $\operatorname{tr}(A) = 0$ gives $d = -a$. Thus $A = a\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} + b\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, so $\dim W = 2$ with basis $\left\{\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}, \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}\right\}$.

</details>

**Exercise 10 (applied).** A 4-joint robot arm has small joint displacements $(\Delta\theta_1, \Delta\theta_2, \Delta\theta_3, \Delta\theta_4) \in \mathbb{R}^4$. Requiring the end-effector to stay on a fixed line imposes $2$ independent linear constraints on the $\Delta\theta_i$. How many degrees of freedom remain? Explain using dimension.

<details markdown="1">
<summary>Answer</summary>

The admissible displacements form the null space of a $2 \times 4$ matrix of rank $2$, which has dimension $4 - 2 = 2$. Hence the robot retains $2$ degrees of freedom.

</details>

**Exercise 11 (advanced).** Let $\dim V = n$ and let $U, W$ be subspaces of $V$ with $\dim U + \dim W > n$. Prove that $U \cap W \ne \{\mathbf{0}\}$.

<details markdown="1">
<summary>Answer</summary>

Since $U + W \subseteq V$, $\dim(U + W) \le n$. By Exercise 4, $\dim(U \cap W) = \dim U + \dim W - \dim(U + W) \ge \dim U + \dim W - n > 0$. Because its dimension is positive, $U \cap W$ contains a nonzero vector.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Basis = linearly independent + spans $V$; every vector has a unique representation in a basis.
- All bases have the same size, $\dim V$. $\dim \mathbb{R}^n = n$, $\dim P_n = n + 1$, $\dim M_{m \times n} = mn$.
- Spanning sets shrink to bases; independent sets extend to bases; with exactly $n$ vectors, check only one condition.
- From a spanning set: take the pivot columns of the original matrix. From a homogeneous system: each free variable gives one basis vector.
</div>
