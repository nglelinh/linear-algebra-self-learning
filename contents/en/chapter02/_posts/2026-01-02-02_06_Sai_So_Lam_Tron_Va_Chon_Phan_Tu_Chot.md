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

- explain why a very small pivot causes Gaussian elimination on a computer to produce completely wrong answers;
- perform Gaussian elimination with *partial pivoting* so that every multiplier satisfies $\lvert \ell_{ik} \rvert \le 1$;
- distinguish algorithmic errors (poor pivoting) from inherent problem sensitivity (a matrix with a large condition number $\kappa(A)$).

</div>

## 1. Opening Problem

A computer cannot store every real number exactly. Standard IEEE 754 `float64` arithmetic keeps only about $16$ significant digits, rounding every operation to the nearest representable number. Usually this rounding error is negligible. Yet try solving the following $2 \times 2$ system in Python/NumPy:

$$
10^{-20} x + y = 1, \qquad x + y = 2 .
$$

The exact algebraic solution is $x = \dfrac{1}{1 - 10^{-20}} \approx 1$ and $y \approx 1$. Running Gaussian elimination in the given row order (using pivot $10^{-20}$) in `float64` yields $x = 0$, $y = 1$—a $100\%$ error in $x$! By contrast, swapping the two equations first and then eliminating returns $x = 1$, $y = 1$. Same algorithm, same data, only the row order changed, yet one answer is exact and the other is completely wrong.

**Question:** What happens inside floating-point arithmetic when we divide by a tiny pivot, how does partial pivoting prevent this failure, and when can even the best pivoting strategy fail to save accuracy?

## 2. Intuition and Exploration

The root cause is **"swamping"** (catastrophic absorption) in finite-precision arithmetic:

1. **Adding a small number to a giant number:** With only $16$ significant digits, adding $1$ to $10^{20}$ puts the $1$ in the 21st decimal place, where it is truncated away: in `float64`, `1e20 - 1` evaluates to `1e20`.
2. **A tiny pivot creates a giant multiplier:** When the pivot $a_{kk}$ is tiny while an entry $a_{ik}$ below it has normal size, the multiplier $\ell_{ik} = a_{ik} / a_{kk}$ becomes huge (such as $10^{20}$). Multiplying the pivot row by $10^{20}$ and subtracting from row $i$ swamps the normal-sized numbers in row $i$, erasing their information.
3. **Row swapping bounds the multiplier:** Always swapping the row with the **largest** $\lvert a_{ik} \rvert$ in the current column up to the pivot position guarantees $\lvert \ell_{ik} \rvert \le 1$. No numbers blow up, and the information in lower rows is preserved.

### Short video: A small pivot ruins elimination

{% include reel.html src="pivot-rounding.mp4" caption="With 3 significant digits, eliminating with the pivot 0.0001 makes the multiplier 10,000 and x comes out wrong by a whole unit. Swapping rows to pick the largest pivot fixes it. Silent version; on-screen text in Vietnamese." %}

