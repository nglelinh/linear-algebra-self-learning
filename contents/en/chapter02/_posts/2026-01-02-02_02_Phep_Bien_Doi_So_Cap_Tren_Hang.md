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

- perform the three elementary row operations on an augmented matrix and record them with standard notation;
- prove that these operations do not change the solution set;
- know that each operation has an inverse of the same type.

</div>

## A motivating example

When solving $x + y = 5$, $2x - y = 1$ at school we usually do three things: swap two equations, multiply an equation by a nonzero number, add a multiple of one equation to another. For instance, subtracting twice the first equation from the second gives $-3y = -9$, so $y = 3$ and then $x = 2$.

Question: why does this neither lose solutions nor create new ones? This lesson answers that question, and from now on we work with the augmented matrix instead of copying the whole system.

## The three elementary operations

<div class="textbook-definition" markdown="1">
**Definition 1 (Elementary row operations).** On a matrix, the following three operations are the *elementary row operations*:

1. **Swap** rows $i$ and $j$, written $R_i \leftrightarrow R_j$.
2. **Scale** row $i$ by a number $c \ne 0$, written $R_i \to c R_i$.
3. **Add** to row $i$ a multiple $c$ of row $j$ ($j \ne i$), written $R_i \to R_i + c R_j$.

Two matrices are *row equivalent* if one can be turned into the other by a finite sequence of elementary row operations.
</div>

The condition $c \ne 0$ in operation 2 is essential. Multiplying an equation by 0 deletes it, and the solution set may grow.

<div class="textbook-lemma" markdown="1">
**Lemma 1 (Each operation has an inverse).** Each elementary row operation can be undone by an elementary row operation of the same type:

- $R_i \leftrightarrow R_j$ is its own inverse;
- $R_i \to c R_i$ is undone by $R_i \to \tfrac1c R_i$;
- $R_i \to R_i + c R_j$ is undone by $R_i \to R_i - c R_j$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The first two cases are clear. In the third case, $R_i \to R_i + cR_j$ leaves row $j$ unchanged, so subtracting $c$ times row $j$ (still the same) afterwards returns row $i$ to its original value.
</div>

## The solution set does not change

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If the augmented matrices $[A \mid b]$ and $[A' \mid b']$ are row equivalent, then the corresponding systems have the same solution set.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** It suffices to consider one operation. Let $S$ be the solution set of the old system and $S'$ that of the new one.

*$S \subseteq S'$.* Take $x \in S$. Each equation of the new system is an old equation (operation 1), or $c$ times an old equation (operation 2), or the sum of equation $i$ and $c$ times equation $j$ (operation 3). Since $x$ satisfies the old equations, it satisfies the new ones: for operation 3, if $r_i \cdot x = b_i$ and $r_j \cdot x = b_j$ then $(r_i + c r_j)\cdot x = b_i + c b_j$.

*$S' \subseteq S$.* By Lemma 1 the old system is obtained from the new one by an elementary operation. Apply the same argument in reverse.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Warning.** Theorem 1 is about operations on the **rows** of the augmented matrix. Column operations (for example swapping two columns) change the roles of the unknowns, so they do not preserve the solution set unless you record the renaming of unknowns.
</div>

## Examples

<div class="textbook-example" markdown="1">
**Example 1.** The opening system as an augmented matrix:

$$
\left[\begin{array}{rr|r} 1 & 1 & 5 \\ 2 & -1 & 1 \end{array}\right]
\xrightarrow{R_2 \to R_2 - 2R_1}
\left[\begin{array}{rr|r} 1 & 1 & 5 \\ 0 & -3 & -9 \end{array}\right]
\xrightarrow{R_2 \to -\frac13 R_2}
\left[\begin{array}{rr|r} 1 & 1 & 5 \\ 0 & 1 & 3 \end{array}\right]
\xrightarrow{R_1 \to R_1 - R_2}
\left[\begin{array}{rr|r} 1 & 0 & 2 \\ 0 & 1 & 3 \end{array}\right].
$$

The last matrix shows the solution $x = 2$, $y = 3$ directly. In the row picture, each step replaces two lines by two other lines *through the same point $(2, 3)$*; the final step gives the lines $x = 2$ and $y = 3$, parallel to the axes.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (a swap is needed).** The system $2y = 4$, $x + y = 3$ has coefficient 0 for $x$ in the first row. Swap first:

$$
\left[\begin{array}{rr|r} 0 & 2 & 4 \\ 1 & 1 & 3 \end{array}\right]
\xrightarrow{R_1 \leftrightarrow R_2}
\left[\begin{array}{rr|r} 1 & 1 & 3 \\ 0 & 2 & 4 \end{array}\right],
$$

then $y = 2$, $x = 1$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (an illegal step).** From $x + y = 2$, $x - y = 0$ (unique solution $(1, 1)$), "multiplying row 2 by 0" leaves only $x + y = 2$, which has infinitely many solutions such as $(2, 0)$. That is why operation 2 requires $c \ne 0$.
</div>

## Application: circuits and equation solvers

In an electric circuit, Kirchhoff's laws give one linear equation at each node and each loop. A real circuit has thousands of unknowns. Circuit simulators (such as SPICE) do not "solve cleverly"; they repeat the three elementary operations in a fixed order, which is Gaussian elimination from Lesson 2.3. Theorem 1 guarantees that after millions of operations the final answer is still a solution of the original circuit (ignoring rounding errors, see Lesson 2.6).

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter02/khu_gauss.html?preset=swap&lang=en" title="Interactive: Gaussian elimination step by step" description="Press ▶ to apply one elementary row operation at a time, with exact fractions." height="680px" %}

## Exercises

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
- Three elementary operations: swap two rows, scale a row by a nonzero number, add a multiple of one row to another.
- Each operation has an inverse of the same type.
- Row-equivalent augmented matrices give systems with the same solution set (Theorem 1).
</div>
