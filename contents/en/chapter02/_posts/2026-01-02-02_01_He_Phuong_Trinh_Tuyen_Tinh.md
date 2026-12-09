---
layout: post
title: "Linear systems: the row picture and the column picture"
chapter: '02'
order: 1
lang: en
categories:
- chapter02
lesson_type: required
excerpt: "Recording a system as an augmented matrix; a solution is an intersection of lines or planes (rows) or the coefficients of a combination of columns (columns)."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- write the coefficient matrix and the augmented matrix $[A \mid b]$ of a linear system;
- explain a solution through the row picture: an intersection of lines, planes, or hyperplanes;
- explain a solution through the column picture: the coefficients that combine the columns of $A$ into the right-hand side $b$;
- recognise the three possibilities for the number of solutions: no solution, exactly one, or infinitely many.

</div>

## 1. Opening Problem

A coffee bar blends two main ingredients—roasted coffee ($x$ parts) and fresh milk ($y$ parts)—for a custom order. To hit the target flavour strength and caffeine level, both conditions must hold simultaneously:

$$
\begin{aligned}
2x - y &= 1,\\
x + y &= 5.
\end{aligned}
$$

Adding the two equations gives $3x = 6$, so $x = 2$ and $y = 3$. In school algebra we view this as finding where two lines cross. Yet there is a second, equally fundamental reading: looking down the *columns* of coefficients, we are asking how many copies of $(2, 1)$ and $(-1, 1)$ combine to reach $(1, 5)$.

**Question:** How are the two viewpoints—"intersecting lines or planes" and "combining coefficient columns to hit the right-hand side"—connected, and why can a linear system never have exactly two solutions?

## 2. Intuition and Exploration

Rather than jumping straight to an elimination algorithm (that is Lesson 2.3), we first learn to *read* a linear system through two complementary geometric pictures:

1. **The row picture (intersection of constraints).** Each equation is a condition. With two unknowns each equation draws a line in the plane; with three unknowns it draws a plane in $\mathbb{R}^3$ (Lesson 1.3). Solutions are the points lying on *all* of those lines or planes at once.
   - In the opening system, $2x - y = 1$ passes through $(0, -1)$ and $(1, 1)$ (rising), while $x + y = 5$ passes through $(5, 0)$ and $(0, 5)$ (falling). They meet at the single point $(2, 3)$.
   - Two lines in the plane have only three possible positions: crossing at one point (one solution), parallel and distinct (no solution), or coincident (infinitely many).

2. **The column picture (linear combinations).** Instead of reading across each row, gather the coefficients of each unknown into a column vector. The opening system becomes a *vector equation*:

$$
x \begin{bmatrix} 2 \\ 1 \end{bmatrix} + y \begin{bmatrix} -1 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 5 \end{bmatrix}.
$$

Now the question is: how many copies of the first column and of the second column combine to produce $b = (1, 5)$? This is exactly the question $b \in \operatorname{span}\{a_1, a_2\}$ from Lesson 1.4. With $x = 2$ and $y = 3$, taking two steps along $(2, 1)$ reaches $(4, 2)$, and three steps along $(-1, 1)$ lands at $(1, 5)$.

### Short video: One system, two pictures

{% include reel.html src="row-column-picture.mp4" caption="Row picture: two lines meet at the solution. Column picture: combine the two columns to reach the right-hand side. When the columns are parallel, both pictures break down together. Silent version; on-screen text in Vietnamese." %}