{% include interactive-frame.html path="interactives/chapter02/khu_gauss.html?preset=round&lang=en" title="Interactive: rounding error and pivoting" description="Rounding to 3 digits with the pivot 0.0001 gives a wrong answer; turn on partial pivoting to fix it." height="680px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Floating-point rounding and unit roundoff).** In base-10 floating-point arithmetic with $t$ significant digits, each real number $a$ is replaced by the nearest representable number $\operatorname{fl}(a)$ of the form $\pm d_1.d_2\ldots d_t \times 10^e$ ($d_1 \ne 0$). The relative rounding error satisfies:

$$
\lvert \operatorname{fl}(a) - a \rvert \le u\,\lvert a \rvert \qquad \text{with } u = \tfrac12 10^{1-t},
$$

where $u$ is the *unit roundoff*.
</div>

For `float64` (base 2, 53-bit significand), $u = 2^{-53} \approx 1.11 \times 10^{-16}$. Every basic arithmetic operation can introduce a relative error of size roughly $u$.

<div class="textbook-definition" markdown="1">
**Definition 2 (Partial pivoting).** At step $k$ of Gaussian elimination (eliminating column $k$), scan rows $k$ and below, select the row with the largest $\lvert a_{ik} \rvert$, swap it into row $k$, and then eliminate.
</div>

<div class="textbook-theorem" markdown="1">
**Proposition 1 (Bounded multipliers).** Under Gaussian elimination with partial pivoting, every multiplier $\ell_{ik} = \dfrac{a_{ik}}{a_{kk}}$ ($i > k$) satisfies $\lvert \ell_{ik} \rvert \le 1$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** After the row swap, $a_{kk}$ has the largest absolute value among entries in column $k$ from row $k$ downwards, so $\lvert a_{kk} \rvert \ge \lvert a_{ik} \rvert$ for all $i > k$. If $a_{kk} = 0$, the entire column from row $k$ down is zero and we move to the next column; if $a_{kk} \ne 0$, dividing by $\lvert a_{kk} \rvert$ gives $\lvert \ell_{ik} \rvert = \lvert a_{ik} / a_{kk} \rvert \le 1$.
</div>

Multipliers bounded by $1$ prevent elimination steps from amplifying entries excessively. In scientific computing, Gaussian elimination with partial pivoting is numerically stable on nearly every matrix encountered in practice; it is the default solver behind `numpy.linalg.solve` (via LAPACK).

### When the problem is to blame: the condition number

Partial pivoting eliminates errors caused by the *algorithm*, but it cannot fix a problem that is inherently *sensitive* (ill-conditioned). Geometrically, if two lines are nearly parallel, a tiny perturbation in $b$ (or a tiny rounding error in the coefficients) shifts their intersection by a huge distance.

This intrinsic sensitivity is measured by the *condition number* $\kappa(A) \ge 1$ of the coefficient matrix $A$ (defined rigorously in Chapter 11 via singular values). A key rule of thumb: solving $[A \mid b]$ in `float64` (about 16 digits of precision) loses roughly $\log_{10}\kappa(A)$ digits of accuracy.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (By hand with 3 significant digits).** Consider $0.0001\,x + y = 1$, $x + y = 2$ (exact solution $x \approx 1.0001$, $y \approx 0.9999$). Round every intermediate result to $3$ significant digits ($u = 5 \times 10^{-3}$).

- *Without swapping:* The pivot is $0.0001$, giving multiplier $\ell = 1 / 0.0001 = 10^4$. Row two becomes:

$$
(1 - 10^4)\, y = 2 - 10^4 \quad\Longrightarrow\quad -1.00\times 10^4\, y = -1.00 \times 10^4 ,
$$

because both $-9999$ and $-9998$ round to $-1.00 \times 10^4$ in 3-digit arithmetic. Thus $y = 1.00$, and row one gives $x = (1 - 1.00)/0.0001 = 0$! The "$2$" on the right-hand side of equation two was completely wiped out by subtracting $10^4$.

- *Swapping first (partial pivoting):* Swapping puts pivot $1$ on top, so $\ell = 0.0001$. Row two becomes $(1 - 0.0001)\, y = 1 - 0.0002$, which rounds to $1.00\, y = 1.00$. Hence $y = 1.00$ and $x = 2 - 1.00 = 1.00$. The error is only in the fourth digit—the best possible accuracy for 3-digit arithmetic.

Geometrically, $0.0001x + y = 1$ and $x + y = 2$ cross cleanly at an angle near $45^\circ$. The problem itself is well-conditioned; the failure came solely from picking a tiny pivot.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Partial pivoting step by step).** Eliminate with partial pivoting on:

$$
\left[\begin{array}{rr|r} 1 & 2 & 3 \\ 3 & 1 & 4 \end{array}\right].
$$

