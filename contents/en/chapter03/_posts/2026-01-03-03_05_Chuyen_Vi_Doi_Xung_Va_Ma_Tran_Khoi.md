---
layout: post
title: "Transpose, symmetric matrices and block matrices"
chapter: '03'
order: 5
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

## 1. Opening Problem

Four students are measured on two (standardised) features: hours of self-study and number of homework sets handed in. Record them as a $4 \times 2$ data matrix $X$, one column per feature:

$$
X = \begin{bmatrix} 1 & 2 \\ 0 & 1 \\ 1 & 0 \\ 2 & 1 \end{bmatrix}.
$$

To see how much the two features "go together", compute the dot product of the two columns: $1\cdot2 + 0\cdot1 + 1\cdot0 + 2\cdot1 = 4$. Together with the squared lengths of the columns ($6$ and $6$), all three numbers fit in one product:

$$
X^T X = \begin{bmatrix} 6 & 4 \\ 4 & 6 \end{bmatrix}.
$$

This matrix is symmetric across its main diagonal.

**Question:** Why is $X^T X$ always symmetric for any matrix $X$ (even non-square), how does the transpose interact with matrix multiplication, and how can we partition large matrices into smaller *blocks* to compute products and inverses cleanly?

## 2. Intuition and Exploration

Transposing $A \mapsto A^T$ reflects a matrix across its main diagonal: rows become columns, columns become rows. From the dot-product perspective, the transpose lets us move a matrix from one side of a dot product to the other:

$$
(Ax) \cdot y = x \cdot (A^T y).
$$

When transposing a product $AB$, the order reverses to $B^T A^T$, just like $(AB)^{-1} = B^{-1}A^{-1}$: the rows of $AB$ come from $A$ (on the left) and the columns from $B$ (on the right), so the columns of $(AB)^T$ must be built from the rows of $B^T$ and columns of $A^T$. That reversal rule immediately explains why $(A^T A)^T = A^T (A^T)^T = A^T A$ is always symmetric!

Meanwhile, when a matrix has block structure (many zeros, identity blocks $I$, or dimensions too large for a CPU cache), we slice it horizontally and vertically into *blocks*. Whenever the column partition of $A$ matches the row partition of $B$, block multiplication works just like ordinary matrix multiplication—simply preserving left-to-right order in each block product.

### Interactive Exploration

{% include interactive-frame.html path="interactives/chapter03/phep_toan_ma_tran.html?mode=T&lang=en" title="Interactive: transpose and symmetric matrices" description="Click an entry of A to see where it goes in Aᵀ; the A + Aᵀ tab builds a symmetric matrix." height="560px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Properties of the transpose).** For matrices of compatible sizes and a number $c$:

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

<div class="textbook-definition" markdown="1">
**Definition 1 (Symmetric, skew-symmetric).** A square matrix $A$ is *symmetric* if $A^T = A$, i.e. $a_{ij} = a_{ji}$ for all $i, j$. It is *skew-symmetric* if $A^T = -A$.
</div>

A symmetric matrix is its own mirror image across the main diagonal. Examples: a table of distances between cities (from $i$ to $j$ equals from $j$ to $i$), the adjacency matrix of an undirected graph, a covariance matrix.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Symmetry of $A^T A$ and $AA^T$).** For every $m \times n$ matrix $A$, the matrices $A^T A$ (order $n$) and $A A^T$ (order $m$) are symmetric. Moreover entry $(i, j)$ of $A^T A$ is the dot product of columns $i$ and $j$ of $A$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $(A^T A)^T = A^T (A^T)^T = A^T A$ by Theorem 1, and likewise for $AA^T$. Entry $(i, j)$ of $A^T A$ is row $i$ of $A^T$ (that is, column $i$ of $A$) dotted with column $j$ of $A$.
</div>

<div class="textbook-theorem" markdown="1">
**Proposition 1 (Symmetric–skew-symmetric decomposition).** Every square matrix $A$ is uniquely the sum of a symmetric and a skew-symmetric matrix:

$$
A = \underbrace{\tfrac12 (A + A^T)}_{\text{symmetric}} + \underbrace{\tfrac12 (A - A^T)}_{\text{skew-symmetric}} .
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Theorem 1 shows directly that the two terms have the stated properties. If $A = S + K = S' + K'$ with $S, S'$ symmetric and $K, K'$ skew-symmetric, then $S - S' = K' - K$ is both symmetric and skew-symmetric, so it equals its own negative and is therefore $0$.
</div>

<div class="textbook-theorem" markdown="1">
**Proposition 2 (Block matrix multiplication).** If the column partition of $A$ matches the row partition of $B$, then $AB$ can be computed block by block exactly as for matrices of numbers, keeping the order in each block product:

$$
\begin{bmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{bmatrix}
\begin{bmatrix} B_{11} & B_{12} \\ B_{21} & B_{22} \end{bmatrix}
= \begin{bmatrix} A_{11}B_{11} + A_{12}B_{21} & A_{11}B_{12} + A_{12}B_{22} \\ A_{21}B_{11} + A_{22}B_{21} & A_{21}B_{12} + A_{22}B_{22} \end{bmatrix}.
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Entry $(i, j)$ of $AB$ is $\sum_k a_{ik} b_{kj}$; split the sum over $k$ into the pieces belonging to the column blocks of $A$; each piece is the corresponding entry of one block product.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (symmetric–skew decomposition).** $A = \begin{bmatrix} 1 & 4 \\ 2 & 3 \end{bmatrix}$ has symmetric part $\begin{bmatrix} 1 & 3 \\ 3 & 3 \end{bmatrix}$ and skew-symmetric part $\begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$. The skew part is the clockwise rotation by $90^\circ$; it contributes nothing to $x^T A x$, because $x^T K x$ is a number equal to its own transpose $x^T K^T x = -x^T K x$, hence 0. This matters for quadratic forms in Chapter 10.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (block multiplication).** Let $A = \begin{bmatrix} A_{11} & I \\ 0 & 2I \end{bmatrix}$ and $B = \begin{bmatrix} I & 0 \\ C & I \end{bmatrix}$ with $2 \times 2$ blocks, $A_{11} = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$, $C = \begin{bmatrix} 1 & 1 \\ 2 & 0 \end{bmatrix}$. Block multiplication gives

$$
AB = \begin{bmatrix} A_{11} + C & I \\ 2C & 2I \end{bmatrix} = \begin{bmatrix} 2 & 3 & 1 & 0 \\ 5 & 4 & 0 & 1 \\ 2 & 2 & 2 & 0 \\ 4 & 0 & 0 & 2 \end{bmatrix}.
$$

We only add two $2 \times 2$ matrices and double $C$, instead of performing 64 multiplications of numbers.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (block diagonal inverse).** If $M = \begin{bmatrix} A & 0 \\ 0 & D \end{bmatrix}$ with $A, D$ square and invertible, then $M^{-1} = \begin{bmatrix} A^{-1} & 0 \\ 0 & D^{-1} \end{bmatrix}$: block multiplication gives $I$. For example $\begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}^{-1} = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}$ and $\begin{bmatrix} 3 & 0 \\ 1 & 1 \end{bmatrix}^{-1} = \begin{bmatrix} 1/3 & 0 \\ -1/3 & 1 \end{bmatrix}$ give at once the inverse of the $4 \times 4$ block diagonal matrix built from them.
</div>

## 5. Applications

- **Gram and covariance matrices:** In machine learning, a data matrix $X$ has $m$ rows (samples) and $n$ columns (features). The $n \times n$ matrix $X^T X$ is the *Gram matrix* of the columns. If each column has had its mean subtracted, then $\tfrac{1}{m-1} X^T X$ is the *covariance matrix*: the diagonal holds the variance of each feature, the off-diagonal entries the covariance between two features. It is symmetric by Theorem 2. Linear regression (Chapter 08) solves $X^T X\, \beta = X^T y$, and PCA (Chapter 11) finds the eigenvectors of the covariance matrix.
- **High-performance computing:** Block matrices are how libraries (BLAS/LAPACK) multiply large matrices: they split them into blocks that fit the CPU's L1/L2 cache, or distribute them across multiple machines or GPUs, each computing some block products.

