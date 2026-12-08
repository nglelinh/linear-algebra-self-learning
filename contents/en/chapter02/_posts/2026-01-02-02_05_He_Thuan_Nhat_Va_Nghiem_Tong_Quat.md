---
layout: post
title: "Homogeneous systems and the general solution"
chapter: '02'
order: 5
lang: en
categories:
- chapter02
lesson_type: required
excerpt: "The solution set of a homogeneous system is the span of a few vectors; the general solution of a system is a particular solution plus the solutions of the associated homogeneous system."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- solve a homogeneous system (all right-hand sides 0) and write its solution set as the span of explicit vectors;
- write the general solution of a system as a particular solution plus solutions of the associated homogeneous system;
- prove that a homogeneous system with more unknowns than equations has a nonzero solution;
- explain the structure of the solution set geometrically: a set through the origin, shifted.

</div>

## A motivating example

In Lesson 2.4, the system $x + 3y + z = 9$, $x + y - z = 1$, $3x + 11y + 5z = 35$ has solutions

$$
(x, y, z) = (-3, 4, 0) + t\,(2, -1, 1).
$$

Substitute the vector $(2, -1, 1)$ into the left-hand sides: $2 - 3 + 1 = 0$, $2 - 1 - 1 = 0$, $6 - 11 + 5 = 0$. It solves the system with the same left-hand side but *right-hand side 0*. And $(-3, 4, 0)$ is one solution of the original system. The general solution is "one solution plus every solution of the homogeneous system". This lesson proves that this is always so.

## Homogeneous systems

<div class="textbook-definition" markdown="1">
**Definition 1 (Homogeneous system).** A linear system whose right-hand sides are all 0, i.e. with augmented matrix $[A \mid 0]$, is *homogeneous*. It always has the *trivial solution* $x = 0$. Its solution set is the *null space* (or *kernel*) of $A$, written $\operatorname{Nul} A$. For a system $[A \mid b]$, the system $[A \mid 0]$ (same left sides, right sides replaced by 0) is its *associated homogeneous system*.
</div>

To keep things short, let $L_i(x) = a_{i1}x_1 + \cdots + a_{in}x_n$ be the left side of equation $i$. Adding term by term gives $L_i(u + v) = L_i(u) + L_i(v)$ and $L_i(cu) = c\,L_i(u)$.

<div class="content-box insight-box textbook-block" markdown="1">
**Note.** In [Lesson 3.1]({{ site.baseurl }}/contents/en/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/), once the matrix–vector product is available, the homogeneous system is written $Ax = 0$ and the system $[A \mid b]$ is written $Ax = b$. Here we only need the equations.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $u, v \in \operatorname{Nul} A$ and $c$ is a real number, then $u + v \in \operatorname{Nul} A$ and $c\,u \in \operatorname{Nul} A$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** For every equation $i$: $L_i(u + v) = L_i(u) + L_i(v) = 0 + 0 = 0$ and $L_i(cu) = c\,L_i(u) = 0$.
</div>

So $\operatorname{Nul} A$ contains $0$ and is closed under both operations: it is a subspace. Elimination shows it is always the span of explicit vectors.

### Writing $\operatorname{Nul} A$ as a span

Bring $A$ to reduced echelon form. Express each pivot variable through the free variables. Write the solution as a sum, each free variable times a vector. Those vectors span $\operatorname{Nul} A$, and their number equals the number of free variables, $n - \operatorname{rank} A$.

<div class="textbook-example" markdown="1">
**Example 1.** Let

$$
A = \begin{bmatrix} 1 & 2 & 1 & 1 \\ 2 & 4 & 3 & 4 \\ 1 & 2 & 2 & 3 \end{bmatrix}
\quad\longrightarrow\quad
\begin{bmatrix} 1 & 2 & 0 & -1 \\ 0 & 0 & 1 & 2 \\ 0 & 0 & 0 & 0 \end{bmatrix}.
$$

