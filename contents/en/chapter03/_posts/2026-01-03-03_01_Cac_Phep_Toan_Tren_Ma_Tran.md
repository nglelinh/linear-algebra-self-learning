---
layout: post
title: "Matrix operations"
chapter: '03'
order: 1
owner: Nguyen Le Linh
lang: en
categories:
- chapter03
lesson_type: required
excerpt: "Adding matrices, scalar multiplication, multiplying two matrices and transposing; when the operations are defined and their basic properties."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- add two matrices, multiply a matrix by a number, multiply two matrices and take a transpose;
- check the sizes of two matrices to see whether their product is defined and what size it has;
- use associativity and distributivity of matrix multiplication, and know that it is not commutative.

</div>

## A motivating example

A class has three students. Their attendance, midterm and final scores form the table

$$
G = \begin{bmatrix} 8 & 7 & 9 \\ 6 & 9 & 7 \\ 10 & 8 & 6 \end{bmatrix}
$$

(each row is a student). The weights of the three score columns are $20\%$, $30\%$, $50\%$, recorded as the vector $w = (0.2, 0.3, 0.5)$. The first student's final grade is $8 \cdot 0.2 + 7 \cdot 0.3 + 9 \cdot 0.5 = 8.2$, the dot product of row 1 with $w$. Doing this for all three rows is computing $Gw = (8.2,\ 7.4,\ 7.4)$.

If the department wants to try a second grading scheme, we put the two weight vectors as the two columns of a matrix $W$ and compute $GW$ at once. That is the product of two matrices.

## Matrices and simple operations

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

Both operations act entry by entry, as for vectors. So they satisfy exactly the eight properties of Theorem 1, Lesson 1.1. An $m \times n$ matrix can be viewed as a vector with $mn$ components.

## Multiplying two matrices

<div class="textbook-definition" markdown="1">
**Definition 3 (Matrix product).** Let $A$ be $m \times n$ and $B$ be $n \times p$. The product $AB$ is the $m \times p$ matrix with

$$
(AB)_{ij} = a_{i1} b_{1j} + a_{i2} b_{2j} + \cdots + a_{in} b_{nj} = \sum_{k=1}^{n} a_{ik} b_{kj} .
$$

In words, entry $(i, j)$ of $AB$ is the dot product of row $i$ of $A$ with column $j$ of $B$.
</div>

The product is defined only when **the number of columns of $A$ equals the number of rows of $B$**. Mnemonic: $(m \times n)(n \times p) = (m \times p)$; the two inner numbers must agree and "cancel".

For $p = 1$, $B$ is a column vector and $AB$ is the matrix–vector product of Lesson 2.1. Moreover, column $j$ of $AB$ is $A$ times column $j$ of $B$: $AB = [A b_1 \ \cdots \ A b_p]$. Lesson 3.2 builds on this.

<div class="textbook-example" markdown="1">
**Example 1.** Let $C = \begin{bmatrix} 1 & 0 & 2 \\ -1 & 3 & 1 \end{bmatrix}$ ($2 \times 3$) and $D = \begin{bmatrix} 3 & 1 \\ 2 & 1 \\ 1 & 0 \end{bmatrix}$ ($3 \times 2$). Then $CD$ is $2 \times 2$:

$$
CD = \begin{bmatrix} 1\cdot3 + 0\cdot2 + 2\cdot1 & 1\cdot1 + 0 + 0 \\ -3 + 6 + 1 & -1 + 3 + 0 \end{bmatrix} = \begin{bmatrix} 5 & 1 \\ 4 & 2 \end{bmatrix},
$$

while $DC$ is $3 \times 3$:

$$
DC = \begin{bmatrix} 2 & 3 & 7 \\ 1 & 3 & 5 \\ 1 & 0 & 2 \end{bmatrix}.
$$

$CD$ and $DC$ do not even have the same size.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (not commutative).** With $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ and $B = \begin{bmatrix} 5 & 6 \\ 7 & 8 \end{bmatrix}$:

$$
AB = \begin{bmatrix} 19 & 22 \\ 43 & 50 \end{bmatrix}, \qquad BA = \begin{bmatrix} 23 & 34 \\ 31 & 46 \end{bmatrix}.
$$

Both are square of the same order, yet $AB \ne BA$. Lesson 3.2 explains this geometrically: multiplying matrices means performing two transformations one after the other, and the order matters.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Properties of the product).** For matrices of compatible sizes and a number $c$:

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

## Transpose

<div class="textbook-definition" markdown="1">
**Definition 4 (Transpose).** The *transpose* of an $m \times n$ matrix $A$ is the $n \times m$ matrix $A^T$ with $(A^T)_{ij} = a_{ji}$: the rows of $A$ become the columns of $A^T$.
</div>

For $C$ in Example 1, $C^T = \begin{bmatrix} 1 & -1 \\ 0 & 3 \\ 2 & 1 \end{bmatrix}$. The dot product can be written with a transpose: $x \cdot y = x^T y$ for column vectors $x, y$. The properties of the transpose, including $(AB)^T = B^T A^T$, are in Lesson 3.5.

## Application: grade sheets and recommender systems

Back to the opening example. Suppose the department tries two grading schemes: the old $w_1 = (0.2, 0.3, 0.5)$ and the new $w_2 = (0.1, 0.4, 0.5)$. Put them together as $W = [w_1 \ w_2]$ of size $3 \times 2$. The $3 \times 2$ product $GW$ gives the grades of 3 students under both schemes in one computation.

Movie recommender systems use the same idea at scale: a "user × feature" matrix (how much someone likes action, comedy, ...) times a "feature × movie" matrix gives a "user × movie" matrix of predicted preferences. A fully connected layer in a neural network is also a matrix product (see the Deep Learning course, Chapter 02).

## Interactive (Minh hoạ)

<!-- TODO(Minh hoạ): embed interactive_math/linear-algebra/matrix_illustration.html (operations, transpose) after copying it into interactives/chapter03/ and localising it; check that the page does not load polyfill.io before embedding. -->

The interactive for this lesson is in preparation.

## Exercises

**Exercise 1 (basic).** With $C, D$ from Example 1, compute $2C - D^T$.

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

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Addition and scalar multiplication act entry by entry.
- $(AB)_{ij}$ = row $i$ of $A$ dotted with column $j$ of $B$; sizes must be $(m \times n)(n \times p)$.
- The product is associative, distributive, has identity $I$, but is not commutative, and $AB = 0$ does not force $A = 0$ or $B = 0$.
- The transpose turns rows into columns; $x \cdot y = x^T y$.
</div>
