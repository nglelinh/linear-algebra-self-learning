---
layout: post
title: "Matrix operations"
chapter: '03'
order: 1
lang: en
categories:
- chapter03
lesson_type: required
excerpt: "Adding matrices, scalar multiplication, the matrix–vector product and the notation Ax = b, multiplying two matrices and transposing; when the operations are defined and their basic properties."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- add two matrices, multiply a matrix by a number, multiply two matrices and take a transpose;
- compute the matrix–vector product $Ax$ by columns and by rows, and write a Chapter 2 system as $Ax = b$;
- check the sizes of two matrices to see whether their product is defined and what size it has;
- use associativity and distributivity of matrix multiplication, and explain why matrix multiplication is not commutative.

</div>

## 1. Opening Problem

A class has three students. Their attendance, midterm and final scores form the table

$$
G = \begin{bmatrix} 8 & 7 & 9 \\ 6 & 9 & 7 \\ 10 & 8 & 6 \end{bmatrix}
$$

(each row is a student). The weights of the three score columns are $20\%$, $30\%$, $50\%$, recorded as the vector $w = (0.2, 0.3, 0.5)$. The first student's final grade is $8 \cdot 0.2 + 7 \cdot 0.3 + 9 \cdot 0.5 = 8.2$, the dot product of row 1 with $w$. Doing this for all three rows is computing $Gw = (8.2,\ 7.4,\ 7.4)$.

If the department wants to test a second grading scheme with a new weight vector $w_2 = (0.1, 0.4, 0.5)$, how can we compute the grades of all three students under both schemes in a single operation?

**Question:** How should we define the product of the score table $G$ and the weight table $W = [w_1 \ w_2]$ so that every entry carries the exact meaning of a final grade, and which familiar algebraic properties of real numbers survive—or fail—for this new operation?

## 2. Intuition and Exploration

Treating tables of numbers as algebraic objects called *matrices* splits their operations into two very different types:

- **Entrywise operations (addition and scalar multiplication):** These behave just like vector operations from Chapter 1. Two matrices of the same size are added entry by entry; multiplying a matrix by a scalar $c$ multiplies every entry by $c$. For addition and scaling, an $m \times n$ matrix is simply a long vector with $mn$ components.
- **Linear-combination operations (matrix–vector and matrix–matrix products):** When computing $Gw$, we do not multiply entry by entry; we take the *dot product* of each row of $G$ with the column $w$. Equivalently, $Ax$ is a linear combination of the columns of $A$ weighted by the entries of $x$. When we stack multiple weight vectors $w_1, w_2$ into a matrix $W$, the product $GW$ computes multiple matrix–vector products side by side: $[Gw_1 \ Gw_2]$.

Because $AB$ pairs rows of $A$ with columns of $B$, the inner dimensions must match: $(m \times n)(n \times p) = (m \times p)$. Because rows (on the left) and columns (on the right) play asymmetric roles, $AB$ and $BA$ generally differ—in fact, one may be defined while the other is not.

### Interactive Exploration

