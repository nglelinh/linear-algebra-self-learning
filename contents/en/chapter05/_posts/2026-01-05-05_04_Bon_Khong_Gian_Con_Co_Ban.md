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

## 1. Opening Problem

Consider the matrix

$$
A = \begin{bmatrix} 1 & 2 & 0 & 1 \\ 2 & 4 & 1 & 3 \\ 3 & 6 & 1 & 4 \end{bmatrix} .
$$

For which right-hand sides $b = (b_1, b_2, b_3)^T$ does $Ax = b$ have a solution? Since $Ax$ is a linear combination of the columns of $A$ (Lesson 3.2), the question is whether $b$ lies in the span of the columns of $A$. Notice that row $3$ of $A$ equals row $1$ plus row $2$. Hence for every $x$, the third entry of $Ax$ equals the sum of the first two entries, giving the necessary condition $b_3 = b_1 + b_2$.

**Question:** Is $b_3 = b_1 + b_2$ also sufficient for $Ax = b$ to be solvable, and how can we read off from the echelon form of $A$ both the full solution structure (in $\mathbb{R}^n$) and the solvability conditions (in $\mathbb{R}^m$)?

## 2. Intuition and Exploration

Every $m \times n$ matrix $A$ naturally gives rise to **four fundamental subspaces**—two living in the input space $\mathbb{R}^n$, and two living in the output space $\mathbb{R}^m$:

- In $\mathbb{R}^n$: the **row space** $\operatorname{Row} A$ holds the row combinations (the directions that contribute to the output), while the **null space** $\operatorname{Nul} A$ holds all vectors $x$ crushed to $0$ by $A$.
- In $\mathbb{R}^m$: the **column space** $\operatorname{Col} A$ holds all right-hand sides $b$ for which $Ax = b$ is solvable, while the **left null space** $\operatorname{Nul} A^T$ holds all constraints $y$ that the entries of $Ax$ must satisfy ($y^T b = 0$).

When Gaussian elimination turns $A$ into $U$, row operations preserve $\operatorname{Row} A$ and $\operatorname{Nul} A$, and they also preserve all linear relations among the columns (even though the columns themselves change). Thus a single elimination gives bases for $\operatorname{Row} A$, $\operatorname{Col} A$, and $\operatorname{Nul} A$—and eliminating $[A \mid I]$ gives $\operatorname{Nul} A^T$ as well.

### Interactive Exploration

{% include interactive-frame.html path="interactives/chapter05/cot_nhan_3d.html?show=row&lang=en" title="Interactive: the fundamental subspaces (the ℝ³ part)" description="Orbit the view: Row A is perpendicular to Nul A; Col A is the set of all Ax." height="760px" %}

### Short video: The column space is a plane

{% include reel.html src="column-space-3d.mp4" caption="A has three columns (1; 0; 1), (0; 1; 1), (1; 1; 2), but column 3 = column 1 + column 2, so every Ax lies on the plane z = x + y. b = (2; 1; 3) is on it, so Ax = b has a solution; b' = (1; 1; 0) is not. Rank 2, and the null space is the line t(1; 1; −1). Silent version; on-screen text in Vietnamese." %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (The four fundamental subspaces).** Let $A$ be $m \times n$.

- The *column space* $\operatorname{Col} A$: the span of the columns of $A$, a subspace of $\mathbb{R}^m$. It is the set of $b$ for which $Ax = b$ is solvable.
- The *row space* $\operatorname{Row} A$: the span of the rows of $A$ (as vectors in $\mathbb{R}^n$); $\operatorname{Row} A = \operatorname{Col} A^T$.
- The *null space* $\operatorname{Nul} A = \{x \in \mathbb{R}^n : Ax = 0\}$, a subspace of $\mathbb{R}^n$.
- The *left null space* $\operatorname{Nul} A^T = \{y \in \mathbb{R}^m : A^T y = 0\}$, i.e., the $y \in \mathbb{R}^m$ with $y^T A = 0$.
</div>

<div class="textbook-lemma" markdown="1">
**Lemma 1 (Invariance under row operations).** If row operations turn $A$ into $U$, then:

1. $\operatorname{Row} A = \operatorname{Row} U$;
2. $\operatorname{Nul} A = \operatorname{Nul} U$;
3. the columns of $A$ and of $U$ satisfy the same linear relations: $\sum c_j a_j = 0 \iff \sum c_j u_j = 0$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) Each new row is a combination of old rows, so $\operatorname{Row} U \subseteq \operatorname{Row} A$; the operations are reversible, giving the reverse inclusion.