## 6. Exercises and Extensions

**Tier 1 — Recognition & Basic Computation.** Let $A = \begin{bmatrix} 1 & 3 \\ -2 & 4 \end{bmatrix}$. Write the decomposition $A = S + K$ into a symmetric matrix $S$ and a skew-symmetric matrix $K$.

<details markdown="1">
<summary>Answer & Hint</summary>

$$S = \tfrac12(A + A^T) = \begin{bmatrix} 1 & 1/2 \\ 1/2 & 4 \end{bmatrix}, \qquad K = \tfrac12(A - A^T) = \begin{bmatrix} 0 & 5/2 \\ -5/2 & 0 \end{bmatrix}.$$
Check: $S + K = A$, $S^T = S$, $K^T = -K$.

</details>

**Tier 2 — Conceptual Understanding & Explanation.** Suppose an $m \times n$ matrix $A$ satisfies $A^T A = 0$. Without expanding complicated sums, use the meaning of the diagonal entries of $A^T A$ to explain why $A$ must be the zero matrix ($A = 0$).

<details markdown="1">
<summary>Answer & Hint</summary>

By Theorem 2, the $(j, j)$ diagonal entry of $A^T A$ is the dot product of column $j$ of $A$ with itself, namely $\|a_j\|^2 = \sum_{i=1}^m a_{ij}^2$. Since $A^T A = 0$, we have $\|a_j\|^2 = 0$ for every $j$, forcing every entry $a_{ij} = 0$, so $A = 0$.

</details>

**Tier 3 — Applied & Multi-Step Problem Solving.** Given a centered $3 \times 2$ data matrix (3 samples, 2 zero-mean features) $X = \begin{bmatrix} 2 & -1 \\ 0 & 2 \\ -2 & -1 \end{bmatrix}$, compute the sample covariance matrix $\Sigma = \tfrac{1}{3-1} X^T X$. Do these two features have positive, negative, or zero correlation?

<details markdown="1">
<summary>Answer & Hint</summary>

$X^T X = \begin{bmatrix} 8 & 0 \\ 0 & 6 \end{bmatrix}$, so $\Sigma = \begin{bmatrix} 4 & 0 \\ 0 & 3 \end{bmatrix}$. The off-diagonal entry is $0$, so the covariance (and correlation) between the two features is $0$ (they are orthogonal).

</details>

**Tier 4 — Proof & Rigorous Reasoning.** Suppose $A$ is symmetric ($A^T = A$) and invertible. Prove that $A^{-1}$ is also symmetric.

<details markdown="1">
<summary>Answer & Hint</summary>

By Theorem 2 (Lesson 3.3), $(A^{-1})^T = (A^T)^{-1}$. Since $A$ is symmetric, $A^T = A$, so $(A^{-1})^T = A^{-1}$. Hence $A^{-1}$ is symmetric.

</details>

**Tier 5 — Extension & Exploration (Open-Ended).** The block elimination formula involving the *Schur complement* $S = D - CA^{-1}B$ (see Exercise 11 below) is central to Kalman filtering, Gaussian Processes, and sparse linear solvers. Verify by block multiplication the block $LDU$ factorization of $M = \begin{bmatrix} A & B \\ C & D \end{bmatrix}$ when $A$ is invertible:
$$M = \begin{bmatrix} I & 0 \\ CA^{-1} & I \end{bmatrix} \begin{bmatrix} A & 0 \\ 0 & S \end{bmatrix} \begin{bmatrix} I & A^{-1}B \\ 0 & I \end{bmatrix}.$$

---

**Additional Practice.**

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

**Exercise 6 (basic).** Let $A = \begin{bmatrix} 1 & 2 \\ -1 & 3 \\ 0 & 4 \end{bmatrix}$. Compute $A^T A$ and $A A^T$, and verify that both are symmetric.

