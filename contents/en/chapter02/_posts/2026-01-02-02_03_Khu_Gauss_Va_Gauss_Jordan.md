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

- recognise matrices in echelon form (REF) and reduced echelon form (RREF), and identify pivots and pivot columns;
- reduce any matrix to echelon form by Gaussian elimination and solve a system by back substitution;
- reduce a matrix to reduced echelon form by Gauss–Jordan elimination and read off the solution directly;
- estimate the $\approx n^3/3$ multiplication cost of Gaussian elimination.

</div>

## 1. Opening Problem

Consider the familiar $3 \times 3$ system:

$$
x + y + z = 6, \qquad 2x + 3y + z = 11, \qquad x - y + 2z = 5 .
$$

The natural strategy is to use the first equation to eliminate $x$ from the other two, and then use the updated second equation to eliminate $y$ from the third. The last equation then involves only $z$. Solving for $z$ and working back upwards gives $y$ and $x$.

This is the idea behind *Gaussian elimination*. Yet if we eliminate entries in an ad-hoc order, we risk undoing zeros created in earlier steps and looping endlessly.

**Question:** What target shape on the augmented matrix $[A \mid b]$ and what systematic order guarantee that elimination always terminates in finitely many steps for any system, and how fast does the computational cost grow when $n$ reaches thousands of unknowns?

## 2. Intuition and Exploration

To keep elimination systematic so that later steps never spoil earlier zeros, we aim for a **"staircase" of zeros** in the bottom-left region of the matrix:

1. **Row Echelon Form (REF):** The first nonzero entry in each nonzero row (the *pivot*) steps strictly down and to the right from one row to the next. Everything beneath the staircase is zero, and any all-zero rows sit at the bottom. Once in echelon form, the bottom equation has the fewest unknowns, so we solve from the bottom up (*back substitution*).
2. **Reduced Row Echelon Form (RREF):** Taking one step further—scaling each nonzero row so its pivot equals $1$, then clearing all entries *above* each pivot from right to left—leaves each pivot column with a single $1$ and zeros everywhere else. No back substitution is needed: the solution is read straight from the last column.

Remarkably, even if two people pick different row swaps or multipliers to reach an echelon form, continuing to **reduced echelon form** always leads both of them to the **exact same matrix**.

{% include interactive-frame.html path="interactives/chapter02/khu_gauss.html?preset=u&lang=en" title="Interactive: Gauss and Gauss–Jordan elimination" description="Forward elimination to echelon form, then on to reduced echelon form." height="680px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Echelon form).** A matrix is in (row) *echelon form* (REF) if:

1. all zero rows (if any) are at the bottom;
2. in each nonzero row, the first nonzero entry from the left (the *pivot*) lies in a column strictly to the right of the pivot of the row above.

A column containing a pivot is called a *pivot column*.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Reduced echelon form).** A matrix in echelon form is in *reduced echelon form* (RREF) if in addition:

3. every pivot equals $1$;
4. in each pivot column, all other entries (both above and below the pivot) are $0$.
</div>

For example, the first matrix below is in echelon form (pivots $2, 3, 4$) while the second is in reduced echelon form:

$$
\begin{bmatrix} 2 & 1 & -1 & 8 \\ 0 & 3 & 5 & 1 \\ 0 & 0 & 0 & 4 \end{bmatrix}, \qquad
\begin{bmatrix} 1 & 0 & -2 & -3 \\ 0 & 1 & 1 & 4 \\ 0 & 0 & 0 & 0 \end{bmatrix}.
$$

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Existence of echelon form — Gaussian elimination).** Every matrix is row equivalent to a matrix in echelon form.
</div>

<div class="textbook-proof" markdown="1">
**Proof (which is the algorithm).** We use induction on the number of rows $m$. If the matrix is all zeros, it is already in echelon form. Otherwise:

1. Find the leftmost nonzero column. Pick a row with a nonzero entry in that column and swap it to the top. This entry in the top row is the pivot $p$.
2. For each row $i$ below with entry $a$ in the pivot column, perform $R_i \to R_i - \tfrac{a}{p} R_1$. Afterwards every entry below $p$ in the pivot column is $0$.
3. Set the top row aside and apply the induction hypothesis to the submatrix of the remaining $m - 1$ rows. Row operations on this submatrix never touch the top row and cannot destroy the zeros created in the pivot column, since all rows of the submatrix already have $0$ there.

Reattaching the top row to the reduced submatrix yields an echelon form: the pivots of all lower rows lie strictly to the right of $p$.
</div>

