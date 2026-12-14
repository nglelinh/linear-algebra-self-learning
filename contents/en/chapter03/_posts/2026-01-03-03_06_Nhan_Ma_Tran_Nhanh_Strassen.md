---
layout: post
title: "Fast matrix multiplication: Strassen's algorithm"
chapter: '03'
order: 6
lang: en
categories:
- chapter03
lesson_type: optional
excerpt: "Multiplying two 2×2 matrices with only 7 multiplications, applied recursively to blocks to multiply n×n matrices with about n^2.81 multiplications."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- count the multiplications of the definition-based matrix product;
- verify Strassen's seven formulas for the product of two $2 \times 2$ matrices;
- explain why applying them recursively to blocks gives complexity $O(n^{\log_2 7}) \approx O(n^{2.81})$;
- know when fast matrix multiplication algorithms pay off in practice.

</div>

## 1. Opening Problem

Multiplying two $n \times n$ matrices by the definition needs $n$ multiplications per entry, $n^3$ in total. For $n = 2$ that is 8. In 1969 Volker Strassen found a way with only 7 multiplications (at the price of more additions). Saving one multiplication out of eight sounds small, but since the "numbers" in the formulas may be whole matrix blocks, the saving compounds at every level of recursion. For $n = 4096$ the usual method needs about $6.9 \times 10^{10}$ multiplications; fully recursive Strassen needs about $1.4 \times 10^{10}$.

**Question:** How can just 7 multiplications (instead of 8) compute all 4 entries of a $2 \times 2$ matrix product without assuming commutativity, and why does saving a single multiplication at size $2 \times 2$ drop the complexity exponent from $3$ down to $\log_2 7 \approx 2.81$?

## 2. Intuition and Exploration

For $n \times n$ matrices, addition costs $O(n^2)$ operations whereas multiplication costs $O(n^3)$—far more expensive as $n$ grows. Strassen's core idea is a *trade-off*: accept a few extra cheap $O(n^2)$ block additions/subtractions to reduce the number of expensive recursive block multiplications from 8 down to 7.

When splitting an $n \times n$ matrix ($n = 2^k$) into four $n/2 \times n/2$ blocks:

- The standard method spawns 8 subproblems of size $n/2$, giving $8^k = (2^k)^3 = n^3$ multiplications.
- Strassen's method spawns only 7 subproblems of size $n/2$, so at depth $k$ the total number of multiplications is $7^k = (2^k)^{\log_2 7} = n^{\log_2 7} \approx n^{2.807}$.

Importantly, for block recursion to remain valid, Strassen's formulas must **never swap** the order of $a_{ij} b_{kl}$ to $b_{kl} a_{ij}$, because matrix multiplication is not commutative!

### Interactive Exploration

{% include interactive-frame.html path="interactives/chapter03/strassen.html?lang=en" title="Interactive: Strassen's algorithm" description="Seven block products instead of eight, and operation counts as n grows." height="760px" %}

{% include interactive-frame.html path="interactives/chapter03/cannon.html?lang=en" title="Interactive: Cannon's parallel matrix multiplication" description="Blocks of A shift left and blocks of B shift up on a processor grid." height="760px" %}

## 3. Formal Definitions and Main Results

Let $A = \begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{bmatrix}$, $B = \begin{bmatrix} b_{11} & b_{12} \\ b_{21} & b_{22} \end{bmatrix}$. Define the seven intermediate products:

$$
\begin{aligned}
M_1 &= (a_{11} + a_{22})(b_{11} + b_{22}), & M_2 &= (a_{21} + a_{22})\, b_{11},\\
M_3 &= a_{11}(b_{12} - b_{22}), & M_4 &= a_{22}(b_{21} - b_{11}),\\
M_5 &= (a_{11} + a_{12})\, b_{22}, & M_6 &= (a_{21} - a_{11})(b_{11} + b_{12}),\\
M_7 &= (a_{12} - a_{22})(b_{21} + b_{22}).
\end{aligned}
$$

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Strassen).** With the $M_i$ above, $C = AB$ satisfies

$$
c_{11} = M_1 + M_4 - M_5 + M_7, \quad c_{12} = M_3 + M_5, \quad c_{21} = M_2 + M_4, \quad c_{22} = M_1 - M_2 + M_3 + M_6 .
$$

The formulas use only addition, subtraction and multiplication, never commutativity of multiplication, so they hold when the $a_{ij}, b_{ij}$ are matrix blocks.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Expand, keeping "entry of $A$ before entry of $B$" in every product. For $c_{12}$: $M_3 + M_5 = a_{11}b_{12} - a_{11}b_{22} + a_{11}b_{22} + a_{12}b_{22} = a_{11}b_{12} + a_{12}b_{22}$, exactly entry $(1, 2)$ of $AB$. For $c_{11}$:

$$
M_1 + M_4 - M_5 + M_7 = (a_{11}b_{11} + a_{11}b_{22} + a_{22}b_{11} + a_{22}b_{22}) + (a_{22}b_{21} - a_{22}b_{11}) - (a_{11}b_{22} + a_{12}b_{22}) + (a_{12}b_{21} + a_{12}b_{22} - a_{22}b_{21} - a_{22}b_{22}),
$$

which simplifies to $a_{11}b_{11} + a_{12}b_{21}$. The remaining two entries are similar. At no step do we swap the two factors of a product, so the argument still works when the entries are matrices.
</div>

For $n = 2^k$, split $A, B$ into four $n/2 \times n/2$ blocks (Lesson 3.5) and apply Theorem 1: this needs 7 block products of size $n/2$ and 18 block additions/subtractions. Each block product is computed the same way.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Complexity of Strassen's algorithm).** Strassen's algorithm, recursing down to $1 \times 1$, uses exactly $7^k = n^{\log_2 7}$ scalar multiplications to multiply two $n \times n$ matrices with $n = 2^k$. The total number of operations (including additions) is $O(n^{\log_2 7})$, where $\log_2 7 \approx 2.807$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Let $T(n)$ be the number of multiplications. Then $T(1) = 1$ and $T(n) = 7\,T(n/2)$, so $T(2^k) = 7^k$. Since $7^k = (2^k)^{\log_2 7} = n^{\log_2 7}$, the claim about multiplications follows. For all operations, let $S(n)$ be the total; $S(n) = 7 S(n/2) + 18 (n/2)^2$. Unrolling,

$$
S(n) = 7^k S(1) + \tfrac{18}{4} n^2 \left(1 + \tfrac74 + \left(\tfrac74\right)^2 + \cdots + \left(\tfrac74\right)^{k-1}\right).
$$

The geometric sum equals $\tfrac{(7/4)^k - 1}{3/4} < \tfrac43 (7/4)^k$, and $n^2 (7/4)^k = 4^k (7/4)^k = 7^k$. Hence $S(n) \le 7^k + 6 \cdot 7^k = 7 \cdot 7^k = O(n^{\log_2 7})$.
</div>

If $n$ is not a power of 2, pad with zero rows and columns; the size at most doubles, so the asymptotic complexity is unchanged.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (computing by hand with Strassen).** $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$, $B = \begin{bmatrix} 5 & 6 \\ 7 & 8 \end{bmatrix}$:

$$
M_1 = 5 \cdot 13 = 65,\ M_2 = 7 \cdot 5 = 35,\ M_3 = 1 \cdot (-2) = -2,\ M_4 = 4 \cdot 2 = 8,\ M_5 = 3 \cdot 8 = 24,\ M_6 = 2 \cdot 11 = 22,\ M_7 = (-2) \cdot 15 = -30.
$$

Then $c_{11} = 65 + 8 - 24 - 30 = 19$, $c_{12} = -2 + 24 = 22$, $c_{21} = 35 + 8 = 43$, $c_{22} = 65 - 35 - 2 + 22 = 50$, matching $AB$ from Lesson 3.2.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (concrete counts).** For $n = 4$: the usual method uses $4^3 = 64$ multiplications; Strassen uses $7^2 = 49$. For $n = 1024 = 2^{10}$: $2^{30} \approx 1.07 \times 10^9$ against $7^{10} \approx 2.8 \times 10^8$, about 3.8 times fewer.
</div>

## 5. Applications

- **Hybrid algorithms in practice:** Libraries recurse with Strassen only down to some threshold size (often a few hundred) and then switch to the usual cache-optimised method, because at small sizes the 18 block additions and memory allocation cost more than the multiplications saved. Strassen is also slightly less numerically stable because of the extra subtractions.
- **Deep learning and parallel hardware:** Fast matrix multiplication matters because it is the core of deep learning: training a large language model is mostly multiplying huge matrices. On parallel computers, Cannon's algorithm (matrix multiplication on a grid of parallel processors) orchestrates block communication across nodes.
- **Theoretical records and AlphaTensor:** The question "how many multiplications are needed" is still open. The best known theoretical exponent is about $2.37$, though those algorithms only pay off for matrices too large to be practical. In 2022 DeepMind's AlphaTensor used reinforcement learning to find a way to multiply two $4 \times 4$ matrices with 47 multiplications in arithmetic modulo 2, fewer than the 49 of two-level Strassen.

## 6. Exercises and Extensions

