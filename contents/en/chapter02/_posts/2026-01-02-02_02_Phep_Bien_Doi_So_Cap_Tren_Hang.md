---
layout: post
title: "Elementary row operations"
chapter: '02'
order: 2
lang: en
categories:
- chapter02
lesson_type: required
excerpt: "The three elementary row operations, why they do not change the solution set, and row-equivalent matrices."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- perform the three elementary row operations on an augmented matrix $[A \mid b]$ and record them with standard notation;
- prove that elementary row operations preserve the solution set of a linear system;
- find the inverse operation for a single row operation or a sequence of row operations;
- distinguish valid row operations from operations that alter the solution set (such as scaling by 0 or swapping columns).

</div>

## 1. Opening Problem

When solving $x + y = 5$, $2x - y = 1$ in school algebra we routinely use three moves: swapping two equations, multiplying an equation by a nonzero number, and adding a multiple of one equation to another. For instance, subtracting twice the first equation from the second gives $-3y = -9$, so $y = 3$ and $x = 2$.

Yet if we carelessly multiply an equation by 0, or update two rows *simultaneously* using the old rows, the resulting system can suddenly acquire infinitely many spurious solutions.

**Question:** Why do these three elementary moves always preserve the exact solution set—neither losing solutions nor introducing new ones—and how do we carry them out directly on the augmented matrix $[A \mid b]$?

## 2. Intuition and Exploration

In the row picture from Lesson 2.1, each row of the augmented matrix $[A \mid b]$ represents a line (in $\mathbb{R}^2$) or a plane (in $\mathbb{R}^3$). Performing a row operation replaces the old lines with new lines that *still pass through the exact same intersection*:

- **Swapping two rows ($R_i \leftrightarrow R_j$):** Only changes the order in which equations are listed; none of the lines move.
- **Scaling a row by $c \ne 0$ ($R_i \to c R_i$):** The scaled equation defines the exact same line or plane. The condition $c \ne 0$ is mandatory: scaling by $0$ turns a line into $0 = 0$ (the entire plane), enlarging the solution set.
- **Adding a multiple of one row to another ($R_i \to R_i + c R_j$):** Geometrically, the new line pivots around the intersection point of the two original lines. After a few steps, the lines become $x = 2$ and $y = 3$, parallel to the coordinate axes, so the solution is immediately visible.

The key reason the solution set never changes is **reversibility**: every elementary row operation can be undone by another elementary row operation, so no information is ever lost.

{% include interactive-frame.html path="interactives/chapter02/khu_gauss.html?preset=swap&lang=en" title="Interactive: Gaussian elimination step by step" description="Press ▶ to apply one elementary row operation at a time, with exact fractions." height="680px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Elementary row operations).** On a matrix, the following three operations are the *elementary row operations*:

1. **Swap** rows $i$ and $j$, written $R_i \leftrightarrow R_j$.
2. **Scale** row $i$ by a nonzero number $c \ne 0$, written $R_i \to c R_i$.
3. **Add** to row $i$ a multiple $c$ of row $j$ ($j \ne i$), written $R_i \to R_i + c R_j$.

Two matrices of the same size are *row equivalent* (written $A \sim B$) if one can be turned into the other by a finite sequence of elementary row operations.
</div>

<div class="textbook-lemma" markdown="1">
**Lemma 1 (Each operation has an inverse).** Each elementary row operation can be undone by an elementary row operation of the same type:

- $R_i \leftrightarrow R_j$ is its own inverse ($R_i \leftrightarrow R_j$);
- $R_i \to c R_i$ ($c \ne 0$) is undone by $R_i \to \tfrac1c R_i$;
- $R_i \to R_i + c R_j$ ($j \ne i$) is undone by $R_i \to R_i - c R_j$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The first two cases are immediate. In the third case, $R_i \to R_i + cR_j$ leaves row $j$ unchanged, so subtracting $c$ times row $j$ (still unchanged) afterwards returns row $i$ to its original entries.
</div>

Using Lemma 1, we obtain the fundamental theorem guaranteeing that row-reducing an augmented matrix $[A \mid b]$ never alters the solution set.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Invariance of the solution set).** If two augmented matrices $[A \mid b]$ and $[A' \mid b']$ are row equivalent, then the corresponding linear systems have the same solution set.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** By induction on the number of operations, it suffices to consider a single elementary row operation. Let $S$ be the solution set of the old system $[A \mid b]$ and $S'$ be that of the new system $[A' \mid b']$.

