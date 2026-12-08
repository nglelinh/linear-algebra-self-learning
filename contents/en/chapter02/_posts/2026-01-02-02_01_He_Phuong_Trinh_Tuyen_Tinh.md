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
- explain a solution through the row picture: an intersection of lines or planes;
- explain a solution through the column picture: the coefficients that combine the coefficient columns into the right-hand side $b$;
- recognise the three possibilities: no solution, exactly one, infinitely many.

</div>

## A motivating example

Consider the system

$$
\begin{aligned}
2x - y &= 1,\\
x + y &= 5.
\end{aligned}
$$

Adding the equations gives $3x = 6$, so $x = 2$ and $y = 3$. This lesson is not about how to solve (that is Lesson 2.3) but about how to *look at* a system. There are two pictures, and both are used throughout the course.

## Linear systems and the augmented matrix

<div class="textbook-definition" markdown="1">
**Definition 1 (Linear system).** A *system of $m$ linear equations in $n$ unknowns* has the form

$$
\begin{aligned}
a_{11} x_1 + a_{12} x_2 + \cdots + a_{1n} x_n &= b_1,\\
&\ \,\vdots\\
a_{m1} x_1 + a_{m2} x_2 + \cdots + a_{mn} x_n &= b_m,
\end{aligned}
$$

with real coefficients $a_{ij}$ and right-hand sides $b_i$. A *solution* is a vector $x = (x_1, \dots, x_n)$ satisfying every equation. The *solution set* is the set of all solutions. The system is *consistent* if it has at least one solution.
</div>

The table of coefficients $A = [a_{ij}]$ with $m$ rows and $n$ columns is the *coefficient matrix*. Appending the right-hand side column $b = (b_1, \dots, b_m)$ gives the *augmented matrix* $[A \mid b]$. Each row of $[A \mid b]$ is one equation; each column (except the last) holds the coefficients of one unknown. "The system $[A \mid b]$" means the system with this augmented matrix.

<div class="content-box insight-box textbook-block" markdown="1">
**Note.** In Chapter 2 a matrix is only a **table of coefficients** for row operations. We do not add or multiply matrices yet. Many books write the system compactly as $Ax = b$; that notation needs the matrix–vector product, introduced in [Lesson 3.1]({{ site.baseurl }}/contents/en/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/).
</div>

<div class="textbook-example" markdown="1">
**Example 1.** The opening system has

$$
A = \begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix}, \quad b = \begin{bmatrix} 1 \\ 5 \end{bmatrix}, \quad [A \mid b] = \left[\begin{array}{rr|r} 2 & -1 & 1 \\ 1 & 1 & 5 \end{array}\right].
$$
</div>

## The row picture

Each equation is a condition. With two unknowns each equation is a *line* in the plane; with three unknowns it is a *plane* in space (Lesson 1.3). The solutions of the system are the points lying on *all* of these lines (planes) at once.

In the opening example, the line $2x - y = 1$ passes through $(0, -1)$ and $(1, 1)$ and rises; the line $x + y = 5$ passes through $(5, 0)$ and $(0, 5)$ and falls. They meet in exactly one point, $(2, 3)$.

Two lines in the plane have only three possible positions: crossing (one solution), parallel (none), coincident (infinitely many). Theorem 2 shows this holds for every system.

## The column picture

Rewrite the opening system by columns:

$$
x \begin{bmatrix} 2 \\ 1 \end{bmatrix} + y \begin{bmatrix} -1 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 5 \end{bmatrix}.
$$

Now the question is: how many copies of the first column and of the second column combine to $b$? This is exactly the question $b \in \operatorname{span}$ from Lesson 1.4. The answer $x = 2$, $y = 3$: two copies of the arrow $(2, 1)$ give $(4, 2)$, then three copies of $(-1, 1)$ reach $(1, 5)$.

Let $a_1, \dots, a_n \in \mathbb{R}^m$ be the columns of the coefficient matrix ($a_j$ holds the coefficients of the unknown $x_j$). The column form above is a *vector equation*: it uses only vector addition and scalar multiplication from Chapter 1.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (The two pictures agree).** The tuple $(x_1, \dots, x_n)$ solves the system $[A \mid b]$ if and only if

