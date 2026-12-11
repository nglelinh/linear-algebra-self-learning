---
layout: post
title: "Number of solutions, free variables and rank"
chapter: '02'
order: 4
lang: en
categories:
- chapter02
lesson_type: required
excerpt: "Reading rank, pivot variables and free variables from echelon form, and deciding whether a system has no solution, one, or infinitely many."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- find the rank of a matrix, the pivot variables, and the free variables from an echelon form;
- apply the Rouché–Capelli (Kronecker–Capelli) theorem to decide whether a system has no solution, a unique solution, or infinitely many solutions;
- write the general solution in parametric form when there are infinitely many solutions;
- analyse the number of solutions of a linear system that depends on parameters.

</div>

## 1. Opening Problem

Gaussian elimination on $x + 3y + z = 9$, $x + y - z = 1$, $3x + 11y + 5z = 35$ produces the reduced echelon form:

$$
\left[\begin{array}{rrr|r} 1 & 0 & -2 & -3 \\ 0 & 1 & 1 & 4 \\ 0 & 0 & 0 & 0 \end{array}\right].
$$

The bottom row reads $0 = 0$: an identity that is always true and imposes no constraint. Only two equations, $x - 2z = -3$ and $y + z = 4$, remain for the three unknowns $(x, y, z)$. The unknown $z$ is completely free: for any arbitrary $z = t \in \mathbb{R}$, we immediately obtain $x = -3 + 2t$ and $y = 4 - t$. The solution set is a line in $\mathbb{R}^3$.

**Question:** Simply by counting pivots in an echelon form of $A$ and of $[A \mid b]$, how can we tell immediately whether any linear system is inconsistent, has a unique solution, or has infinitely many solutions depending on how many parameters?

## 2. Intuition and Exploration

Think of each independent equation as a constraint that removes $1$ degree of freedom from the solution space:

- **True number of constraints (Rank $\operatorname{rank} A$):** A matrix may have many rows, yet some rows are merely combinations of others (turning into $0 = 0$ during elimination). The remaining nonzero rows in echelon form—equivalently, the number of pivots—count the *genuinely independent constraints*.
- **When the right-hand side column $b$ has a pivot ($\operatorname{rank}[A \mid b] > \operatorname{rank} A$):** This happens precisely when a row becomes $(0, \dots, 0 \mid 1)$, i.e. $0 = 1$. The system is contradictory and **inconsistent**.
- **When the system is consistent ($\operatorname{rank}[A \mid b] = \operatorname{rank} A = r$):** The $r$ unknowns corresponding to pivot columns (*pivot variables*) are uniquely determined once we pick values for the remaining $n - r$ unknowns (*free variables*).
  - If $r = n$: there are no free variables ($n - r = 0$), so every unknown is locked $\implies$ **unique solution**.
  - If $r < n$: there are $n - r \ge 1$ free variables that can vary arbitrarily $\implies$ **infinitely many solutions** with $n - r$ parameters.

{% include interactive-frame.html path="interactives/chapter02/khu_gauss.html?preset=inf&lang=en" title="Interactive: number of solutions, free variables and rank" description="Pick the no-solution, unique or infinitely-many examples; see the rank and the general solution." height="680px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Rank).** The *rank* of a matrix $A$, written $\operatorname{rank} A$, is the number of pivots (equivalently, the number of nonzero rows) in an echelon form of $A$.
</div>

By Theorem 2 of Lesson 2.3, the reduced echelon form is unique, so the pivot positions do not depend on how we eliminate. Thus $\operatorname{rank} A$ is well defined. Because each row and each column contains at most one pivot, $\operatorname{rank} A \le \min(m, n)$ for any $m \times n$ matrix $A$.

<div class="textbook-definition" markdown="1">
**Definition 2 (Pivot and free variables).** Consider a system with augmented matrix $[A \mid b]$ and an echelon form of it. An unknown $x_j$ corresponding to a pivot column of $A$ is a *pivot variable* (or *basic variable*). The remaining unknowns (not corresponding to any pivot column of $A$) are *free variables*.
</div>

In the opening problem, columns $1$ and $2$ are pivot columns, so $x, y$ are pivot variables, $z$ is free, and $\operatorname{rank} A = 2$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Rouché–Capelli / Kronecker–Capelli).** Consider a system of $m$ linear equations in $n$ unknowns with augmented matrix $[A \mid b]$ ($A$ is $m \times n$).

