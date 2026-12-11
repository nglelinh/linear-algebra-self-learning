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

- solve a homogeneous system $[A \mid 0]$ (all right-hand sides 0) and write its solution set $\operatorname{Nul} A$ as the span of explicit vectors;
- express the general solution of a consistent system $[A \mid b]$ as $x_p + x_h$ (a particular solution plus solutions of the associated homogeneous system);
- prove that a homogeneous system with more unknowns than equations ($m < n$) always has a nonzero solution;
- explain the geometry of the solution set as a subspace through the origin shifted by a particular solution.

</div>

## 1. Opening Problem

In Lesson 2.4, the system $x + 3y + z = 9$, $x + y - z = 1$, $3x + 11y + 5z = 35$ had the general solution:

$$
(x, y, z) = (-3, 4, 0) + t\,(2, -1, 1), \qquad t \in \mathbb{R}.
$$

Substitute the direction vector $v = (2, -1, 1)$ into the left-hand sides: $2 - 3 + 1 = 0$, $2 - 1 - 1 = 0$, $6 - 11 + 5 = 0$. It solves the system with the exact same left-hand sides but *all right-hand sides equal to 0*. Meanwhile, $(-3, 4, 0)$ is one specific solution of the original system. The general solution takes the form: *"one particular solution plus every solution of the homogeneous system"*.

**Question:** Why is the solution set of $[A \mid 0]$ always closed under addition and scalar multiplication, and does this $x = x_p + x_h$ structure hold for every consistent linear system?

## 2. Intuition and Exploration

Picture the geometry of lines and planes:

1. **A homogeneous system $[A \mid 0]$ always passes through the origin $O$:** When every right-hand side is $0$, $x = 0$ satisfies every equation (*the trivial solution*). Geometrically, the solution set $\operatorname{Nul} A$ is the origin itself, a line through the origin, or a plane through the origin. If $u$ and $v$ are solutions, then $u + v$ and $cu$ are also solutions.
2. **A non-homogeneous system $[A \mid b]$ is a parallel shift:** Changing the right-hand side from $0$ to $b$ shifts the planes away from the origin without tilting them. If the system has at least one solution $x_p$ (*a particular solution*), then any other solution $x$ differs from $x_p$ by $x_h = x - x_p$, which cancels the left-hand sides to $0$—so $x_h \in \operatorname{Nul} A$. Conversely, adding any $x_h \in \operatorname{Nul} A$ to $x_p$ leaves the left-hand sides equal to $b$.

In short: changing $b$ merely **translates** the solution set by $x_p$; it never alters its shape or direction.

{% include interactive-frame.html path="interactives/chapter02/khu_gauss.html?preset=hom&lang=en" title="Interactive: homogeneous systems and the general solution" description="A homogeneous system always has the zero solution; general solution = particular solution + combination of Nul A vectors." height="680px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Homogeneous system and null space).** A linear system whose right-hand sides are all $0$, i.e. with augmented matrix $[A \mid 0]$, is *homogeneous*. It always has the *trivial solution* $x = 0$. Its solution set is the *null space* (or *kernel*) of $A$, written $\operatorname{Nul} A$.

For a system $[A \mid b]$, the system $[A \mid 0]$ (same left-hand sides, right-hand sides replaced by $0$) is its *associated homogeneous system*.
</div>

To write clean proofs without matrix multiplication, let $L_i(x) = a_{i1}x_1 + \cdots + a_{in}x_n$ denote the left-hand side of equation $i$. By the distributive property of real numbers, we always have:
$$
L_i(u + v) = L_i(u) + L_i(v) \qquad \text{and} \qquad L_i(cu) = c\,L_i(u).
$$

<div class="content-box insight-box textbook-block" markdown="1">
**Note.** In [Lesson 3.1]({{ site.baseurl }}/contents/en/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/), once the matrix–vector product is available, the homogeneous system is written $Ax = 0$ and the system $[A \mid b]$ is written $Ax = b$. Here we only need the equations.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Closure of $\operatorname{Nul} A$).** If $u, v \in \operatorname{Nul} A$ and $c \in \mathbb{R}$ is a real number, then $u + v \in \operatorname{Nul} A$ and $c\,u \in \operatorname{Nul} A$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Since $u, v \in \operatorname{Nul} A$, for every equation $i \in \{1, \dots, m\}$ we have $L_i(u) = 0$ and $L_i(v) = 0$. Therefore:
$$
L_i(u + v) = L_i(u) + L_i(v) = 0 + 0 = 0, \qquad L_i(cu) = c\,L_i(u) = c \cdot 0 = 0.
$$
Hence both $u + v$ and $cu$ belong to $\operatorname{Nul} A$.
</div>

