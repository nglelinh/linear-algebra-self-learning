---
layout: post
title: "Matrix multiplication: four views"
chapter: '03'
order: 2
lang: en
categories:
- chapter03
lesson_type: required
excerpt: "Computing AB by entries, by columns, by rows and as a sum of column–row products; matrix multiplication is composition of transformations."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- compute $AB$ in four ways: entries, columns, rows, sum of column–row products;
- choose the view that best reveals the column space, row structure, or rank of a product;
- explain a matrix product as the composition of two transformations, and why $AB \ne BA$ geometrically.

</div>

## 1. Opening Problem

In the plane, the $90^\circ$ counterclockwise rotation sends $e_1 = (1, 0)$ to $(0, 1)$ and $e_2 = (0, 1)$ to $(-1, 0)$. The horizontal shear keeps $e_1$ and pushes $e_2$ to $(1, 1)$. Recording the images of $e_1, e_2$ as columns gives two matrices

$$
R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}, \qquad S = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}.
$$

Shear then rotate, or rotate then shear: does the unit square land in the same place? With matrices, $RS = \begin{bmatrix} 0 & -1 \\ 1 & 1 \end{bmatrix}$ while $SR = \begin{bmatrix} 1 & -1 \\ 1 & 0 \end{bmatrix}$. The results differ.

**Question:** Why does the seemingly mechanical formula for matrix multiplication correspond exactly to performing two transformations one after the other, and besides computing each entry $(AB)_{ij}$ individually, what other views reveal the structure of $AB$ at a glance?

## 2. Intuition and Exploration

A matrix product $AB$ is a single sum $\sum_k a_{ik} b_{kj}$ organized in four different ways, depending on whether you want to read **one entry**, **one column**, **one row**, or **the entire matrix as a sum of rank-1 layers**:

1. **By entries:** Dot row $i$ of $A$ with column $j$ of $B$. Handy when you only need a few entries.
2. **By columns:** Each column of $AB$ is $A b_j$—a linear combination of the columns of $A$. This immediately shows that the column space of $AB$ sits inside the column space of $A$.
3. **By rows:** Each row of $AB$ is $(\text{row } i \text{ of } A)B$—a linear combination of the rows of $B$. This is why elementary row operations are left multiplications.
4. **Sum of column–row products (outer products):** Pair column $k$ of $A$ with row $k$ of $B$ into a matrix of rank at most $1$, and add all $n$ layers.

Geometrically, every $m \times n$ matrix $A$ defines a map $x \mapsto Ax$ from $\mathbb{R}^n$ to $\mathbb{R}^m$, where column $j$ of $A$ is the image of $e_j$. Applying $B$ first and then $A$ sends $x$ to $Bx$ and then to $A(Bx) = (AB)x$. Read right to left: $B$ sits on the right, so $B$ acts first.

### Interactive Exploration

{% include interactive-frame.html path="interactives/chapter03/phep_toan_ma_tran.html?mode=mul&lang=en" title="Interactive: four views of matrix multiplication" description="Pick a view: row · column, by columns, by rows, or a sum of column × row products." height="560px" %}

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=compose&lang=en" title="Interactive: multiplying matrices composes two maps" description="Apply B, then A to the plane; compare AB and BA." height="640px" %}

### Short Video: Matrix multiplication is composition

{% include reel.html src="composition-grid.mp4" caption="A shear A followed by a rotation B is exactly the single matrix BA; swap the order and the flag lands elsewhere, so AB ≠ BA. Each column of BA is B times a column of A. Silent version; on-screen text in Vietnamese." %}

## 3. Formal Definitions and Main Results

**View 1 (by entries).** This is the definition from Lesson 3.1: $(AB)_{ij}$ is the dot product of row $i$ of $A$ with column $j$ of $B$. Use it when you need only a few entries, or for small matrices by hand.