1. The system is consistent if and only if $\operatorname{rank} A = \operatorname{rank}\,[A \mid b]$, i.e. the last column (the right-hand side $b$) of the echelon form contains no pivot.
2. If the system is consistent:
   - when $\operatorname{rank} A = n$, the solution is unique;
   - when $\operatorname{rank} A < n$, there are infinitely many solutions, and the general solution has exactly $n - \operatorname{rank} A$ free parameters.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** By Lesson 2.2 we may replace the system by the one given by the reduced echelon form of $[A \mid b]$ without changing the solution set.

*Part 1.* If the last column $b$ has a pivot, its row reads $(0, \dots, 0 \mid 1)$, the impossible equation $0 = 1$, so the system is inconsistent; in that case $\operatorname{rank}[A \mid b] = \operatorname{rank} A + 1$. Conversely, if the last column has no pivot, all pivots of $[A \mid b]$ lie in $A$, so $\operatorname{rank}[A \mid b] = \operatorname{rank} A$. Assign each free variable an arbitrary value; then every nonzero row in RREF has the form "pivot variable $+$ (combination of free variables) $=$ constant", which uniquely determines each pivot variable. Hence at least one solution exists.

*Part 2.* Also from RREF: every solution arises by assigning values to the free variables and solving for the pivot variables, and distinct choices of free variables produce distinct solutions. The number of free variables is $n - \operatorname{rank} A$. If this is $0$ ($\operatorname{rank} A = n$) there is a unique solution; if $n - \operatorname{rank} A \ge 1$ there are infinitely many solutions with $n - \operatorname{rank} A$ parameters.
</div>

<div class="textbook-theorem" markdown="1">
**Corollary 1 (Underdetermined systems).** A linear system with fewer equations than unknowns ($m < n$) has either no solution or infinitely many solutions (never a unique solution).
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Since $\operatorname{rank} A \le m < n$, if the system is consistent then the number of free variables is $n - \operatorname{rank} A \ge n - m \ge 1$, giving infinitely many solutions.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Rank of a $4 \times 5$ matrix).** The matrix

$$
B = \begin{bmatrix} 1 & 2 & -1 & 3 & 1 \\ 2 & 4 & 0 & 2 & 6 \\ 1 & 2 & 1 & -1 & 5 \\ 3 & 6 & -1 & 5 & 7 \end{bmatrix}
$$

has reduced echelon form

$$
\begin{bmatrix} 1 & 2 & 0 & 1 & 3 \\ 0 & 0 & 1 & -2 & 2 \\ 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 \end{bmatrix}.
$$

There are two pivots (columns 1 and 3), so $\operatorname{rank} B = 2$. The four rows of $B$ contain only two independent conditions: for example, row 4 equals row 1 plus row 2.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Parameter analysis).** Discuss the number of solutions in terms of $m$:

$$
x + y + z = 1, \qquad x + 2y + m z = 2, \qquad 2x + 3y + 4z = m + 1 .
$$

Perform $R_2 \to R_2 - R_1$, $R_3 \to R_3 - 2R_1$, and then $R_3 \to R_3 - R_2$:

$$
\left[\begin{array}{ccc|c} 1 & 1 & 1 & 1 \\ 0 & 1 & m - 1 & 1 \\ 0 & 0 & 3 - m & m - 2 \end{array}\right].
$$

- **If $m \ne 3$:** Three pivots in $A$, $\operatorname{rank} A = \operatorname{rank}[A \mid b] = 3 = n$, so there is a **unique solution** with $z = \dfrac{m - 2}{3 - m}$. For example, $m = 2$ gives $(x, y, z) = (0, 1, 0)$.
- **If $m = 3$:** The last row is $(0, 0, 0 \mid 1)$, i.e. $0 = 1$. Here $\operatorname{rank} A = 2 < 3 = \operatorname{rank}[A \mid b]$, so there is **no solution**.

Geometrically, for $m = 3$ the three planes meet pairwise in three parallel lines—like the three faces of a triangular prism—with no point in common.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Parametric solution).** In the opening system, $\operatorname{rank} A = \operatorname{rank}[A \mid b] = 2 < 3$, so there are infinitely many solutions with $3 - 2 = 1$ parameter ($z = t$):

$$
(x, y, z) = (-3 + 2t,\, 4 - t,\, t) = (-3, 4, 0) + t\,(2, -1, 1), \qquad t \in \mathbb{R}.
$$

This is the parametric equation of a line in $\mathbb{R}^3$ (Lesson 1.3): the common intersection line of the three planes.
</div>

## 5. Applications

