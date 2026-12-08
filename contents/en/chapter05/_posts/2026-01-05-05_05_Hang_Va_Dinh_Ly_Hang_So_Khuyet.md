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

## A motivating example

The matrix

$$
A = \begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 0 & 1 \end{bmatrix}
$$

maps $\mathbb{R}^3$ to $\mathbb{R}^3$. Row 2 is twice row 1, so the rank is 2: the column space is a plane, the plane $b_2 = 2b_1$. A 3-dimensional space is squashed onto a 2-dimensional plane, so one dimension is "lost". Where did it go? It is the null space: the line through $(-1, -1, 1)$, all of whose points are squashed to the origin. Count: $2 + 1 = 3$.

## The theorem

<div class="textbook-definition" markdown="1">
**Definition 1.** The *rank* of $A$ is $\operatorname{rank} A = \dim \operatorname{Col} A$. The *nullity* of $A$ is $\dim \operatorname{Nul} A$.
</div>

By Lesson 5.4 the rank also equals the number of pivot columns and $\dim \operatorname{Row} A$, matching the definition of rank in Lesson 2.4.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Rank–nullity theorem).** For an $m \times n$ matrix $A$,

$$
\operatorname{rank} A + \dim \operatorname{Nul} A = n .
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Reduce $A$ to echelon form. Each of the $n$ columns is either a pivot column or corresponds to a free variable. The number of pivot columns is $\operatorname{rank} A$; the number of free variables is the number of special solutions, which is $\dim \operatorname{Nul} A$ by Theorem 1 of Lesson 5.4. Together they make $n$.
</div>

<div class="textbook-theorem" markdown="1">
**Corollary 1 (Dimensions of the four subspaces).** For an $m \times n$ matrix $A$ of rank $r$:

$$
\dim \operatorname{Col} A = \dim \operatorname{Row} A = r, \qquad \dim \operatorname{Nul} A = n - r, \qquad \dim \operatorname{Nul} A^T = m - r .
$$

In particular $\operatorname{rank} A^T = \operatorname{rank} A$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The first two equalities are Lesson 5.4. Apply Theorem 1 to the $n \times m$ matrix $A^T$: $\operatorname{rank} A^T + \dim \operatorname{Nul} A^T = m$, and $\operatorname{rank} A^T = \dim \operatorname{Col} A^T = \dim \operatorname{Row} A = r$.
</div>

Geometrically: the null space measures the dimensions that get "squashed away", the image measures what remains, and together they always make up the original dimension.

<div class="textbook-example" markdown="1">
**Example 1.** For $A$ in the motivating example, $r = 2$, $\dim \operatorname{Nul} A = 3 - 2 = 1$ and $\dim \operatorname{Nul} A^T = 3 - 2 = 1$: the left null space is spanned by $(-2, 1, 0)$, recording "row 2 minus twice row 1 is 0". The system $Ax = (1, 2, 5)$ is solvable since $b_2 = 2b_1$; its solution set is a line parallel to $(-1, -1, 1)$. The system $Ax = (1, 3, 0)$ has no solution because $b$ lies off the column plane.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (without solving).** A $5 \times 7$ matrix has rank 3. Then $Ax = 0$ has a 4-dimensional solution space; $\operatorname{Col} A$ is a 3-dimensional subspace of $\mathbb{R}^5$, so $Ax = b$ is not solvable for every $b$; and $\dim \operatorname{Nul} A^T = 2$, so there are two independent conditions for $Ax = b$ to be solvable.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (square matrices).** For a square $n \times n$ matrix $A$: $Ax = b$ is solvable for every $b$ $\iff \operatorname{rank} A = n \iff \dim \operatorname{Nul} A = 0 \iff$ the solution is unique. The properties "onto" and "one-to-one" (Chapter 6) coincide for square matrices; this is Theorem 3 of Lesson 3.3 seen through dimension.
</div>

## Application: counting independent loops in a network

Take a connected network with $n$ nodes and $m$ wires. Its $m \times n$ incidence matrix $A$ has $-1$ at the start node and $+1$ at the end node of each wire. $Av = 0$ exactly when the potentials at both ends of every wire agree, i.e. $v$ is constant on the connected network, so $\dim \operatorname{Nul} A = 1$ and $\operatorname{rank} A = n - 1$. The number of independent loops (Lesson 5.4) is

$$
\dim \operatorname{Nul} A^T = m - (n - 1) = m - n + 1 .
$$

For example, a square with 4 nodes and 4 edges plus one diagonal has $5 - 4 + 1 = 2$ independent loops, the two triangles. The loop around the whole square is the sum of those two. This is Euler's formula for graphs, and it is the number of independent Kirchhoff voltage equations needed to solve a circuit.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter05/cot_nhan_3d.html?lang=en" title="Interactive: rank and the rank–nullity theorem" description="Pick matrices of rank 3, 2, 1, 0 and check dim Col A + dim Nul A = 3." height="760px" %}

## Exercises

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
- $\operatorname{rank} A + \dim \operatorname{Nul} A = n$ (the number of columns).
- Dimensions: $\operatorname{Col}$, $\operatorname{Row}$: $r$; $\operatorname{Nul} A$: $n - r$; $\operatorname{Nul} A^T$: $m - r$.
- Number of solution parameters $= n - r$; number of solvability conditions $= m - r$.
- For a square matrix, solvable for every $b$ $\iff$ unique solution $\iff$ full rank.
</div>