In column 1, since $\lvert 3 \rvert > \lvert 1 \rvert$, swap rows to place $(3, 1 \mid 4)$ on top. The multiplier is $\ell = 1/3$ ($\lvert \ell \rvert \le 1$): row two becomes $(0, \tfrac53 \mid \tfrac53)$. Back substitution gives $y = 1$, $x = 1$. When computing by hand with exact fractions, swapping is optional, but understanding it is essential for reading numerical library code.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (The Hilbert matrix — an ill-conditioned problem).** The $10 \times 10$ Hilbert matrix $H_{ij} = \dfrac{1}{i + j - 1}$ is famous for its huge condition number: $\kappa(H) \approx 1.6 \times 10^{13}$. Choose $b$ so that the exact solution is $x = (1, \dots, 1)$ (i.e. $b_i$ is the sum of row $i$ of $H$), and solve with `numpy.linalg.solve` (which uses partial pivoting): the largest error in the computed solution is about $2 \times 10^{-4}$. Just as predicted, $\log_{10}(1.6 \times 10^{13}) \approx 13$ of the 16 digits in `float64` are lost.
</div>

## 5. Applications

**Engineering simulation and finite-element analysis.** Structural analysis software (computing stresses in bridges, high-rise frames, and aircraft wings) routinely solves linear systems with millions of unknowns. Engineers rely on two takeaways from this lesson: first, standard numerical libraries already apply pivoting to prevent algorithmic blow-up; second, if simulated deflections swing wildly under tiny changes to input loads, the fault lies in the *physical model* having a huge condition number $\kappa(A)$ (e.g. a nearly unstable truss or a poorly constrained beam), not in the computer.

**Computational effort ($O(n^3)$ FLOPs).** Beyond floating-point accuracy, operation counts govern algorithm choice. Computing the full reduced row echelon form (RREF) of an $n \times n$ matrix takes roughly $2n^3 + n^2$ multiplications and additions (about $n^2$ row replacements at $2n$ operations each). By contrast, forward Gaussian elimination plus back-substitution requires only about $\frac{2}{3}n^3$ operations—three times faster than computing RREF or forming $A^{-1}$ explicitly to evaluate $A^{-1}\mathbf{b}$. Because of the $n^3$ scaling, enlarging a system by a factor of $10$ multiplies runtime by roughly $1000$.

## 6. Exercises and Extensions

### Tier 1: Basic — Recognition & Direct Computation

**Problem 1.1.** In floating-point arithmetic rounded to $3$ significant digits, compute:
(a) $\operatorname{fl}(500 + 0.24)$;
(b) $\operatorname{fl}(\operatorname{fl}(500 + 0.24) - 500)$.

<details markdown="1">
<summary>Answer & Hint</summary>

(a) $500.24$ rounds to $5.00 \times 10^2 = 500$.
(b) $\operatorname{fl}(500 - 500) = 0$. The $0.24$ is completely lost.

</details>

**Problem 1.2.** When applying partial pivoting at step $k = 1$ to $\begin{bmatrix} 2 & -1 & 4 \\ -9 & 3 & 1 \\ 6 & 5 & -2 \end{bmatrix}$, which row becomes the pivot row, and what are the multipliers $\ell_{21}, \ell_{31}$?

<details markdown="1">
<summary>Answer & Hint</summary>

In column 1, $\lvert -9 \rvert = 9$ is largest, so swap **row 2** to row 1: $\begin{bmatrix} -9 & 3 & 1 \\ 2 & -1 & 4 \\ 6 & 5 & -2 \end{bmatrix}$.
The multipliers are $\ell_{21} = \dfrac{2}{-9} = -\tfrac29$ and $\ell_{31} = \dfrac{6}{-9} = -\tfrac23$, both satisfying $\lvert \ell_{i1} \rvert \le 1$.

</details>

### Tier 2: Conceptual — Connecting Ideas

**Problem 2.1.** A $2 \times 2$ linear system solved in `float64` (using partial pivoting) has a solution error of about $10^{-5}$. Assuming the input data are accurate to $10^{-16}$, estimate the order of magnitude of the condition number $\kappa(A)$.

<details markdown="1">
<summary>Answer & Hint</summary>

`float64` carries about $16$ significant digits. Retaining accuracy to $10^{-5}$ means roughly $16 - 5 = 11$ digits were lost. Hence $\log_{10}\kappa(A) \approx 11$, so $\kappa(A) \approx 10^{11}$.

</details>

