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

## 1. Opening Problem

Take four vectors in $\mathbb{R}^3$:

$$
v_1 = (1, 2, 1),\quad v_2 = (2, 4, 2),\quad v_3 = (1, 0, 1),\quad v_4 = (0, 1, 0).
$$

We see at once that $v_2 = 2v_1$ and $v_4 = \tfrac12(v_1 - v_3)$, so $v_1$ and $v_3$ alone already span the same subspace (the plane through the origin with normal $v_1 \times v_3 = (2, 0, -2)$, i.e., $x = z$). The other two vectors are completely redundant.

**Question:** What two properties must a "minimal reference system" for a vector space $V$ satisfy so that every vector in $V$ has a unique representation, and could the same space ever have two minimal reference systems with different numbers of vectors?

## 2. Intuition and Exploration

For a family of vectors to act as a coordinate system for $V$:

- It must **span $V$** (every vector in $V$ can be reached).
- It must have **no redundant vectors**, i.e., be **linearly independent** (there is no roundabout way to write $0$, or any vector, in two different ways).

With extra vectors, coordinates fail to be unique; with too few vectors, some elements of $V$ cannot be expressed at all. Striking the exact balance—"just enough to span, yet linearly independent"—produces a *basis*. Remarkably, no matter which basis we pick, the number of vectors in it is invariant: this invariant is the *dimension* of the space.

### Interactive Exploration

{% include interactive-frame.html path="interactives/chapter01/to_hop_tuyen_tinh.html?mode=coords&lang=en" title="Interactive: a basis gives unique coordinates" description="Drag a, b, w: when {a, b} is a basis, w has exactly one pair of coordinates; when a, b are parallel it does not." height="640px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Basis).** A family $\{b_1, \dots, b_n\}$ in a vector space $V$ is a *basis* of $V$ if it is linearly independent and spans $V$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Unique representation).** $\{b_1, \dots, b_n\}$ is a basis of $V$ if and only if every $v \in V$ can be written *uniquely* as $v = c_1 b_1 + \dots + c_n b_n$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** "Can be written" is spanning. If $v = \sum c_i b_i = \sum d_i b_i$, then $\sum (c_i - d_i) b_i = 0$, and independence gives $c_i = d_i$. Conversely, if representations are always unique, then $0 = \sum 0 \cdot b_i$ is the only representation of $0$, which is linear independence.
</div>

Standard bases: $\{e_1, \dots, e_n\}$ for $\mathbb{R}^n$; $\{1, x, \dots, x^n\}$ for $P_n$; the four matrices $E_{11}, E_{12}, E_{21}, E_{22}$ (a single $1$, zeros elsewhere) for $M_{2 \times 2}$.

<div class="textbook-lemma" markdown="1">
**Lemma 1 (Exchange lemma).** If $V$ is spanned by $m$ vectors $w_1, \dots, w_m$, then every linearly independent family in $V$ has at most $m$ vectors.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Suppose $u_1, \dots, u_k \in V$ with $k > m$. Each $u_j = \sum_i a_{ij} w_i$. Form the $m \times k$ matrix $A = [a_{ij}]$. The homogeneous system $Ac = 0$ has more unknowns than equations, so it has a nonzero solution $c \ne 0$ (Lesson 2.5). Then

$$
\sum_j c_j u_j = \sum_j c_j \sum_i a_{ij} w_i = \sum_i \Big( \sum_j a_{ij} c_j \Big) w_i = \sum_i 0 \cdot w_i = 0,
$$

so $u_1, \dots, u_k$ are linearly dependent.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Dimension).** If $V$ has a basis of $n$ vectors, every basis of $V$ has exactly $n$ vectors. The number $n$ is the *dimension* of $V$, written $\dim V$. By convention $\dim\{0\} = 0$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Take two bases with $n$ and $k$ vectors. The second is independent and the first spans $V$, so $k \le n$ by Lemma 1. Swapping roles gives $n \le k$, hence $k = n$.
</div>

Thus $\dim \mathbb{R}^n = n$, $\dim P_n = n + 1$, and $\dim M_{m \times n} = mn$. The space $F(\mathbb{R})$ has no finite basis: the functions $1, x, x^2, \dots$ give independent families of any size, so we call it *infinite-dimensional*.

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Shrinking, extending, and half-checking).** Let $\dim V = n$.