<div class="textbook-theorem" markdown="1">
**Proposition 1 (View 2 — by columns).** If $B = [b_1 \ \cdots \ b_p]$ then $AB = [A b_1 \ \cdots \ A b_p]$. Each column of $AB$ is a linear combination of the columns of $A$, with coefficients from the corresponding column of $B$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Entry $i$ of column $j$ of $AB$ is $\sum_k a_{ik} b_{kj}$, which is also entry $i$ of $A b_j$. By Definition 3 of Lesson 3.1, $A b_j = \sum_k b_{kj} a_k$ is a combination of the columns $a_k$ of $A$.
</div>

Consequence: every column of $AB$ lies in the span of the columns of $A$. Use this view for questions about the *column space*, or when solving several systems $Ax = b_j$ at once.

<div class="textbook-theorem" markdown="1">
**Proposition 2 (View 3 — by rows).** Row $i$ of $AB$ equals (row $i$ of $A$) times $B$. Each row of $AB$ is a linear combination of the rows of $B$, with coefficients from the corresponding row of $A$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Entry $j$ of row $i$ of $AB$ is $\sum_k a_{ik} b_{kj}$, the $j$-th component of the row vector $\sum_k a_{ik}\,(\text{row } k \text{ of } B)$.
</div>

Elementary row operations are left multiplications by a matrix (Lesson 3.4) precisely because of this view.

<div class="textbook-theorem" markdown="1">
**Proposition 3 (View 4 — sum of column–row / outer products).** Let $a_k$ be column $k$ of $A$ and $r_k$ row $k$ of $B$. Then

$$
AB = a_1 r_1 + a_2 r_2 + \cdots + a_n r_n ,
$$

where each $a_k r_k$ (column times row) is an $m \times p$ matrix of rank at most 1.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Entry $(i, j)$ of $a_k r_k$ is $a_{ik} b_{kj}$. Summing over $k$ gives $\sum_k a_{ik} b_{kj} = (AB)_{ij}$.
</div>

This view underlies the SVD in Chapter 11: a matrix is written as a sum of rank-1 matrices, and keeping the few largest terms compresses data.

Each $m \times n$ matrix $A$ gives a transformation $x \mapsto Ax$ from $\mathbb{R}^n$ to $\mathbb{R}^m$. Column $j$ of $A$ is the image of $e_j$ (the vector with 1 in position $j$): $A e_j = a_j$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Product is composition).** For every $x$, $(AB)x = A(Bx)$. Applying $AB$ to $x$ is the same as applying $B$ first, then $A$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** View $x$ as a one-column matrix and use associativity (Theorem 3, Lesson 3.1).
</div>

Mind the order: in $AB$, the transformation $B$ stands on the right and acts **first**. Read from right to left, as in a composition $f(g(x))$.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (four ways to the same product).** $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$, $B = \begin{bmatrix} 5 & 6 \\ 7 & 8 \end{bmatrix}$.

- Entries: $(AB)_{11} = 1\cdot5 + 2\cdot7 = 19$, $(AB)_{12} = 22$, $(AB)_{21} = 43$, $(AB)_{22} = 50$.
- Columns: column 1 of $AB$ is $5(1, 3) + 7(2, 4) = (19, 43)$.
- Rows: row 2 of $AB$ is $3(5, 6) + 4(7, 8) = (43, 50)$.
- Column–row:

$$
\begin{bmatrix} 1 \\ 3 \end{bmatrix}\begin{bmatrix} 5 & 6 \end{bmatrix} + \begin{bmatrix} 2 \\ 4 \end{bmatrix}\begin{bmatrix} 7 & 8 \end{bmatrix} = \begin{bmatrix} 5 & 6 \\ 15 & 18 \end{bmatrix} + \begin{bmatrix} 14 & 16 \\ 28 & 32 \end{bmatrix} = \begin{bmatrix} 19 & 22 \\ 43 & 50 \end{bmatrix}.
$$
</div>

<div class="textbook-example" markdown="1">
**Example 2 (the opening example as pictures).** $RS$ is shear first, rotation second. The unit square is sheared into the parallelogram with vertices $(1, 0), (2, 1), (1, 1)$, then rotated by $90^\circ$: the columns of $RS$ are $R(1, 0) = (0, 1)$ and $R(1, 1) = (-1, 1)$.