(2) Equivalent systems have the same solutions (Lesson 2.2).

(3) $\sum c_j a_j = 0$ means $c \in \operatorname{Nul} A$, and $\sum c_j u_j = 0$ means $c \in \operatorname{Nul} U$; apply (2).
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Bases from the echelon form).** Let $U$ be an echelon form of $A$ with $r$ pivot columns.

1. The nonzero rows of $U$ form a basis of $\operatorname{Row} A$.
2. The columns of $A$ (not of $U$) in the pivot positions form a basis of $\operatorname{Col} A$.
3. The special solutions (one for each free variable) form a basis of $\operatorname{Nul} A$.

Hence $\dim \operatorname{Row} A = \dim \operatorname{Col} A = r = \operatorname{rank} A$ and $\dim \operatorname{Nul} A = n - r$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) The nonzero rows span $\operatorname{Row} U = \operatorname{Row} A$. They are independent: each row has its pivot in a column where all lower rows are $0$, so in a combination equal to $0$ the coefficient of the top row must be $0$, then that of the next row, and so on.

(2) In $U$ the pivot columns are independent and every other column is a combination of them (read off the reduced echelon form). By Lemma 1(3) these relations hold for the columns of $A$ too.

(3) The general solution of $Ax = 0$ is a combination of the special solutions (Lesson 2.5), and they are independent because the $k$-th special solution has a $1$ in the position of the $k$-th free variable, where the others have $0$.
</div>

Note: the columns of $U$ are usually *not* in $\operatorname{Col} A$. Row operations change the column space; they only preserve the linear relations between columns.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Bases of $\operatorname{Row} A$, $\operatorname{Col} A$, $\operatorname{Nul} A$).** For $A$ from the opening problem, apply $R_2 - 2R_1$, $R_3 - 3R_1$, then $R_3 - R_2$:

$$
U = \begin{bmatrix} 1 & 2 & 0 & 1 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix} .
$$

Pivots in columns $1$ and $3$, $r = 2$, free variables $x_2 = s$, $x_4 = t$.

- $\operatorname{Row} A$: basis $(1, 2, 0, 1)$, $(0, 0, 1, 1)$. Dimension $2$.
- $\operatorname{Col} A$: columns $1$ and $3$ of $A$, namely $(1, 2, 3)$ and $(0, 1, 1)$. Dimension $2$: a plane in $\mathbb{R}^3$.
- $\operatorname{Nul} A$: $x_3 = -t$, $x_1 = -2s - t$, so a basis is $(-2, 1, 0, 0)$ and $(-1, 0, -1, 1)$. Dimension $4 - 2 = 2$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Left null space).** Find $y$ with $A^T y = 0$. The relation "row $3$ = row $1$ + row $2$" reads $-r_1 - r_2 + r_3 = 0$, i.e., $y = (-1, -1, 1)$. Since $m - r = 3 - 2 = 1$ (Lesson 5.5), this is a basis of $\operatorname{Nul} A^T$.

A general method: eliminate $[A \mid I]$; the rows of the right block beside the zero rows of $U$ form a basis of $\operatorname{Nul} A^T$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Solvability condition).** If $Ax = b$ then $y^T b = y^T A x = 0$ for every $y \in \operatorname{Nul} A^T$. With $y = (-1, -1, 1)$, this gives $b_3 = b_1 + b_2$. Conversely, eliminating $[A \mid b]$ gives the last row $[0\ 0\ 0\ 0 \mid b_3 - b_1 - b_2]$, so the condition is also sufficient. For instance $b = (1, 1, 2)$ is solvable and $b' = (1, 1, 3)$ is not. Geometrically, $\operatorname{Col} A$ is the plane $-b_1 - b_2 + b_3 = 0$ with normal $y$.
</div>

## 5. Applications

In an electrical circuit, the incidence matrix $A$ (rows are wires, columns are nodes) gives the voltage drops along wires from the node potentials: $e = Av$. A measured voltage vector $e$ is consistent if and only if $e \in \operatorname{Col} A$, that is, $y^T e = 0$ for every $y \in \operatorname{Nul} A^T$.