$$
x_1 a_1 + x_2 a_2 + \cdots + x_n a_n = b .
$$

Hence the system is consistent if and only if $b$ lies in the span of the columns $a_1, \dots, a_n$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Vector addition and scaling act component by component (Lesson 1.1), so the $i$-th component of the left side is $a_{i1}x_1 + \cdots + a_{in}x_n$. Two vectors are equal when all components are equal. Comparing $i$-th components gives exactly the $i$-th equation of the system. So the two conditions coincide.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Never exactly two solutions).** If a linear system has two different solutions, it has infinitely many.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Suppose $u \ne v$ are both solutions. For every number $t$ let $w = (1 - t)u + t v$. In the $i$-th equation:

$$
\sum_{j} a_{ij} w_j = (1 - t)\sum_{j} a_{ij} u_j + t \sum_{j} a_{ij} v_j = (1 - t) b_i + t b_i = b_i .
$$

So $w$ satisfies every equation. Different $t$ give different $w = u + t(v - u)$, because $v - u \ne 0$. Geometrically: the whole line through $u$ and $v$ consists of solutions.
</div>

## Examples

<div class="textbook-example" markdown="1">
**Example 2 (no solution).** The system $x + 2y = 3$, $2x + 4y = 5$. Rows: both lines have normal direction $(1, 2)$, so they are parallel; doubling the first equation gives $2x + 4y = 6 \ne 5$, so they do not coincide. Columns: the columns $(1, 2)$ and $(2, 4)$ are parallel, their span is the line $y = 2x$, and $b = (3, 5)$ is not on it.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (three unknowns).** The system

$$
x + y + z = 6, \qquad 2x + 3y + z = 11, \qquad x - y + 2z = 5
$$

has the solution $(1, 2, 3)$ (substitute to check). Rows: three planes in space meet at one point, like the corner of a room where two walls and the floor meet. Columns:

$$
1\begin{bmatrix}1\\2\\1\end{bmatrix} + 2\begin{bmatrix}1\\3\\-1\end{bmatrix} + 3\begin{bmatrix}1\\1\\2\end{bmatrix} = \begin{bmatrix}6\\11\\5\end{bmatrix}.
$$
</div>

## Application: a curve through data points

Find the parabola $y = ax^2 + bx + c$ through the three points $(1, 2)$, $(2, 3)$, $(3, 6)$. Each point gives a linear equation in the unknowns $a, b, c$:

$$
a + b + c = 2, \qquad 4a + 2b + c = 3, \qquad 9a + 3b + c = 6.
$$

Subtracting the first equation from the other two: $3a + b = 1$ and $8a + 2b = 4$, i.e. $4a + b = 2$. Hence $a = 1$, $b = -2$, $c = 3$, and the parabola is $y = x^2 - 2x + 3$. The equations are linear in the *coefficients* $a, b, c$ even though the curve is not a line. This is the idea behind interpolation and regression (Chapter 08): plotting software and linear machine-learning models all reduce to a linear system like this.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter02/hang_cot.html?lang=en" title="Interactive: the row picture and the column picture" description="Edit a 2 × 2 system and drag b: the intersection of two lines (left) and mixing the two columns into b (right)." height="640px" %}

### Short video: One system, two pictures

{% include reel.html src="row-column-picture.mp4" caption="Row picture: two lines meet at the solution. Column picture: combine the two columns to reach the right-hand side. When the columns are parallel, both pictures break down together. Silent version; on-screen text in Vietnamese." %}

## Exercises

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

**Exercise 10 (applied).** In the column picture, when does a linear system $Ax = b$ have at least one solution?

<details markdown="1">
<summary>Answer & Hint</summary>

$Ax = b$ is consistent if and only if $b$ can be written as a linear combination of the columns of $A$, i.e., $b \in \operatorname{span}\{a_1, \dots, a_n\}$.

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