- *Show $S \subseteq S'$:* Take any $x \in S$. Each equation of the new system is an old equation (operation 1), or $c$ times an old equation (operation 2), or the sum of equation $i$ and $c$ times equation $j$ (operation 3). Since $x$ satisfies every old equation, it satisfies every new one: for instance, under operation 3, if $r_i \cdot x = b_i$ and $r_j \cdot x = b_j$ then $(r_i + c r_j)\cdot x = b_i + c b_j$. Hence $x \in S'$.
- *Show $S' \subseteq S$:* By Lemma 1, the old system $[A \mid b]$ is obtained from $[A' \mid b']$ by a single elementary row operation. Applying the same argument in reverse shows that every $x \in S'$ lies in $S$.

Thus $S = S'$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Warning.** Theorem 1 applies only to operations on the **rows** of the augmented matrix. Column operations (such as swapping two columns of $A$) permute the roles of the unknowns $x_i$ and $x_j$, so they do not preserve the solution set unless you record the renaming; swapping the right-hand side column $b$ with a column of $A$ alters the system completely.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Solving via the augmented matrix).** The opening system $x + y = 5$, $2x - y = 1$ as an augmented matrix:

$$
\left[\begin{array}{rr|r} 1 & 1 & 5 \\ 2 & -1 & 1 \end{array}\right]
\xrightarrow{R_2 \to R_2 - 2R_1}
\left[\begin{array}{rr|r} 1 & 1 & 5 \\ 0 & -3 & -9 \end{array}\right]
\xrightarrow{R_2 \to -\frac13 R_2}
\left[\begin{array}{rr|r} 1 & 1 & 5 \\ 0 & 1 & 3 \end{array}\right]
\xrightarrow{R_1 \to R_1 - R_2}
\left[\begin{array}{rr|r} 1 & 0 & 2 \\ 0 & 1 & 3 \end{array}\right].
$$

The final matrix gives $x = 2$, $y = 3$ directly. In the row picture, each step replaces two lines by two other lines *through the same point $(2, 3)$*; the final step produces the lines $x = 2$ and $y = 3$, parallel to the axes.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (When a row swap is needed).** The system $2y = 4$, $x + y = 3$ has coefficient 0 for $x$ in the first row. Swap rows first to bring a nonzero coefficient to the top:

$$
\left[\begin{array}{rr|r} 0 & 2 & 4 \\ 1 & 1 & 3 \end{array}\right]
\xrightarrow{R_1 \leftrightarrow R_2}
\left[\begin{array}{rr|r} 1 & 1 & 3 \\ 0 & 2 & 4 \end{array}\right]
\xrightarrow{R_2 \to \frac12 R_2}
\left[\begin{array}{rr|r} 1 & 1 & 3 \\ 0 & 1 & 2 \end{array}\right]
\xrightarrow{R_1 \to R_1 - R_2}
\left[\begin{array}{rr|r} 1 & 0 & 1 \\ 0 & 1 & 2 \end{array}\right],
$$

giving the unique solution $x = 1$, $y = 2$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (An illegal operation).** Starting from $x + y = 2$, $x - y = 0$ (unique solution $(1, 1)$), "multiplying row 2 by 0" leaves only $x + y = 2$ and $0 = 0$, which has infinitely many solutions such as $(2, 0)$ and $(0, 2)$. That is why operation 2 requires $c \ne 0$.
</div>

## 5. Applications

**Electric circuits and equation solvers.** In electrical engineering, Kirchhoff's current and voltage laws produce one linear equation at each node and each loop. A real integrated circuit can involve thousands or millions of unknowns (node voltages). Circuit simulators such as SPICE do not look for ad-hoc shortcuts; they apply the three elementary row operations in a systematic order—Gaussian elimination from Lesson 2.3. Theorem 1 guarantees that even after millions of steps, the final answer still solves the original circuit equations (up to rounding errors, see Lesson 2.6).

## 6. Exercises and Extensions

### Tier 1: Basic — Recognition & Direct Computation