**Problem 2.2.** If we multiply the first equation of the opening system $10^{-20} x + y = 1$, $x + y = 2$ by $10^{20}$ to get $x + 10^{20} y = 10^{20}$, $x + y = 2$, would standard partial pivoting swap the rows? Explain why this can still lose accuracy without row scaling (equilibration).

<details markdown="1">
<summary>Answer & Hint</summary>

In column 1 both entries are now $1$, so standard partial pivoting does not swap rows. Yet row 1 mixes $10^{20}$ with $1$, so $R_2 \to R_2 - R_1$ computes $1 - 10^{20}$, still swamping the $1$ in row 2 in `float64`. This is why production solvers also use *row equilibration* (scaled partial pivoting).

</details>

### Tier 3: Applied — Problem Solving & Analysis

**Problem 3.1.** Solve the following system in $3$-digit arithmetic both without swapping and with partial pivoting, and compare with the exact solution:
$$
\begin{cases}
0.002\,x + y = 1.00, \\
2.00\,x + 3.00\,y = 5.00.
\end{cases}
$$

<details markdown="1">
<summary>Answer & Hint</summary>

Exact solution: $y \approx 0.998$, $x \approx 1.003$.
- *Without swapping:* $\ell = 2.00 / 0.002 = 1000$. Row 2 becomes $(3 - 1000)y = 5 - 1000 \implies -997 y = -995$, which rounds in 3 digits to $-1.00 \times 10^3 y = -1.00 \times 10^3$, giving $y = 1.00$ and $x = (1.00 - 1.00)/0.002 = 0$ (completely wrong!).
- *With partial pivoting (swapping):* $\ell = 0.002 / 2.00 = 0.001$. Row 2 becomes $(1 - 0.003)y = 1 - 0.005 \implies 0.997 y = 0.995 \implies y \approx 0.998$, and $x = (5.00 - 3.00 \times 0.998)/2.00 = (5.00 - 2.99)/2.00 = 1.005 \approx 1.01$ (close to exact).

</details>

**Problem 3.2.** Use partial pivoting (with exact fractions) to solve:
$$
\left[\begin{array}{rrr|r}
1 & 2 & 1 & 4 \\
-4 & 1 & 2 & -1 \\
2 & -3 & 1 & 0
\end{array}\right].
$$

<details markdown="1">
<summary>Answer & Hint</summary>

- Column 1: $\lvert -4 \rvert$ is largest, swap $R_1 \leftrightarrow R_2$: $\left[\begin{array}{rrr|r} -4 & 1 & 2 & -1 \\ 1 & 2 & 1 & 4 \\ 2 & -3 & 1 & 0 \end{array}\right]$.
- Eliminate with $\ell_{21} = -\tfrac14$, $\ell_{31} = -\tfrac12$: $\left[\begin{array}{rrr|r} -4 & 1 & 2 & -1 \\ 0 & \tfrac94 & \tfrac32 & \tfrac{15}{4} \\ 0 & -\tfrac52 & 2 & -\tfrac12 \end{array}\right]$.
- Column 2: $\lvert -\tfrac52 \rvert = 2.5 > \tfrac94 = 2.25$, swap $R_2 \leftrightarrow R_3$: $\left[\begin{array}{rrr|r} -4 & 1 & 2 & -1 \\ 0 & -\tfrac52 & 2 & -\tfrac12 \\ 0 & \tfrac94 & \tfrac32 & \tfrac{15}{4} \end{array}\right]$.
- Eliminate with $\ell_{32} = -\tfrac{9}{10}$: row 3 becomes $(0, 0, \tfrac{33}{10} \mid \tfrac{33}{10})$, giving $z = 1$, $y = 1$, $x = 1$.

</details>

### Tier 4: Analytical & Proof — Rigorous Reasoning

**Problem 4.1.** Assuming exact arithmetic on an $n \times n$ matrix $A$, define the growth factor $g = \dfrac{\max_{i,j,k} \lvert a_{ij}^{(k)} \rvert}{\max_{i,j} \lvert a_{ij} \rvert}$ (ratio of the largest entry encountered during elimination to the largest initial entry). Prove that with partial pivoting, after the first elimination step ($k = 1$), every updated entry satisfies $\lvert a_{ij}^{(1)} \rvert \le 2 \max_{p,q} \lvert a_{pq} \rvert$ (so after $n - 1$ steps, $g \le 2^{n-1}$).

