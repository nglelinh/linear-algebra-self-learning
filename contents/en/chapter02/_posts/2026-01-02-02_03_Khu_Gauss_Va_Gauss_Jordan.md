---
layout: post
title: "Gaussian and Gauss–Jordan elimination"
chapter: '02'
order: 3
lang: en
categories:
- chapter02
lesson_type: required
excerpt: "Echelon form, pivots, reduced echelon form; Gaussian elimination, back substitution and Gauss–Jordan."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- recognise matrices in echelon form and reduced echelon form, and point out the pivots;
- bring a matrix to echelon form by Gaussian elimination and solve a system by back substitution;
- bring a matrix to reduced echelon form by Gauss–Jordan and read off the solution;
- estimate the number of operations in Gaussian elimination.

</div>

## A motivating example

Solve

$$
x + y + z = 6, \qquad 2x + 3y + z = 11, \qquad x - y + 2z = 5 .
$$

Idea: use the first equation to remove $x$ from the other two, then use the new second equation to remove $y$ from the third. The last equation contains only $z$. Solve for $z$, then work back up to get $y$ and $x$. This is *Gaussian elimination*. This lesson turns it into an algorithm that works for every system.

## Echelon form

<div class="textbook-definition" markdown="1">
**Definition 1 (Echelon form).** A matrix is in (row) *echelon form* if:

1. all zero rows (if any) are at the bottom;
2. in each nonzero row, the first nonzero entry from the left (the *pivot*) lies in a column to the right of the pivot of the row above.

A column containing a pivot is a *pivot column*.
</div>

Visually: the pivots form a staircase going down from left to right, and every entry below each step is 0.

<div class="textbook-definition" markdown="1">
**Definition 2 (Reduced echelon form).** A matrix in echelon form is in *reduced echelon form* if in addition:

3. every pivot equals 1;
4. in each pivot column, all other entries (above and below the pivot) are 0.
</div>

For example, the first matrix below is in echelon form and the second is in reduced echelon form:

$$
\begin{bmatrix} 2 & 1 & -1 & 8 \\ 0 & 3 & 5 & 1 \\ 0 & 0 & 0 & 4 \end{bmatrix}, \qquad
\begin{bmatrix} 1 & 0 & -2 & -3 \\ 0 & 1 & 1 & 4 \\ 0 & 0 & 0 & 0 \end{bmatrix}.
$$

## The Gaussian elimination algorithm

<div class="textbook-theorem" markdown="1">
**Theorem 1.** Every matrix is row equivalent to a matrix in echelon form.
</div>

<div class="textbook-proof" markdown="1">
**Proof (this is the algorithm).** Induction on the number of rows. If the matrix is zero it is already in echelon form. Otherwise:

1. Find the first nonzero column from the left. Choose a row with a nonzero entry in that column and swap it to the top. That entry is the pivot $p$.
2. For each row $i$ below with entry $a$ in the pivot column, do $R_i \to R_i - \tfrac{a}{p} R_1$. Afterwards every entry below $p$ is 0.
3. Set the top row aside and apply the induction hypothesis to the submatrix of the remaining rows. Operations on the submatrix do not touch the top row and do not spoil the zeros created in the pivot column, since all rows of the submatrix have 0 there.

The top row together with the submatrix in echelon form is in echelon form: the pivots of the lower rows lie to the right of $p$.
</div>

Once in echelon form, we solve from the last equation upwards: *back substitution*.

<div class="textbook-example" markdown="1">
**Example 1.** The opening system:

$$
\left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 2 & 3 & 1 & 11 \\ 1 & -1 & 2 & 5 \end{array}\right]
\xrightarrow[R_3 \to R_3 - R_1]{R_2 \to R_2 - 2R_1}
\left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 0 & 1 & -1 & -1 \\ 0 & -2 & 1 & -1 \end{array}\right]
\xrightarrow{R_3 \to R_3 + 2R_2}
\left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 0 & 1 & -1 & -1 \\ 0 & 0 & -1 & -3 \end{array}\right].
$$

Back substitution: $-z = -3$ so $z = 3$; $y - z = -1$ so $y = 2$; $x + y + z = 6$ so $x = 1$. Solution $(1, 2, 3)$.

Geometry: at each step the three planes are replaced by three other planes still passing through $(1, 2, 3)$. The final plane $z = 3$ is horizontal, and the second plane $y - z = -1$ is parallel to the $x$-axis.
</div>