**Traffic flow control.** A roundabout has three junctions $A, B, C$. Cars enter at $A$ at 300 cars/hour, exit at $B$ at 100 cars/hour, and exit at $C$ at 200 cars/hour. Let $x_1$ be the flow $A \to B$, $x_2$ the flow $B \to C$, and $x_3$ the flow $A \to C$. Conservation of flow at each junction (inflow equals outflow) gives:

$$
A:\ x_1 + x_3 = 300, \qquad B:\ x_1 = x_2 + 100, \qquad C:\ x_2 + x_3 = 200 .
$$

The coefficient matrix has rank 2 (equation $C$ follows from $A$ and $B$), leaving $3 - 2 = 1$ free variable: setting $x_3 = t$ gives $x_1 = 300 - t$ and $x_2 = 200 - t$. A traffic engineer can choose $t$—for instance closing $A \to C$ for roadwork ($t = 0$)—and immediately know the other two segments must carry 300 and 200 cars/hour. Nonnegativity $x_i \ge 0$ adds $0 \le t \le 200$.

## 6. Exercises and Extensions

### Tier 1: Basic — Recognition & Direct Computation

**Problem 1.1.** Given the echelon matrix $U = \begin{bmatrix} 2 & -1 & 4 & 0 & 3 \\ 0 & 0 & 5 & 1 & -2 \\ 0 & 0 & 0 & 0 & 0 \end{bmatrix}$, determine $\operatorname{rank} U$, the pivot columns, the pivot variables, and the free variables when $U$ is the coefficient matrix of a homogeneous system $[U \mid 0]$.

<details markdown="1">
<summary>Answer & Hint</summary>

- There are $2$ nonzero rows, with pivots in column $1$ (entry $2$) and column $3$ (entry $5$). Thus $\operatorname{rank} U = 2$.
- Pivot variables: $x_1, x_3$; free variables: $x_2, x_4, x_5$.

</details>

**Problem 1.2.** A consistent system of $6$ equations in $4$ unknowns has a coefficient matrix of rank $4$. How many free variables and how many solutions does it have?

<details markdown="1">
<summary>Answer & Hint</summary>

The number of free variables is $n - r = 4 - 4 = 0$. Since the system is consistent with zero free variables, it has a **unique solution**.

</details>

### Tier 2: Conceptual — Connecting Ideas

**Problem 2.1.** Suppose a $3 \times 3$ linear system has coefficient matrix $A$ with $\operatorname{rank} A = 2$. Can this system have a unique solution for some right-hand side $b$? Can it be inconsistent? Explain.

<details markdown="1">
<summary>Answer & Hint</summary>

- It can never have a unique solution: if it is consistent, it has $n - \operatorname{rank} A = 3 - 2 = 1 \ge 1$ free variable, so it must have infinitely many solutions.
- It can be inconsistent: since $\operatorname{rank} A = 2 < 3$, an echelon form of $A$ has a zero row; if the corresponding entry of $b$ after reduction is nonzero, then $\operatorname{rank}[A \mid b] = 3 > 2$, giving no solution.

</details>

**Problem 2.2.** Explain why a $3 \times 5$ matrix can never have rank $4$.

<details markdown="1">
<summary>Answer & Hint</summary>

Each row can contain at most one pivot. With only $3$ rows, there can be at most $3$ pivots, so $\operatorname{rank} A \le \min(3, 5) = 3 < 4$.

</details>

### Tier 3: Applied — Problem Solving & Analysis

**Problem 3.1.** Discuss the number of solutions in terms of $k$:
$$
\begin{cases}
x + 2y + z = 2, \\
2x + 5y + 3z = 5, \\
x + 3y + kz = k.
\end{cases}
$$

<details markdown="1">
<summary>Answer & Hint</summary>

Augmented matrix

$$
\left[\begin{array}{rrr|r} 1 & 2 & 1 & 2 \\ 2 & 5 & 3 & 5 \\ 1 & 3 & k & k \end{array}\right] \xrightarrow[R_3 \to R_3 - R_1]{R_2 \to R_2 - 2R_1} \left[\begin{array}{rrr|r} 1 & 2 & 1 & 2 \\ 0 & 1 & 1 & 1 \\ 0 & 1 & k-1 & k-2 \end{array}\right] \xrightarrow{R_3 \to R_3 - R_2} \left[\begin{array}{rrr|r} 1 & 2 & 1 & 2 \\ 0 & 1 & 1 & 1 \\ 0 & 0 & k-2 & k-3 \end{array}\right].
$$

