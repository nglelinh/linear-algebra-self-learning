---
layout: post
title: "Rank and the rank–nullity theorem"
chapter: '05'
order: 5
lang: en
categories:
- chapter05
lesson_type: required
excerpt: "rank A + dim Nul A = n: the dimension of the solution space, the dimensions of the four subspaces, and consequences for square matrices."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state and prove the rank–nullity theorem $\operatorname{rank} A + \dim \operatorname{Nul} A = n$;
- get the dimensions of all four fundamental subspaces from the rank;
- use the theorem to know the number of parameters in a solution without solving;
- explain why, for a square matrix, "solvable for every $b$" is the same as "unique solution".

</div>

## 1. Opening Problem

The matrix

$$
A = \begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 0 & 1 \end{bmatrix}
$$

maps $\mathbb{R}^3$ to $\mathbb{R}^3$. Row $2$ is twice row $1$, so the rank is $2$: the column space $\operatorname{Col} A$ is just the plane $b_2 = 2b_1$ in $\mathbb{R}^3$. A $3$-dimensional space is squashed onto a $2$-dimensional plane, so $1$ dimension is "lost". Where did it go? It lives in the null space $\operatorname{Nul} A$: the line through $(-1, -1, 1)$, all of whose points are crushed to $0$. Counting dimensions gives $2 + 1 = 3$.

**Question:** Does the conservation rule "surviving dimensions ($\operatorname{rank} A$) + crushed dimensions ($\dim \operatorname{Nul} A$) = input dimension ($n$)" hold for every $m \times n$ matrix, and what does the single number $r = \operatorname{rank} A$ tell us about all four fundamental subspaces?

## 2. Intuition and Exploration

When Gaussian elimination reduces an $m \times n$ matrix $A$ to echelon form, each of its $n$ columns falls into exactly one of two roles:

- **Pivot column:** contributes a new independent direction to $\operatorname{Col} A$ (increasing $\operatorname{rank} A$ by $1$).
- **Non-pivot column (free variable):** generates an independent special solution in $\operatorname{Nul} A$ (increasing $\dim \operatorname{Nul} A$ by $1$).

Because these two sets partition all $n$ columns of $A$, the dimensions of the image and the null space must sum to $n$. Geometrically, the null space measures the dimensions crushed to zero while the column space measures the dimensions that survive, so the two always balance out.

### Interactive Exploration

{% include interactive-frame.html path="interactives/chapter05/cot_nhan_3d.html?lang=en" title="Interactive: rank and the rank–nullity theorem" description="Pick matrices of rank 3, 2, 1, 0 and check dim Col A + dim Nul A = 3." height="760px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Rank and nullity).** The *rank* of $A$ is $\operatorname{rank} A = \dim \operatorname{Col} A$. The *nullity* of $A$ is $\dim \operatorname{Nul} A$.
</div>

By Lesson 5.4, the rank also equals the number of pivot columns and $\dim \operatorname{Row} A$, matching the definition of rank in Lesson 2.4.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Rank–nullity theorem).** For every $m \times n$ matrix $A$,

$$
\operatorname{rank} A + \dim \operatorname{Nul} A = n .
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Reduce $A$ to echelon form. Each of the $n$ columns is either a pivot column or corresponds to a free variable. The number of pivot columns is $\operatorname{rank} A$; the number of free variables is the number of special solutions, which equals $\dim \operatorname{Nul} A$ by Theorem 1 of Lesson 5.4. Together they total $n$.
</div>

<div class="textbook-theorem" markdown="1">
**Corollary 1 (Dimensions of the four subspaces).** For an $m \times n$ matrix $A$ of rank $r$:

$$
\dim \operatorname{Col} A = \dim \operatorname{Row} A = r, \qquad \dim \operatorname{Nul} A = n - r, \qquad \dim \operatorname{Nul} A^T = m - r .
$$