1. Every spanning set of $V$ contains a basis (drop vectors that are combinations of the others).
2. Every independent family in $V$ can be extended to a basis.
3. A family of exactly $n$ vectors is a basis if it is independent, or if it spans $V$; only one condition needs checking.
4. If $W$ is a subspace of $V$, then $\dim W \le n$, with equality if and only if $W = V$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) If a spanning set is dependent, one vector is a combination of the others (Lesson 1.5); removing it keeps the span. Repeat until independent.

(2) If an independent family $S$ does not span $V$, take $v \notin \operatorname{span} S$; then $S \cup \{v\}$ is still independent (otherwise $v$ would be a combination of $S$). By Lemma 1 this stops after at most $n$ vectors.

(3) An independent family of $n$ vectors: if it did not span, extending it would produce a basis with more than $n$ vectors, contradicting Theorem 2. A spanning family of $n$ vectors: by (1) it contains a basis, which must have $n$ vectors, so it is the family itself.

(4) A basis of $W$ is independent in $V$, so it has at most $n$ vectors; if it has $n$ vectors, by (3) it is a basis of $V$, so $W = V$.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (From a spanning set).** For the four vectors of the opening problem, place them as columns and row-reduce:

$$
\begin{bmatrix} 1 & 2 & 1 & 0 \\ 2 & 4 & 0 & 1 \\ 1 & 2 & 1 & 0 \end{bmatrix} \to \begin{bmatrix} 1 & 2 & 1 & 0 \\ 0 & 0 & -2 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix} .
$$

The pivot columns are $1$ and $3$. The *corresponding columns of the original matrix*, $v_1$ and $v_3$, form a basis of the span; the dimension is $2$. (Lesson 5.4 explains why we take columns of the original matrix rather than the echelon form.)
</div>

<div class="textbook-example" markdown="1">
**Example 2 (From a system).** Find a basis of $W = \{x \in \mathbb{R}^4 : x_1 + x_2 - x_3 = 0,\ x_2 + x_4 = 0\}$.

The matrix is already in echelon form, with pivots in columns $1$ and $2$ and free variables $x_3 = s$, $x_4 = t$. The second equation gives $x_2 = -t$, and the first gives $x_1 = s + t$:

$$
x = s\,(1, 0, 1, 0) + t\,(1, -1, 0, 1) .
$$

These two vectors are independent (look at entries $3$ and $4$), so they form a basis of $W$ and $\dim W = 2$: four unknowns minus two independent equations.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Extending to a basis).** Extend $u = (1, 1, 0)$ to a basis of $\mathbb{R}^3$. Try adding $e_1$: $\{u, e_1\}$ is independent. Add $e_3$:

$$
\det[u\ e_1\ e_3] = \begin{vmatrix} 1 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{vmatrix} = -1 \ne 0.
$$

Thus $\{u, e_1, e_3\}$ is a basis of $\mathbb{R}^3$; by Theorem 3(3) there is no need to check spanning.
</div>

## 5. Applications

Dimension is the number of **degrees of freedom**—the number of independent parameters needed to specify an element completely:

- **Matrices and geometry:** A $3 \times 3$ symmetric matrix has $6$ free entries ($3$ on the diagonal, $3$ above it), so the space of such matrices has dimension $6$, not $9$.
- **Mechanics and computer vision:** The position and orientation of a rigid body in 3D space take $6$ parameters; an affine map of the plane also has $6$ parameters. When an algorithm must fit a model from measurements, the dimension tells how many independent equations are needed at minimum.

## 6. Exercises and Extensions

### 5-Tier Exercise System

**Tier 1 — Recognition & Quick Check.** In $P_3$, consider $S = \{1, 1 + x, 1 + x + x^2\}$. Without lengthy computation, explain whether $S$ can be a basis of $P_3$.

<details markdown="1">
<summary>Answer</summary>

No. Because $\dim P_3 = 4$ and $S$ has only $3$ vectors, $S$ cannot span $P_3$ (by Theorem 2, every basis of $P_3$ must contain $4$ vectors).

