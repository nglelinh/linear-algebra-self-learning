---
layout: post
title: "Rounding errors and pivoting"
chapter: '02'
order: 6
lang: en
categories:
- chapter02
lesson_type: optional
excerpt: "Why Gaussian elimination on a computer must choose the pivot of largest absolute value; floating-point numbers and the condition number."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- explain why a very small pivot makes Gaussian elimination on a computer give wrong answers;
- perform Gaussian elimination with *partial pivoting*;
- distinguish errors caused by the algorithm (poor pivoting) from errors caused by the problem itself (a matrix with a large condition number).

</div>

## A motivating example

A computer cannot store every real number. The `float64` type keeps about 16 significant digits, and every operation is rounded to the nearest representable number. Usually this error is tiny. But try the system

$$
10^{-20} x + y = 1, \qquad x + y = 2 .
$$

The exact solution is $x = \dfrac{1}{1 - 10^{-20}} \approx 1$, $y \approx 1$. Gaussian elimination in the given order (pivot $10^{-20}$) in NumPy gives $x = 0$, $y = 1$. Swapping the equations first and then eliminating gives $x = 1$, $y = 1$. Same algorithm, only the row order differs, and one answer is completely wrong.

## Floating-point numbers

<div class="textbook-definition" markdown="1">
**Definition 1 (Rounding to $t$ digits).** In floating-point arithmetic with $t$ significant digits, each real number $a$ is replaced by the nearest number $\operatorname{fl}(a)$ of the form $\pm d_1.d_2\ldots d_t \times 10^e$. The relative error satisfies $\lvert \operatorname{fl}(a) - a \rvert \le u\,\lvert a \rvert$ with $u = \tfrac12 10^{1-t}$, the *unit roundoff*.
</div>

For `float64` (base 2), $u \approx 1.1 \times 10^{-16}$. An important consequence: adding a small number to a very large one may change nothing. In `float64`, $10^{20} - 1$ is rounded to exactly $10^{20}$.

## Analysing the example

<div class="textbook-example" markdown="1">
**Example 1 (by hand with 3 digits).** The system $0.0001\,x + y = 1$, $x + y = 2$ has exact solution $x \approx 1.0001$, $y \approx 0.9999$. Round every intermediate result to 3 significant digits.

*Without swapping.* The multiplier is $\ell = 1 / 0.0001 = 10^4$. Row two becomes

$$
(1 - 10^4)\, y = 2 - 10^4 \quad\Longrightarrow\quad -1.00\times 10^4\, y = -1.00 \times 10^4 ,
$$

since both $-9999$ and $-9998$ round to $-1.00 \times 10^4$. So $y = 1$, and then $x = (1 - y)/0.0001 = 0$. The information "2" on the right of equation two was swallowed by the subtraction of $10^4$.

*Swapping first.* The pivot is $1$ and the multiplier $\ell = 0.0001$. Row two: $(1 - 0.0001)\, y = 1 - 0.0002$, rounded to $1.00\, y = 1.00$. So $y = 1$, $x = 2 - y = 1$. The error is only in the fourth digit, exactly the accuracy of 3-digit arithmetic.
</div>

Geometry: the lines $0.0001x + y = 1$ and $x + y = 2$ cross clearly, at an angle close to $45^\circ$. The problem is not hard. The trouble is that the algorithm picked a tiny pivot, so the multiplier was huge and amplified the rounding error.

## Partial pivoting

<div class="textbook-definition" markdown="1">
**Definition 2 (Partial pivoting).** At each step, when eliminating column $k$, choose among rows $k$ and below the row with the largest $\lvert a_{ik} \rvert$, swap it into position $k$, and then eliminate.
</div>

<div class="textbook-theorem" markdown="1">
**Proposition 1.** With partial pivoting every multiplier $\ell_{ik} = a_{ik}/a_{kk}$ satisfies $\lvert \ell_{ik} \rvert \le 1$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** After the swap, $\lvert a_{kk} \rvert \ge \lvert a_{ik} \rvert$ for every $i > k$, so $\lvert a_{ik} / a_{kk} \rvert \le 1$.
</div>