Once $[A \mid b]$ is in echelon form, solving from the last nonzero equation upwards is *back substitution*. *Gauss–Jordan elimination* continues from echelon form: divide each nonzero row by its pivot to make every pivot $1$, then eliminate entries *above* each pivot from right to left to reach reduced echelon form.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Uniqueness of the reduced echelon form).** Every matrix is row equivalent to a unique matrix in reduced echelon form.
</div>

We accept this theorem without full proof. (Idea: two row-equivalent reduced matrices share the same solution set for the homogeneous system $[A \mid 0]$, and from that set one can uniquely reconstruct the pivot positions and non-pivot entries.) A major consequence is that the locations of the pivot columns depend only on the original matrix, never on the elimination sequence. Their count will be the *rank* in Lesson 2.4. By contrast, echelon form (before reduction) is *not* unique: multiplying any row by $2$ still gives a valid echelon form.

### Operation count

For an $n \times n$ system, eliminating the first column updates $n - 1$ rows of roughly $n$ entries each, costing about $n^2$ multiplications. The second column takes about $(n-1)^2$, and so on. In total, forward elimination uses

$$
n^2 + (n-1)^2 + \cdots + 1^2 = \frac{n(n+1)(2n+1)}{6} \approx \frac{n^3}{3}
$$

multiplications (and roughly as many additions), while back substitution needs only about $n^2/2$ operations. For $n = 1000$, Gaussian elimination requires roughly $3.3 \times 10^8$ multiplications, which a modern laptop finishes in under a second. Doubling $n$ multiplies the runtime by roughly $2^3 = 8$.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Gaussian elimination and back substitution).** Solve the opening system $x + y + z = 6$, $2x + 3y + z = 11$, $x - y + 2z = 5$:

$$
\left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 2 & 3 & 1 & 11 \\ 1 & -1 & 2 & 5 \end{array}\right]
\xrightarrow[R_3 \to R_3 - R_1]{R_2 \to R_2 - 2R_1}
\left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 0 & 1 & -1 & -1 \\ 0 & -2 & 1 & -1 \end{array}\right]
\xrightarrow{R_3 \to R_3 + 2R_2}
\left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 0 & 1 & -1 & -1 \\ 0 & 0 & -1 & -3 \end{array}\right].
$$

Back substitution: $-z = -3 \implies z = 3$; then $y - z = -1 \implies y = 2$; finally $x + y + z = 6 \implies x = 1$. Solution: $(1, 2, 3)$. Geometrically, each step replaces the three planes by three other planes still passing through $(1, 2, 3)$, until the last plane $z = 3$ is horizontal and the second plane $y - z = -1$ is parallel to the $x$-axis.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Continuing with Gauss–Jordan).** Starting from the echelon form in Example 1, perform $R_3 \to -R_3$ to get $(0, 0, 1 \mid 3)$, then clear upwards from right to left:

$$
\left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 0 & 1 & -1 & -1 \\ 0 & 0 & 1 & 3 \end{array}\right]
\xrightarrow[R_1 \to R_1 - R_3]{R_2 \to R_2 + R_3}
\left[\begin{array}{rrr|r} 1 & 1 & 0 & 3 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 3 \end{array}\right]
\xrightarrow{R_1 \to R_1 - R_2}
\left[\begin{array}{rrr|r} 1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 3 \end{array}\right].
$$

The last column gives the solution $(1, 2, 3)$ directly.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Pivot different from 1).** Solve $2x + y - z = 8$, $-3x - y + 2z = -11$, $-2x + y + 2z = -3$ using the first pivot $2$:

$$
\left[\begin{array}{rrr|r} 2 & 1 & -1 & 8 \\ -3 & -1 & 2 & -11 \\ -2 & 1 & 2 & -3 \end{array}\right]
\xrightarrow[R_3 \to R_3 + R_1]{R_2 \to R_2 + \frac32 R_1}
\left[\begin{array}{rrr|r} 2 & 1 & -1 & 8 \\ 0 & \tfrac12 & \tfrac12 & 1 \\ 0 & 2 & 1 & 5 \end{array}\right]
\xrightarrow{R_3 \to R_3 - 4R_2}
\left[\begin{array}{rrr|r} 2 & 1 & -1 & 8 \\ 0 & \tfrac12 & \tfrac12 & 1 \\ 0 & 0 & -1 & 1 \end{array}\right].
$$

Back substitution: $z = -1$; $\tfrac12 y - \tfrac12 = 1 \implies y = 3$; $2x + 3 + 1 = 8 \implies x = 2$. Solution: $(2, 3, -1)$.
</div>