Thus $\operatorname{Nul} A$ contains $0$ and is closed under vector addition and scalar multiplication: it is a *subspace* (studied in Chapter 5). Moreover, by reducing $A$ to RREF, expressing each pivot variable in terms of the free variables, and factoring out each free variable, we always obtain $\operatorname{Nul} A$ as the $\operatorname{span}$ of $n - \operatorname{rank} A$ linearly independent vectors.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (More unknowns than equations).** A homogeneous system $[A \mid 0]$ of $m$ equations in $n$ unknowns with $m < n$ always has a nonzero (nontrivial) solution.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** A homogeneous system is always consistent (it always has $x = 0$). By Corollary 1 of Lesson 2.4, since $m < n$ we have $\operatorname{rank} A \le m < n$, so there are $n - \operatorname{rank} A \ge 1$ free variables. Setting one free variable to $1$ and all other free variables to $0$ uniquely determines the pivot variables and produces a nonzero solution.
</div>

Theorem 2 also completes the proof of Theorem 3 in Lesson 1.5: $k > n$ vectors in $\mathbb{R}^n$ are always linearly dependent, because $c_1 v_1 + \cdots + c_k v_k = 0$ is a homogeneous system of $n$ equations in $k$ unknowns $(c_1, \dots, c_k)$.

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Structure of the general solution).** Let $x_p$ be one solution of the system $[A \mid b]$ (a *particular solution*). Then the solution set of $[A \mid b]$ is

$$
\{\, x_p + x_h : x_h \in \operatorname{Nul} A \,\}.
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.**
- *Forward:* If $x_h \in \operatorname{Nul} A$, then for every equation $i$, $L_i(x_p + x_h) = L_i(x_p) + L_i(x_h) = b_i + 0 = b_i$, so $x_p + x_h$ solves $[A \mid b]$.
- *Converse:* If $x$ is any solution of $[A \mid b]$, set $x_h = x - x_p$. Then for every $i$, $L_i(x_h) = L_i(x) - L_i(x_p) = b_i - b_i = 0$, so $x_h \in \operatorname{Nul} A$ and $x = x_p + x_h$.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Writing $\operatorname{Nul} A$ as a span).** Given $A$ and its reduced echelon form:

$$
A = \begin{bmatrix} 1 & 2 & 1 & 1 \\ 2 & 4 & 3 & 4 \\ 1 & 2 & 2 & 3 \end{bmatrix}
\quad\longrightarrow\quad
\begin{bmatrix} 1 & 2 & 0 & -1 \\ 0 & 0 & 1 & 2 \\ 0 & 0 & 0 & 0 \end{bmatrix}.
$$

Pivot columns are 1 and 3; free variables are $x_2 = s$ and $x_4 = t$. From the two nonzero rows, $x_1 = -2s + t$ and $x_3 = -2t$. Grouping by $s$ and $t$:

$$
x = s \begin{bmatrix} -2 \\ 1 \\ 0 \\ 0 \end{bmatrix} + t \begin{bmatrix} 1 \\ 0 \\ -2 \\ 1 \end{bmatrix},
\qquad \operatorname{Nul} A = \operatorname{span}\{(-2, 1, 0, 0),\ (1, 0, -2, 1)\}.
$$

These two spanning vectors are linearly independent: looking at components 2 and 4, only the first has a $1$ in position 2, and only the second has a $1$ in position 4. The null space is a "plane" through the origin in $\mathbb{R}^4$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (General solution $x_p + x_h$).** With $A$ from Example 1 and $b = (3, 8, 5)$, the RREF of $[A \mid b]$ has two nonzero rows: $x_1 + 2x_2 - x_4 = 1$ and $x_3 + 2x_4 = 2$. Setting all free variables to $0$ ($s = t = 0$) gives a particular solution $x_p = (1, 0, 2, 0)$ (check: $1 + 2 = 3$, $2 + 6 = 8$, $1 + 4 = 5$). By Theorem 3, the general solution is:

$$
x = (1, 0, 2, 0) + s\,(-2, 1, 0, 0) + t\,(1, 0, -2, 1), \qquad s, t \in \mathbb{R}.
$$
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Geometry of translation).** The homogeneous system $x + y + z = 0$, $x - y + 2z = 0$ represents two planes through the origin $O$. Setting $z = t$ and adding the equations gives $2x + 3z = 0$, so $x = -\tfrac32 t$ and $y = \tfrac12 t$. The null space is the line $\operatorname{span}\{(-3, 1, 2)\}$ through the origin. Changing the right-hand side to $b = (1, 0)$ shifts the intersection line away from the origin (e.g. through $x_p = (\tfrac12, \tfrac12, 0)$), keeping it parallel to $(-3, 1, 2)$.
</div>

## 5. Applications

**Solution structure in linear differential equations.** Consider the differential equation $y'' + y = 1$. The constant function $y_p = 1$ is a particular solution. Meanwhile, the associated homogeneous equation $y'' + y = 0$ has general solution $y_h = c_1 \cos t + c_2 \sin t$. The general solution of the original equation is:

$$
y = 1 + c_1 \cos t + c_2 \sin t .
$$

The reason is identical to Theorem 3: the differential operator $y \mapsto y'' + y$ is *linear* just like the left-hand sides $L_i$, preserving addition and scalar multiplication. In mechanical and electrical engineering, $y_h$ describes the natural free oscillation of a system, while $y_p$ describes its steady-state response to an external driving force.

## 6. Exercises and Extensions

### Tier 1: Basic — Recognition & Direct Computation

**Problem 1.1.** Solve the homogeneous system $[A \mid 0]$ and write $\operatorname{Nul} A$ as a $\operatorname{span}$ for:
$$
A = \begin{bmatrix} 1 & -3 & 2 & 0 \\ 0 & 0 & 1 & 4 \end{bmatrix}.
$$

<details markdown="1">
<summary>Answer & Hint</summary>

Apply $R_1 \to R_1 - 2R_2$ to reach RREF: $\begin{bmatrix} 1 & -3 & 0 & -8 \\ 0 & 0 & 1 & 4 \end{bmatrix}$.
Pivot variables $x_1, x_3$; free variables $x_2 = s$, $x_4 = t$. Then $x_1 = 3s + 8t$ and $x_3 = -4t$.
Thus $\operatorname{Nul} A = \operatorname{span}\{(3, 1, 0, 0),\ (8, 0, -4, 1)\}$.

</details>

**Problem 1.2.** Suppose $x_p = (2, -1, 0)$ is a particular solution of $[A \mid b]$ and $\operatorname{Nul} A = \operatorname{span}\{(1, 2, -1)\}$. Write the general solution and find two other solutions of $[A \mid b]$.

<details markdown="1">
<summary>Answer & Hint</summary>

General solution: $x = (2, -1, 0) + t(1, 2, -1)$ ($t \in \mathbb{R}$).
For $t = 1$: $(3, 1, -1)$; for $t = -1$: $(1, -3, 1)$.

</details>

### Tier 2: Conceptual — Connecting Ideas

**Problem 2.1.** A homogeneous system $[A \mid 0]$ of $4$ equations in $6$ unknowns reduces to an RREF with $3$ nonzero rows. How many linearly independent vectors are needed to span $\operatorname{Nul} A$?

<details markdown="1">
<summary>Answer & Hint</summary>

The number of nonzero rows is $\operatorname{rank} A = 3$. The number of free variables is $n - \operatorname{rank} A = 6 - 3 = 3$. Hence $\operatorname{Nul} A$ is spanned by $3$ linearly independent vectors.

</details>

**Problem 2.2.** Suppose the solution set of $[A \mid b]$ is a plane passing through $(1, 0, 2)$ that does not contain the origin $(0, 0, 0)$ in $\mathbb{R}^3$. What is the geometric shape of $\operatorname{Nul} A$?

<details markdown="1">
<summary>Answer & Hint</summary>

