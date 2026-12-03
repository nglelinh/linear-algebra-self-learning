---
layout: post
title: "Transpose, symmetric matrices and block matrices"
chapter: '03'
order: 5
owner: Nguyen Le Linh
lang: en
categories:
- chapter03
lesson_type: required
excerpt: "Properties of the transpose, (AB)ᵀ = BᵀAᵀ, symmetric matrices and AᵀA, block multiplication."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- use the properties of the transpose, in particular $(AB)^T = B^T A^T$;
- recognise symmetric matrices and prove that $A^T A$ and $AA^T$ are always symmetric;
- split matrices into blocks and multiply block by block like matrices of numbers;
- use $A^T A$ to compute all dot products between data columns.

</div>

## A motivating example

Four students are measured on two (standardised) features: hours of self-study and number of homework sets handed in. Record them as a $4 \times 2$ data matrix $X$, one column per feature:

$$
X = \begin{bmatrix} 1 & 2 \\ 0 & 1 \\ 1 & 0 \\ 2 & 1 \end{bmatrix}.
$$

To see how much the two features "go together", compute the dot product of the two columns: $1\cdot2 + 0\cdot1 + 1\cdot0 + 2\cdot1 = 4$. Together with the squared lengths of the columns ($6$ and $6$), all three numbers fit in one product:

$$
X^T X = \begin{bmatrix} 6 & 4 \\ 4 & 6 \end{bmatrix}.
$$

This matrix is symmetric about its diagonal. This lesson explains why, and why $X^T X$ appears everywhere in statistics and machine learning.

## Properties of the transpose

<div class="textbook-theorem" markdown="1">
**Theorem 1.** For matrices of compatible sizes and a number $c$:

1. $(A^T)^T = A$;
2. $(A + B)^T = A^T + B^T$ and $(cA)^T = c A^T$;
3. $(AB)^T = B^T A^T$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) and (2) follow directly from $(A^T)_{ij} = a_{ji}$. For (3), let $A$ be $m \times n$ and $B$ be $n \times p$. Entry $(i, j)$ of $(AB)^T$ is entry $(j, i)$ of $AB$, namely $\sum_k a_{jk} b_{ki}$. Entry $(i, j)$ of $B^T A^T$ is $\sum_k (B^T)_{ik} (A^T)_{kj} = \sum_k b_{ki} a_{jk}$. The sums agree.
</div>

Note the reversed order, as in $(AB)^{-1} = B^{-1}A^{-1}$. For three matrices, $(ABC)^T = C^T B^T A^T$.

Dot products and transposes are linked by a frequently used identity: for $x \in \mathbb{R}^n$, $y \in \mathbb{R}^m$ and $A$ of size $m \times n$,

$$
(Ax) \cdot y = (Ax)^T y = x^T A^T y = x \cdot (A^T y).
$$

This identity is a coordinate-free way to define the transpose, and it will be used often in Chapters 07 and 10.

## Symmetric matrices

<div class="textbook-definition" markdown="1">
**Definition 1 (Symmetric, skew-symmetric).** A square matrix $A$ is *symmetric* if $A^T = A$, i.e. $a_{ij} = a_{ji}$ for all $i, j$. It is *skew-symmetric* if $A^T = -A$.
</div>

A symmetric matrix is its own mirror image across the main diagonal. Examples: a table of distances between cities (from $i$ to $j$ equals from $j$ to $i$), the adjacency matrix of an undirected graph, a covariance matrix.

<div class="textbook-theorem" markdown="1">
**Theorem 2.** For every $m \times n$ matrix $A$, the matrices $A^T A$ (order $n$) and $A A^T$ (order $m$) are symmetric. Moreover entry $(i, j)$ of $A^T A$ is the dot product of columns $i$ and $j$ of $A$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $(A^T A)^T = A^T (A^T)^T = A^T A$ by Theorem 1, and likewise for $AA^T$. Entry $(i, j)$ of $A^T A$ is row $i$ of $A^T$ (that is, column $i$ of $A$) dotted with column $j$ of $A$.
</div>

<div class="textbook-theorem" markdown="1">
**Proposition 1.** Every square matrix $A$ is uniquely the sum of a symmetric and a skew-symmetric matrix:

$$
A = \underbrace{\tfrac12 (A + A^T)}_{\text{symmetric}} + \underbrace{\tfrac12 (A - A^T)}_{\text{skew-symmetric}} .
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Theorem 1 shows directly that the two terms have the stated properties. If $A = S + K = S' + K'$ with $S, S'$ symmetric and $K, K'$ skew-symmetric, then $S - S' = K' - K$ is both symmetric and skew-symmetric, so it equals its own negative and is therefore $0$.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** $A = \begin{bmatrix} 1 & 4 \\ 2 & 3 \end{bmatrix}$ has symmetric part $\begin{bmatrix} 1 & 3 \\ 3 & 3 \end{bmatrix}$ and skew-symmetric part $\begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$. The skew part is the clockwise rotation by $90^\circ$; it contributes nothing to $x^T A x$, because $x^T K x$ is a number equal to its own transpose $x^T K^T x = -x^T K x$, hence 0. This matters for quadratic forms in Chapter 10.
</div>

## Block matrices

A large matrix can be cut into *blocks* by horizontal and vertical lines. If the column partition of $A$ matches the row partition of $B$, then $AB$ can be computed block by block exactly as for matrices of numbers, keeping the order in each block product:

$$
\begin{bmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{bmatrix}
\begin{bmatrix} B_{11} & B_{12} \\ B_{21} & B_{22} \end{bmatrix}
= \begin{bmatrix} A_{11}B_{11} + A_{12}B_{21} & A_{11}B_{12} + A_{12}B_{22} \\ A_{21}B_{11} + A_{22}B_{21} & A_{21}B_{12} + A_{22}B_{22} \end{bmatrix}.
$$

Reason: entry $(i, j)$ of $AB$ is $\sum_k a_{ik} b_{kj}$; split the sum over $k$ into the pieces belonging to the column blocks of $A$; each piece is an entry of one block product.

<div class="textbook-example" markdown="1">
**Example 2.** Let $A = \begin{bmatrix} A_{11} & I \\ 0 & 2I \end{bmatrix}$ and $B = \begin{bmatrix} I & 0 \\ C & I \end{bmatrix}$ with $2 \times 2$ blocks, $A_{11} = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$, $C = \begin{bmatrix} 1 & 1 \\ 2 & 0 \end{bmatrix}$. Block multiplication gives

$$
AB = \begin{bmatrix} A_{11} + C & I \\ 2C & 2I \end{bmatrix} = \begin{bmatrix} 2 & 3 & 1 & 0 \\ 5 & 4 & 0 & 1 \\ 2 & 2 & 2 & 0 \\ 4 & 0 & 0 & 2 \end{bmatrix}.
$$

We only add two $2 \times 2$ matrices and double $C$, instead of performing 64 multiplications of numbers.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (block diagonal inverse).** If $M = \begin{bmatrix} A & 0 \\ 0 & D \end{bmatrix}$ with $A, D$ square and invertible, then $M^{-1} = \begin{bmatrix} A^{-1} & 0 \\ 0 & D^{-1} \end{bmatrix}$: block multiplication gives $I$. For example $\begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}^{-1} = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}$ and $\begin{bmatrix} 3 & 0 \\ 1 & 1 \end{bmatrix}^{-1} = \begin{bmatrix} 1/3 & 0 \\ -1/3 & 1 \end{bmatrix}$ give at once the inverse of the $4 \times 4$ block diagonal matrix built from them.
</div>

## Application: Gram and covariance matrices

In machine learning, a data matrix $X$ has $m$ rows (samples) and $n$ columns (features). The $n \times n$ matrix $X^T X$ is the *Gram matrix* of the columns. If each column has had its mean subtracted, then $\tfrac{1}{m-1} X^T X$ is the *covariance matrix*: the diagonal holds the variance of each feature, the off-diagonal entries the covariance between two features. It is symmetric by Theorem 2. Linear regression (Chapter 08) solves $X^T X\, \beta = X^T y$, and PCA (Chapter 11) finds the eigenvectors of the covariance matrix.

Block matrices are also how libraries multiply large matrices: they split them into blocks that fit the CPU cache, or distribute them over several machines, each computing some block products.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter03/phep_toan_ma_tran.html?mode=T" title="Interactive: transpose and symmetric matrices" description="Click an entry of A to see where it goes in Aᵀ; the A + Aᵀ tab builds a symmetric matrix (Vietnamese UI)." height="560px" %}

## Exercises

**Exercise 1 (basic).** For $A = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}$, $B = \begin{bmatrix} 3 & 0 \\ 1 & 1 \end{bmatrix}$, check that $(AB)^T = B^T A^T$ and $(AB)^T \ne A^T B^T$.

<details>
<summary>Answer</summary>

$AB = \begin{bmatrix} 5 & 2 \\ 1 & 1 \end{bmatrix}$, $(AB)^T = \begin{bmatrix} 5 & 1 \\ 2 & 1 \end{bmatrix} = B^T A^T$, while $A^T B^T = \begin{bmatrix} 3 & 1 \\ 6 & 3 \end{bmatrix}$.

</details>

**Exercise 2 (basic).** Find $a, b, c$ so that $\begin{bmatrix} 1 & a & 3 \\ 2 & 4 & b \\ c & 5 & 6 \end{bmatrix}$ is symmetric.

<details>
<summary>Answer</summary>

$a = 2$, $b = 5$, $c = 3$.

</details>

**Exercise 3 (applied).** Prove: if $A, B$ are symmetric of the same order, then $AB$ is symmetric if and only if $AB = BA$.

<details>
<summary>Answer</summary>

$(AB)^T = B^T A^T = BA$. So $(AB)^T = AB$ if and only if $BA = AB$.

</details>

**Exercise 4 (applied).** Compute $XX^T$ for $X$ from the opening example. What does entry $(i, j)$ mean?

<details>
<summary>Answer</summary>

$XX^T = \begin{bmatrix} 5 & 2 & 1 & 4 \\ 2 & 1 & 0 & 1 \\ 1 & 0 & 1 & 2 \\ 4 & 1 & 2 & 5 \end{bmatrix}$. Entry $(i, j)$ is the dot product of students $i$ and $j$ (two rows), a measure of how similar they are.

</details>

**Exercise 5 (advanced).** Let $M = \begin{bmatrix} A & B \\ 0 & D \end{bmatrix}$ with $A, D$ square and invertible. Find $M^{-1}$ in block form.

<details>
<summary>Answer</summary>

$M^{-1} = \begin{bmatrix} A^{-1} & -A^{-1} B D^{-1} \\ 0 & D^{-1} \end{bmatrix}$. Check by block multiplication: block $(1, 2)$ of $MM^{-1}$ is $-AA^{-1}BD^{-1} + BD^{-1} = 0$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $(AB)^T = B^T A^T$; $(Ax)\cdot y = x \cdot (A^T y)$.
- Symmetric: $A^T = A$. $A^TA$ and $AA^T$ are always symmetric; $A^TA$ holds all dot products between the columns of $A$.
- Every square matrix = symmetric part + skew-symmetric part.
- Multiply block by block like numbers, keeping the order in each block product.
</div>