Multipliers bounded by 1 mean that no elimination step blows up the entries of the matrix by much. In practice, Gaussian elimination with partial pivoting is stable on almost every matrix one meets; it is the algorithm inside `numpy.linalg.solve` (through the LAPACK library).

<div class="textbook-example" markdown="1">
**Example 2.** Eliminate with pivoting on the augmented matrix

$$
\left[\begin{array}{rr|r} 1 & 2 & 3 \\ 3 & 1 & 4 \end{array}\right].
$$

In column 1, $\lvert 3 \rvert > \lvert 1 \rvert$, so swap: $(3, 1 \mid 4)$ goes on top. The multiplier is $\ell = 1/3$: row two becomes $(0, \tfrac53 \mid \tfrac53)$. Back substitution: $y = 1$, $x = 1$. By hand pivoting is unnecessary, but the habit helps when reading library code.
</div>

## When the problem is to blame: the condition number

Pivoting cures errors caused by the algorithm. It cannot cure a problem that is sensitive by nature. If two lines are nearly parallel, a small change in the right-hand side moves their intersection far away. This sensitivity is measured by the *condition number* $\kappa(A)$ of the coefficient matrix $A$, defined precisely in Chapter 11 through singular values. Rule of thumb: solving a system in `float64` loses about $\log_{10}\kappa(A)$ of the 16 digits.

<div class="textbook-example" markdown="1">
**Example 3 (the Hilbert matrix).** The $10 \times 10$ Hilbert matrix $H_{ij} = \dfrac{1}{i + j - 1}$ has $\kappa(H) \approx 1.6 \times 10^{13}$. Choose the right-hand side $b$ so that the exact solution is $x = (1, \dots, 1)$, i.e. $b_i$ is the sum of row $i$ of $H$, then solve the system with `numpy.linalg.solve` (with pivoting): the largest error is about $2 \times 10^{-4}$. About 13 digits are lost, as predicted.
</div>

## Application: engineering simulation

Finite-element software (for the strength of bridges, building frames, aircraft wings) solves systems with millions of unknowns. An engineer needs two facts from this lesson: the library already pivots to avoid algorithmic errors, and if the result still swings wildly when the data change very little, the problem lies in the model (a large condition number, say a beam that is barely supported), not in the computer.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter02/khu_gauss.html?preset=round&lang=en" title="Interactive: rounding error and pivoting" description="Rounding to 3 digits with the pivot 0.0001 gives a wrong answer; turn on partial pivoting to fix it." height="680px" %}

### Short video: A small pivot ruins elimination

{% include reel.html src="pivot-rounding.mp4" caption="With 3 significant digits, eliminating with the pivot 0.0001 makes the multiplier 10,000 and x comes out wrong by a whole unit. Swapping rows to pick the largest pivot fixes it. Silent version; on-screen text in Vietnamese." %}

## Exercises

**Exercise 1 (basic).** In 3-digit arithmetic compute $\operatorname{fl}(1000 + 0.4)$ and $\operatorname{fl}(\operatorname{fl}(1000 + 0.4) - 1000)$.

<details>
<summary>Answer</summary>

$1000.4$ rounds to $1.00 \times 10^3$; the difference is $0$. The $0.4$ is lost.

</details>

**Exercise 2 (basic).** With partial pivoting, which row becomes the pivot row in column 1 of a matrix whose first column is $(2, -7, 5)$?

<details>
<summary>Answer</summary>

Row 2, because $\lvert -7 \rvert$ is largest.

</details>

**Exercise 3 (applied).** Solve $0.001\,x + y = 1$, $x - y = 0$ in 3-digit arithmetic, first without and then with a row swap. Compare with the exact solution $x = y = 1/1.001 \approx 0.999$.

<details>
<summary>Answer</summary>

