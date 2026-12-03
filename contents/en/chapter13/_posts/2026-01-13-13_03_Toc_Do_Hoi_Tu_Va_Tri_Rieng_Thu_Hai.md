---
layout: post
title: "Rate of Convergence and the Second Eigenvalue"
chapter: '13'
order: 3
owner: Nguyen Le Linh
lang: en
categories:
- chapter13
lesson_type: required
excerpt: "The error xₖ − π decays like |λ₂|ᵏ, where λ₂ is the eigenvalue of second-largest modulus; the spectral gap 1 − |λ₂| decides how many steps a chain needs to 'forget' its starting point."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- write $x_k - \pi$ in terms of the eigenvectors of $P$ and prove that the error decays like $\lvert\lambda_2\rvert^k$;
- compute $P^k$ by diagonalization and estimate how many steps make the error smaller than a threshold;
- explain the spectral gap $1 - \lvert\lambda_2\rvert$ and recognize slowly mixing chains.

</div>

## A motivating example

The weather chain (Lesson 13-01) nearly reached its stationary distribution after $10$ days. The chain $P = \begin{bmatrix} 0.99 & 0.01 \\ 0.01 & 0.99 \end{bmatrix}$ (two states that rarely switch) has stationary distribution $(\tfrac12, \tfrac12)$, but starting from $(1, 0)$ it is still at about $(0.91, 0.09)$ after $10$ steps. What decides the speed? The answer lies in the **second** eigenvalue.

## The eigenvector expansion

Suppose $P$ is diagonalizable with eigenvalues $\lambda_1 = 1 > \lvert\lambda_2\rvert \ge \lvert\lambda_3\rvert \ge \dots$ and eigenvectors $v_1 = \pi, v_2, \dots, v_n$. Write $x_0 = c_1\pi + c_2v_2 + \dots + c_nv_n$. Then (Lesson 09-06)

$$
x_k = P^kx_0 = c_1\pi + c_2\lambda_2^kv_2 + \dots + c_n\lambda_n^kv_n.
$$

For $i \ge 2$: $\mathbf{1}^Tv_i = \mathbf{1}^TPv_i = \lambda_i\mathbf{1}^Tv_i$ (since $\mathbf{1}^TP = \mathbf{1}^T$), so $\mathbf{1}^Tv_i = 0$ when $\lambda_i \neq 1$: the other eigenvectors have entries summing to $0$. Summing the entries of $x_0$ gives $c_1 = 1$.

<div class="textbook-theorem" markdown="1">
**Theorem 1.** For $P$ regular and diagonalizable, there is a constant $C$ (depending on $x_0$) such that

$$
\lVert x_k - \pi \rVert \le C\,\lvert\lambda_2\rvert^k \quad\text{for all } k.
$$

The number $1 - \lvert\lambda_2\rvert$ is called the **spectral gap**. The larger the spectral gap, the faster the chain converges.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $x_k - \pi = \sum_{i \ge 2}c_i\lambda_i^kv_i$, so $\lVert x_k - \pi \rVert \le \sum_{i \ge 2}\lvert c_i\rvert\lvert\lambda_i\rvert^k\lVert v_i \rVert \le \Big(\sum_{i \ge 2}\lvert c_i\rvert\lVert v_i \rVert\Big)\lvert\lambda_2\rvert^k$.
</div>

If $P$ is not diagonalizable, the conclusion still holds up to a polynomial factor in $k$ (Jordan form, Lesson 09-08), which does not change the exponential rate.

<div class="textbook-example" markdown="1">
**Example 1 (the weather chain).** $P = \begin{bmatrix} 0.8 & 0.4 \\ 0.2 & 0.6 \end{bmatrix}$ has $\operatorname{tr} P = 1.4$, so $\lambda_2 = 0.4$, with eigenvector $v_2 = (1, -1)$. From $x_0 = (1, 0) = \pi + \tfrac13(1, -1)$:

$$
x_k = \begin{bmatrix} 2/3 \\ 1/3 \end{bmatrix} + \frac{0.4^k}{3}\begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

Check: $k = 1$ gives $(0.8, 0.2)$ and $k = 2$ gives $(0.72, 0.28)$, matching Lesson 13-01. The error is below $10^{-6}$ when $0.4^k < 3 \cdot 10^{-6}$, i.e. $k \ge 14$.

For the whole matrix:

$$
P^k = \begin{bmatrix} 2/3 & 2/3 \\ 1/3 & 1/3 \end{bmatrix} + 0.4^k\begin{bmatrix} 1/3 & -2/3 \\ -1/3 & 2/3 \end{bmatrix}.
$$

The first term is $\pi\mathbf{1}^T$, the limit in the Perron–Frobenius theorem (Lesson 13-02).
</div>