**Problem 1.1.** Starting from $\left[\begin{array}{rr|r} 1 & -2 & 3 \\ 2 & 1 & 11 \end{array}\right]$, apply $R_2 \to R_2 - 2R_1$, then $R_2 \to \tfrac15 R_2$, then $R_1 \to R_1 + 2R_2$, and read off the solution.

<details markdown="1">
<summary>Answer & Hint</summary>

- $R_2 \to R_2 - 2R_1$: $\left[\begin{array}{rr|r} 1 & -2 & 3 \\ 0 & 5 & 5 \end{array}\right]$.
- $R_2 \to \tfrac15 R_2$: $\left[\begin{array}{rr|r} 1 & -2 & 3 \\ 0 & 1 & 1 \end{array}\right]$.
- $R_1 \to R_1 + 2R_2$: $\left[\begin{array}{rr|r} 1 & 0 & 5 \\ 0 & 1 & 1 \end{array}\right]$.
The solution is $(x_1, x_2) = (5, 1)$.

</details>

**Problem 1.2.** Write the inverse of each elementary row operation: (a) $R_1 \leftrightarrow R_3$; (b) $R_2 \to -4 R_2$; (c) $R_3 \to R_3 + \tfrac32 R_1$.

<details markdown="1">
<summary>Answer & Hint</summary>

(a) $R_1 \leftrightarrow R_3$; (b) $R_2 \to -\tfrac14 R_2$; (c) $R_3 \to R_3 - \tfrac32 R_1$.

</details>

### Tier 2: Conceptual — Connecting Ideas

**Problem 2.1.** A student applies the sequence: step 1 is $R_2 \to R_2 - 2R_1$, step 2 is $R_1 \to 3R_1$, step 3 is $R_1 \leftrightarrow R_2$. Write the inverse sequence that restores the original matrix (pay attention to the order).

<details markdown="1">
<summary>Answer & Hint</summary>

Undo in reverse order from last to first:
1. $R_1 \leftrightarrow R_2$;
2. $R_1 \to \tfrac13 R_1$;
3. $R_2 \to R_2 + 2R_1$.

</details>

**Problem 2.2.** Explain briefly: if you swap two columns of the coefficient matrix $A$ in $[A \mid b]$, does the solution set remain unchanged? If not, how does it change?

<details markdown="1">
<summary>Answer & Hint</summary>

No, it does not stay the same. Swapping columns $j$ and $k$ of $A$ swaps the roles of the unknowns $x_j$ and $x_k$. Every solution $(x_1, \dots, x_j, \dots, x_k, \dots, x_n)$ of the old system becomes $(x_1, \dots, x_k, \dots, x_j, \dots, x_n)$ in the new system.

</details>

### Tier 3: Applied — Problem Solving & Analysis

**Problem 3.1.** Using only elementary row operations on the augmented matrix, solve:
$$
\begin{cases}
x + 2y - z = 3, \\
2x + 5y + z = 11, \\
-x - y + 4z = 3.
\end{cases}
$$

<details markdown="1">
<summary>Answer & Hint</summary>

Augmented matrix $\left[\begin{array}{rrr|r} 1 & 2 & -1 & 3 \\ 2 & 5 & 1 & 11 \\ -1 & -1 & 4 & 3 \end{array}\right]$.
- $R_2 \to R_2 - 2R_1$ and $R_3 \to R_3 + R_1$: $\left[\begin{array}{rrr|r} 1 & 2 & -1 & 3 \\ 0 & 1 & 3 & 5 \\ 0 & 1 & 3 & 6 \end{array}\right]$.
- $R_3 \to R_3 - R_2$: row 3 becomes $(0, 0, 0 \mid 1)$, i.e. $0 = 1$. The system is **inconsistent** (no solution).

</details>

**Problem 3.2.** For which values of $k$ are $\begin{bmatrix} 1 & 3 \\ 2 & k \end{bmatrix}$ and $\begin{bmatrix} 1 & 3 \\ 0 & 1 \end{bmatrix}$ row equivalent?

<details markdown="1">
<summary>Answer & Hint</summary>