{% include interactive-frame.html path="interactives/chapter03/phep_toan_ma_tran.html?mode=add&lang=en" title="Interactive: matrix operations" description="Edit A and B; pick A + B, k·A, Aᵀ or A·B and hover over a result entry." height="560px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Matrix).** An *$m \times n$ matrix* is a table of numbers with $m$ rows and $n$ columns. The entry in row $i$, column $j$ of $A$ is written $a_{ij}$ or $(A)_{ij}$. Two matrices are equal when they have the same size and all corresponding entries are equal. An $n \times n$ matrix is a *square matrix of order $n$*.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Addition and scalar multiplication).** For $A, B$ of the same size $m \times n$ and a number $c$:

$$
(A + B)_{ij} = a_{ij} + b_{ij}, \qquad (cA)_{ij} = c\, a_{ij}.
$$

The zero matrix $0$ has all entries 0. The *identity matrix* $I_n$ is the square matrix of order $n$ with 1 on the main diagonal and 0 elsewhere.
</div>

Both operations act entry by entry, as for vectors, so they satisfy exactly the eight properties of Theorem 1, Lesson 1.1.

In Chapter 2 the augmented matrix $[A \mid b]$ was only a table of coefficients. The next definition turns the left side of a linear system into a product.

<div class="textbook-definition" markdown="1">
**Definition 3 (Matrix–vector product).** Let $A$ be an $m \times n$ matrix with columns $a_1, \dots, a_n \in \mathbb{R}^m$ and let $x \in \mathbb{R}^n$. Define

$$
Ax = x_1 a_1 + x_2 a_2 + \cdots + x_n a_n .
$$
</div>

The $i$-th component of $Ax$ is $a_{i1}x_1 + \cdots + a_{in}x_n$, the dot product of row $i$ of $A$ with $x$. So $Ax$ can be computed in two ways: by columns (a combination of columns) and by rows (dot products). These are exactly the two pictures of a system in [Lesson 2.1]({{ site.baseurl }}/contents/en/chapter02/02_01_He_Phuong_Trinh_Tuyen_Tinh/).

<div class="textbook-theorem" markdown="1">
**Theorem 1 (A system is $Ax = b$).** The system with augmented matrix $[A \mid b]$ is exactly the equation $Ax = b$: a vector $x$ solves the system if and only if $Ax = b$. In particular, the homogeneous system of [Lesson 2.5]({{ site.baseurl }}/contents/en/chapter02/02_05_He_Thuan_Nhat_Va_Nghiem_Tong_Quat/) is $Ax = 0$, and $\operatorname{Nul} A = \{x : Ax = 0\}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The $i$-th component of $Ax$ is the left side of equation $i$. So $Ax = b$ exactly when every equation holds.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Linearity).** For all $x, y \in \mathbb{R}^n$ and numbers $c, d$: $A(cx + dy) = c\,Ax + d\,Ay$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** By Definition 3, $A(cx + dy) = \sum_j (c x_j + d y_j) a_j = c \sum_j x_j a_j + d \sum_j y_j a_j$, using Theorem 1 of Lesson 1.1.
</div>

With this notation the results of Chapter 2 become much shorter. Theorem 2 of Lesson 2.1 (never exactly two solutions) is one line: if $Au = Av = b$ then $A\big((1 - t)u + tv\big) = (1 - t)b + tb = b$. Theorem 3 of Lesson 2.5 becomes: if $Ax_p = b$, every solution of $Ax = b$ has the form $x_p + x_h$ with $Ax_h = 0$. From now on the course writes linear systems as $Ax = b$.

<div class="textbook-definition" markdown="1">
**Definition 4 (Matrix product).** Let $A$ be $m \times n$ and $B$ be $n \times p$. The product $AB$ is the $m \times p$ matrix with

$$
(AB)_{ij} = a_{i1} b_{1j} + a_{i2} b_{2j} + \cdots + a_{in} b_{nj} = \sum_{k=1}^{n} a_{ik} b_{kj} .
$$

In words, entry $(i, j)$ of $AB$ is the dot product of row $i$ of $A$ with column $j$ of $B$.
</div>

The product is defined only when **the number of columns of $A$ equals the number of rows of $B$**. Mnemonic: $(m \times n)(n \times p) = (m \times p)$; the two inner numbers must agree and "cancel". For $p = 1$, $B$ is a column vector and $AB$ is the matrix–vector product of Definition 3. Moreover, column $j$ of $AB$ is $A$ times column $j$ of $B$: $AB = [A b_1 \ \cdots \ A b_p]$ (Lesson 3.2 builds on this).

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Properties of the product).** For matrices of compatible sizes and a number $c$:

1. $(AB)C = A(BC)$ (associativity);
2. $A(B + C) = AB + AC$ and $(A + B)C = AC + BC$ (distributivity);
3. $c(AB) = (cA)B = A(cB)$;
4. $I_m A = A = A I_n$ for $A$ of size $m \times n$.

