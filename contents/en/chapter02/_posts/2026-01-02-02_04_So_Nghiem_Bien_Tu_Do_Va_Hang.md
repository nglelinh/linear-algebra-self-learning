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

- find the rank of a matrix, the pivot variables and the free variables from echelon form;
- use the Rouché–Capelli (Kronecker–Capelli) theorem to decide whether a system has no solution, exactly one, or infinitely many;
- write the general solution with parameters when there are infinitely many solutions;
- analyse systems that depend on a parameter.

</div>

## A motivating example

Elimination on the system $x + 3y + z = 9$, $x + y - z = 1$, $3x + 11y + 5z = 35$ gives the reduced echelon form

$$
\left[\begin{array}{rrr|r} 1 & 0 & -2 & -3 \\ 0 & 1 & 1 & 4 \\ 0 & 0 & 0 & 0 \end{array}\right].
$$

The last row says $0 = 0$: always true, no information. Only two equations $x - 2z = -3$ and $y + z = 4$ remain for three unknowns. The unknown $z$ is unconstrained: choose $z = t$ freely, then $x = -3 + 2t$, $y = 4 - t$. The system has infinitely many solutions lying on a line in $\mathbb{R}^3$. This lesson turns that observation into a general rule.

## Rank, pivot variables and free variables

<div class="textbook-definition" markdown="1">
**Definition 1 (Rank).** The *rank* of a matrix $A$, written $\operatorname{rank} A$, is the number of pivots in an echelon form of $A$.
</div>

By Theorem 2 of Lesson 2.3 the pivot positions do not depend on how we eliminate, so the rank is well defined. The rank is at most the number of rows and at most the number of columns, since each row and each column contains at most one pivot.

<div class="textbook-definition" markdown="1">
**Definition 2 (Pivot and free variables).** Consider a system with augmented matrix $[A \mid b]$ and an echelon form of it. An unknown $x_j$ corresponding to a pivot column of $A$ is a *pivot variable* (basic variable). The other unknowns are *free variables*.
</div>

In the opening example columns 1 and 2 are pivot columns, so $x, y$ are pivot variables and $z$ is free. The rank of $A$ is 2.

## The theorem on the number of solutions

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Rouché–Capelli).** Consider a system of $m$ equations in $n$ unknowns with augmented matrix $[A \mid b]$ ($A$ is $m \times n$).

1. The system is consistent if and only if $\operatorname{rank} A = \operatorname{rank}\,[A \mid b]$, i.e. the last column of the echelon form contains no pivot.
2. If the system is consistent: when $\operatorname{rank} A = n$ the solution is unique; when $\operatorname{rank} A < n$ there are infinitely many solutions, and the general solution has exactly $n - \operatorname{rank} A$ parameters.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** By Lesson 2.2 we may replace the system by the one given by the reduced echelon form of $[A \mid b]$.

*Part 1.* If the last column has a pivot, its row reads $(0, \dots, 0 \mid 1)$, the equation $0 = 1$, so there is no solution. In that case $\operatorname{rank}[A \mid b] = \operatorname{rank} A + 1$. If the last column has no pivot, the two ranks agree. Give each free variable an arbitrary value; every nonzero row has the form "pivot variable $+$ (combination of free variables) $=$ number", so the pivot variables can be computed. That is a solution.

*Part 2.* Also from the reduced form: every solution arises exactly in this way, and different values of the free variables give different solutions. The number of free variables is $n - \operatorname{rank} A$. If it is 0 there is exactly one solution; if it is positive there are infinitely many.
</div>

<div class="textbook-theorem" markdown="1">
**Corollary 1.** A system with fewer equations than unknowns ($m < n$) has either no solution or infinitely many.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $\operatorname{rank} A \le m < n$, so if a solution exists there is at least one free variable.
</div>

## Examples

<div class="textbook-example" markdown="1">
**Example 1 (rank of a $4 \times 5$ matrix).** The matrix

$$
B = \begin{bmatrix} 1 & 2 & -1 & 3 & 1 \\ 2 & 4 & 0 & 2 & 6 \\ 1 & 2 & 1 & -1 & 5 \\ 3 & 6 & -1 & 5 & 7 \end{bmatrix}
$$

has reduced echelon form

$$
\begin{bmatrix} 1 & 2 & 0 & 1 & 3 \\ 0 & 0 & 1 & -2 & 2 \\ 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 \end{bmatrix}.
$$