{% include interactive-frame.html path="interactives/chapter02/hang_cot.html?lang=en" title="Interactive: the row picture and the column picture" description="Edit a 2 × 2 system and drag b: the intersection of two lines (left) and mixing the two columns into b (right)." height="640px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Linear system and augmented matrix).** A *system of $m$ linear equations in $n$ unknowns* has the form

$$
\begin{aligned}
a_{11} x_1 + a_{12} x_2 + \cdots + a_{1n} x_n &= b_1,\\
&\ \,\vdots\\
a_{m1} x_1 + a_{m2} x_2 + \cdots + a_{mn} x_n &= b_m,
\end{aligned}
$$

with real coefficients $a_{ij}$ and right-hand sides $b_i$. A *solution* is a vector $x = (x_1, \dots, x_n) \in \mathbb{R}^n$ satisfying every equation. The *solution set* is the set of all solutions. The system is *consistent* if it has at least one solution, and *inconsistent* if its solution set is empty.

The $m \times n$ table of coefficients $A = [a_{ij}]$ is the *coefficient matrix*. Appending the right-hand side column $b = (b_1, \dots, b_m)$ gives the *augmented matrix* $[A \mid b]$. Saying "the system $[A \mid b]$" means the linear system with this augmented matrix.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Note.** In Chapter 2 a matrix is only a **table of coefficients** for row operations. We do not add or multiply matrices yet. Many books write the system compactly as $Ax = b$; that notation needs the matrix–vector product, introduced in [Lesson 3.1]({{ site.baseurl }}/contents/en/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/).
</div>

Let $a_1, \dots, a_n \in \mathbb{R}^m$ be the columns of the coefficient matrix $A$ ($a_j$ holds the coefficients of the unknown $x_j$). The following theorem shows that the row picture and the column picture are equivalent formulations of the exact same problem.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (The two pictures agree).** A tuple $(x_1, \dots, x_n)$ solves the system $[A \mid b]$ if and only if it satisfies the vector equation

$$
x_1 a_1 + x_2 a_2 + \cdots + x_n a_n = b .
$$

Hence the system $[A \mid b]$ is consistent if and only if $b \in \operatorname{span}\{a_1, \dots, a_n\}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Vector addition and scalar multiplication act component by component (Lesson 1.1), so the $i$-th component of the left-hand side $x_1 a_1 + \cdots + x_n a_n$ is $a_{i1}x_1 + a_{i2}x_2 + \cdots + a_{in}x_n$. Two vectors in $\mathbb{R}^m$ are equal if and only if all corresponding components are equal. Comparing the $i$-th components of both sides gives exactly the $i$-th equation of the system. So the two conditions coincide.
</div>

Because linear equations preserve linear combinations of the form $(1 - t)u + tv$, a linear system can never have finitely many solutions greater than one.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Never exactly two solutions).** If a linear system $[A \mid b]$ has two distinct solutions, it has infinitely many. Consequently, every linear system has no solution, a unique solution, or infinitely many solutions.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Suppose $u \ne v$ are both solutions of $[A \mid b]$. For every real number $t \in \mathbb{R}$, set $w = (1 - t)u + t v = u + t(v - u)$. Substituting $w$ into the $i$-th equation gives

$$
\sum_{j=1}^n a_{ij} w_j = (1 - t)\sum_{j=1}^n a_{ij} u_j + t \sum_{j=1}^n a_{ij} v_j = (1 - t) b_i + t b_i = b_i .
$$

Thus $w$ satisfies every equation for all $t \in \mathbb{R}$. Since $v - u \ne 0$, distinct values of $t$ produce distinct vectors $w$. Geometrically, the entire line through $u$ and $v$ lies inside the solution set, so there are infinitely many solutions.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Augmented matrix).** The opening system $2x - y = 1$, $x + y = 5$ has coefficient matrix, right-hand side vector, and augmented matrix:

$$
A = \begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix}, \qquad b = \begin{bmatrix} 1 \\ 5 \end{bmatrix}, \qquad [A \mid b] = \left[\begin{array}{rr|r} 2 & -1 & 1 \\ 1 & 1 & 5 \end{array}\right].
$$
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Inconsistent system in both pictures).** Consider $x + 2y = 3$, $2x + 4y = 5$.

- *Row picture:* Both lines share the normal direction $(1, 2)$, so they are parallel; doubling the first equation gives $2x + 4y = 6 \ne 5$, so they do not coincide. Thus they have no intersection.
- *Column picture:* The vector equation is $x\begin{bmatrix}1\\2\end{bmatrix} + y\begin{bmatrix}2\\4\end{bmatrix} = \begin{bmatrix}3\\5\end{bmatrix}$. The columns $(1, 2)$ and $(2, 4)$ are parallel, so their span is the line $y = 2x$ (i.e. $x_2 = 2x_1$). The vector $b = (3, 5)$ does not lie on this line ($5 \ne 2 \cdot 3$), so the system is inconsistent.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Three unknowns in $\mathbb{R}^3$).** The system

$$
x + y + z = 6, \qquad 2x + 3y + z = 11, \qquad x - y + 2z = 5
$$

has the solution $(1, 2, 3)$ (substitute into all three equations to verify).
- *Row picture:* Three planes in space meet at a single point, like the corner of a room where two walls and the floor intersect.
- *Column picture:* The weights $(1, 2, 3)$ combine the three columns into $b$:

$$
1\begin{bmatrix}1\\2\\1\end{bmatrix} + 2\begin{bmatrix}1\\3\\-1\end{bmatrix} + 3\begin{bmatrix}1\\1\\2\end{bmatrix} = \begin{bmatrix}6\\11\\5\end{bmatrix}.
$$
</div>

## 5. Applications

**Polynomial interpolation through data points.** Find the parabola $y = ax^2 + bx + c$ passing through $(1, 2)$, $(2, 3)$, and $(3, 6)$. Substituting each point yields a linear system in the unknown *coefficients* $a, b, c$:

$$
a + b + c = 2, \qquad 4a + 2b + c = 3, \qquad 9a + 3b + c = 6.
$$

Subtracting the first equation from the other two gives $3a + b = 1$ and $8a + 2b = 4$ (i.e. $4a + b = 2$). Hence $a = 1$, $b = -2$, $c = 3$, and the parabola is $y = x^2 - 2x + 3$. Although the curve is nonlinear in $x$, the equations are linear in the coefficients $a, b, c$. This is the core idea behind curve fitting in computer graphics and linear regression in machine learning (Chapter 08).

## 6. Exercises and Extensions

### Tier 1: Basic — Recognition & Direct Computation

**Problem 1.1.** Write the coefficient matrix $A$, the augmented matrix $[A \mid b]$, and the column vector equation $x_1 a_1 + \cdots + x_n a_n = b$ for the system:
$$
\begin{cases}
2x_1 - x_2 + 3x_3 = 4, \\
x_1 + 4x_3 = -1.
\end{cases}
$$

<details markdown="1">
<summary>Answer & Hint</summary>

- Coefficient matrix: $A = \begin{bmatrix} 2 & -1 & 3 \\ 1 & 0 & 4 \end{bmatrix}$; augmented matrix: $[A \mid b] = \left[\begin{array}{rrr|r} 2 & -1 & 3 & 4 \\ 1 & 0 & 4 & -1 \end{array}\right]$.
- Vector equation: $x_1 \begin{bmatrix} 2 \\ 1 \end{bmatrix} + x_2 \begin{bmatrix} -1 \\ 0 \end{bmatrix} + x_3 \begin{bmatrix} 3 \\ 4 \end{bmatrix} = \begin{bmatrix} 4 \\ -1 \end{bmatrix}$.

</details>

**Problem 1.2.** Given the augmented matrix $\left[\begin{array}{rr|r} 1 & -3 & 2 \\ 2 & 1 & 11 \end{array}\right]$, write the corresponding linear system and check whether $(x_1, x_2) = (5, 1)$ is a solution.

<details markdown="1">
<summary>Answer & Hint</summary>

The system is $x_1 - 3x_2 = 2$ and $2x_1 + x_2 = 11$. Substituting $(5, 1)$ gives $5 - 3(1) = 2$ and $2(5) + 1 = 11$. Both equations hold, so $(5, 1)$ is a solution.

</details>

### Tier 2: Conceptual — Connecting Ideas

**Problem 2.1.** Let $a_1 = \begin{bmatrix} 1 \\ 3 \end{bmatrix}$ and $a_2 = \begin{bmatrix} -2 \\ -6 \end{bmatrix}$. Without solving equations, use the column picture to determine when $x_1 a_1 + x_2 a_2 = b$ is consistent for $b = (b_1, b_2) \in \mathbb{R}^2$.

<details markdown="1">
<summary>Answer & Hint</summary>

Since $a_2 = -2a_1$, $\operatorname{span}\{a_1, a_2\}$ is the line through the origin and $(1, 3)$, consisting of vectors $(t, 3t)$. Thus the system is consistent if and only if $b_2 = 3b_1$.

</details>

**Problem 2.2.** What geometric shapes can the solution set of three linear equations in $\mathbb{R}^3$ take? List the possibilities using Theorem 2 and explain briefly.

<details markdown="1">
<summary>Answer & Hint</summary>

The solution set can only be empty (no solution, e.g. parallel planes or a triangular prism), a single point (unique solution), a line (infinitely many solutions with 1 parameter), or a plane (infinitely many solutions when all three equations are proportional). It can never consist of exactly two points.

</details>

### Tier 3: Applied — Problem Solving & Analysis

**Problem 3.1.** A workshop blends two alloys $A$ and $B$ made of copper and zinc. Each kg of alloy $A$ contains $0.6\text{ kg}$ copper and $0.4\text{ kg}$ zinc; each kg of alloy $B$ contains $0.3\text{ kg}$ copper and $0.7\text{ kg}$ zinc. How many kg $x$ of $A$ and $y$ of $B$ are needed to obtain a mixture with $3.6\text{ kg}$ copper and $4.4\text{ kg}$ zinc? Write the problem as a column vector equation and solve for $(x, y)$.