In general $AB \ne BA$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** We prove associativity; the other properties are checked directly from the definition. Entry $(i, l)$ of $(AB)C$ is

$$
\sum_{j} (AB)_{ij} c_{jl} = \sum_j \sum_k a_{ik} b_{kj} c_{jl},
$$

and entry $(i, l)$ of $A(BC)$ is $\sum_k a_{ik} (BC)_{kl} = \sum_k \sum_j a_{ik} b_{kj} c_{jl}$. Both double sums contain the same terms in a different order, so they are equal.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Warning.** Two familiar facts about real numbers fail for matrices:

- $AB = 0$ does not imply $A = 0$ or $B = 0$. For example $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix} = 0$.
- $(A + B)^2 = A^2 + AB + BA + B^2$, which differs from $A^2 + 2AB + B^2$ when $AB \ne BA$.
</div>

<div class="textbook-definition" markdown="1">
**Definition 5 (Transpose).** The *transpose* of an $m \times n$ matrix $A$ is the $n \times m$ matrix $A^T$ with $(A^T)_{ij} = a_{ji}$: the rows of $A$ become the columns of $A^T$.
</div>

The dot product can be written with a transpose: $x \cdot y = x^T y$ for column vectors $x, y$. The properties of the transpose, including $(AB)^T = B^T A^T$, are in Lesson 3.5.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (matrix–vector product).** With $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \\ 0 & -1 \end{bmatrix}$ and $x = (2, -1)$: by columns, $Ax = 2(1, 3, 0) - (2, 4, -1) = (0, 2, 1)$; by rows, $1\cdot 2 + 2 \cdot(-1) = 0$, $3 \cdot 2 + 4 \cdot (-1) = 2$, $0 \cdot 2 + (-1)(-1) = 1$. Both ways give the same result.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (matrix multiplication and transpose).** Let $C = \begin{bmatrix} 1 & 0 & 2 \\ -1 & 3 & 1 \end{bmatrix}$ ($2 \times 3$) and $D = \begin{bmatrix} 3 & 1 \\ 2 & 1 \\ 1 & 0 \end{bmatrix}$ ($3 \times 2$). Then $CD$ is $2 \times 2$:

$$
CD = \begin{bmatrix} 1\cdot3 + 0\cdot2 + 2\cdot1 & 1\cdot1 + 0 + 0 \\ -3 + 6 + 1 & -1 + 3 + 0 \end{bmatrix} = \begin{bmatrix} 5 & 1 \\ 4 & 2 \end{bmatrix},
$$

while $DC$ is $3 \times 3$:

$$
DC = \begin{bmatrix} 2 & 3 & 7 \\ 1 & 3 & 5 \\ 1 & 0 & 2 \end{bmatrix}.
$$

$CD$ and $DC$ do not even have the same size. For $C$, the transpose is $C^T = \begin{bmatrix} 1 & -1 \\ 0 & 3 \\ 2 & 1 \end{bmatrix}$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (not commutative).** With $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ and $B = \begin{bmatrix} 5 & 6 \\ 7 & 8 \end{bmatrix}$:

$$
AB = \begin{bmatrix} 19 & 22 \\ 43 & 50 \end{bmatrix}, \qquad BA = \begin{bmatrix} 23 & 34 \\ 31 & 46 \end{bmatrix}.
$$

Both are square of the same order, yet $AB \ne BA$. Lesson 3.2 explains this geometrically: multiplying matrices means performing two transformations one after the other, and the order matters.
</div>

## 5. Applications

Returning to the opening example: suppose the department compares the old scheme $w_1 = (0.2, 0.3, 0.5)$ and the new scheme $w_2 = (0.1, 0.4, 0.5)$. Stacking them as $W = [w_1 \ w_2]$ ($3 \times 2$), the $3 \times 2$ product $GW$ computes the grades of all 3 students under both schemes at once:

$$
GW = \begin{bmatrix} 8 & 7 & 9 \\ 6 & 9 & 7 \\ 10 & 8 & 6 \end{bmatrix} \begin{bmatrix} 0.2 & 0.1 \\ 0.3 & 0.4 \\ 0.5 & 0.5 \end{bmatrix} = \begin{bmatrix} 8.2 & 8.1 \\ 7.4 & 7.7 \\ 7.4 & 7.2 \end{bmatrix}.
$$

At larger scale, matrix multiplication powers modern data science and machine learning:

- **Recommender systems:** A "user × feature" matrix (measuring preference for action, comedy, etc.) multiplied by a "feature × movie" matrix produces a "user × movie" matrix of predicted ratings.
- **Deep neural networks:** A fully connected layer transforms an input batch $X$ via a matrix product $XW + b$ (see the Deep Learning course, Chapter 02).

## 6. Exercises and Extensions

**Tier 1 — Recognition & Basic Computation.** Let $A = \begin{bmatrix} 2 & -1 \\ 0 & 3 \\ 1 & 4 \end{bmatrix}$ and $B = \begin{bmatrix} 1 & 2 & 0 \\ -1 & 1 & 3 \end{bmatrix}$. Determine the sizes of $AB$, $BA$, and $A^T + B$ (when defined), and compute each defined matrix.

<details markdown="1">
<summary>Answer & Hint</summary>

- $A$ is $3 \times 2$ and $B$ is $2 \times 3$, so $AB$ is $3 \times 3$, $BA$ is $2 \times 2$, and $A^T + B$ is $2 \times 3$—all three are defined.
- $AB = \begin{bmatrix} 3 & 3 & -3 \\ -3 & 3 & 9 \\ -3 & 6 & 12 \end{bmatrix}$, $BA = \begin{bmatrix} 2 & 5 \\ 1 & 16 \end{bmatrix}$, $A^T + B = \begin{bmatrix} 3 & 2 & 1 \\ 0 & 4 & 7 \end{bmatrix}$.

</details>

**Tier 2 — Conceptual Understanding & Explanation.** Without multiplying any matrices out, use the column-combination meaning of $Ax$ to explain why if two columns of $A$ are identical, then $Ax = 0$ must have a nonzero solution, and write down one such solution.

<details markdown="1">
<summary>Answer & Hint</summary>

If columns $i$ and $j$ ($i \ne j$) of $A$ are equal ($a_i = a_j$), choose $x$ with $x_i = 1$, $x_j = -1$, and all other entries $0$. By Definition 3, $Ax = 1\cdot a_i + (-1)\cdot a_j = 0$, while $x \ne 0$.

</details>

**Tier 3 — Applied & Multi-Step Problem Solving.** A factory produces 2 products $P_1, P_2$ from 3 raw materials $M_1, M_2, M_3$. The requirement matrix $R = \begin{bmatrix} 2 & 1 & 3 \\ 1 & 4 & 2 \end{bmatrix}$ records units of $M_j$ per unit of $P_i$. Unit prices of $M_1, M_2, M_3$ from two suppliers $S_1, S_2$ are given by $C = \begin{bmatrix} 5 & 4 \\ 2 & 3 \\ 6 & 5 \end{bmatrix}$. Write a matrix product that gives the material cost for each product at each supplier and compute it.

<details markdown="1">
<summary>Answer & Hint</summary>

Compute $RC$ ($2 \times 2$, rows = products, columns = suppliers):
$$RC = \begin{bmatrix} 2(5)+1(2)+3(6) & 2(4)+1(3)+3(5) \\ 1(5)+4(2)+2(6) & 1(4)+4(3)+2(5) \end{bmatrix} = \begin{bmatrix} 30 & 26 \\ 25 & 26 \end{bmatrix}.$$
Supplier $S_2$ is cheaper for $P_1$ (26 vs. 30), while $S_1$ is slightly cheaper for $P_2$ (25 vs. 26).

</details>