- If $k \ne 2$: $\operatorname{rank} A = \operatorname{rank}[A \mid b] = 3$, **unique solution**.
- If $k = 2$: row 3 becomes $(0, 0, 0 \mid -1)$, so $\operatorname{rank} A = 2 < 3 = \operatorname{rank}[A \mid b]$, **no solution**.

</details>

**Problem 3.2.** Find all conditions on $(b_1, b_2, b_3)$ for the system below to be consistent, and write its general solution when those conditions hold:
$$
\begin{cases}
x_1 - 2x_2 + x_3 = b_1, \\
2x_1 - 4x_2 + 2x_3 = b_2, \\
-x_1 + 2x_2 - x_3 = b_3.
\end{cases}
$$

<details markdown="1">
<summary>Answer & Hint</summary>

Applying $R_2 \to R_2 - 2R_1$ and $R_3 \to R_3 + R_1$ gives

$$
\left[\begin{array}{rrr|r} 1 & -2 & 1 & b_1 \\ 0 & 0 & 0 & b_2 - 2b_1 \\ 0 & 0 & 0 & b_3 + b_1 \end{array}\right].
$$

- Consistency condition: $b_2 = 2b_1$ and $b_3 = -b_1$.
- Then $\operatorname{rank} A = 1$, with $2$ free variables $x_2 = s$, $x_3 = t$, giving $(b_1 + 2s - t,\, s,\, t)$.

</details>

### Tier 4: Analytical & Proof — Rigorous Reasoning

**Problem 4.1.** Let $A$ be an $m \times n$ matrix with $\operatorname{rank} A = m$. Prove that the system $[A \mid b]$ is **always consistent** for every right-hand side $b \in \mathbb{R}^m$.

<details markdown="1">
<summary>Answer & Hint</summary>

Since $\operatorname{rank} A = m$ and $[A \mid b]$ has $m$ rows, we have $\operatorname{rank}[A \mid b] \le m$. On the other hand, every pivot of $A$ remains a pivot of $[A \mid b]$, so $\operatorname{rank}[A \mid b] \ge \operatorname{rank} A = m$. Hence $\operatorname{rank}[A \mid b] = m = \operatorname{rank} A$ for every $b \in \mathbb{R}^m$. By Theorem 1 (Rouché–Capelli), $[A \mid b]$ is always consistent.

</details>

### Tier 5: Extension & Programming — Open Challenge

**Problem 5.1.** In Python, construct a $4 \times 5$ matrix $A$ of rank $2$ (for example, by making rows 3 and 4 linear combinations of rows 1 and 2) and compare `numpy.linalg.matrix_rank(A)` with the number of pivots in `sympy.Matrix(A).rref()`. Then perturb one entry of a dependent row by $10^{-15}$ and observe how `matrix_rank(A, tol=...)` behaves across different tolerance values.

**Additional Practice.**

**Exercise 1 (basic).** Find the rank of $\begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 0 & 1 \end{bmatrix}$.

<details>
<summary>Answer</summary>

Row 2 is twice row 1; rows 1 and 3 are not proportional. The rank is 2.

</details>

**Exercise 2 (basic).** A consistent system of 5 equations in 7 unknowns has a coefficient matrix of rank 4. How many parameters does the general solution have?

<details>
<summary>Answer</summary>

$7 - 4 = 3$ parameters.

</details>

**Exercise 3 (applied).** Discuss in terms of $k$: $x + y + z = 1$, $x + 2y + 3z = 2$, $2x + 3y + 4z = k$.

<details>
<summary>Answer</summary>

Row 3 minus rows 1 and 2 gives $0 = k - 3$. If $k \ne 3$: no solution. If $k = 3$: infinitely many solutions $(x, y, z) = (t, 1 - 2t, t)$.

</details>

**Exercise 4 (applied).** Prove: if a system of $n$ equations in $n$ unknowns has a unique solution for *one* right-hand side $b$, then it has a unique solution for *every* right-hand side.

<details>
<summary>Answer</summary>