In particular $\operatorname{rank} A^T = \operatorname{rank} A$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The first two equalities are from Lesson 5.4. Apply Theorem 1 to the $n \times m$ matrix $A^T$: $\operatorname{rank} A^T + \dim \operatorname{Nul} A^T = m$, and $\operatorname{rank} A^T = \dim \operatorname{Col} A^T = \dim \operatorname{Row} A = r$.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1.** For $A$ in the opening problem, $r = 2$, $\dim \operatorname{Nul} A = 3 - 2 = 1$, and $\dim \operatorname{Nul} A^T = 3 - 2 = 1$: the left null space is spanned by $(-2, 1, 0)$, recording "row $2$ minus twice row $1$ is $0$". The system $Ax = (1, 2, 5)$ is solvable since $b_2 = 2b_1$; its solution set is a line parallel to $(-1, -1, 1)$. The system $Ax = (1, 3, 0)$ has no solution because $b$ lies off the column plane.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Counting parameters without solving).** A $5 \times 7$ matrix has rank $3$. Then $Ax = 0$ has a $4$-dimensional solution space; $\operatorname{Col} A$ is a $3$-dimensional subspace of $\mathbb{R}^5$, so $Ax = b$ is not solvable for every $b$; and $\dim \operatorname{Nul} A^T = 2$, meaning there are two independent conditions for $Ax = b$ to be solvable.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Square matrices).** For a square $n \times n$ matrix $A$: $Ax = b$ is solvable for every $b$ $\iff \operatorname{rank} A = n \iff \dim \operatorname{Nul} A = 0 \iff$ the solution is unique. The properties "onto" and "one-to-one" (Chapter 6) coincide for square matrices—this is Theorem 3 of Lesson 3.3 seen through dimension.
</div>

## 5. Applications

Consider a connected network (such as an electrical circuit or pipe network) with $n$ nodes and $m$ wires. Its $m \times n$ incidence matrix $A$ (each row has $-1$ at the start node and $+1$ at the end node) satisfies $Av = 0$ exactly when the potentials at both ends of every wire agree—that is, $v$ is constant on the connected network. Hence $\dim \operatorname{Nul} A = 1$ and $\operatorname{rank} A = n - 1$.

By Corollary 1, the number of independent loops in the network (Lesson 5.4) is

$$
\dim \operatorname{Nul} A^T = m - (n - 1) = m - n + 1 .
$$

For example, a square with $4$ nodes and $4$ edges plus $1$ diagonal has $5 - 4 + 1 = 2$ independent loops (the two triangles); the loop around the outer square is the sum of those two. This is Euler's formula for graphs, and it counts the independent Kirchhoff voltage equations needed to solve the circuit.

## 6. Exercises and Extensions

### 5-Tier Exercise System

**Tier 1 — Recognition & Quick Check.** A $6 \times 9$ matrix $A$ has $\operatorname{rank} A = 4$. Find the dimensions of all four fundamental subspaces of $A$.

<details markdown="1">
<summary>Answer</summary>

- $\dim \operatorname{Col} A = \dim \operatorname{Row} A = 4$.
- $\dim \operatorname{Nul} A = 9 - 4 = 5$.
- $\dim \operatorname{Nul} A^T = 6 - 4 = 2$.

</details>

**Tier 2 — Computation & Core Technique.** Let $A = \begin{bmatrix} 1 & -1 & 2 & 0 & 3 \\ 2 & -2 & 4 & 1 & 7 \\ -1 & 1 & -2 & 2 & -1 \end{bmatrix}$. Find $\operatorname{rank} A$, $\dim \operatorname{Nul} A$, and $\dim \operatorname{Nul} A^T$.

<details markdown="1">
<summary>Answer & Hint</summary>

Row reduction gives $R_2 - 2R_1 = (0, 0, 0, 1, 1)$ and $R_3 + R_1 = (0, 0, 0, 2, 2)$; then $R_3 - 2R_2$ gives a zero row. There are $2$ pivots, so $\operatorname{rank} A = 2$. Thus $\dim \operatorname{Nul} A = 5 - 2 = 3$ and $\dim \operatorname{Nul} A^T = 3 - 2 = 1$.

</details>

**Tier 3 — Analysis & Conceptual Connection.** A $4 \times 4$ linear system $Ax = b$ has a unique solution for one specific right-hand side $b_0$. Is $Ax = b_1$ guaranteed to have a unique solution for *every* other right-hand side $b_1 \in \mathbb{R}^4$? Explain using the rank–nullity theorem.

<details markdown="1">
<summary>Answer & Hint</summary>