## 5. Applications

**Balancing chemical equations.** Balance the combustion of propane: $a\,\mathrm{C_3H_8} + b\,\mathrm{O_2} \to c\,\mathrm{CO_2} + d\,\mathrm{H_2O}$. Counting atoms of each element on both sides yields a homogeneous linear system of 3 equations in 4 unknowns $(a, b, c, d)$:

$$
\text{C: } 3a - c = 0, \qquad \text{H: } 8a - 2d = 0, \qquad \text{O: } 2b - 2c - d = 0 .
$$

Reducing to RREF with $d$ free gives $a = \tfrac14 d$, $b = \tfrac54 d$, $c = \tfrac34 d$. Choosing $d = 4$ for the smallest positive integers yields $\mathrm{C_3H_8} + 5\,\mathrm{O_2} \to 3\,\mathrm{CO_2} + 4\,\mathrm{H_2O}$. Chemical software balances complex reactions using this exact procedure.

## 6. Exercises and Extensions

### Tier 1: Basic — Recognition & Direct Computation

**Problem 1.1.** Which of the following matrices are in echelon form (REF), which are in reduced echelon form (RREF), and which are neither? Identify all pivots.
$$
M_1 = \begin{bmatrix} 1 & 2 & 0 & 5 \\ 0 & 0 & 1 & -1 \\ 0 & 0 & 0 & 0 \end{bmatrix}, \quad
M_2 = \begin{bmatrix} 1 & 0 & 3 \\ 0 & 2 & 4 \\ 0 & 0 & 1 \end{bmatrix}, \quad
M_3 = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 0 & 0 \\ 0 & 1 & 3 \end{bmatrix}.
$$

<details markdown="1">
<summary>Answer & Hint</summary>

- $M_1$: Reduced echelon form (RREF); pivots are $1$ in columns $1$ and $3$, and all other entries in those columns are $0$.
- $M_2$: Echelon form (REF) but not reduced (row 2 pivot is $2 \ne 1$, and nonzero entries $3, 4$ sit above the pivot in column 3).
- $M_3$: Neither (a zero row lies above a nonzero row).

</details>

**Problem 1.2.** Reduce $\left[\begin{array}{rr|r} 2 & 4 & 10 \\ 1 & -1 & 2 \end{array}\right]$ to echelon form and solve by back substitution.

<details markdown="1">
<summary>Answer & Hint</summary>

Swap $R_1 \leftrightarrow R_2$ first to avoid fractions:

$$
\left[\begin{array}{rr|r} 1 & -1 & 2 \\ 2 & 4 & 10 \end{array}\right] \xrightarrow{R_2 \to R_2 - 2R_1} \left[\begin{array}{rr|r} 1 & -1 & 2 \\ 0 & 6 & 6 \end{array}\right].
$$

Back substitution: $6y = 6 \implies y = 1$, $x - 1 = 2 \implies x = 3$.

</details>

### Tier 2: Conceptual — Connecting Ideas

**Problem 2.1.** Let $A = \begin{bmatrix} 1 & 2 & 3 \\ 2 & 5 & 8 \end{bmatrix}$. Find two *distinct* matrices in echelon form (REF) that are both row equivalent to $A$, and verify that both reduce to the *same* RREF.

<details markdown="1">
<summary>Answer & Hint</summary>

- Way 1: $R_2 \to R_2 - 2R_1$ gives $U_1 = \begin{bmatrix} 1 & 2 & 3 \\ 0 & 1 & 2 \end{bmatrix}$.
- Way 2: Scaling row 2 by $3$ gives $U_2 = \begin{bmatrix} 1 & 2 & 3 \\ 0 & 3 & 6 \end{bmatrix}$.
Both $U_1$ and $U_2$ reduce to the unique RREF $\begin{bmatrix} 1 & 0 & -1 \\ 0 & 1 & 2 \end{bmatrix}$.

</details>

**Problem 2.2.** A server takes $0.2\text{ seconds}$ to solve a $1000 \times 1000$ system by Gaussian elimination. Estimate how long it will take to solve a $3000 \times 3000$ system with the same algorithm.

<details markdown="1">
<summary>Answer & Hint</summary>

Because the operation count scales as $\tfrac13 n^3$, tripling $n$ multiplies the cost by roughly $3^3 = 27$. The estimated runtime is $0.2 \times 27 = 5.4\text{ seconds}$.

</details>

### Tier 3: Applied — Problem Solving & Analysis