<details markdown="1">
<summary>Answer & Hint</summary>

Let $M = \max_{p,q} \lvert a_{pq} \rvert$. After swapping rows at step 1, $\lvert \ell_{i1} \rvert \le 1$ for all $i > 1$. For every entry in row $i > 1$, column $j > 1$:
$$a_{ij}^{(1)} = a_{ij} - \ell_{i1} a_{1j}.$$
By the triangle inequality:
$$\lvert a_{ij}^{(1)} \rvert \le \lvert a_{ij} \rvert + \lvert \ell_{i1} \rvert \cdot \lvert a_{1j} \rvert \le M + 1 \cdot M = 2M.$$
Repeating this bound across $n - 1$ elimination steps, the maximum entry at most doubles at each step, yielding $g \le 2^{n-1}$. (In practice, $g$ rarely exceeds a small constant, despite this worst-case theoretical bound.)

</details>

### Tier 5: Extension & Programming — Open Challenge

**Problem 5.1.** Write a Python experiment using the Hilbert matrix $H_n$ (`scipy.linalg.hilbert(n)`) for $n = 2, 4, 6, 8, 10, 12$. For each $n$, set the exact solution to $x_{\text{true}} = \mathbf{1}$ (all ones), compute $b$ as the row sums of $H_n$, solve $\hat{x}$ with `numpy.linalg.solve(H_n, b)`, and print a table of $n$, $\kappa(H_n)$ (`numpy.linalg.cond(H_n)`), $\log_{10}\kappa(H_n)$, and the actual error $\max_i \lvert \hat{x}_i - 1 \rvert$ to verify the rule of thumb.

**Additional Practice.**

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

### Chapter 2 Problem Set (10 Problems)

1. Solve $\begin{cases} 2x + y = 5 \\ x - 3y = -1 \end{cases}$ by Gaussian elimination.
2. Reduce $\begin{pmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 1 & 1 \end{pmatrix}$ to RREF.
3. Find the rank of $A = \begin{pmatrix} 1 & 2 & -1 & 3 \\ 2 & 4 & -2 & 6 \\ 0 & 1 & 1 & -1 \end{pmatrix}$.
4. Find the general solution to $[A \mid 0]$ for $A = \begin{pmatrix} 1 & -2 & 1 & 3 \\ 2 & -4 & 3 & 5 \end{pmatrix}$.
5. Find all $m$ for which $\begin{cases} x + y + z = 1 \\ x + 2y + 3z = 2 \\ 2x + 3y + mz = 3 \end{cases}$ has a unique solution.
6. Find $m$ for infinitely many solutions in Problem 5 and write the general solution.
7. Fit $y = ax^2 + bx + c$ through $(0, 1), (1, 3), (-1, 5)$.
8. Balance $x_1 \text{Fe} + x_2 \text{O}_2 \to x_3 \text{Fe}_2\text{O}_3$ as a homogeneous system.
9. Compare solving $\begin{cases} 10^{-4} x + y = 1 \\ x + y = 2 \end{cases}$ with and without partial pivoting at 3 significant digits.
10. Prove that if $[A \mid b]$ has two distinct solutions $x_1 \ne x_2$, it has infinitely many.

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
- Computers round every operation with unit roundoff $u$; adding a small number to a very large one can wipe out the small number completely.
- A tiny pivot creates a huge multiplier $\ell_{ik}$, amplifying rounding errors.
- Partial pivoting (swapping the row with the largest $\lvert a_{ik} \rvert$ into the pivot position) guarantees $\lvert \ell_{ik} \rvert \le 1$ and is standard in numerical libraries.
- A matrix with a large condition number $\kappa(A)$ still yields inaccurate solutions (losing about $\log_{10}\kappa(A)$ digits in `float64`); that sensitivity belongs to the problem itself.
</div>