Applying $R_2 \to R_2 - 2R_1$ to the first matrix gives $\begin{bmatrix} 1 & 3 \\ 0 & k - 6 \end{bmatrix}$.
- If $k \ne 6$: scaling row 2 by $\frac{1}{k - 6}$ yields $\begin{bmatrix} 1 & 3 \\ 0 & 1 \end{bmatrix}$, so they are row equivalent.
- If $k = 6$: row 2 is all zeros, and no sequence of row operations can turn a zero row into $(0, 1)$, so they are not row equivalent.
Thus the condition is $k \ne 6$.

</details>

### Tier 4: Analytical & Proof — Rigorous Reasoning

**Problem 4.1.** Suppose two matrices $A$ and $B$ are row equivalent and $A$ has a zero row. Must $B$ also have a zero row? Prove or give a counterexample.

<details markdown="1">
<summary>Answer & Hint</summary>

**Not necessarily!** Adding a nonzero row to a zero row removes the zero row: for example, $\begin{bmatrix} 1 & 2 \\ 0 & 0 \end{bmatrix} \xrightarrow{R_2 \to R_2 + R_1} \begin{bmatrix} 1 & 2 \\ 1 & 2 \end{bmatrix}$, where $B$ has no zero row. However, as we will see in Lesson 2.4, row-equivalent matrices always have the same *rank*, so $B$ can always be row-reduced back to a matrix with a zero row.

</details>

### Tier 5: Extension & Programming — Open Challenge

**Problem 5.1.** Write three small Python functions `swap_rows(M, i, j)`, `scale_row(M, i, c)` (checking `c != 0`), and `add_row_multiple(M, i, j, c)` using `fractions.Fraction` (or `numpy.ndarray`) that return updated copies without mutating the input matrix. Test them on Problem 1.1 and write a check that applying the inverse operations in reverse order recovers the original matrix exactly.

**Additional Practice.**

**Exercise 1 (basic).** Apply $R_2 \to R_2 - 3R_1$ and then $R_1 \leftrightarrow R_2$ to $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$.

<details>
<summary>Answer</summary>

After step one: $\begin{bmatrix} 1 & 2 \\ 0 & -2 \end{bmatrix}$. After step two: $\begin{bmatrix} 0 & -2 \\ 1 & 2 \end{bmatrix}$.

</details>

**Exercise 2 (basic).** Give the inverse of the sequence in Exercise 1 (in the right order).

<details>
<summary>Answer</summary>

Undo from the end: $R_1 \leftrightarrow R_2$, then $R_2 \to R_2 + 3R_1$.

</details>

**Exercise 3 (applied).** Solve $x + 2y = 4$, $3x + 5y = 7$ using only operations on the augmented matrix, recording each step.

<details>
<summary>Answer</summary>

$R_2 \to R_2 - 3R_1$: row two becomes $(0, -1 \mid -5)$; $R_2 \to -R_2$: $(0, 1 \mid 5)$; $R_1 \to R_1 - 2R_2$: $(1, 0 \mid -6)$. Solution $x = -6$, $y = 5$.

</details>

**Exercise 4 (applied).** Does the step "$R_1 \to R_1 + R_2$ and simultaneously $R_2 \to R_2 + R_1$" (both using the old rows) preserve the solution set? Try it on $x + y = 1$, $-x - y = -1$.

<details>
<summary>Answer</summary>

Not necessarily. In the example both new rows are $0 = 0$, and the solution set grows from a line to the whole plane. This is not a sequence of elementary operations, because the second step would have to use the *updated* row 1.

</details>

**Exercise 5 (advanced).** Show that the swap $R_1 \leftrightarrow R_2$ can be done with operations of types 2 and 3. (Hint: $R_1 \to R_1 + R_2$, $R_2 \to R_2 - R_1$, ...)

<details>
<summary>Answer</summary>

With rows $u, v$: $R_1 \to R_1 + R_2$ gives $(u + v, v)$; $R_2 \to R_2 - R_1$ gives $(u + v, -u)$; $R_1 \to R_1 + R_2$ gives $(v, -u)$; $R_2 \to -R_2$ gives $(v, u)$.

</details>

**Exercise 6 (basic).** Given $\begin{bmatrix} 2 & 4 & -2 \\ 1 & 3 & 5 \end{bmatrix}$, perform $R_1 \to \tfrac12 R_1$ followed by $R_2 \to R_2 - R_1$.

<details markdown="1">
<summary>Answer & Hint</summary>