**Problem 3.1.** Solve by Gauss–Jordan elimination:
$$
\begin{cases}
x_1 + 2x_2 - x_3 = 3, \\
2x_1 + 5x_2 + x_3 = 10, \\
x_1 + 3x_2 + 2x_3 = 7.
\end{cases}
$$

<details markdown="1">
<summary>Answer & Hint</summary>

Forward elimination:

$$
\left[\begin{array}{rrr|r} 1 & 2 & -1 & 3 \\ 2 & 5 & 1 & 10 \\ 1 & 3 & 2 & 7 \end{array}\right] \xrightarrow[R_3 \to R_3 - R_1]{R_2 \to R_2 - 2R_1} \left[\begin{array}{rrr|r} 1 & 2 & -1 & 3 \\ 0 & 1 & 3 & 4 \\ 0 & 1 & 3 & 4 \end{array}\right] \xrightarrow{R_3 \to R_3 - R_2} \left[\begin{array}{rrr|r} 1 & 2 & -1 & 3 \\ 0 & 1 & 3 & 4 \\ 0 & 0 & 0 & 0 \end{array}\right].
$$

Backward phase ($R_1 \to R_1 - 2R_2$):

$$
\left[\begin{array}{rrr|r} 1 & 0 & -7 & -5 \\ 0 & 1 & 3 & 4 \\ 0 & 0 & 0 & 0 \end{array}\right].
$$

General solution: $x_3 = t$, $x_2 = 4 - 3t$, $x_1 = -5 + 7t$ ($t \in \mathbb{R}$).

</details>

**Problem 3.2.** Balance $a\,\mathrm{FeS_2} + b\,\mathrm{O_2} \to c\,\mathrm{Fe_2O_3} + d\,\mathrm{SO_2}$ by setting up a linear system and using Gaussian elimination.

<details markdown="1">
<summary>Answer & Hint</summary>

Element balance: Fe: $a = 2c$; S: $2a = d$; O: $2b = 3c + 2d$.
Setting $c = t$ gives $a = 2t$, $d = 4t$, and $2b = 3t + 8t = 11t \implies b = \tfrac{11}{2}t$. Choosing $t = 2$ gives $(a, b, c, d) = (4, 11, 2, 8)$:
$4\,\mathrm{FeS_2} + 11\,\mathrm{O_2} \to 2\,\mathrm{Fe_2O_3} + 8\,\mathrm{SO_2}$.

</details>

### Tier 4: Analytical & Proof — Rigorous Reasoning

**Problem 4.1.** Prove that in the *back substitution* phase for an $n \times n$ system already in echelon form (with $n$ nonzero pivots on the main diagonal), the total number of multiplications/divisions is $\frac{n(n+1)}{2} \approx \frac{n^2}{2}$ and the total number of subtractions is $\frac{n(n-1)}{2} \approx \frac{n^2}{2}$.

<details markdown="1">
<summary>Answer & Hint</summary>

In row $n$, we perform $1$ division ($x_n = b_n / u_{nn}$). In row $n - 1$, we perform $1$ multiplication, $1$ subtraction, and $1$ division. In general, at row $i$ ($i = n, n-1, \dots, 1$), $n - i$ unknowns are already known, requiring $n - i$ multiplications, $n - i$ subtractions, and $1$ division. Summing over $k = n - i$ from $0$ to $n - 1$ gives $\sum_{k=0}^{n-1}(k + 1) = \frac{n(n+1)}{2}$ multiplications/divisions and $\sum_{k=0}^{n-1} k = \frac{n(n-1)}{2}$ subtractions.

</details>

### Tier 5: Extension & Programming — Open Challenge

**Problem 5.1.** Write a Python function `gauss_solve_count(A, b)` that implements Gaussian elimination and back substitution on NumPy arrays while counting the exact number of scalar multiplications and divisions executed for $n \in \{10, 50, 100, 200\}$. Plot the operation count (or runtime) on a log-log scale against $n$ to verify that the slope is close to $3$ (confirming $O(n^3)$ scaling).

**Additional Practice.**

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

### Extra Practice: Gauss & Gauss–Jordan Elimination (10 Problems)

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
- Echelon form (REF): pivots step down from left to right, zeros below each pivot. Reduced echelon form (RREF): in addition, pivots are $1$ and each pivot column has a single nonzero entry.
- Gaussian elimination brings every matrix to echelon form; back substitution yields the solution.
- Gauss–Jordan gives the reduced echelon form, which is unique for each matrix; pivot positions do not depend on the elimination path.
- Gaussian elimination for an $n \times n$ system costs about $n^3/3$ multiplications (plus $n^2/2$ in back substitution).
</div>