Yes. Because $Ax = b_0$ has a unique solution, the homogeneous system $Ax = 0$ has only the trivial solution, so $\dim \operatorname{Nul} A = 0$. By rank–nullity, $\operatorname{rank} A = 4 - 0 = 4$. Since $A$ has $4$ rows, $\dim \operatorname{Col} A = 4$, which forces $\operatorname{Col} A = \mathbb{R}^4$; thus $Ax = b_1$ is solvable (and uniquely so) for every $b_1 \in \mathbb{R}^4$.

</details>

**Tier 4 — Proof & Rigorous Reasoning.** Let $A$ be an $m \times n$ matrix with $\operatorname{rank} A = m$. Prove that $A^T y = 0$ has only the trivial solution $y = 0$ and that $Ax = b$ is solvable for every $b \in \mathbb{R}^m$.

<details markdown="1">
<summary>Answer & Hint</summary>

By Corollary 1, $\dim \operatorname{Nul} A^T = m - \operatorname{rank} A = m - m = 0$, so $A^T y = 0$ has only $y = 0$. Moreover, $\operatorname{Col} A \subseteq \mathbb{R}^m$ has dimension $\operatorname{rank} A = m = \dim \mathbb{R}^m$, so by Theorem 3(4) of Lesson 5.3 we have $\operatorname{Col} A = \mathbb{R}^m$, meaning $Ax = b$ is solvable for every $b \in \mathbb{R}^m$.

</details>

**Tier 5 — Exploration & Extension (Open-Ended).** For a *disconnected* graph with $V$ vertices, $E$ edges, and $k$ connected components, determine $\dim \operatorname{Nul} A$ for its $E \times V$ edge-vertex incidence matrix $A$, and use the rank–nullity theorem to derive a general formula for the number of independent cycles $\dim \operatorname{Nul} A^T$ in terms of $E, V$, and $k$.

---

**Additional Practice.**

**Exercise 1 (basic).** A $4 \times 6$ matrix $A$ has $\dim \operatorname{Nul} A = 3$. Find the rank and the dimensions of the four subspaces.

<details>
<summary>Answer</summary>

$r = 3$; $\dim \operatorname{Col} = \dim \operatorname{Row} = 3$, $\dim \operatorname{Nul} A = 3$, $\dim \operatorname{Nul} A^T = 1$.

</details>

**Exercise 2 (basic).** Is there a $3 \times 5$ matrix with a 1-dimensional null space?

<details>
<summary>Answer</summary>

No: the rank is at most 3, so $\dim \operatorname{Nul} A \ge 5 - 3 = 2$.

</details>

**Exercise 3 (applied).** Let $u \in \mathbb{R}^m$, $v \in \mathbb{R}^n$ be nonzero. Find the rank of $A = uv^T$ and describe $\operatorname{Nul} A$.

<details>
<summary>Answer</summary>

Every column is a multiple of $u$, so $r = 1$. $Ax = u(v^T x) = 0 \iff v \cdot x = 0$: the hyperplane orthogonal to $v$, of dimension $n - 1$.

</details>

**Exercise 4 (applied).** A system of 10 equations in 12 unknowns has a general solution with exactly 2 parameters. Is it solvable for every right-hand side?

<details>
<summary>Answer</summary>

$\dim \operatorname{Nul} A = 2$, so $r = 10 = m$ and $\operatorname{Col} A = \mathbb{R}^{10}$: solvable for every right-hand side.

</details>

**Exercise 5 (advanced).** Prove $\operatorname{rank}(A^T A) = \operatorname{rank} A$.

<details>
<summary>Answer</summary>

If $A^T A x = 0$ then $x^T A^T A x = \lVert Ax \rVert^2 = 0$, so $Ax = 0$. Thus $\operatorname{Nul}(A^T A) = \operatorname{Nul} A$; both matrices have $n$ columns, so they have the same rank by Theorem 1.

</details>

**Exercise 6 (basic).** Let $A = \begin{bmatrix} 1 & 2 & -1 & 3 \\ 2 & 4 & -2 & 6 \\ -1 & -2 & 2 & -1 \end{bmatrix}$. Find $\operatorname{rank} A$, $\dim \operatorname{Nul} A$, $\dim \operatorname{Row} A$, and $\dim \operatorname{Nul} A^T$.

<details markdown="1">
<summary>Answer</summary>