<details markdown="1">
<summary>Answer & Hint</summary>

Vector equation: $x\begin{bmatrix}0.6\\0.4\end{bmatrix} + y\begin{bmatrix}0.3\\0.7\end{bmatrix} = \begin{bmatrix}3.6\\4.4\end{bmatrix}$. Multiplying by 10 gives $6x + 3y = 36$ (so $2x + y = 12$) and $4x + 7y = 44$. Substituting $y = 12 - 2x$ into the second equation gives $4x + 84 - 14x = 44 \implies 10x = 40 \implies x = 4$, and $y = 4$.

</details>

**Problem 3.2.** Find all values of $k$ for which the system $2x - y = 4$, $-6x + 3y = k$ is consistent, and describe the solution set in both the row picture and the column picture.

<details markdown="1">
<summary>Answer & Hint</summary>

Multiplying the first equation by $-3$ gives $-6x + 3y = -12$, so the system is consistent if and only if $k = -12$. When $k = -12$, the two lines coincide in the row picture, and $b = (4, -12)$ lies on the line spanned by $(2, -6)$ and $(-1, 3)$ in the column picture, giving infinitely many solutions $(t, 2t - 4)$.

</details>

### Tier 4: Analytical & Proof — Rigorous Reasoning

**Problem 4.1.** Suppose a linear system $[A \mid b]$ has two solutions $u$ and $v$, while $[A \mid b']$ is obtained by keeping the columns of $A$ and setting the right-hand side to $b' = 2b$. Prove that $u + v$ is always a solution of $[A \mid b']$.

<details markdown="1">
<summary>Answer & Hint</summary>

By Theorem 1, $u_1 a_1 + \cdots + u_n a_n = b$ and $v_1 a_1 + \cdots + v_n a_n = b$. Adding these two vector equations componentwise (using Chapter 1 properties) yields:
$$(u_1 + v_1)a_1 + \cdots + (u_n + v_n)a_n = b + b = 2b = b'.$$
Therefore $u + v$ solves $[A \mid b']$.

</details>

### Tier 5: Extension & Programming — Open Challenge

**Problem 5.1.** Write a short Python script using `matplotlib` (and NumPy) to plot two side-by-side panels for the system $x + 2y = 5$, $3x - y = 1$: the left panel showing the two lines and their intersection (row picture), and the right panel drawing the column vectors $a_1 = (1, 3)$, $a_2 = (2, -1)$, $b = (5, 1)$, and the vector sum $x a_1 + y a_2 = b$ (column picture). Change $b$ to $(2, 6)$ and observe how both panels update.

**Additional Practice.**

**Exercise 1 (basic).** Write the coefficient matrix and the augmented matrix of the system $3x - z = 2$, $x + y + z = 0$.

<details>
<summary>Answer</summary>

$A = \begin{bmatrix} 3 & 0 & -1 \\ 1 & 1 & 1 \end{bmatrix}$, $[A \mid b] = \left[\begin{array}{rrr|r} 3 & 0 & -1 & 2 \\ 1 & 1 & 1 & 0 \end{array}\right]$.

</details>

**Exercise 2 (basic).** Write the system $x + 2y = 0$, $3x + 4y = 2$, $-y = 1$ as a vector equation in columns. Is it consistent?

<details>
<summary>Answer</summary>

$x(1, 3, 0) + y(2, 4, -1) = (0, 2, 1)$. The third equation gives $y = -1$, the first gives $x = 2$, and the second holds: $6 - 4 = 2$. So the solution is $(2, -1)$, i.e. $(0, 2, 1) = 2(1, 3, 0) - (2, 4, -1)$ lies in the span of the two columns.

</details>

**Exercise 3 (applied).** For which $k$ is the system $x + 2y = 3$, $2x + 4y = k$ consistent? How many solutions are there then? Explain with both pictures.

<details>
<summary>Answer</summary>

$k = 6$, and then there are infinitely many solutions $x = 3 - 2t$, $y = t$. Rows: the two lines coincide. Columns: $b = (3, 6)$ lies on the line spanned by the two parallel columns.

</details>

**Exercise 4 (applied).** Find the parabola $y = ax^2 + bx + c$ through $(0, 1)$, $(1, 0)$, $(2, 3)$.

<details>
<summary>Answer</summary>

$c = 1$; $a + b = -1$; $4a + 2b = 2$. Hence $a = 2$, $b = -3$: $y = 2x^2 - 3x + 1$.

</details>

**Exercise 5 (advanced).** Let $u, v$ be two solutions of the system $[A \mid b]$. Prove that $(1 - t)u + tv$ is a solution for every $t$, but $u + v$ is not a solution when $b \ne 0$.

<details>
<summary>Answer</summary>

The first part is the proof of Theorem 2. For $u + v$: the $i$-th equation gives $\sum_j a_{ij}(u_j + v_j) = b_i + b_i = 2b_i$. Since $b \ne 0$, some $b_i \ne 0$, and then $2b_i \ne b_i$, so $u + v$ fails the $i$-th equation.

</details>

**Exercise 6 (basic).** Write the linear system corresponding to the augmented matrix:
$$\left[\begin{array}{ccc|c} 2 & -1 & 0 & 4 \\ 0 & 3 & 5 & -2 \\ 1 & 1 & -2 & 0 \end{array}\right].$$

<details markdown="1">
<summary>Answer & Hint</summary>

$$\begin{cases} 2x_1 - x_2 = 4, \\ 3x_2 + 5x_3 = -2, \\ x_1 + x_2 - 2x_3 = 0. \end{cases}$$

</details>

**Exercise 7 (basic).** Rewrite the vector equation $x_1 \begin{bmatrix} 1 \\ 2 \end{bmatrix} + x_2 \begin{bmatrix} -3 \\ 1 \end{bmatrix} = \begin{bmatrix} 7 \\ 0 \end{bmatrix}$ as a linear system and solve for $(x_1, x_2)$.

<details markdown="1">
<summary>Answer & Hint</summary>

The system is $x_1 - 3x_2 = 7$ and $2x_1 + x_2 = 0$. Substituting $x_2 = -2x_1$ into the first equation gives $7x_1 = 7 \implies x_1 = 1$, $x_2 = -2$.

</details>

**Exercise 8 (applied).** Describe geometrically (in the row picture) the solution set of $x + y + z = 2$ and $2x + 2y + 2z = 5$.

<details markdown="1">
<summary>Answer & Hint</summary>

The two equations represent two distinct parallel planes in $\mathbb{R}^3$ ($x + y + z = 2$ and $x + y + z = 2.5$). Since they never intersect, the system is **inconsistent** (no solution).

</details>

**Exercise 9 (applied).** Find the line $y = ax + b$ passing through $(1, 3)$ and $(4, -3)$ by setting up a linear system for $(a, b)$.

<details markdown="1">
<summary>Answer & Hint</summary>

System: $a + b = 3$ and $4a + b = -3$. Subtracting gives $3a = -6 \implies a = -2$, and $b = 5$. Thus $y = -2x + 5$.

</details>

**Exercise 10 (applied).** In the column picture, when does a linear system $[A \mid b]$ have at least one solution?

<details markdown="1">
<summary>Answer & Hint</summary>

$[A \mid b]$ is consistent if and only if $b$ can be written as a linear combination of the columns of $A$, i.e., $b \in \operatorname{span}\{a_1, \dots, a_n\}$.

</details>

**Exercise 11 (advanced).** Find the cubic polynomial $p(x) = ax^3 + bx^2 + cx + d$ passing through $(0, 1)$, $(1, 2)$, $(-1, 0)$, and $(2, 9)$.

<details markdown="1">
<summary>Answer & Hint</summary>

At $x = 0$, $d = 1$. At $x = 1$ and $x = -1$: $a + b + c = 1$ and $-a + b - c = -1$. Adding gives $2b = 0 \implies b = 0$ and $a + c = 1$. At $x = 2$: $8a + 2c + 1 = 9 \implies 4a + c = 4$. Subtracting $a + c = 1$ gives $3a = 3 \implies a = 1$, $c = 0$. Hence $p(x) = x^3 + 1$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- A system of $m$ equations in $n$ unknowns is recorded by its augmented matrix $[A \mid b]$, a table of coefficients for row operations.
- Row picture: solutions are intersections of lines or planes.
- Column picture: the system is the vector equation $x_1 a_1 + \cdots + x_n a_n = b$, and it is consistent if and only if $b$ is in the span of the columns.
- The compact notation $Ax = b$ (matrix–vector product) comes in Lesson 3.1.
- A linear system has no solution, exactly one, or infinitely many.
</div>