**Tier 4 — Proof & Rigorous Reasoning.** Prove that for any two square matrices $A, B$ of order $n$, the identity $(A + B)(A - B) = A^2 - B^2$ holds if and only if $A$ and $B$ commute ($AB = BA$).

<details markdown="1">
<summary>Answer & Hint</summary>

By distributivity (Theorem 3):
$$(A + B)(A - B) = A^2 - AB + BA - B^2.$$
This equals $A^2 - B^2$ if and only if $-AB + BA = 0$, i.e., $AB = BA$.

</details>

**Tier 5 — Extension & Exploration (Open-Ended).** A square matrix $A$ is called *nilpotent* if $A^k = 0$ for some positive integer $k$. Write a Python function to test whether a given $n \times n$ matrix is nilpotent and find the smallest such $k$. Experiment with strictly upper triangular matrices (zeros on and below the main diagonal) of various sizes $n$ and conjecture an upper bound on $k$.

---

**Additional Practice.**

**Exercise 1 (basic).** With $C, D$ from Example 2, compute $2C - D^T$.

<details>
<summary>Answer</summary>

$D^T = \begin{bmatrix} 3 & 2 & 1 \\ 1 & 1 & 0 \end{bmatrix}$, so $2C - D^T = \begin{bmatrix} -1 & -2 & 3 \\ -3 & 5 & 2 \end{bmatrix}$.

</details>

**Exercise 2 (basic).** $A$ is $2 \times 3$, $B$ is $3 \times 4$, $C$ is $4 \times 2$. Which products are defined and what are their sizes: $AB$, $BA$, $ABC$, $CA$, $BC$?

<details>
<summary>Answer</summary>

$AB$: $2 \times 4$. $BA$: undefined. $ABC$: $2 \times 2$. $CA$: $4 \times 3$. $BC$: $3 \times 2$.

</details>

**Exercise 3 (applied).** Find all matrices $X = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$ that commute with $J = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, i.e. $XJ = JX$.

<details>
<summary>Answer</summary>

$XJ = \begin{bmatrix} a & a + b \\ c & c + d \end{bmatrix}$, $JX = \begin{bmatrix} a + c & b + d \\ c & d \end{bmatrix}$. Comparing: $c = 0$, $a = d$. So $X = \begin{bmatrix} a & b \\ 0 & a \end{bmatrix} = aI + bN$ with $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$.

</details>

**Exercise 4 (applied).** Compute $GW$ from the application. Which student benefits from the new scheme?

<details>
<summary>Answer</summary>

Column 1: $(8.2, 7.4, 7.4)$. Column 2: $(0.8 + 2.8 + 4.5, \ 0.6 + 3.6 + 3.5, \ 1.0 + 3.2 + 3.0) = (8.1, 7.7, 7.2)$. The second student benefits (high midterm score).

</details>

**Exercise 5 (advanced).** Let $N = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}$. Compute $N^2$, $N^3$. Deduce $(I + N)^{k}$ for every $k \ge 2$.

<details>
<summary>Answer</summary>

$N^2$ has a single 1 at position $(1, 3)$; $N^3 = 0$. Since $I$ commutes with $N$, the binomial expansion applies: $(I + N)^k = I + kN + \binom{k}{2} N^2$.

</details>

**Exercise 6 (basic).** Let $A = \begin{bmatrix} 1 & -2 & 3 \\ 0 & 4 & -1 \end{bmatrix}$ and $B = \begin{bmatrix} 2 & 1 \\ -1 & 0 \\ 3 & 2 \end{bmatrix}$. Compute $AB$ and $BA$ (if defined).

<details markdown="1">
<summary>Answer & Hint</summary>

- $AB$ is $2 \times 2$: $AB = \begin{bmatrix} 13 & 7 \\ -7 & -2 \end{bmatrix}$.
- $BA$ is $3 \times 3$: $BA = \begin{bmatrix} 2 & 0 & 5 \\ -1 & 2 & -3 \\ 3 & 2 & 7 \end{bmatrix}$.

</details>