<details markdown="1">
<summary>Answer & Hint</summary>

$$A^T A = \begin{bmatrix} 2 & -1 \\ -1 & 29 \end{bmatrix},\quad A A^T = \begin{bmatrix} 5 & 5 & 8 \\ 5 & 10 & 12 \\ 8 & 12 & 16 \end{bmatrix}.$$
Both satisfy $M^T = M$.

</details>

**Exercise 7 (basic).** A square matrix $K$ is skew-symmetric if $K^T = -K$. Give a nonzero $3 \times 3$ example and prove that all diagonal entries of $K$ must be $0$.

<details markdown="1">
<summary>Answer & Hint</summary>

Example: $K = \begin{bmatrix} 0 & 2 & -1 \\ -2 & 0 & 5 \\ 1 & -5 & 0 \end{bmatrix}$.
Proof: $(K^T)_{ii} = k_{ii} = -k_{ii} \implies 2k_{ii} = 0 \implies k_{ii} = 0$.

</details>

**Exercise 8 (applied).** Use block multiplication to compute $\begin{bmatrix} I_2 & A \\ 0 & I_2 \end{bmatrix} \begin{bmatrix} I_2 & B \\ 0 & I_2 \end{bmatrix}$ where $A, B$ are $2 \times 2$ matrices.

<details markdown="1">
<summary>Answer & Hint</summary>

$$\begin{bmatrix} I_2 & A \\ 0 & I_2 \end{bmatrix} \begin{bmatrix} I_2 & B \\ 0 & I_2 \end{bmatrix} = \begin{bmatrix} I_2 & A + B \\ 0 & I_2 \end{bmatrix}.$$

</details>

**Exercise 9 (applied).** Prove that if $A$ is invertible, then $A^T$ is invertible and $(A^T)^{-1} = (A^{-1})^T$.

<details markdown="1">
<summary>Answer & Hint</summary>

Taking transposes of $AA^{-1} = I$ and $A^{-1}A = I$ gives $(A^{-1})^T A^T = I$ and $A^T (A^{-1})^T = I$. Hence $(A^T)^{-1} = (A^{-1})^T$.

</details>

**Exercise 10 (applied).** Prove that every square matrix $A$ can be written uniquely as $A = S + K$, where $S$ is symmetric ($S^T = S$) and $K$ is skew-symmetric ($K^T = -K$).

<details markdown="1">
<summary>Answer & Hint</summary>

Set $S = \tfrac12(A + A^T)$ and $K = \tfrac12(A - A^T)$. Clearly $S^T = S$, $K^T = -K$, and $S + K = A$. For uniqueness, $A = S_1 + K_1 \implies A^T = S_1 - K_1$, forcing $S_1 = \tfrac12(A + A^T) = S$ and $K_1 = \tfrac12(A - A^T) = K$.

</details>

**Exercise 11 (advanced).** Consider the block matrix $M = \begin{bmatrix} A & B \\ C & D \end{bmatrix}$ with $A$ square and invertible. In the block elimination:
$$\begin{bmatrix} I & 0 \\ -CA^{-1} & I \end{bmatrix} \begin{bmatrix} A & B \\ C & D \end{bmatrix} = \begin{bmatrix} A & B \\ 0 & S \end{bmatrix},$$
find the block $S$ (called the Schur complement of $A$ in $M$).

<details markdown="1">
<summary>Answer & Hint</summary>

Multiplying the blocks gives $-CA^{-1}A + C = 0$ in the $(2,1)$ block and $S = D - C A^{-1} B$ in the $(2,2)$ block.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $(AB)^T = B^T A^T$; $(Ax)\cdot y = x \cdot (A^T y)$.
- Symmetric: $A^T = A$. $A^TA$ and $AA^T$ are always symmetric; $A^TA$ holds all dot products between the columns of $A$.
- Every square matrix = symmetric part + skew-symmetric part.
- Multiply block by block like numbers, keeping the order in each block product.
</div>
