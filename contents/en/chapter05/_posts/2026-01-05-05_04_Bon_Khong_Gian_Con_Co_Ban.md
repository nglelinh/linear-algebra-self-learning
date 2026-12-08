---
layout: post
title: "The four fundamental subspaces"
chapter: '05'
order: 4
lang: en
categories:
- chapter05
lesson_type: required
excerpt: "Column space, row space, null space and left null space of a matrix: how to find their bases and dimensions, and what each one means."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- define the column space, row space, null space and the null space of $A^T$;
- find bases of all four spaces from the echelon form of $A$;
- explain why $\dim \operatorname{Col} A = \dim \operatorname{Row} A$;
- use the left null space to write the solvability condition for $Ax = b$.

</div>

## A motivating example

Let

$$
A = \begin{bmatrix} 1 & 2 & 0 & 1 \\ 2 & 4 & 1 & 3 \\ 3 & 6 & 1 & 4 \end{bmatrix} .
$$

For which right-hand sides $b$ does $Ax = b$ have a solution? $Ax$ is a combination of the columns of $A$ (Lesson 3.2), so the question is whether $b$ lies in the span of the columns. Notice that row 3 is row 1 plus row 2. So for every $x$ the third entry of $Ax$ is the sum of the first two, and a necessary condition is $b_3 = b_1 + b_2$. This lesson shows the condition is also sufficient, and gives a systematic way to find such conditions.

## The four spaces

<div class="textbook-definition" markdown="1">
**Definition 1.** Let $A$ be $m \times n$.

- The *column space* $\operatorname{Col} A$: the span of the columns of $A$, a subspace of $\mathbb{R}^m$. It is the set of $b$ for which $Ax = b$ is solvable.
- The *row space* $\operatorname{Row} A$: the span of the rows of $A$ (as vectors in $\mathbb{R}^n$); $\operatorname{Row} A = \operatorname{Col} A^T$.
- The *null space* $\operatorname{Nul} A = \{x \in \mathbb{R}^n : Ax = 0\}$.
- The *left null space* $\operatorname{Nul} A^T = \{y \in \mathbb{R}^m : A^T y = 0\}$, i.e. the $y$ with $y^T A = 0$.
</div>

Two spaces live in $\mathbb{R}^n$ (row space and null space) and two in $\mathbb{R}^m$ (column space and left null space).

## Bases from the echelon form

<div class="textbook-lemma" markdown="1">
**Lemma 1.** If row operations turn $A$ into $U$, then:

1. $\operatorname{Row} A = \operatorname{Row} U$;
2. $\operatorname{Nul} A = \operatorname{Nul} U$;
3. the columns of $A$ and of $U$ satisfy the same linear relations: $\sum c_j a_j = 0 \iff \sum c_j u_j = 0$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) Each new row is a combination of old rows, so $\operatorname{Row} U \subseteq \operatorname{Row} A$; the operations are reversible, giving the other inclusion. (2) Equivalent systems have the same solutions (Lesson 2.2). (3) $\sum c_j a_j = 0$ means $c \in \operatorname{Nul} A$, and $\sum c_j u_j = 0$ means $c \in \operatorname{Nul} U$; use (2).
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** Let $U$ be an echelon form of $A$ with $r$ pivot columns.

1. The nonzero rows of $U$ form a basis of $\operatorname{Row} A$.
2. The columns of $A$ (not of $U$) in the pivot positions form a basis of $\operatorname{Col} A$.
3. The special solutions (one for each free variable) form a basis of $\operatorname{Nul} A$.

Hence $\dim \operatorname{Row} A = \dim \operatorname{Col} A = r = \operatorname{rank} A$ and $\dim \operatorname{Nul} A = n - r$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) The nonzero rows span $\operatorname{Row} U = \operatorname{Row} A$. They are independent: each row has its pivot in a column where all lower rows are 0, so in a combination equal to 0 the coefficient of the top row must be 0, then that of the next row, and so on. (2) In $U$ the pivot columns are independent and every other column is a combination of them (read off the reduced echelon form). By Lemma 1(3) these relations hold for the columns of $A$ too. (3) The general solution of $Ax = 0$ is a combination of the special solutions (Lesson 2.5), and they are independent because the $k$-th special solution has a 1 in the position of the $k$-th free variable, where the others have 0.
</div>

Note: the columns of $U$ are usually *not* in $\operatorname{Col} A$. Row operations change the column space; they only preserve the relations between columns.