**Exercise 7 (basic).** Compute the matrix-vector product $Ax$ for $A = \begin{bmatrix} 2 & 0 & -1 \\ 1 & 3 & 2 \\ -1 & 1 & 4 \end{bmatrix}$ and $x = \begin{bmatrix} 1 \\ -2 \\ 3 \end{bmatrix}$.

<details markdown="1">
<summary>Answer & Hint</summary>

$Ax = 1\begin{bmatrix} 2 \\ 1 \\ -1 \end{bmatrix} - 2\begin{bmatrix} 0 \\ 3 \\ 1 \end{bmatrix} + 3\begin{bmatrix} -1 \\ 2 \\ 4 \end{bmatrix} = \begin{bmatrix} -1 \\ 1 \\ 9 \end{bmatrix}$.

</details>

**Exercise 8 (applied).** Let $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ and $B = \begin{bmatrix} 2 & -4 \\ -1 & 2 \end{bmatrix}$. Compute $AB$ and $BA$. What two properties of real numbers fail for matrix multiplication?

<details markdown="1">
<summary>Answer & Hint</summary>

$AB = \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix}$, whereas $BA = \begin{bmatrix} -6 & -12 \\ 3 & 6 \end{bmatrix} \ne 0$.
(1) $AB = 0$ does not imply $A = 0$ or $B = 0$; (2) multiplication is not commutative ($AB \ne BA$).

</details>

**Exercise 9 (applied).** A square matrix $A$ with $A^2 = A$ is called idempotent. Check if $P = \begin{bmatrix} 1/2 & 1/2 \\ 1/2 & 1/2 \end{bmatrix}$ is idempotent, and find a $2 \times 2$ diagonal idempotent matrix other than $0$ and $I$.

<details markdown="1">
<summary>Answer & Hint</summary>

- $P^2 = \begin{bmatrix} 1/2 & 1/2 \\ 1/2 & 1/2 \end{bmatrix} = P$, so $P$ is idempotent.
- Diagonal example: $D = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ (or $\begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix}$).

</details>

**Exercise 10 (applied).** The trace of an $n \times n$ matrix $A$ is $\operatorname{tr}(A) = \sum_{i=1}^n a_{ii}$. Prove that $\operatorname{tr}(AB) = \operatorname{tr}(BA)$ for any $m \times n$ matrix $A$ and $n \times m$ matrix $B$.

<details markdown="1">
<summary>Answer & Hint</summary>

$$\operatorname{tr}(AB) = \sum_{i=1}^m (AB)_{ii} = \sum_{i=1}^m \sum_{j=1}^n a_{ij} b_{ji} = \sum_{j=1}^n \sum_{i=1}^m b_{ji} a_{ij} = \sum_{j=1}^n (BA)_{jj} = \operatorname{tr}(BA).$$

</details>

**Exercise 11 (advanced).** For $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, compute $A^2, A^3$, conjecture a formula for $A^k$ ($k \ge 1$), and prove it by induction.

<details markdown="1">
<summary>Answer & Hint</summary>

$A^2 = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}$, $A^3 = \begin{bmatrix} 1 & 3 \\ 0 & 1 \end{bmatrix}$; conjecture $A^k = \begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}$.
Base case $k = 1$ holds. Assuming it holds for $k$:
$$A^{k+1} = A^k A = \begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & k + 1 \\ 0 & 1 \end{bmatrix}.$$

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Addition and scalar multiplication act entry by entry.
- $Ax = x_1 a_1 + \cdots + x_n a_n$ (by columns), and its $i$-th component is row $i$ dotted with $x$; the system $[A \mid b]$ of Chapter 2 is written $Ax = b$.
- $(AB)_{ij}$ = row $i$ of $A$ dotted with column $j$ of $B$; sizes must be $(m \times n)(n \times p)$.
- The product is associative, distributive, has identity $I$, but is not commutative, and $AB = 0$ does not force $A = 0$ or $B = 0$.
- The transpose turns rows into columns; $x \cdot y = x^T y$.
</div>