Pivot columns are 1 and 3; the free variables are $x_2 = s$, $x_4 = t$. From the two rows: $x_1 = -2s + t$, $x_3 = -2t$. Hence

$$
x = s \begin{bmatrix} -2 \\ 1 \\ 0 \\ 0 \end{bmatrix} + t \begin{bmatrix} 1 \\ 0 \\ -2 \\ 1 \end{bmatrix},
\qquad \operatorname{Nul} A = \operatorname{span}\{(-2, 1, 0, 0),\ (1, 0, -2, 1)\}.
$$

These two vectors are independent: look at components 2 and 4; only the first vector has a 1 in position 2, only the second has a 1 in position 4. The null space is a "plane" through the origin in $\mathbb{R}^4$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (More unknowns than equations).** A homogeneous system of $m$ equations in $n$ unknowns with $m < n$ always has a nonzero solution.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** A homogeneous system is always consistent. By Corollary 1 of Lesson 2.4, since $m < n$ there is at least one free variable. Set it to 1 and the other free variables to 0 to get a nonzero solution.
</div>

Theorem 2 completes the proof of Theorem 3 in Lesson 1.5: $k > n$ vectors in $\mathbb{R}^n$ are always dependent, because $c_1 v_1 + \cdots + c_k v_k = 0$ is a homogeneous system of $n$ equations in $k$ unknowns.

## The general solution of a non-homogeneous system

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Structure of the solution set).** Let $x_p$ be one solution of the system $[A \mid b]$ (a *particular solution*). Then the solution set of the system is

$$
\{\, x_p + x_h : x_h \in \operatorname{Nul} A \,\}.
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $x_h \in \operatorname{Nul} A$ then $L_i(x_p + x_h) = b_i + 0 = b_i$ for every $i$, so $x_p + x_h$ is a solution. Conversely, if $x$ is a solution then $L_i(x - x_p) = b_i - b_i = 0$ for every $i$, so $x_h = x - x_p$ lies in $\operatorname{Nul} A$ and $x = x_p + x_h$.
</div>

Geometry: the solution set of the system $[A \mid b]$ is $\operatorname{Nul} A$ *translated* by a vector $x_p$. In $\mathbb{R}^3$, if $\operatorname{Nul} A$ is a line through the origin, the solution set of the system is a parallel line; if $\operatorname{Nul} A = \{0\}$ the solution is unique. Changing the right-hand side $b$ only moves the solution set; it does not change its shape.

<div class="textbook-example" markdown="1">
**Example 2.** With $A$ from Example 1 and $b = (3, 8, 5)$, the reduced echelon form of $[A \mid b]$ has two nonzero rows: $x_1 + 2x_2 - x_4 = 1$ and $x_3 + 2x_4 = 2$. Setting the free variables to 0 gives the particular solution $x_p = (1, 0, 2, 0)$. Check: $1 + 2 = 3$, $2 + 6 = 8$, $1 + 4 = 5$. General solution:

$$
x = (1, 0, 2, 0) + s\,(-2, 1, 0, 0) + t\,(1, 0, -2, 1).
$$
</div>

<div class="textbook-example" markdown="1">
**Example 3.** The system $x + y + z = 0$, $x - y + 2z = 0$ (two planes through the origin). Free variable $z = t$: adding the equations gives $2x + 3z = 0$, so $x = -\tfrac32 t$, $y = \tfrac12 t$. The null space is the line $\operatorname{span}\{(-3, 1, 2)\}$, the intersection line of the two planes. Changing the right-hand side to $(1, 0)$ moves the intersection line but keeps it parallel to $(-3, 1, 2)$.
</div>

## Application: the same structure in differential equations

The differential equation $y'' + y = 1$ has the particular solution $y_p = 1$. The homogeneous equation $y'' + y = 0$ has the solutions $c_1 \cos t + c_2 \sin t$. The general solution is

$$
y = 1 + c_1 \cos t + c_2 \sin t .
$$