After $R_1 \to \tfrac12 R_1$: $\begin{bmatrix} 1 & 2 & -1 \\ 1 & 3 & 5 \end{bmatrix}$.
After $R_2 \to R_2 - R_1$: $\begin{bmatrix} 1 & 2 & -1 \\ 0 & 1 & 6 \end{bmatrix}$.

</details>

**Exercise 7 (basic).** Find the elementary row operation turning $A = \begin{bmatrix} 1 & 3 \\ 4 & 10 \end{bmatrix}$ into $B = \begin{bmatrix} 1 & 3 \\ 0 & -2 \end{bmatrix}$, and the inverse operation turning $B$ back into $A$.

<details markdown="1">
<summary>Answer & Hint</summary>

- $A \to B$: $R_2 \to R_2 - 4R_1$.
- $B \to A$: $R_2 \to R_2 + 4R_1$.

</details>

**Exercise 8 (applied).** Are $\begin{bmatrix} 1 & 2 & 3 \\ 2 & 5 & 7 \end{bmatrix}$ and $\begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \end{bmatrix}$ row equivalent? Prove your answer.

<details markdown="1">
<summary>Answer & Hint</summary>

Yes. Starting from the first matrix, $R_2 \to R_2 - 2R_1$ gives $\begin{bmatrix} 1 & 2 & 3 \\ 0 & 1 & 1 \end{bmatrix}$, and $R_1 \to R_1 - 2R_2$ gives $\begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \end{bmatrix}$.

</details>

**Exercise 9 (applied).** Explain why $R_2 \to 0 \cdot R_2$ is **not** an elementary row operation. Give an example where allowing it changes the solution set of a system.

<details markdown="1">
<summary>Answer & Hint</summary>

Scaling requires a nonzero constant $c \ne 0$ so the operation is reversible. Multiplying by $0$ destroys the second equation. For example, $x = 1, y = 2$ has unique solution $(1, 2)$, whereas $x = 1, 0 = 0$ has infinitely many solutions $(1, t)$.

</details>

**Exercise 10 (applied).** Use elementary row operations to solve:
$$\begin{cases} x + y + z = 6, \\ 2y + 5z = -4, \\ 2x + 5y - z = 27. \end{cases}$$

<details markdown="1">
<summary>Answer & Hint</summary>

Augmented matrix $\left[\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & 2 & 5 & -4 \\ 2 & 5 & -1 & 27 \end{array}\right]$.
- $R_3 \to R_3 - 2R_1$: $\left[\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & 2 & 5 & -4 \\ 0 & 3 & -3 & 15 \end{array}\right]$.
- $R_3 \to \tfrac13 R_3$ then $R_2 \leftrightarrow R_3$: $\left[\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & 1 & -1 & 5 \\ 0 & 2 & 5 & -4 \end{array}\right]$.
- $R_3 \to R_3 - 2R_2$: $\left[\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & 1 & -1 & 5 \\ 0 & 0 & 7 & -14 \end{array}\right]$.
Back-substitution gives $z = -2$, $y = 3$, $x = 5$. Solution: $(5, 3, -2)$.

</details>

**Exercise 11 (advanced).** Prove that row equivalence ($A \sim B$ if $A$ can be transformed into $B$ by finitely many elementary row operations) is an equivalence relation on $m \times n$ matrices.

<details markdown="1">
<summary>Answer & Hint</summary>

- **Reflexive:** $A \sim A$ via $0$ operations (or $R_1 \to 1 \cdot R_1$).
- **Symmetric:** Every elementary row operation has an inverse that is also an elementary row operation; reversing the sequence and inverting each step turns $B$ back into $A$.
- **Transitive:** Concatenating a sequence from $A$ to $B$ with one from $B$ to $C$ gives a sequence from $A$ to $C$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Three elementary row operations: swap two rows ($R_i \leftrightarrow R_j$), scale a row by a nonzero number ($R_i \to c R_i$, $c \ne 0$), and add a multiple of one row to another ($R_i \to R_i + c R_j$).
- Each operation has an inverse of the same type.
- Row-equivalent augmented matrices yield systems with the same solution set (Theorem 1).
- Scaling by $0$, updating rows simultaneously with old values, or performing column operations do not preserve the solution set in the same way.
</div>