There are two pivots (columns 1 and 3), so $\operatorname{rank} B = 2$. The four rows of $B$ "contain" only two independent equations: for instance row 4 equals row 1 plus row 2.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (a parameter).** Discuss the number of solutions of

$$
x + y + z = 1, \qquad x + 2y + m z = 2, \qquad 2x + 3y + 4z = m + 1 .
$$

Do $R_2 \to R_2 - R_1$, $R_3 \to R_3 - 2R_1$, then $R_3 \to R_3 - R_2$:

$$
\left[\begin{array}{ccc|c} 1 & 1 & 1 & 1 \\ 0 & 1 & m - 1 & 1 \\ 0 & 0 & 3 - m & m - 2 \end{array}\right].
$$

- If $m \ne 3$: three pivots, $\operatorname{rank} A = 3 = n$, a unique solution with $z = \dfrac{m - 2}{3 - m}$. For example $m = 2$ gives $(x, y, z) = (0, 1, 0)$.
- If $m = 3$: the last row is $(0, 0, 0 \mid 1)$, i.e. $0 = 1$. No solution: $\operatorname{rank} A = 2 < 3 = \operatorname{rank}[A \mid b]$.

Geometry: for $m = 3$ the three planes meet pairwise in three parallel lines, like the three faces of a triangular prism, and have no common point.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** The opening system: $\operatorname{rank} A = \operatorname{rank}[A \mid b] = 2 < 3$, so infinitely many solutions with $3 - 2 = 1$ parameter:

$$
(x, y, z) = (-3, 4, 0) + t\,(2, -1, 1).
$$

This is a parametric equation of a line (Lesson 1.3): the common intersection line of the three planes.
</div>

## Application: traffic flow

A roundabout has three junctions $A, B, C$. Cars enter at $A$ at 300 cars/hour, leave at $B$ at 100 cars/hour and leave at $C$ at 200 cars/hour. Let $x_1$ be the flow $A \to B$, $x_2$ the flow $B \to C$, $x_3$ the flow $A \to C$. Conservation of flow at each junction (in equals out):

$$
A:\ x_1 + x_3 = 300, \qquad B:\ x_1 = x_2 + 100, \qquad C:\ x_2 + x_3 = 200 .
$$

The coefficient matrix has rank 2 (equation $C$ follows from the other two), so there is one free variable: $x_3 = t$, $x_1 = 300 - t$, $x_2 = 200 - t$. A traffic engineer can choose $t$, for instance close the road $A \to C$ for repairs ($t = 0$), and immediately knows the other two roads must carry 300 and 200 cars/hour. The conditions $x_i \ge 0$ add $0 \le t \le 200$.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter02/khu_gauss.html?preset=inf&lang=en" title="Interactive: number of solutions, free variables and rank" description="Pick the no-solution, unique or infinitely-many examples; see the rank and the general solution." height="680px" %}

## Exercises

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

Applying $R_2 \to R_2 - 2R_1$ gives $\left[\begin{array}{cc|c} 1 & 1 & 1 \\ 0 & a - 2 & b - 2 \end{array}\right]$.
- $a \ne 2$: **unique solution**.
- $a = 2, b \ne 2$: **no solution**.
- $a = 2, b = 2$: **infinitely many solutions** ($1$ free variable).

</details>

**Exercise 11 (advanced).** Prove that $\operatorname{rank}(A) \le \min(m, n)$ for every $m \times n$ matrix $A$. When $m < n$, can the homogeneous system $Ax = 0$ have only the trivial solution $x = 0$?

<details markdown="1">
<summary>Answer & Hint</summary>

Each row contains at most one pivot, so $r \le m$; each column contains at most one pivot, so $r \le n$. Hence $r \le \min(m, n)$. When $m < n$, we get $r \le m < n$, so there are $n - r \ge 1$ free variables and $Ax = 0$ always has infinitely many nontrivial solutions.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- The rank is the number of pivots; pivot variables correspond to pivot columns, the other unknowns are free.
- Consistent if and only if $\operatorname{rank} A = \operatorname{rank}[A \mid b]$.
- When consistent: unique if $\operatorname{rank} A = n$; infinitely many if $\operatorname{rank} A < n$, with $n - \operatorname{rank} A$ parameters.
- Fewer equations than unknowns never gives a unique solution.
</div>