The reason is exactly Theorem 3: the map $y \mapsto y'' + y$ is "linear" like the left sides $L_i$, i.e. it respects addition and scalar multiplication. The Differential Equations course uses this "particular + homogeneous" structure throughout. In engineering, the homogeneous solution describes the free vibration of a system and the particular solution its response to an external force.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter02/khu_gauss.html?preset=hom&lang=en" title="Interactive: homogeneous systems and the general solution" description="A homogeneous system always has the zero solution; general solution = particular solution + combination of Nul A vectors." height="680px" %}

## Exercises

**Exercise 1 (basic).** Write $\operatorname{Nul} A$ as a span for $A = \begin{bmatrix} 1 & -1 & 2 \\ 2 & -2 & 4 \end{bmatrix}$.

<details>
<summary>Answer</summary>

Rank 1, two free variables $x_2 = s$, $x_3 = t$: $x_1 = s - 2t$. $\operatorname{Nul} A = \operatorname{span}\{(1, 1, 0), (-2, 0, 1)\}$, a plane through the origin.

</details>

**Exercise 2 (basic).** Suppose $x_p = (1, 1)$ solves the system $[A \mid b]$ and $\operatorname{Nul} A = \operatorname{span}\{(2, -1)\}$. Write the general solution and give another solution.

<details>
<summary>Answer</summary>

$x = (1, 1) + t(2, -1)$. With $t = 1$: $(3, 0)$.

</details>

**Exercise 3 (applied).** Solve $x_1 + 2x_2 - x_3 = 4$, $2x_1 + 4x_2 + x_3 = 5$ and write the solution as $x_p + x_h$.

<details>
<summary>Answer</summary>

$R_2 \to R_2 - 2R_1$: $3x_3 = -3$, $x_3 = -1$. Then $x_1 + 2x_2 = 3$. With $x_2 = t$: $x = (3, 0, -1) + t(-2, 1, 0)$.

</details>

**Exercise 4 (applied).** Prove: if $x_1$ and $x_2$ solve the system $[A \mid b]$, then $x_1 - x_2 \in \operatorname{Nul} A$, but $x_1 + x_2$ solves the system $[A \mid 2b]$, not $[A \mid b]$ (when $b \ne 0$).

<details>
<summary>Answer</summary>

For every $i$: $L_i(x_1 - x_2) = b_i - b_i = 0$ and $L_i(x_1 + x_2) = 2b_i$. Since $b \ne 0$, some $b_i \ne 0$, and then $2b_i \ne b_i$. That is why the solution set of a non-homogeneous system is not a subspace.

</details>

**Exercise 5 (advanced / programming).** Use `sympy.Matrix(A).nullspace()` with $A$ from Example 1 and compare with the hand-computed vectors. Then use `scipy.linalg.null_space(A)` (floating point) and check that its columns span the same space.

<details>
<summary>Answer</summary>

SymPy returns exactly $(-2, 1, 0, 0)$ and $(1, 0, -2, 1)$. SciPy returns two different orthonormal vectors (computed from the SVD, Chapter 11). Each SciPy vector is a combination of the two SymPy vectors and vice versa; check that the matrix of all four columns still has rank 2.

</details>

**Exercise 6 (basic).** Write the solution set of $Ax = 0$ as a $\operatorname{span}$ for:
$$A = \begin{bmatrix} 1 & 2 & -1 & 3 \\ 2 & 4 & -2 & 6 \end{bmatrix}.$$

<details markdown="1">
<summary>Answer & Hint</summary>

The RREF is $\begin{bmatrix} 1 & 2 & -1 & 3 \\ 0 & 0 & 0 & 0 \end{bmatrix}$. Pivot $x_1$, free variables $x_2, x_3, x_4$, and $x_1 = -2x_2 + x_3 - 3x_4$. Thus:
$$\operatorname{Nul} A = \operatorname{span}\{(-2, 1, 0, 0),\ (1, 0, 1, 0),\ (-3, 0, 0, 1)\}.$$

</details>