Row reduction turns row 2 into $(0, 0, 0, 0)$ and row 3 into $(0, 0, 1, 2)$. There are $2$ pivots, so $\operatorname{rank} A = 2$. Hence $\dim \operatorname{Row} A = 2$, $\dim \operatorname{Nul} A = 4 - 2 = 2$, and $\dim \operatorname{Nul} A^T = 3 - 2 = 1$.

</details>

**Exercise 7 (basic).** Can a $5 \times 3$ matrix have $\dim \operatorname{Nul} A = 0$? Can it have $\dim \operatorname{Nul} A^T = 1$? Explain.

<details markdown="1">
<summary>Answer</summary>

Yes to $\dim \operatorname{Nul} A = 0$ (when $\operatorname{rank} A = 3$, i.e., its $3$ columns are linearly independent). No to $\dim \operatorname{Nul} A^T = 1$, because $\operatorname{rank} A \le 3$ forces $\dim \operatorname{Nul} A^T = 5 - \operatorname{rank} A \ge 2$.

</details>

**Exercise 8 (applied).** A connected graph has $6$ vertices and $10$ edges. Its $6 \times 10$ node-edge incidence matrix $A$ has $\operatorname{rank} A = 5$. Find the number of independent cycles ($\dim \operatorname{Nul} A$).

<details markdown="1">
<summary>Answer</summary>

By the rank–nullity theorem, $\dim \operatorname{Nul} A = 10 - \operatorname{rank} A = 10 - 5 = 5$ independent cycles (matching $E - V + 1 = 10 - 6 + 1 = 5$).

</details>

**Exercise 9 (applied).** Let $A$ be $m \times n$ and $B$ be $n \times p$. Prove that $\operatorname{rank}(AB) \le \min(\operatorname{rank} A, \operatorname{rank} B)$.

<details markdown="1">
<summary>Answer</summary>

Every column of $AB$ is a linear combination of columns of $A$, so $\operatorname{Col}(AB) \subseteq \operatorname{Col} A$ and $\operatorname{rank}(AB) \le \operatorname{rank} A$. Similarly, every row of $AB$ is a linear combination of rows of $B$, so $\operatorname{Row}(AB) \subseteq \operatorname{Row} B$ and $\operatorname{rank}(AB) \le \operatorname{rank} B$.

</details>

**Exercise 10 (applied).** Let $A$ be an $n \times n$ matrix satisfying $A^2 = 0$. Prove that $\operatorname{rank} A \le \frac{n}{2}$.

<details markdown="1">
<summary>Answer</summary>

Since $A(Ax) = 0$ for all $x$, $\operatorname{Col} A \subseteq \operatorname{Nul} A$, so $\operatorname{rank} A \le \dim \operatorname{Nul} A = n - \operatorname{rank} A$. Rearranging gives $2 \operatorname{rank} A \le n$, or $\operatorname{rank} A \le \frac{n}{2}$.

</details>

**Exercise 11 (advanced).** Prove Sylvester's rank inequality for $n \times n$ matrices $A, B$: $\operatorname{rank}(AB) \ge \operatorname{rank} A + \operatorname{rank} B - n$.

<details markdown="1">
<summary>Answer</summary>

Consider the linear map $T : \operatorname{Col} B \to \mathbb{R}^n$ defined by $T(y) = Ay$. Its image is $\operatorname{Col}(AB)$ and its kernel is $\operatorname{Col} B \cap \operatorname{Nul} A$. By rank–nullity on $T$, $\operatorname{rank} B = \operatorname{rank}(AB) + \dim(\operatorname{Col} B \cap \operatorname{Nul} A) \le \operatorname{rank}(AB) + \dim \operatorname{Nul} A = \operatorname{rank}(AB) + (n - \operatorname{rank} A)$, which yields the inequality.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\operatorname{rank} A + \dim \operatorname{Nul} A = n$ (the number of columns of $A$).
- Dimensions of the four subspaces: $\dim \operatorname{Col} A = \dim \operatorname{Row} A = r$; $\dim \operatorname{Nul} A = n - r$; $\dim \operatorname{Nul} A^T = m - r$.
- Number of solution parameters $= n - r$; number of independent solvability conditions $= m - r$.
- For a square matrix, solvable for every $b$ $\iff$ unique solution $\iff$ full rank.
</div>