<div class="textbook-example" markdown="1">
**Example 1.** For $A$ from the motivating example, $R_2 - 2R_1$, $R_3 - 3R_1$, then $R_3 - R_2$:

$$
U = \begin{bmatrix} 1 & 2 & 0 & 1 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix} .
$$

Pivots in columns 1 and 3, $r = 2$, free variables $x_2 = s$, $x_4 = t$.

- $\operatorname{Row} A$: basis $(1, 2, 0, 1)$, $(0, 0, 1, 1)$. Dimension 2.
- $\operatorname{Col} A$: columns 1 and 3 of $A$, namely $(1, 2, 3)$ and $(0, 1, 1)$. Dimension 2: a plane in $\mathbb{R}^3$.
- $\operatorname{Nul} A$: $x_3 = -t$, $x_1 = -2s - t$, so a basis is $(-2, 1, 0, 0)$ and $(-1, 0, -1, 1)$. Dimension $4 - 2 = 2$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (left null space).** Find $y$ with $A^T y = 0$. The relation "row 3 = row 1 + row 2" reads $-r_1 - r_2 + r_3 = 0$, i.e. $y = (-1, -1, 1)$. Since $m - r = 3 - 2 = 1$ (Lesson 5.5), this is a basis of $\operatorname{Nul} A^T$.

A general method: eliminate on $[A \mid I]$; the rows of the right part next to the zero rows of $U$ give a basis of $\operatorname{Nul} A^T$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (solvability condition).** If $Ax = b$ then $y^T b = y^T A x = 0$ for every $y \in \operatorname{Nul} A^T$. With $y = (-1, -1, 1)$: $b_3 = b_1 + b_2$. Conversely, eliminating $[A \mid b]$ gives the last row $[0\ 0\ 0\ 0 \mid b_3 - b_1 - b_2]$, so the condition is also sufficient. For instance $b = (1, 1, 2)$ is solvable and $b' = (1, 1, 3)$ is not. Geometrically, $\operatorname{Col} A$ is the plane $-b_1 - b_2 + b_3 = 0$ with normal $y$.
</div>

## Application: checking data and Kirchhoff's law

In an electrical circuit, the incidence matrix $A$ (rows are wires, columns are nodes) gives the voltage drops along wires: $e = Av$, where $v$ holds the node potentials. A measured voltage vector $e$ is consistent exactly when $e \in \operatorname{Col} A$, that is, $y^T e = 0$ for every $y \in \operatorname{Nul} A^T$. Each such $y$ corresponds to a closed loop in the circuit, and $y^T e = 0$ is Kirchhoff's voltage law: the voltage drops around a loop sum to 0. The left null space gives exactly the "checks" the data must pass.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter05/cot_nhan_3d.html?show=row&lang=en" title="Interactive: the fundamental subspaces (the ℝ³ part)" description="Orbit the view: Row A is perpendicular to Nul A; Col A is the set of all Ax." height="760px" %}

### Short video: The column space is a plane

{% include reel.html src="column-space-3d.mp4" caption="A has three columns (1; 0; 1), (0; 1; 1), (1; 1; 2), but column 3 = column 1 + column 2, so every Ax lies on the plane z = x + y. b = (2; 1; 3) is on it, so Ax = b has a solution; b' = (1; 1; 0) is not. Rank 2, and the null space is the line t(1; 1; −1). Silent version; on-screen text in Vietnamese." %}

## Exercises

**Exercise 1 (basic).** Find bases of the four subspaces of $\begin{bmatrix} 1 & 3 \\ 2 & 6 \end{bmatrix}$ and sketch them.

<details>
<summary>Answer</summary>

$\operatorname{Col}$: $(1, 2)$. $\operatorname{Row}$: $(1, 3)$. $\operatorname{Nul}$: $(-3, 1)$. $\operatorname{Nul} A^T$: $(-2, 1)$. Four lines through the origin; $\operatorname{Nul} A \perp \operatorname{Row} A$ and $\operatorname{Nul} A^T \perp \operatorname{Col} A$.

</details>

**Exercise 2 (basic).** For $A$ in Example 1, check that $(1, 2, 3) \cdot (-1, -1, 1) = 0$ and $(1, 2, 0, 1) \cdot (-2, 1, 0, 0) = 0$. What do you notice?

<details>
<summary>Answer</summary>