**Tier 1 — Recognition & Basic Computation.** Compute all seven Strassen intermediate products $M_1, \dots, M_7$ for $A = \begin{bmatrix} 2 & 1 \\ 0 & 3 \end{bmatrix}$ and $B = \begin{bmatrix} 1 & -1 \\ 2 & 4 \end{bmatrix}$, and assemble $C = AB$.

<details markdown="1">
<summary>Answer & Hint</summary>

- $M_1 = (2+3)(1+4) = 25$, $M_2 = (0+3)\cdot 1 = 3$, $M_3 = 2(-1-4) = -10$, $M_4 = 3(2-1) = 3$, $M_5 = (2+1)\cdot 4 = 12$, $M_6 = (0-2)(1-1) = 0$, $M_7 = (1-3)(2+4) = -12$.
- $c_{11} = 25 + 3 - 12 - 12 = 4$, $c_{12} = -10 + 12 = 2$, $c_{21} = 3 + 3 = 6$, $c_{22} = 25 - 3 - 10 + 0 = 12$.
- Result $C = \begin{bmatrix} 4 & 2 \\ 6 & 12 \end{bmatrix}$.

</details>

**Tier 2 — Conceptual Understanding & Explanation.** Suppose someone accidentally writes $M_3 = (b_{12} - b_{22}) a_{11}$ instead of $a_{11}(b_{12} - b_{22})$ in Strassen's formulas. Does this mistake affect $2 \times 2$ matrices of real numbers, and what happens when the formula is applied recursively to $n/2 \times n/2$ matrix blocks?

<details markdown="1">
<summary>Answer & Hint</summary>

For $1 \times 1$ real numbers, multiplication commutes, so the answer is still right. However, for $n/2 \times n/2$ matrix blocks, multiplication is non-commutative, so $(B_{12} - B_{22})A_{11} \ne A_{11}(B_{12} - B_{22})$, causing the recursive algorithm to produce the **wrong** result (or even fail size compatibility if blocks are non-square).

</details>

**Tier 3 — Applied & Multi-Step Problem Solving.** Suppose a library runs recursive Strassen down to a base block size of $m = 128$ (switching to standard $m^3$ multiplication at $128 \times 128$). Count the total scalar multiplications used by this hybrid algorithm to multiply two $1024 \times 1024$ matrices, and compare with $1024^3$.

<details markdown="1">
<summary>Answer & Hint</summary>

Since $1024 = 2^3 \cdot 128$, there are $3$ levels of Strassen recursion, producing $7^3 = 343$ subproblems of size $128 \times 128$.
Total scalar multiplications: $343 \times 128^3 = 343 \times 2\,097\,152 = 719\,323\,136 \approx 7.19 \times 10^8$.
Compared with $1024^3 \approx 1.074 \times 10^9$, the hybrid method saves about $33\%$ of the multiplications.

</details>

**Tier 4 — Proof & Rigorous Reasoning.** Verify by non-commutative algebra (keeping $a$ factors to the left of $b$ factors) that $c_{22} = M_1 - M_2 + M_3 + M_6$ indeed equals $a_{21}b_{12} + a_{22}b_{22}$.

<details markdown="1">
<summary>Answer & Hint</summary>

Expand each term (preserving $a$ before $b$):
- $M_1 = a_{11}b_{11} + a_{11}b_{22} + a_{22}b_{11} + a_{22}b_{22}$
- $-M_2 = -a_{21}b_{11} - a_{22}b_{11}$
- $M_3 = a_{11}b_{12} - a_{11}b_{22}$
- $M_6 = a_{21}b_{11} + a_{21}b_{12} - a_{11}b_{11} - a_{11}b_{12}$
Adding all four, the terms $a_{11}b_{11}, a_{11}b_{22}, a_{22}b_{11}, a_{21}b_{11}, a_{11}b_{12}$ cancel in pairs, leaving $a_{21}b_{12} + a_{22}b_{22}$.

</details>

**Tier 5 — Extension & Exploration (Open-Ended).** If you discover a way to multiply two $3 \times 3$ matrices using only $21$ scalar multiplications (instead of $3^3 = 27$), the resulting recursive algorithm runs in $O(n^{\log_3 21})$. Compute $\log_3 21$ and compare it with Strassen's $\log_2 7$. (Hint: in 1976, Laderman found a $3 \times 3$ algorithm using $23$ multiplications—is its exponent better or worse than Strassen's?)

---

**Additional Practice.**

**Exercise 1 (basic).** Use Strassen's formulas to compute $\begin{bmatrix} 1 & 0 \\ 2 & 1 \end{bmatrix}\begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix}$ and compare with the usual method.

<details>
<summary>Answer</summary>