$SR$ is rotation first, shear second. The square is rotated to the square with sides $(0, 1)$ and $(-1, 0)$, then sheared horizontally: $S(0, 1) = (1, 1)$ and $S(-1, 0) = (-1, 0)$. The final parallelogram leans the other way. The two operations cannot be swapped, so $RS \ne SR$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (two rotations).** The rotation by angle $\alpha$ has matrix $R_\alpha = \begin{bmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{bmatrix}$. Rotating by $\beta$ and then by $\alpha$ is rotating by $\alpha + \beta$, so $R_\alpha R_\beta = R_{\alpha+\beta}$. Multiplying out and comparing entry $(1, 1)$:

$$
\cos\alpha\cos\beta - \sin\alpha\sin\beta = \cos(\alpha + \beta).
$$

The trigonometric addition formula is a matrix product. Here $R_\alpha R_\beta = R_\beta R_\alpha$: rotations about the same origin commute.
</div>

## 5. Applications

- **Neural networks and nonlinear activations:** A two-layer linear neural network computes $y = W_2 (W_1 x)$. By Theorem 1 this equals a single layer with matrix $W = W_2 W_1$. That is why deep networks need nonlinear activations between layers; otherwise extra layers add no expressive power.
- **Chain rule and backpropagation:** During training, the derivative of a composition of transformations is a product of Jacobian matrices (the chain rule in the Calculus course), and deep-learning libraries evaluate these products right-to-left or left-to-right depending on computational cost.
- **Data compression via rank-1 sums (View 4):** A $1000 \times 1000$ grayscale image can be closely approximated by a sum of just a few dozen outer products $a_k r_k$ rather than storing all $10^6$ pixels (the foundation of SVD in Chapter 11).

## 6. Exercises and Extensions

**Tier 1 — Recognition & Basic Computation.** Let $A = \begin{bmatrix} 1 & -1 \\ 2 & 0 \\ 0 & 3 \end{bmatrix}$ and $B = \begin{bmatrix} 2 & 4 \\ -1 & 3 \end{bmatrix}$. Use the column view to compute column 1 of $AB$, and use the row view to compute row 3 of $AB$.

<details markdown="1">
<summary>Answer & Hint</summary>

- Column 1 of $AB$: $2\begin{bmatrix} 1 \\ 2 \\ 0 \end{bmatrix} - 1\begin{bmatrix} -1 \\ 0 \\ 3 \end{bmatrix} = \begin{bmatrix} 3 \\ 4 \\ -3 \end{bmatrix}$.
- Row 3 of $AB$: $0\begin{bmatrix} 2 & 4 \end{bmatrix} + 3\begin{bmatrix} -1 & 3 \end{bmatrix} = \begin{bmatrix} -3 & 9 \end{bmatrix}$.

</details>

**Tier 2 — Conceptual Understanding & Explanation.** Let $M = \begin{bmatrix} 2 & 4 & -6 \\ -1 & -2 & 3 \\ 3 & 6 & -9 \end{bmatrix}$. Without Gaussian elimination, use View 4 (outer products) to explain why any matrix whose columns are scalar multiples of one another can be written as a single outer product $uv^T$. Find such a pair $u, v$.

<details markdown="1">
<summary>Answer & Hint</summary>

Column 2 is $2$ times column 1, and column 3 is $-3$ times column 1. Thus $M$ is formed by a single base column $u = (2, -1, 3)^T$ multiplied by the coefficient row $v^T = (1, 2, -3)$:
$$M = \begin{bmatrix} 2 \\ -1 \\ 3 \end{bmatrix}\begin{bmatrix} 1 & 2 & -3 \end{bmatrix}.$$

</details>

**Tier 3 — Applied & Multi-Step Problem Solving.** In $\mathbb{R}^2$, orthogonal projection onto the $x$-axis has matrix $P = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$, and the $90^\circ$ counterclockwise rotation is $R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$. Compute $PR$ and $RP$. For $x = (2, 3)^T$, compute $(PR)x$ and $(RP)x$ and explain the geometric difference.

<details markdown="1">
<summary>Answer & Hint</summary>

- $PR = \begin{bmatrix} 0 & -1 \\ 0 & 0 \end{bmatrix}$, so $(PR)x = (-3, 0)^T$ (rotate $(2, 3)$ to $(-3, 2)$, then project onto the $x$-axis).
- $RP = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$, so $(RP)x = (0, 2)^T$ (project $(2, 3)$ to $(2, 0)$, then rotate $90^\circ$ to $(0, 2)$).

</details>

**Tier 4 — Proof & Rigorous Reasoning.** Suppose $A$ is $m \times n$, $v \in \mathbb{R}^n$ satisfies $Av = 0$, and $B = v w^T$ is an $n \times p$ outer product for some $w \in \mathbb{R}^p$. Prove that $AB = 0$.

<details markdown="1">
<summary>Answer & Hint</summary>

By View 2 (columns), column $j$ of $B$ is $w_j v$, so column $j$ of $AB$ is $A(w_j v) = w_j (Av) = w_j \cdot 0 = 0$. Since every column of $AB$ is zero, $AB = 0$.

</details>

**Tier 5 — Extension & Exploration (Open-Ended).** For a product of three matrices $ABC$, $(AB)C$ and $A(BC)$ yield the same result, yet the number of scalar multiplications can differ dramatically when dimensions vary. Suppose $A$ is $10 \times 100$, $B$ is $100 \times 5$, and $C$ is $5 \times 50$. Count the scalar multiplications for $(AB)C$ versus $A(BC)$, and look up the *Matrix Chain Multiplication* dynamic programming algorithm used to optimize parenthesization in neural-network backpropagation.

---

**Additional Practice.**

**Exercise 1 (basic).** Compute column 2 of $AB$ for $A = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & -1 \end{bmatrix}$, $B = \begin{bmatrix} 1 & 3 \\ 2 & 0 \\ 0 & 1 \end{bmatrix}$ using only the column view.

<details>
<summary>Answer</summary>

$3(1, 0) + 0(0, 1) + 1(2, -1) = (5, -1)$.

</details>

**Exercise 2 (basic).** Write $\begin{bmatrix} 2 & 4 \\ 3 & 6 \end{bmatrix}$ as a column times a row.

<details>
<summary>Answer</summary>

$\begin{bmatrix} 2 \\ 3 \end{bmatrix}\begin{bmatrix} 1 & 2 \end{bmatrix}$. The matrix has rank 1.

</details>

**Exercise 3 (applied).** The reflection across the $x$-axis is $F = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$. Compute $FR$ and $RF$ with $R$ the $90^\circ$ rotation. Which geometric transformation is each product?

<details>
<summary>Answer</summary>

$FR = \begin{bmatrix} 0 & -1 \\ -1 & 0 \end{bmatrix}$: reflection across the line $y = -x$. $RF = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$: reflection across the line $y = x$.

</details>

**Exercise 4 (applied).** Prove: if $B$ has a zero column then $AB$ has that column zero; if $A$ has a zero row then $AB$ has that row zero.

<details>
<summary>Answer</summary>

Columns: column $j$ of $AB$ is $A b_j = A\,0 = 0$. Rows: row $i$ of $AB$ is (row $i$ of $A$)$B = 0 B = 0$.

</details>

**Exercise 5 (advanced / programming).** For two random $500 \times 500$ matrices in NumPy, compare the time of `A @ B` with a triple Python loop following the definition. Why is the gap so large although the number of multiplications is the same?

<details>
<summary>Answer</summary>

`A @ B` takes milliseconds; the Python loop takes tens of seconds. BLAS libraries organise the work in blocks that fit the cache, use the CPU's vector instructions and several cores; the cost of the Python loop is in the interpreter, not in the multiplications.

</details>

**Exercise 6 (basic).** Let $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ and $B = \begin{bmatrix} 2 & -1 \\ 1 & 3 \end{bmatrix}$. Express $AB$ as a sum of $2$ rank-1 outer products (View 4).

<details markdown="1">
<summary>Answer & Hint</summary>

$$AB = \begin{bmatrix} 1 \\ 3 \end{bmatrix}\begin{bmatrix} 2 & -1 \end{bmatrix} + \begin{bmatrix} 2 \\ 4 \end{bmatrix}\begin{bmatrix} 1 & 3 \end{bmatrix} = \begin{bmatrix} 2 & -1 \\ 6 & -3 \end{bmatrix} + \begin{bmatrix} 2 & 6 \\ 4 & 12 \end{bmatrix} = \begin{bmatrix} 4 & 5 \\ 10 & 9 \end{bmatrix}.$$

</details>

**Exercise 7 (basic).** Use the row picture (View 3) to compute the first row of $AB$ for $A = \begin{bmatrix} 2 & -1 & 3 \\ 0 & 4 & 1 \end{bmatrix}$ and $B = \begin{bmatrix} 1 & 0 \\ -2 & 5 \\ 3 & 1 \end{bmatrix}$.

<details markdown="1">
<summary>Answer & Hint</summary>

Row 1 of $AB$ is a linear combination of the rows of $B$ with coefficients from row 1 of $A$:
$$2\begin{bmatrix} 1 & 0 \end{bmatrix} - 1\begin{bmatrix} -2 & 5 \end{bmatrix} + 3\begin{bmatrix} 3 & 1 \end{bmatrix} = \begin{bmatrix} 13 & -2 \end{bmatrix}.$$

</details>

**Exercise 8 (applied).** Let $E = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ -3 & 0 & 1 \end{bmatrix}$ and let $A$ be any $3 \times 4$ matrix with rows $r_1, r_2, r_3$. Use the row view to describe the rows of $EA$.

<details markdown="1">
<summary>Answer & Hint</summary>

The rows of $EA$ are $r_1$, $r_2$, and $r_3 - 3r_1$. Left-multiplication by $E$ performs the row operation $R_3 \to R_3 - 3R_1$.

</details>

**Exercise 9 (applied).** Let $A$ be an $n \times n$ matrix and $D = \operatorname{diag}(d_1, \dots, d_n)$. Using the column and row views, describe the difference between $AD$ and $DA$.

<details markdown="1">
<summary>Answer & Hint</summary>

- In $AD$, column $j$ of $A$ is scaled by $d_j$.
- In $DA$, row $i$ of $A$ is scaled by $d_i$.

</details>

**Exercise 10 (applied).** Use View 2 (columns) to explain why every column of $AB$ is a linear combination of the columns of $A$, and deduce that $\operatorname{rank}(AB) \le \operatorname{rank}(A)$.

<details markdown="1">
<summary>Answer & Hint</summary>

Column $j$ of $AB$ is $Ab_j = \sum_k b_{kj} a_k$, a linear combination of the columns of $A$. Thus the column space of $AB$ is contained in the column space of $A$, so $\operatorname{rank}(AB) \le \operatorname{rank}(A)$.

</details>

**Exercise 11 (advanced).** Let $u, v \in \mathbb{R}^n$ be nonzero column vectors and $M = uv^T$. Prove that $M^2 = (v^T u) M$.

<details markdown="1">
<summary>Answer & Hint</summary>

By associativity of matrix multiplication:
$$M^2 = (u v^T)(u v^T) = u (v^T u) v^T.$$
Since $v^T u$ is a $1 \times 1$ scalar, it factors out:
$$M^2 = (v^T u)(u v^T) = (v^T u) M.$$

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Entries: row times column. Columns: $AB = [Ab_1 \cdots Ab_p]$. Rows: rows of $AB$ are combinations of rows of $B$. Column–row: $AB = \sum_k a_k r_k$, a sum of rank-1 matrices.
- Column $j$ of $A$ is the image of $e_j$.
- $(AB)x = A(Bx)$: a product is a composition, $B$ first then $A$; order matters, so $AB \ne BA$ in general.
</div>