</details>

**Tier 2 — Computation & Core Technique.** Find a basis and the dimension of $W = \{x \in \mathbb{R}^4 : x_1 - x_2 + 2x_3 + x_4 = 0,\ 2x_1 - 2x_2 + 5x_3 + 3x_4 = 0\}$.

<details markdown="1">
<summary>Answer & Hint</summary>

Row-reducing the coefficient matrix gives
$$
\begin{bmatrix} 1 & -1 & 2 & 1 \\ 2 & -2 & 5 & 3 \end{bmatrix} \to \begin{bmatrix} 1 & -1 & 2 & 1 \\ 0 & 0 & 1 & 1 \end{bmatrix} \to \begin{bmatrix} 1 & -1 & 0 & -1 \\ 0 & 0 & 1 & 1 \end{bmatrix}.
$$
Free variables $x_2 = s, x_4 = t$ give $x_3 = -t$ and $x_1 = s + t$. A basis of $W$ is $\{(1, 1, 0, 0), (1, 0, -1, 1)\}$ and $\dim W = 2$.

</details>

**Tier 3 — Analysis & Conceptual Connection.** Consider three vectors in $\mathbb{R}^3$: $v_1 = (1, 0, 2)$, $v_2 = (0, 1, -1)$, and $v_3 = (2, 3, k)$. Find all $k$ for which $\{v_1, v_2, v_3\}$ is a basis of $\mathbb{R}^3$, and find $\dim(\operatorname{span}\{v_1, v_2, v_3\})$ in the remaining case.

<details markdown="1">
<summary>Answer & Hint</summary>

Since there are $3$ vectors in $\mathbb{R}^3$ ($\dim \mathbb{R}^3 = 3$), by Theorem 3(3) they form a basis if and only if they are linearly independent, i.e., $\det[v_1\ v_2\ v_3] \ne 0$. Computing the determinant:
$$
\begin{vmatrix} 1 & 0 & 2 \\ 0 & 1 & 3 \\ 2 & -1 & k \end{vmatrix} = 1(k + 3) + 2(0 - 2) = k - 1.
$$
So they form a basis whenever $k \ne 1$. When $k = 1$, $v_3 = 2v_1 + 3v_2$ while $v_1, v_2$ are independent, so $\dim(\operatorname{span}\{v_1, v_2, v_3\}) = 2$.

</details>

**Tier 4 — Proof & Rigorous Reasoning.** Suppose $\{v_1, v_2, v_3\}$ is a basis of a vector space $V$. Prove that $\{v_1 + v_2,\ v_2 + v_3,\ v_3 + v_1\}$ is also a basis of $V$.

<details markdown="1">
<summary>Answer & Hint</summary>

Since $\dim V = 3$ and the new set has $3$ vectors, Theorem 3(3) implies it suffices to check linear independence. Suppose
$$
c_1(v_1 + v_2) + c_2(v_2 + v_3) + c_3(v_3 + v_1) = 0 \implies (c_1 + c_3)v_1 + (c_1 + c_2)v_2 + (c_2 + c_3)v_3 = 0.
$$
Because $\{v_1, v_2, v_3\}$ is independent, $c_1 + c_3 = 0$, $c_1 + c_2 = 0$, and $c_2 + c_3 = 0$. Adding all three gives $2(c_1 + c_2 + c_3) = 0$, whence $c_1 = c_2 = c_3 = 0$.

</details>

**Tier 5 — Exploration & Extension (Open-Ended).** For an integer $n \ge 1$, consider the subspace $W = \{A \in M_{n \times n} : \operatorname{tr}(A) = 0\}$ of trace-zero square matrices and the subspace $S = \{A \in M_{n \times n} : A^T = A\}$ of symmetric matrices. Determine $\dim W$, $\dim S$, $\dim(W \cap S)$, and $\dim(W + S)$ in terms of $n$.

---

**Additional Practice.**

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
- Spanning sets shrink to bases; independent sets extend to bases; with exactly $n = \dim V$ vectors, only one condition needs checking.
- From a spanning set: take the pivot columns of the original matrix. From a homogeneous system: each free variable gives one basis vector.
</div>