$M_1 = 2 \cdot 5 = 10$, $M_2 = 3 \cdot 3 = 9$, $M_3 = 1 \cdot (-1) = -1$, $M_4 = 1 \cdot (-3) = -3$, $M_5 = 1 \cdot 2 = 2$, $M_6 = 1 \cdot 4 = 4$, $M_7 = (-1) \cdot 2 = -2$. Then $C = \begin{bmatrix} 3 & 1 \\ 6 & 4 \end{bmatrix}$, matching the usual method.

</details>

**Exercise 2 (basic).** Verify $c_{21} = M_2 + M_4$ by expanding.

<details>
<summary>Answer</summary>

$M_2 + M_4 = a_{21}b_{11} + a_{22}b_{11} + a_{22}b_{21} - a_{22}b_{11} = a_{21}b_{11} + a_{22}b_{21}$.

</details>

**Exercise 3 (applied).** For $n = 2^k$, find the smallest $k$ for which fully recursive Strassen uses fewer than half the multiplications of the usual method.

<details>
<summary>Answer</summary>

We need $(7/8)^k < 1/2$, i.e. $k > \ln 2 / \ln(8/7) \approx 5.19$. So $k = 6$, $n = 64$.

</details>

**Exercise 4 (applied).** A variant (Winograd) uses 7 multiplications and 15 block additions instead of 18. Write the recurrence and say whether the exponent changes.

<details>
<summary>Answer</summary>

$S(n) = 7S(n/2) + 15(n/2)^2$. The exponent is still $\log_2 7$; only the leading constant changes.

</details>

**Exercise 5 (advanced / programming).** Implement recursive Strassen in NumPy, stopping at size $m$ and using `@` for small blocks. Time it for $n = 1024$ with $m = 32, 64, 128, 256$ and compare with `A @ B`.

<details>
<summary>Answer</summary>

Results depend on the machine, but a Python implementation is usually slower than plain `A @ B` for every $m$, because BLAS is highly optimised and creating temporary blocks costs time. Strassen's rounding error is usually a little larger than that of `A @ B`, because of the extra subtractions.

</details>

**Chapter 3 Problem Set (10 Problems)**

1. Compute $AB$ and $BA$ for $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ and $B = \begin{pmatrix} 0 & 1 \\ -1 & 2 \end{pmatrix}$.
2. Find all $2\times 2$ matrices commuting with $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$.
3. Compute $A^n$ for $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$.
4. Invert $A = \begin{pmatrix} 2 & 5 \\ 1 & 3 \end{pmatrix}$.
5. Use Gauss–Jordan elimination to invert $\begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 1 \end{pmatrix}$.
6. Find the $LU$ factorization of $A = \begin{pmatrix} 2 & 3 \\ 4 & 9 \end{pmatrix}$.
7. Prove $(AB)^T = B^T A^T$ and $(AB)^{-1} = B^{-1} A^{-1}$ for invertible $A, B$.
8. Prove that every skew-symmetric matrix ($A^T = -A$) has zero diagonal entries.
9. Find the inverse of the block diagonal matrix $\begin{pmatrix} A & 0 \\ 0 & B \end{pmatrix}$.
10. Compare scalar multiplications for $4\times 4$ matrices: standard ($n^3$) vs. Strassen ($7^2$).

<details markdown="1">
<summary>Answers & Hints (Chapter 3)</summary>

1. $AB = \begin{pmatrix} -2 & 5 \\ -4 & 11 \end{pmatrix}$, $BA = \begin{pmatrix} 3 & 4 \\ 5 & 6 \end{pmatrix}$.
2. $\begin{pmatrix} a & b \\ 0 & a \end{pmatrix}$.
3. $\begin{pmatrix} 1 & n \\ 0 & 1 \end{pmatrix}$.
4. $\begin{pmatrix} 3 & -5 \\ -1 & 2 \end{pmatrix}$.
5. $\tfrac{1}{2}\begin{pmatrix} 1 & -1 & 1 \\ 1 & 1 & -1 \\ -1 & 1 & 1 \end{pmatrix}$.
6. $L = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}, U = \begin{pmatrix} 2 & 3 \\ 0 & 3 \end{pmatrix}$.
7. $(AB)(B^{-1}A^{-1}) = I$.
8. $a_{ii} = -a_{ii} \implies a_{ii} = 0$.
9. $\text{diag}(A^{-1}, B^{-1})$.
10. $64$ vs. $49$ (two levels of recursion).

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Multiplication by the definition: $n^3$ multiplications.
- Strassen: 7 multiplications for a $2 \times 2$ product, with formulas that do not use commutativity and so apply to blocks.
- Block recursion gives $n^{\log_2 7} \approx n^{2.81}$ multiplications and the same order for all operations.
- In practice it pays off only for large matrices; libraries combine Strassen with the usual method.
</div>