## Gauss–Jordan

*Gauss–Jordan* continues from echelon form: divide each row by its pivot to make the pivots 1, then clear the entries *above* each pivot, working from right to left. The result is the reduced echelon form, from which the solution is read off without back substitution.

<div class="textbook-example" markdown="1">
**Example 2.** Continue Example 1. Do $R_3 \to -R_3$ to get row three $(0, 0, 1 \mid 3)$. Then

$$
\xrightarrow[R_1 \to R_1 - R_3]{R_2 \to R_2 + R_3}
\left[\begin{array}{rrr|r} 1 & 1 & 0 & 3 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 3 \end{array}\right]
\xrightarrow{R_1 \to R_1 - R_2}
\left[\begin{array}{rrr|r} 1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 3 \end{array}\right].
$$

The last column is the solution.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (pivot different from 1).** The system $2x + y - z = 8$, $-3x - y + 2z = -11$, $-2x + y + 2z = -3$. Eliminate with pivot $2$:

$$
\xrightarrow[R_3 \to R_3 + R_1]{R_2 \to R_2 + \frac32 R_1}
\left[\begin{array}{rrr|r} 2 & 1 & -1 & 8 \\ 0 & \tfrac12 & \tfrac12 & 1 \\ 0 & 2 & 1 & 5 \end{array}\right]
\xrightarrow{R_3 \to R_3 - 4R_2}
\left[\begin{array}{rrr|r} 2 & 1 & -1 & 8 \\ 0 & \tfrac12 & \tfrac12 & 1 \\ 0 & 0 & -1 & 1 \end{array}\right].
$$

Back substitution: $z = -1$; $\tfrac12 y - \tfrac12 = 1$ so $y = 3$; $2x + 3 + 1 = 8$ so $x = 2$. Solution $(2, 3, -1)$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Uniqueness of the reduced echelon form).** Every matrix is row equivalent to exactly one matrix in reduced echelon form.
</div>

We accept this theorem without full proof. (Idea: two row-equivalent reduced matrices have the same solution set for the homogeneous system, and from that set one can read back the pivot positions and the non-pivot entries.) An important consequence: the positions of the pivot columns depend only on the original matrix, not on how we eliminate. Their number will be the *rank* in Lesson 2.4. An echelon form that is not reduced is not unique: doubling a row still gives an echelon form.

## Operation count

For an $n \times n$ system, eliminating the first column updates $n - 1$ rows of about $n$ entries each: about $n^2$ multiplications. The second column takes about $(n-1)^2$, and so on. In total about

$$
n^2 + (n-1)^2 + \cdots + 1^2 \approx \frac{n^3}{3}
$$

multiplications (and as many additions), while back substitution needs only about $n^2/2$. For $n = 1000$, Gaussian elimination needs about $3 \times 10^8$ multiplications, which a laptop does in under a second. Doubling $n$ multiplies the time by about 8.

## Application: balancing chemical equations

Balance $a\,\mathrm{C_3H_8} + b\,\mathrm{O_2} \to c\,\mathrm{CO_2} + d\,\mathrm{H_2O}$. Count each element on both sides:

$$
\text{C: } 3a = c, \qquad \text{H: } 8a = 2d, \qquad \text{O: } 2b = 2c + d .
$$

This is a homogeneous system of 3 equations in 4 unknowns. Elimination gives the reduced form with $d$ free: $a = d/4$, $b = 5d/4$, $c = 3d/4$. Choose $d = 4$ for the smallest integers: $\mathrm{C_3H_8} + 5\,\mathrm{O_2} \to 3\,\mathrm{CO_2} + 4\,\mathrm{H_2O}$. Chemistry software balances equations exactly this way.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter02/khu_gauss.html?preset=u&lang=en" title="Interactive: Gauss and Gauss–Jordan elimination" description="Forward elimination to echelon form, then on to reduced echelon form." height="680px" %}

## Exercises

**Exercise 1 (basic).** Solve by Gauss–Jordan: $x - 2y + z = 0$, $2y - 8z = 8$, $5x - 5z = 10$.

<details>
<summary>Answer</summary>

$(x, y, z) = (1, 0, -1)$.

</details>