Both are 0. Every vector of $\operatorname{Nul} A$ is orthogonal to every row of $A$ (since $Ax = 0$ says each row dotted with $x$ is 0). Chapter 7 develops this.

</details>

**Exercise 3 (applied).** Find the condition on $b$ for $x_1 + x_2 = b_1$, $x_2 + x_3 = b_2$, $x_1 - x_3 = b_3$ to be solvable.

<details>
<summary>Answer</summary>

Row 1 minus row 2 equals row 3, so $b_1 - b_2 - b_3 = 0$.

</details>

**Exercise 4 (applied).** Prove $\operatorname{Col}(AB) \subseteq \operatorname{Col} A$ and $\operatorname{Nul} B \subseteq \operatorname{Nul}(AB)$. Deduce $\operatorname{rank}(AB) \le \operatorname{rank} A$.

<details>
<summary>Answer</summary>

$ABx = A(Bx)$ is a combination of the columns of $A$. If $Bx = 0$ then $ABx = 0$. A subspace has dimension at most that of the space containing it (Theorem 3, Lesson 5.3).

</details>

**Exercise 5 (programming).** Use SymPy's `A.columnspace()`, `A.rowspace()`, `A.nullspace()`, `A.T.nullspace()` to check Examples 1 and 2.

<details>
<summary>Answer</summary>

SymPy returns $(1, 2, 3)$, $(0, 1, 1)$; $(1, 2, 0, 1)$, $(0, 0, 1, 1)$; $(-2, 1, 0, 0)$, $(-1, 0, -1, 1)$; $(-1, -1, 1)$.

</details>

## Extra Practice: The Four Fundamental Subspaces (10 Problems)

1. Find bases for $C(A), N(A), C(A^T), N(A^T)$ of $A = \begin{pmatrix} 1 & 2 \\ 3 & 6 \end{pmatrix}$.
2. Repeat Problem 1 for $A = \begin{pmatrix} 1 & 0 & 2 \\ 0 & 1 & -1 \\ 1 & 1 & 1 \end{pmatrix}$.
3. Verify $N(A) \perp C(A^T)$ for Problem 1.
4. A $4\times 6$ matrix has $\dim N(A) = 4$. Find $\text{rank}(A)$ and $\dim N(A^T)$.
5. Construct a matrix $A$ with $C(A) = \text{span}\{(1, 2, 1)^T\}$ and $N(A) = \text{span}\{(1, -1)^T\}$.
6. Explain why $Ax = b$ is solvable iff $b \perp N(A^T)$.
7. Find the dimensions of all four subspaces for $A = u v^T$ ($u \in \mathbb{R}^m\setminus\{0\}, v \in \mathbb{R}^n\setminus\{0\}$).
8. Prove $\text{rank}(A^T A) = \text{rank}(A)$.
9. If $A$ is $3\times 5$ with $C(A) = \mathbb{R}^3$, what is $N(A^T)$?
10. State the two dimension identities linking the four subspaces of an $m\times n$ matrix.

<details markdown="1">
<summary>Answers & Hints</summary>

1. $(1,3)^T$; $(-2,1)^T$; $(1,2)^T$; $(-3,1)^T$.
2. Rank $2$: $N(A) = \text{span}\{(-2,1,1)^T\}$, $N(A^T) = \text{span}\{(-1,-1,1)^T\}$.
3. $(-2,1)\cdot(1,2) = 0$.
4. $2$ and $2$.
5. $\begin{pmatrix} 1 & 1 \\ 2 & 2 \\ 1 & 1 \end{pmatrix}$.
6. $C(A) = N(A^T)^\perp$.
7. $1, 1, n-1, m-1$.
8. $N(A^T A) = N(A)$ since $x^T A^T A x = \lVert Ax\rVert^2$.
9. $\{0\}$.
10. $r + (n-r) = n$ and $r + (m-r) = m$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\operatorname{Col} A, \operatorname{Nul} A^T \subseteq \mathbb{R}^m$; $\operatorname{Row} A, \operatorname{Nul} A \subseteq \mathbb{R}^n$.
- Nonzero rows of $U$: basis of $\operatorname{Row} A$. Pivot columns *of $A$*: basis of $\operatorname{Col} A$. Special solutions: basis of $\operatorname{Nul} A$.
- $\dim \operatorname{Col} A = \dim \operatorname{Row} A = \operatorname{rank} A$.
- $Ax = b$ is solvable $\iff y^T b = 0$ for every $y \in \operatorname{Nul} A^T$.
</div>