Without swap: $\ell = 1000$, row two $-1.00\times10^3\, y = -1.00 \times 10^3$, $y = 1$, $x = (1 - 1)/0.001 = 0$, completely wrong. With swap: $\ell = 0.001$, row two $1.00\, y = 1.00$, $y = 1$, $x = 1$, wrong only in the third digit.

</details>

**Exercise 4 (applied).** Explain why in Example 1 rounding in row two does *no* harm once the rows are swapped, even though rounding still happens.

<details>
<summary>Answer</summary>

The multiplier $0.0001$ is small, so row two changes only by a tiny amount. The rounding error is at the $10^{-3}$ level for numbers of size $1$, exactly the available accuracy; it is not amplified.

</details>

**Exercise 5 (advanced / programming).** Implement Gaussian elimination with and without partial pivoting in about 20 lines of NumPy. Compare with `numpy.linalg.solve` on the opening system and on the $8 \times 8$ Hilbert matrix.

<details>
<summary>Answer</summary>

Without pivoting the opening system gives $x = 0$. With pivoting it gives $x = 1$, like `solve`. For the $8 \times 8$ Hilbert matrix ($\kappa \approx 1.5 \times 10^{10}$) all three lose about 10 digits: that is the limit of the problem, not of the algorithm.

</details>

## Chapter 2 Problem Set (10 Problems)

1. Solve $\begin{cases} 2x + y = 5 \\ x - 3y = -1 \end{cases}$ by Gaussian elimination.
2. Reduce $\begin{pmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 1 & 1 \end{pmatrix}$ to RREF.
3. Find the rank of $A = \begin{pmatrix} 1 & 2 & -1 & 3 \\ 2 & 4 & -2 & 6 \\ 0 & 1 & 1 & -1 \end{pmatrix}$.
4. Find the general solution to $Ax = 0$ for $A = \begin{pmatrix} 1 & -2 & 1 & 3 \\ 2 & -4 & 3 & 5 \end{pmatrix}$.
5. Find all $m$ for which $\begin{cases} x + y + z = 1 \\ x + 2y + 3z = 2 \\ 2x + 3y + mz = 3 \end{cases}$ has a unique solution.
6. Find $m$ for infinitely many solutions in Problem 5 and write the general solution.
7. Fit $y = ax^2 + bx + c$ through $(0, 1), (1, 3), (-1, 5)$.
8. Balance $x_1 \text{Fe} + x_2 \text{O}_2 \to x_3 \text{Fe}_2\text{O}_3$ as a homogeneous system.
9. Compare solving $\begin{cases} 10^{-4} x + y = 1 \\ x + y = 2 \end{cases}$ with and without partial pivoting at 3 significant digits.
10. Prove that if $Ax = b$ has two distinct solutions $x_1 \ne x_2$, it has infinitely many.

<details markdown="1">
<summary>Answers & Hints (Chapter 2)</summary>

1. $(2, 1)$.
2. $\begin{pmatrix} 1 & 0 & -1 \\ 0 & 1 & 2 \\ 0 & 0 & 0 \end{pmatrix}$.
3. $2$.
4. $t_1(2, 1, 0, 0)^T + t_2(-4, 0, 1, 1)^T$.
5. $m \ne 4$.
6. $m = 4$: $(z, 1 - 2z, z)^T$.
7. $a = 3, b = -1, c = 1$.
8. $(4, 3, 2)$.
9. Partial pivoting avoids dividing by $10^{-4}$ and preserves $x \approx 1.00, y \approx 1.00$.
10. $(1-t)x_1 + tx_2$ is a solution for every $t \in \mathbb{R}$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Computers round every operation; adding a small number to a very large one can lose the small number.
- A small pivot means a large multiplier, which amplifies rounding errors.
- Partial pivoting (swap up the row with the largest $\lvert a_{ik} \rvert$) keeps $\lvert \ell_{ik} \rvert \le 1$ and is standard in every library.
- A matrix with a large condition number still gives inaccurate solutions; that is a property of the problem.
</div>