**Exercise 2 (basic).** Which matrices are in echelon form, in reduced echelon form? $\begin{bmatrix} 1 & 0 & 2 \\ 0 & 0 & 1 \end{bmatrix}$, $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, $\begin{bmatrix} 1 & 3 & 0 \\ 0 & 0 & 1 \end{bmatrix}$.

<details>
<summary>Answer</summary>

The first is in echelon form but not reduced (the 2 sits above the pivot in column 3). The second is not in echelon form. The third is in reduced echelon form.

</details>

**Exercise 3 (applied).** Balance $a\,\mathrm{Al} + b\,\mathrm{O_2} \to c\,\mathrm{Al_2O_3}$.

<details>
<summary>Answer</summary>

Al: $a = 2c$; O: $2b = 3c$. With $c = 2$: $a = 4$, $b = 3$, i.e. $4\,\mathrm{Al} + 3\,\mathrm{O_2} \to 2\,\mathrm{Al_2O_3}$.

</details>

**Exercise 4 (applied).** Count exactly the multiplications and divisions in the elimination phase (without back substitution) for a general $3 \times 4$ augmented matrix, skipping nothing.

<details>
<summary>Answer</summary>

Column 1: 2 rows, each with 1 division for the multiplier and 3 multiplications: 8. Column 2: 1 row, 1 division and 2 multiplications: 3. Total 11.

</details>

**Exercise 5 (advanced / programming).** Write a Python function `rref(M)` using `fractions.Fraction` that brings a matrix to reduced echelon form. Test it on Example 1 and compare with `sympy.Matrix(...).rref()`.

<details>
<summary>Answer</summary>

The function scans the columns, finds a pivot row from the current row down, swaps, divides the row by the pivot, then clears that column in *every* other row. On Example 1 it must return a matrix with last column $(1, 2, 3)$ and pivot columns $(0, 1, 2)$, matching SymPy.

</details>

## Extra Practice: Gauss & Gauss–Jordan Elimination (10 Problems)

1. Solve $\begin{cases} x + y + z = 6 \\ 2x - y + z = 3 \\ x + 2y - z = 2 \end{cases}$ by Gaussian elimination.
2. Solve $\begin{cases} x + 2y - z = 1 \\ 2x + 4y - 2z = 3 \end{cases}$.
3. Find the general solution of $\begin{cases} x_1 + 2x_2 - x_3 + x_4 = 2 \\ 2x_1 + 4x_2 - x_3 + 3x_4 = 5 \end{cases}$.
4. Find the consistency condition on $(b_1, b_2, b_3)$ for $\begin{cases} x + 2y = b_1 \\ 2x + 4y = b_2 \\ 3x + 6y = b_3 \end{cases}$.
5. Solve the homogeneous system $x - 2y + 3z = 0, \; 2x - 4y + 6z = 0$.
6. Find $k$ so that $\begin{cases} x + ky = 1 \\ kx + y = 1 \end{cases}$ is inconsistent.
7. Find $k$ so that the system in Problem 6 has infinitely many solutions.
8. Solve the circuit equations $I_1 - I_2 - I_3 = 0$, $2I_1 + 4I_2 = 10$, $4I_2 - 3I_3 = 0$.
9. Count pivots and free variables in $\begin{pmatrix} 1 & 3 & 0 & 2 & 1 \\ 0 & 0 & 1 & -1 & 4 \\ 0 & 0 & 0 & 0 & 0 \end{pmatrix}$.
10. Why does a pivot in the augmented column $b$ imply no solution?

<details markdown="1">
<summary>Answers & Hints</summary>

1. $(1, 2, 3)$.
2. Inconsistent.
3. $(1 - 2x_2 - 2x_4, x_2, -1 + x_4, x_4)^T$.
4. $b_2 = 2b_1, b_3 = 3b_1$.
5. $y(2, 1, 0)^T + z(-3, 0, 1)^T$.
6. $k = -1$.
7. $k = 1$.
8. $(35/13, 15/13, 20/13)$.
9. $2$ pivots, $3$ free variables.
10. The equation reads $0 = 1$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Echelon form: pivots step down from left to right, zeros below the pivots. Reduced form: in addition pivots are 1 and each pivot column has a single nonzero entry.
- Gaussian elimination brings every matrix to echelon form; back substitution gives the solution.
- Gauss–Jordan gives the reduced echelon form, which is unique; the pivot positions do not depend on how we eliminate.
- Gaussian elimination for an $n \times n$ system costs about $n^3/3$ multiplications.
</div>