**Exercise 7 (basic).** Suppose $x_1 = (1, 2, 0)$ and $x_2 = (3, 1, -1)$ are two solutions to $Ax = b$. Find a nonzero solution to $Ax = 0$ and another solution to $Ax = b$.

<details markdown="1">
<summary>Answer & Hint</summary>

- Their difference solves the homogeneous system: $x_h = x_2 - x_1 = (2, -1, -1) \ne 0$ satisfies $Ax_h = 0$.
- Another solution to $Ax = b$ is $x_1 + 2x_h = (5, 0, -2)$ (or $\tfrac12(x_1 + x_2) = (2, \tfrac32, -\tfrac12)$).

</details>

**Exercise 8 (applied).** Given that $x_p = (2, -1, 3)$ solves $Ax = b$ and $\operatorname{Nul} A = \operatorname{span}\{(1, 1, 0), (0, -2, 1)\}$, check whether $y = (4, -3, 5)$ is also a solution to $Ax = b$.

<details markdown="1">
<summary>Answer & Hint</summary>

$y$ is a solution iff $y - x_p \in \operatorname{Nul} A$. Here $y - x_p = (2, -2, 2)$. Solving $c_1(1, 1, 0) + c_2(0, -2, 1) = (2, -2, 2)$ gives $c_1 = 2, c_2 = 2$, and the middle component is $2 - 4 = -2$, which matches! So $y$ **is** a solution.

</details>

**Exercise 9 (applied).** Solve the nonhomogeneous system and write the general solution in the form $x_p + x_h$:
$$\begin{cases} x_1 - 2x_2 + x_3 = 3, \\ 2x_1 - 4x_2 + 5x_3 = 9. \end{cases}$$

<details markdown="1">
<summary>Answer & Hint</summary>

Row reduction gives $\left[\begin{array}{ccc|c} 1 & -2 & 0 & 2 \\ 0 & 0 & 1 & 1 \end{array}\right]$. With free variable $x_2 = t$, we have $x_3 = 1$ and $x_1 = 2 + 2t$:
$$x = (2, 0, 1) + t(2, 1, 0),\quad t \in \mathbb{R}.$$

</details>

**Exercise 10 (applied).** Compare the solution structure of the differential equation $y'' - y = 2$ with $Ax = b$: give a particular solution $y_p$ and the general solution of the homogeneous equation $y'' - y = 0$.

<details markdown="1">
<summary>Answer & Hint</summary>

A constant particular solution is $y_p(t) = -2$. The homogeneous equation $y'' - y = 0$ has general solution $y_h(t) = c_1 e^t + c_2 e^{-t}$. By linearity, the general solution of $y'' - y = 2$ is $y(t) = -2 + c_1 e^t + c_2 e^{-t}$, mirroring $x = x_p + x_h$.

</details>

**Exercise 11 (advanced).** Prove that a consistent system $Ax = b$ has a **unique** solution if and only if the associated homogeneous system $Ax = 0$ has only the trivial solution $x = 0$.

<details markdown="1">
<summary>Answer & Hint</summary>

Let $x_p$ be one solution to $Ax = b$. Every solution has the form $x_p + x_h$ with $x_h \in \operatorname{Nul} A$.
- If $\operatorname{Nul} A = \{0\}$, then $x_p + x_h = x_p$ is unique.
- Conversely, if $x_p$ is unique, then for every $x_h \in \operatorname{Nul} A$, $x_p + x_h$ also solves $Ax = b$, so $x_p + x_h = x_p \implies x_h = 0$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\operatorname{Nul} A$ is the solution set of the homogeneous system $[A \mid 0]$; it contains $0$, is closed under addition and scaling, and is the span of $n - \operatorname{rank} A$ vectors read off from the reduced echelon form.
- A homogeneous system with more unknowns than equations always has a nonzero solution.
- The general solution of the system $[A \mid b]$ is $x_p + x_h$ with $x_h \in \operatorname{Nul} A$: the solution set is $\operatorname{Nul} A$ shifted.
- In Lesson 3.1 these two systems are written compactly as $Ax = 0$ and $Ax = b$.
</div>
