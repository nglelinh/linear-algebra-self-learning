---
layout: post
title: "Linear systems: the row picture and the column picture"
chapter: '02'
order: 1
owner: Nguyen Le Linh
lang: en
categories:
- chapter02
lesson_type: required
excerpt: "Writing a system as Ax = b; a solution is an intersection of lines or planes (rows) or the coefficients of a combination of columns (columns)."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- write a linear system in matrix form $Ax = b$ and as an augmented matrix $[A \mid b]$;
- explain a solution through the row picture: an intersection of lines or planes;
- explain a solution through the column picture: the coefficients that combine the columns of $A$ into $b$;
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

## Linear systems and matrix form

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

The table of coefficients $A = [a_{ij}]$ with $m$ rows and $n$ columns is the *coefficient matrix*. Appending the column $b$ gives the *augmented matrix* $[A \mid b]$. The system is written compactly as $Ax = b$, where the product $Ax$ is defined in Section 4.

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

<div class="textbook-definition" markdown="1">
**Definition 2 (Matrix–vector product).** Let $A$ be an $m \times n$ matrix with columns $a_1, \dots, a_n \in \mathbb{R}^m$ and let $x \in \mathbb{R}^n$. Define

$$
Ax = x_1 a_1 + x_2 a_2 + \cdots + x_n a_n .
$$
</div>

The $i$-th component of $Ax$ is $a_{i1}x_1 + \cdots + a_{in}x_n$, the dot product of row $i$ of $A$ with $x$. So the same product $Ax$ can be computed in two ways: by columns (a combination of columns) and by rows (dot products). The two pictures of a system come from here.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (The two pictures agree).** The system $Ax = b$ is consistent if and only if $b$ lies in the span of the columns of $A$. Moreover $x$ is a solution if and only if $x_1, \dots, x_n$ are the coefficients of a representation $b = x_1 a_1 + \cdots + x_n a_n$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** By Definition 2, the equation $Ax = b$ is the equation $x_1 a_1 + \cdots + x_n a_n = b$. Comparing $i$-th components of both sides gives exactly the $i$-th equation of the system. So the two conditions coincide.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Never exactly two solutions).** If $Ax = b$ has two different solutions, it has infinitely many.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Suppose $Au = b$ and $Av = b$ with $u \ne v$. For every number $t$ let $w = u + t(v - u)$. Since $A(cx + dy) = cAx + dAy$ (check directly from Definition 2),

$$
Aw = Au + t(Av - Au) = b + t(b - b) = b .
$$

Different $t$ give different $w$, because $v - u \ne 0$. Geometrically: the whole line through $u$ and $v$ consists of solutions.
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

Subtracting the first equation from the other two: $3a + b = 1$ and $8a + 2b = 4$, i.e. $4a + b = 2$. Hence $a = 1$, $b = -2$, $c = 3$, and the parabola is $y = x^2 - 2x + 3$. The equations are linear in the *coefficients* $a, b, c$ even though the curve is not a line. This is the idea behind interpolation and regression (Chapter 08): plotting software and linear machine-learning models all reduce to a system $Ax = b$.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter02/hang_cot.html" title="Interactive: the row picture and the column picture" description="Edit a 2 × 2 system and drag b: the intersection of two lines (left) and mixing the two columns into b (right). Vietnamese UI." height="640px" %}

### Short video: One system, two pictures

{% include reel.html src="row-column-picture.mp4" caption="Row picture: two lines meet at the solution. Column picture: combine the two columns to reach the right-hand side. When the columns are parallel, both pictures break down together. Silent version; on-screen text in Vietnamese." %}

## Exercises

**Exercise 1 (basic).** Write the coefficient matrix and the augmented matrix of the system $3x - z = 2$, $x + y + z = 0$.

<details>
<summary>Answer</summary>

$A = \begin{bmatrix} 3 & 0 & -1 \\ 1 & 1 & 1 \end{bmatrix}$, $[A \mid b] = \left[\begin{array}{rrr|r} 3 & 0 & -1 & 2 \\ 1 & 1 & 1 & 0 \end{array}\right]$.

</details>

**Exercise 2 (basic).** Compute $Ax$ by columns and by rows for $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \\ 0 & -1 \end{bmatrix}$, $x = (2, -1)$.

<details>
<summary>Answer</summary>

By columns: $2(1, 3, 0) - (2, 4, -1) = (0, 2, 1)$. By rows: $1\cdot 2 + 2 \cdot(-1) = 0$, $3 \cdot 2 + 4 \cdot (-1) = 2$, $0 - (-1) = 1$.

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

**Exercise 5 (advanced).** Prove $A(cx + dy) = c\,Ax + d\,Ay$ for all $x, y \in \mathbb{R}^n$ and numbers $c, d$ (used in Theorem 2).

<details>
<summary>Answer</summary>

By Definition 2, $A(cx + dy) = \sum_j (c x_j + d y_j) a_j = c \sum_j x_j a_j + d \sum_j y_j a_j$, using Theorem 1 of Lesson 1.1.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- A system of $m$ equations in $n$ unknowns is written $Ax = b$; the augmented matrix is $[A \mid b]$.
- Row picture: solutions are intersections of lines or planes.
- Column picture: $Ax = x_1 a_1 + \cdots + x_n a_n$, and the system is consistent if and only if $b$ is in the span of the columns.
- A linear system has no solution, exactly one, or infinitely many.
</div>