By Theorem 3, the solution set of $[A \mid b]$ is a translation of $\operatorname{Nul} A$. Therefore $\operatorname{Nul} A$ is the plane **through the origin** $(0, 0, 0)$ that is **parallel** to the solution plane of $[A \mid b]$.

</details>

### Tier 3: Applied — Problem Solving & Analysis

**Problem 3.1.** Solve the non-homogeneous system and write the general solution in the form $x = x_p + x_h$:
$$
\begin{cases}
x_1 + 2x_2 - x_3 + 3x_4 = 2, \\
2x_1 + 4x_2 + x_3 + 9x_4 = 7.
\end{cases}
$$

<details markdown="1">
<summary>Answer & Hint</summary>

Augmented matrix

$$
\left[\begin{array}{rrrr|r} 1 & 2 & -1 & 3 & 2 \\ 2 & 4 & 1 & 9 & 7 \end{array}\right] \xrightarrow{R_2 \to R_2 - 2R_1} \left[\begin{array}{rrrr|r} 1 & 2 & -1 & 3 & 2 \\ 0 & 0 & 3 & 3 & 3 \end{array}\right] \xrightarrow{R_2 \to \frac13 R_2} \left[\begin{array}{rrrr|r} 1 & 2 & -1 & 3 & 2 \\ 0 & 0 & 1 & 1 & 1 \end{array}\right] \xrightarrow{R_1 \to R_1 + R_2} \left[\begin{array}{rrrr|r} 1 & 2 & 0 & 4 & 3 \\ 0 & 0 & 1 & 1 & 1 \end{array}\right].
$$

Free variables $x_2 = s$, $x_4 = t$ give $x_1 = 3 - 2s - 4t$ and $x_3 = 1 - t$.
General solution: $x = (3, 0, 1, 0) + s(-2, 1, 0, 0) + t(-4, 0, -1, 1)$.

</details>

**Problem 3.2.** Find the condition on $b = (b_1, b_2)$ for $x_1 - 3x_2 + 2x_3 = b_1$, $-2x_1 + 6x_2 - 4x_3 = b_2$ to be consistent, and verify from the general solution that the difference of any two solutions lies in $\operatorname{Nul} A$.

<details markdown="1">
<summary>Answer & Hint</summary>

Applying $R_2 \to R_2 + 2R_1$ gives $0 = b_2 + 2b_1$, so consistency requires $b_2 = -2b_1$. The general solution is then $x = (b_1, 0, 0) + s(3, 1, 0) + t(-2, 0, 1)$. The difference of two solutions with parameters $(s_1, t_1)$ and $(s_2, t_2)$ is $(s_1 - s_2)(3, 1, 0) + (t_1 - t_2)(-2, 0, 1) \in \operatorname{Nul} A$.

</details>

### Tier 4: Analytical & Proof — Rigorous Reasoning

**Problem 4.1.** Prove that if $u$ and $v$ are two solutions of a non-homogeneous system $[A \mid b]$ (with $b \ne 0$), then the linear combination $\alpha u + \beta v$ is a solution of $[A \mid b]$ if and only if $\alpha + \beta = 1$.

<details markdown="1">
<summary>Answer & Hint</summary>

For every equation $i \in \{1, \dots, m\}$:
$$L_i(\alpha u + \beta v) = \alpha L_i(u) + \beta L_i(v) = \alpha b_i + \beta b_i = (\alpha + \beta)b_i.$$
- If $\alpha + \beta = 1$, then $(\alpha + \beta)b_i = b_i$ for all $i$, so $\alpha u + \beta v$ solves $[A \mid b]$.
- Conversely, if $\alpha u + \beta v$ solves $[A \mid b]$ and $b \ne 0$, there is some index $i$ with $b_i \ne 0$, forcing $(\alpha + \beta)b_i = b_i \implies \alpha + \beta = 1$.

</details>

### Tier 5: Extension & Programming — Open Challenge

**Problem 5.1.** Use `sympy.Matrix(A).nullspace()` in Python to compute a basis for $\operatorname{Nul} A$ for a $3 \times 5$ matrix $A$ of your choice with rank $2$, and find a particular solution $x_p$ for a consistent system $[A \mid b]$ using `sympy.linsolve((A, b))`. Verify programmatically that for random scalars $(s, t, r) \in \mathbb{R}^3$, $x_p + s v_1 + t v_2 + r v_3$ satisfies all equations of $[A \mid b]$ exactly (using `Fraction`) or within $10^{-12}$ in floating-point.