Each vector $y \in \operatorname{Nul} A^T$ corresponds to a closed loop in the circuit, and $y^T e = 0$ is **Kirchhoff's voltage law**: the voltage drops around any closed loop sum to $0$. The left null space gives the exact consistency checks that measured data must pass.

## 6. Exercises and Extensions

### 5-Tier Exercise System

**Tier 1 — Recognition & Quick Check.** Let $A$ be a $3 \times 5$ matrix. Which of the four fundamental subspaces live in $\mathbb{R}^3$ and which live in $\mathbb{R}^5$?

<details markdown="1">
<summary>Answer</summary>

- $\operatorname{Col} A$ and $\operatorname{Nul} A^T$ live in $\mathbb{R}^3$.
- $\operatorname{Row} A$ and $\operatorname{Nul} A$ live in $\mathbb{R}^5$.

</details>

**Tier 2 — Computation & Core Technique.** Find bases and dimensions for all four fundamental subspaces of $A = \begin{bmatrix} 1 & 2 & 1 \\ 2 & 4 & 2 \\ 0 & 1 & 1 \end{bmatrix}$.

<details markdown="1">
<summary>Answer & Hint</summary>

Eliminating $R_2 - 2R_1$ and swapping rows $2$ and $3$ gives
$$
U = \begin{bmatrix} 1 & 2 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 0 \end{bmatrix}.
$$
- Pivots in columns $1, 2$ ($r = 2$): basis of $\operatorname{Row} A$ is $\{(1, 2, 1), (0, 1, 1)\}$; basis of $\operatorname{Col} A$ is $\{(1, 2, 0), (2, 4, 1)\}$ (columns $1, 2$ of $A$).
- Free variable $x_3 = t$: $x_2 = -t$, $x_1 = t$, so a basis of $\operatorname{Nul} A$ is $\{(1, -1, 1)\}$.
- Row $2$ of $A$ is twice row $1$: $-2r_1 + r_2 = 0$, so a basis of $\operatorname{Nul} A^T$ is $\{(-2, 1, 0)\}$.

</details>

**Tier 3 — Analysis & Conceptual Connection.** Using a concrete $2 \times 2$ example, explain why we must take the pivot columns of the *original* matrix $A$ as a basis for $\operatorname{Col} A$, rather than the pivot columns of its echelon form $U$.

<details markdown="1">
<summary>Answer & Hint</summary>

Consider $A = \begin{bmatrix} 1 & 2 \\ 1 & 2 \end{bmatrix}$. Applying $R_2 - R_1$ gives $U = \begin{bmatrix} 1 & 2 \\ 0 & 0 \end{bmatrix}$. The pivot column of $A$ is $(1, 1)^T$, which spans the line $y = x$ ($\operatorname{Col} A$); the pivot column of $U$ is $(1, 0)^T$, which spans the $x$-axis ($\ne \operatorname{Col} A$). Row operations alter the column space.

</details>

**Tier 4 — Proof & Rigorous Reasoning.** Prove that every vector $x \in \operatorname{Nul} A$ is orthogonal (dot product equal to $0$) to every vector $r \in \operatorname{Row} A$.

<details markdown="1">
<summary>Answer & Hint</summary>

Let $r_1^T, \dots, r_m^T$ be the rows of $A$. Since $x \in \operatorname{Nul} A$, we have $Ax = 0$, meaning $r_i \cdot x = 0$ for each $i = 1, \dots, m$. Any $r \in \operatorname{Row} A$ has the form $r = \sum_{i=1}^m c_i r_i$, so $r \cdot x = \sum_{i=1}^m c_i (r_i \cdot x) = 0$.

</details>

**Tier 5 — Exploration & Extension (Open-Ended).** Given a matrix $A \in M_{m \times n}$, set up a row-reduction procedure on $[A \mid I]$ that simultaneously produces the reduced row echelon form $R$ of $A$ and an invertible matrix $E$ such that $EA = R$. Explain why the last $m - r$ rows of $E$ always form a basis of $\operatorname{Nul} A^T$.

---

**Additional Practice.**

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

### Extra Practice: The Four Fundamental Subspaces (10 Problems)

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