<div class="textbook-example" markdown="1">
**Example 2 (the motivating example).** For $P = \begin{bmatrix} 0.99 & 0.01 \\ 0.01 & 0.99 \end{bmatrix}$, $\lambda_2 = 0.98$ and $x_k = (\tfrac12, \tfrac12) + \tfrac12 \cdot 0.98^k(1, -1)$. After $10$ steps, $0.98^{10} \approx 0.82$: $x_{10} \approx (0.91, 0.09)$. For an error below $1\%$ we need $0.98^k < 0.02$, i.e. $k \ge 194$. The spectral gap $0.02$ is tiny: the chain has two nearly separate "clusters", and moving between them is the bottleneck.
</div>

**Mixing time.** The number of steps for the error to shrink by a factor $e$ is about $1/\ln(1/\lvert\lambda_2\rvert) \approx 1/(1 - \lvert\lambda_2\rvert)$ when $\lvert\lambda_2\rvert$ is close to $1$. This is the practical meaning of the spectral gap.

**Periodicity.** If some eigenvalue other than $1$ has $\lvert\lambda\rvert = 1$ (like $-1$ for the path $1 - 2 - 3$), the spectral gap is $0$ and the chain does not converge. A common fix is the **lazy** chain $\tfrac12(I + P)$, which has the same stationary distribution and eigenvalues $\tfrac12(1 + \lambda)$, so $-1$ becomes $0$.

## Application: how many shuffles are enough?

Shuffling a $52$-card deck is a Markov chain on the $52!$ permutations, whose stationary distribution is uniform. Bayer and Diaconis (1992) analyzed the riffle shuffle (cut in half and interleave) and showed that about $7$ shuffles are needed for the deck to be close to uniformly random; with fewer, the deck still clearly remembers its original order. In MCMC (Lesson 13-02), the spectral gap of the chain decides how long to run before sampling, so moves are designed to make the gap large.

## Interactive (Minh hoạ)

<!-- TODO(Minh hoạ): build a new page simulating a Markov chain with the distribution's path in the probability triangle (step sizes shrinking like |λ₂|ᵏ) for lessons 1, 2, 3 (PLAN.md, Chapter 13); check that it does not load polyfill.io. -->

The interactive for this lesson is in preparation.

## Exercises

**Exercise 1.** Show that for the two-state chain $P = \begin{bmatrix} 1 - a & b \\ a & 1 - b \end{bmatrix}$, $\lambda_2 = 1 - a - b$. When does the chain converge fastest?

<details>
<summary>Answer</summary>

$\operatorname{tr} P = 2 - a - b = 1 + \lambda_2$. Fastest when $\lambda_2 = 0$, i.e. $a + b = 1$: then every column of $P$ equals $\pi$ and the chain is stationary after a single step.

</details>

**Exercise 2.** For the store chain $P = \begin{bmatrix} 0.7 & 0.1 \\ 0.3 & 0.9 \end{bmatrix}$ with $x_0 = (0.5, 0.5)$, how many weeks until brand A's share is within $0.01$ of its stationary value $0.25$?

<details>
<summary>Answer</summary>

$\lambda_2 = 1 - 0.3 - 0.1 = 0.6$ and $x_0 - \pi = (0.25, -0.25)$, so $(x_k)_1 - 0.25 = 0.25 \cdot 0.6^k$. We need $0.6^k < 0.04$, i.e. $k \ge 7$.

</details>

**Exercise 3.** Compute $P^{10}$ for the weather chain with the formula of Example 1 (to $6$ decimal places).

<details>
<summary>Answer</summary>

$0.4^{10} \approx 1.0486 \cdot 10^{-4}$. $P^{10} \approx \begin{bmatrix} 0.666702 & 0.666597 \\ 0.333298 & 0.333403 \end{bmatrix}$.

</details>

**Exercise 4.** Find the eigenvalues of the lazy random walk $\tfrac12(I + P)$ on the path $1 - 2 - 3$ and its rate of convergence.

<details>
<summary>Answer</summary>

$P_{\text{path}}$ has eigenvalues $1, 0, -1$, so the lazy chain has $1, \tfrac12, 0$. The error decays like $(\tfrac12)^k$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $x_k - \pi = \sum_{i \ge 2}c_i\lambda_i^kv_i$; the error decays like $\lvert\lambda_2\rvert^k$.
- Spectral gap $1 - \lvert\lambda_2\rvert$; the mixing time is about $1/(1 - \lvert\lambda_2\rvert)$.
- $P^k = \pi\mathbf{1}^T + \sum_{i \ge 2}\lambda_i^k(\dots)$, computed by diagonalization.
- Eigenvalues of modulus $1$ other than $1$ prevent convergence; the lazy chain $\tfrac12(I + P)$ fixes this.
</div>