A unique solution forces $\operatorname{rank} A = n$, so every row has a pivot. Then the last column of $[A \mid b']$ cannot contain a pivot for any $b'$, and there are still no free variables.

</details>

**Exercise 5 (advanced / programming).** Use `sympy.Matrix(...).rref()` on Example 2 with $m$ as a symbol. Why can SymPy give a wrong answer for the special value $m = 3$ if we are not careful?

<details>
<summary>Answer</summary>

During elimination SymPy may divide by $3 - m$ without treating $3 - m = 0$ separately, so the result is only valid for "generic" $m$. Split the cases yourself: substitute $m = 3$ and eliminate again.

</details>

**Exercise 6 (basic).** The augmented matrix of a system has RREF:
$$\left[\begin{array}{cccc|c} 1 & 0 & 2 & 0 & 3 \\ 0 & 1 & -1 & 0 & 4 \\ 0 & 0 & 0 & 1 & -2 \\ 0 & 0 & 0 & 0 & 0 \end{array}\right].$$
Identify the rank of the coefficient matrix, the pivot variables, the free variables, and write the general solution.

<details markdown="1">
<summary>Answer & Hint</summary>

- Rank $r = 3$; pivot variables: $x_1, x_2, x_4$; free variable: $x_3 = t \in \mathbb{R}$.
- General solution: $x_1 = 3 - 2t$, $x_2 = 4 + t$, $x_3 = t$, $x_4 = -2$.

</details>

**Exercise 7 (basic).** A linear system of $4$ equations in $3$ unknowns has coefficient matrix of rank $3$. How many free variables does it have? Must it be consistent for every right-hand side $b \in \mathbb{R}^4$?

<details markdown="1">
<summary>Answer & Hint</summary>

Number of free variables is $n - r = 3 - 3 = 0$, so any solution is unique. However, since there are $4$ rows and rank $3$, the RREF has a zero row in the coefficient block; if the corresponding entry in $b$ reduces to a nonzero value, the system is **inconsistent**. So it is not consistent for every $b \in \mathbb{R}^4$.

</details>

**Exercise 8 (applied).** Find all values of $a$ for which $A = \begin{bmatrix} 1 & 2 & 1 \\ 2 & 4 & a \\ 3 & 6 & 3 \end{bmatrix}$ has rank $1$, and when it has rank $2$.

<details markdown="1">
<summary>Answer & Hint</summary>

Row operations $R_2 \to R_2 - 2R_1$ and $R_3 \to R_3 - 3R_1$ yield:
$$\begin{bmatrix} 1 & 2 & 1 \\ 0 & 0 & a - 2 \\ 0 & 0 & 0 \end{bmatrix}.$$
- If $a = 2$: $\operatorname{rank}(A) = 1$.
- If $a \ne 2$: $\operatorname{rank}(A) = 2$.

</details>

**Exercise 9 (applied).** A consistent system of $3$ equations in $5$ unknowns is given. What is the minimum possible number of free parameters in its general solution?

<details markdown="1">
<summary>Answer & Hint</summary>

Since $m = 3$, the rank satisfies $r \le 3$. Thus the number of free variables is $n - r = 5 - r \ge 5 - 3 = 2$. There are **at least $2$** free parameters.

</details>

**Exercise 10 (applied).** Discuss the number of solutions in terms of $a, b$:
$$\begin{cases} x + y = 1, \\ 2x + ay = b. \end{cases}$$

<details markdown="1">
<summary>Answer & Hint</summary>

Applying $R_2 \to R_2 - 2R_1$ gives

$$
\left[\begin{array}{cc|c} 1 & 1 & 1 \\ 0 & a - 2 & b - 2 \end{array}\right].
$$

- $a \ne 2$: **unique solution**.
- $a = 2, b \ne 2$: **no solution**.
- $a = 2, b = 2$: **infinitely many solutions** ($1$ free variable).

</details>

**Exercise 11 (advanced).** Prove that $\operatorname{rank}(A) \le \min(m, n)$ for every $m \times n$ matrix $A$. When $m < n$, can the homogeneous system $[A \mid 0]$ have only the trivial solution $x = 0$?

<details markdown="1">
<summary>Answer & Hint</summary>

Each row contains at most one pivot, so $r \le m$; each column contains at most one pivot, so $r \le n$. Hence $r \le \min(m, n)$. When $m < n$, we get $r \le m < n$, so there are $n - r \ge 1$ free variables and $[A \mid 0]$ always has infinitely many nontrivial solutions.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- The rank $\operatorname{rank} A$ is the number of pivots; pivot variables correspond to pivot columns of $A$, and the remaining unknowns are free.
- The system $[A \mid b]$ is consistent if and only if $\operatorname{rank} A = \operatorname{rank}[A \mid b]$.
- When consistent: unique if $\operatorname{rank} A = n$; infinitely many if $\operatorname{rank} A < n$, with $n - \operatorname{rank} A$ free parameters.
- Fewer equations than unknowns ($m < n$) never yields a unique solution.
</div>