**Additional Practice.**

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

**Exercise 6 (basic).** Write the solution set of $[A \mid 0]$ as a $\operatorname{span}$ for:
$$A = \begin{bmatrix} 1 & 2 & -1 & 3 \\ 2 & 4 & -2 & 6 \end{bmatrix}.$$

<details markdown="1">
<summary>Answer & Hint</summary>

The RREF is $\begin{bmatrix} 1 & 2 & -1 & 3 \\ 0 & 0 & 0 & 0 \end{bmatrix}$. Pivot $x_1$, free variables $x_2, x_3, x_4$, and $x_1 = -2x_2 + x_3 - 3x_4$. Thus:
$$\operatorname{Nul} A = \operatorname{span}\{(-2, 1, 0, 0),\ (1, 0, 1, 0),\ (-3, 0, 0, 1)\}.$$

</details>

**Exercise 7 (basic).** Suppose $x_1 = (1, 2, 0)$ and $x_2 = (3, 1, -1)$ are two solutions to $[A \mid b]$. Find a nonzero solution to $[A \mid 0]$ and another solution to $[A \mid b]$.

<details markdown="1">
<summary>Answer & Hint</summary>

- Their difference solves the homogeneous system: $x_h = x_2 - x_1 = (2, -1, -1) \ne 0$ lies in $\operatorname{Nul} A$.
- Another solution to $[A \mid b]$ is $x_1 + 2x_h = (5, 0, -2)$ (or $\tfrac12(x_1 + x_2) = (2, \tfrac32, -\tfrac12)$).

</details>

**Exercise 8 (applied).** Given that $x_p = (2, -1, 3)$ solves $[A \mid b]$ and $\operatorname{Nul} A = \operatorname{span}\{(1, 1, 0), (0, -2, 1)\}$, check whether $y = (4, -3, 5)$ is also a solution to $[A \mid b]$.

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

**Exercise 10 (applied).** Compare the solution structure of the differential equation $y'' - y = 2$ with $[A \mid b]$: give a particular solution $y_p$ and the general solution of the homogeneous equation $y'' - y = 0$.

<details markdown="1">
<summary>Answer & Hint</summary>

A constant particular solution is $y_p(t) = -2$. The homogeneous equation $y'' - y = 0$ has general solution $y_h(t) = c_1 e^t + c_2 e^{-t}$. By linearity, the general solution of $y'' - y = 2$ is $y(t) = -2 + c_1 e^t + c_2 e^{-t}$, mirroring $x = x_p + x_h$.

</details>

**Exercise 11 (advanced).** Prove that a consistent system $[A \mid b]$ has a **unique** solution if and only if the associated homogeneous system $[A \mid 0]$ has only the trivial solution $x = 0$.

<details markdown="1">
<summary>Answer & Hint</summary>

Let $x_p$ be one solution to $[A \mid b]$. Every solution has the form $x_p + x_h$ with $x_h \in \operatorname{Nul} A$.
- If $\operatorname{Nul} A = \{0\}$, then $x_p + x_h = x_p$ is unique.
- Conversely, if $x_p$ is unique, then for every $x_h \in \operatorname{Nul} A$, $x_p + x_h$ also solves $[A \mid b]$, so $x_p + x_h = x_p \implies x_h = 0$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\operatorname{Nul} A$ is the solution set of the homogeneous system $[A \mid 0]$; it contains $0$, is closed under addition and scalar multiplication, and is the $\operatorname{span}$ of $n - \operatorname{rank} A$ vectors read off from the reduced echelon form.
- A homogeneous system with more unknowns than equations ($m < n$) always has a nonzero solution.
- The general solution of a consistent system $[A \mid b]$ is $x_p + x_h$ with $x_h \in \operatorname{Nul} A$: the solution set is $\operatorname{Nul} A$ shifted by $x_p$.
- In Lesson 3.1 these two systems are written compactly as $Ax = 0$ and $Ax = b$.
</div>
