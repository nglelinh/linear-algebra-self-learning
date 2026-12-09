---
layout: post
title: "Rate of Convergence and the Second Eigenvalue"
chapter: '13'
order: 3
lang: en
categories:
- chapter13
lesson_type: required
excerpt: "The error xₖ − π decays like |λ₂|ᵏ, where λ₂ is the eigenvalue of second-largest modulus; the spectral gap 1 − |λ₂| decides how many steps a chain needs to 'forget' its starting point."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- expand $x_k - \pi$ in eigenvectors of $P$ and prove that the error decays like $\lvert\lambda_2\rvert^k$;
- compute $P^k$ via diagonalization and estimate how many steps are needed for the error to fall below a threshold;
- explain the spectral gap $1 - \lvert\lambda_2\rvert$, mixing time, and how lazy chains eliminate periodicity.

</div>

## 1. Opening Problem: Fast Chains vs. "Stubborn" Chains

The weather chain (Lesson 13-01) nearly reaches its stationary distribution after $10$ days. By contrast, consider $P = \begin{bmatrix} 0.99 & 0.01 \\ 0.01 & 0.99 \end{bmatrix}$ (two states that rarely switch). Both chains are symmetric, yet this one has stationary distribution $(\tfrac12, \tfrac12)$, and starting from $(1, 0)$ leaves it stuck near $(0.91,\ 0.09)$ after $10$ steps!

**Question:** Which quantity of the matrix $P$ determines how many steps a Markov chain takes to "forget" its initial state and converge to $\pi$?

## 2. Intuition and Exploration: The Second Eigenvalue Controls Decay

Expanding $x_0$ in eigenvectors of $P$, the $\lambda_1 = 1$ component is the stationary distribution $\pi$ (unchanged as $k$ grows), while every remaining error component gets multiplied by $\lambda_i^k$. Since $\lvert\lambda_i\rvert < 1$ for a regular chain, they decay exponentially — and the slowest-decaying term is governed by the eigenvalue of second-largest modulus $\lvert\lambda_2\rvert$.

{% include interactive-frame.html path="interactives/chapter13/markov.html?mode=rate&preset=slow&lang=en" title="Interactive: |λ₂| sets the convergence speed" description="Compare the error ‖xₖ − π‖ with |λ₂|ᵏ for different matrices." height="820px" %}

## 3. Formal Definitions and Main Results

Suppose $P$ is diagonalizable with eigenvalues $\lambda_1 = 1 > \lvert\lambda_2\rvert \ge \lvert\lambda_3\rvert \ge \dots$ and eigenvectors $v_1 = \pi, v_2, \dots, v_n$. Write $x_0 = c_1\pi + c_2v_2 + \dots + c_nv_n$. Then (Lesson 09-06):

$$
x_k = P^kx_0 = c_1\pi + c_2\lambda_2^kv_2 + \dots + c_n\lambda_n^kv_n.
$$

For $i \ge 2$: $\mathbf{1}^Tv_i = \mathbf{1}^TPv_i = \lambda_i\mathbf{1}^Tv_i$ (since $\mathbf{1}^TP = \mathbf{1}^T$), so $\mathbf{1}^Tv_i = 0$ whenever $\lambda_i \neq 1$: all other eigenvectors have entries summing to $0$. Summing the entries of $x_0$ gives $c_1 = 1$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Rate of convergence and spectral gap).** For $P$ regular and diagonalizable, there exists a constant $C$ (depending on $x_0$) such that

$$
\lVert x_k - \pi \rVert \le C\,\lvert\lambda_2\rvert^k \quad\text{for all } k.
$$

The quantity $1 - \lvert\lambda_2\rvert$ is called the **spectral gap**. The larger the spectral gap, the faster the chain converges.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $x_k - \pi = \sum_{i \ge 2}c_i\lambda_i^kv_i$, so $\lVert x_k - \pi \rVert \le \sum_{i \ge 2}\lvert c_i\rvert\lvert\lambda_i\rvert^k\lVert v_i \rVert \le \Big(\sum_{i \ge 2}\lvert c_i\rvert\lVert v_i \rVert\Big)\lvert\lambda_2\rvert^k$.
</div>

If $P$ is not diagonalizable, the bound still holds up to a polynomial factor in $k$ (Jordan form, Lesson 09-08), without changing the exponential rate.

**Mixing time and lazy chains:**
- The number of steps to shrink the error by a factor of $e$ is roughly $1/\ln(1/\lvert\lambda_2\rvert) \approx 1/(1 - \lvert\lambda_2\rvert)$ when $\lvert\lambda_2\rvert$ is close to $1$.
- If there is an eigenvalue other than $1$ with $\lvert\lambda\rvert = 1$ (such as $-1$ on the path $1 - 2 - 3$), the spectral gap is $0$ and the chain fails to converge. A standard fix is the **lazy** chain $\tfrac12(I + P)$, which has the same stationary distribution and eigenvalues $\tfrac12(1 + \lambda)$, moving $-1$ to $0$.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Weather chain).** $P = \begin{bmatrix} 0.8 & 0.4 \\ 0.2 & 0.6 \end{bmatrix}$ has $\operatorname{tr} P = 1.4$, so $\lambda_2 = 0.4$, with eigenvector $v_2 = (1, -1)$. From $x_0 = (1, 0) = \pi + \tfrac13(1, -1)$:

$$
x_k = \begin{bmatrix} 2/3 \\ 1/3 \end{bmatrix} + \frac{0.4^k}{3}\begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

Check: $k = 1$ gives $(0.8,\ 0.2)$, $k = 2$ gives $(0.72,\ 0.28)$, matching Lesson 13-01. Error drops below $10^{-6}$ when $0.4^k < 3 \cdot 10^{-6}$, i.e., $k \ge 14$.

For the full matrix:

$$
P^k = \begin{bmatrix} 2/3 & 2/3 \\ 1/3 & 1/3 \end{bmatrix} + 0.4^k\begin{bmatrix} 1/3 & -2/3 \\ -1/3 & 2/3 \end{bmatrix}.
$$

The first term is $\pi\mathbf{1}^T$, the Perron–Frobenius limit (Lesson 13-02).
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Solving the opening problem).** For $P = \begin{bmatrix} 0.99 & 0.01 \\ 0.01 & 0.99 \end{bmatrix}$, $\lambda_2 = 0.98$ and $x_k = (\tfrac12, \tfrac12) + \tfrac12 \cdot 0.98^k(1, -1)$. After $10$ steps, $0.98^{10} \approx 0.82$: $x_{10} \approx (0.91,\ 0.09)$. To get the error under $1\%$ takes $0.98^k < 0.02$, or $k \ge 194$. The spectral gap $0.02$ is tiny: the chain has two nearly isolated clusters, and crossing between them is a bottleneck.
</div>

## 5. Applications: How Many Shuffles Are Enough?

Shuffling a $52$-card deck is a Markov chain on $52!$ permutations whose stationary distribution is uniform. Bayer and Diaconis (1992) analyzed riffle shuffles (splitting the deck and interleaving) and proved that about $7$ shuffles suffice to bring the deck close to uniform; fewer shuffles leave clear traces of the original order. In MCMC (Lesson 13-02), the spectral gap dictates the burn-in time before sampling, so transitions are engineered to maximize the spectral gap.

## 6. Exercises and Extensions

**Tier 1 – Computational.**

1. Consider the $2$-state chain $P = \begin{bmatrix} 0.6 & 0.2 \\ 0.4 & 0.8 \end{bmatrix}$. Find the stationary distribution $\pi$, the second eigenvalue $\lambda_2$, and the spectral gap $1 - \lvert\lambda_2\rvert$.
2. For $P$ in Exercise 1 and $x_0 = (1, 0)^T$, find an explicit formula for $x_k = P^k x_0$ and the smallest $k$ such that $\lvert (x_k)_1 - \frac{1}{3} \rvert < 10^{-3}$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. Solving $P\pi = \pi$ gives $\pi = (\frac{1}{3}, \frac{2}{3})^T$. From $\operatorname{tr} P = 1.4 = 1 + \lambda_2$, $\lambda_2 = 0.4$. Spectral gap is $1 - \lvert\lambda_2\rvert = 0.6$.
2. $v_2 = (1, -1)^T$, $x_0 = \pi + \frac{2}{3}v_2 \implies x_k = \begin{bmatrix} 1/3 \\ 2/3 \end{bmatrix} + \frac{2}{3}(0.4)^k \begin{bmatrix} 1 \\ -1 \end{bmatrix}$. We need $\frac{2}{3}(0.4)^k < 10^{-3} \iff 0.4^k < 0.0015 \implies k = 8$.

</details>

**Tier 2 – Conceptual.**

3. Diagonalize $P = \begin{bmatrix} 0.5 & 0.25 \\ 0.5 & 0.75 \end{bmatrix}$ to write $P^k$ in the form $\pi \mathbf{1}^T + \lambda_2^k E_2$.
4. Find the eigenvalues of the lazy random walk $\tfrac12(I + P)$ on the path $1 - 2 - 3$ and its convergence rate.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. $\lambda_1 = 1$ with $\pi = (1/3, 2/3)^T$, $\lambda_2 = 0.25$ with $v_2 = (-1, 1)^T$: $P^k = \frac{1}{3}\begin{bmatrix} 1 & 1 \\ 2 & 2 \end{bmatrix} + \left(\frac{1}{4}\right)^k \frac{1}{3}\begin{bmatrix} 2 & -1 \\ -2 & 1 \end{bmatrix}$.
4. $P_{\text{path}}$ has eigenvalues $1, 0, -1$, so the lazy chain has $1, \tfrac12, 0$. Error decays like $(\tfrac12)^k$.
{: start="3"}

</details>

**Tier 3 – Analytical & Proofs.**

5. Prove that for the two-state chain $P = \begin{bmatrix} 1 - a & b \\ a & 1 - b \end{bmatrix}$, $\lambda_2 = 1 - a - b$. When does the chain converge fastest?
6. Let $P$ be a diagonalizable $3 \times 3$ column-stochastic matrix with eigenvalues $1, \lambda_2, \lambda_3$ satisfying $\lvert\lambda_2\rvert, \lvert\lambda_3\rvert < 1$. Prove $\lim_{k \to \infty} P^k = \pi \mathbf{1}^T$, where $\pi$ is the unique stationary distribution ($P\pi = \pi$, $\mathbf{1}^T\pi = 1$).
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. $\operatorname{tr} P = 2 - a - b = 1 + \lambda_2$. Fastest when $\lambda_2 = 0$, i.e., $a + b = 1$: every column of $P$ equals $\pi$, reaching stationarity in a single step!
6. Write $P = Q \operatorname{diag}(1, \lambda_2, \lambda_3) Q^{-1}$ with first column $\pi$ in $Q$. Since $\mathbf{1}^T P = \mathbf{1}^T$ and $\mathbf{1}^T \pi = 1$, the top row of $Q^{-1}$ is $\mathbf{1}^T$. As $k \to \infty$, $\lambda_2^k, \lambda_3^k \to 0 \implies P^k \to \pi\mathbf{1}^T$.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. Compare the $4$-cycle random walk $P$ (Exercise 11 below) with its lazy version $P_{\text{lazy}} = \frac{1}{2}(I + P)$: do they share the same stationary distribution, and why does merely adding a $50\%$ probability of "staying put" transform an eternally oscillating chain into one converging at rate $(1/2)^k$?
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. Same stationary distribution because $P\pi = \pi \implies \frac{1}{2}(I+P)\pi = \pi$. The transformation shifts every eigenvalue $\lambda$ to $\frac{1+\lambda}{2}$, pulling $-1$ (which caused period-$2$ oscillation) to $0$ and keeping all eigenvalues other than $1$ strictly inside the unit disk $\lvert\lambda\rvert < 1$.
{: start="7"}

</details>

**Tier 5 – Exploratory.**

8. Connect the spectral gap $1 - \lvert\lambda_2\rvert$ to network/graph structure: why does a graph consisting of two dense "communities" linked by a single narrow bridge always have $\lambda_2$ very close to $1$ (small spectral gap, slow mixing)?
{: start="8"}

**Additional Practice.**

9. For the shop chain $P = \begin{bmatrix} 0.7 & 0.1 \\ 0.3 & 0.9 \end{bmatrix}$ and $x_0 = (0.5,\ 0.5)$, how many weeks does it take for A's market share to be within $0.01$ of its stationary value $0.25$?
10. Compute $P^{10}$ for the weather chain using the formula from Example 1 (to $6$ decimal places).
11. Find all eigenvalues of the random walk on the $4$-cycle $P = \frac{1}{2}\begin{bmatrix} 0 & 1 & 0 & 1 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 1 & 0 & 1 & 0 \end{bmatrix}$, and explain why $P^k$ fails to converge as $k \to \infty$.
12. Consider the lazy random walk $P_{\text{lazy}} = \frac{1}{2}(I + P)$ for the $4$-cycle in Exercise 11. Find its eigenvalues and convergence rate $\lvert \lambda_2 \rvert$.
{: start="9"}

<details markdown="1">
<summary>Answers & Hints (Additional Practice)</summary>

9. $\lambda_2 = 0.6$, $(x_k)_1 - 0.25 = 0.25 \cdot 0.6^k < 0.01 \implies k \ge 7$.
10. $0.4^{10} \approx 1.0486 \cdot 10^{-4}$. $P^{10} \approx \begin{bmatrix} 0.666702 & 0.666597 \\ 0.333298 & 0.333403 \end{bmatrix}$.
11. Eigenvalues are $1, 0, 0, -1$; because $\lambda = -1$ has modulus $1$, $P^k$ alternates between $P$ (odd $k$) and $P^2$ (even $k$).
12. Eigenvalues of $P_{\text{lazy}}$ are $1, \frac{1}{2}, \frac{1}{2}, 0$; converges at rate $(1/2)^k$.
{: start="9"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $x_k - \pi = \sum_{i \ge 2}c_i\lambda_i^kv_i$; the error decays like $\lvert\lambda_2\rvert^k$.
- Spectral gap $1 - \lvert\lambda_2\rvert$; mixing time roughly $1/(1 - \lvert\lambda_2\rvert)$.
- $P^k = \pi\mathbf{1}^T + \sum_{i \ge 2}\lambda_i^k(\dots)$; computed via diagonalization.
- Eigenvalues of modulus $1$ other than $1$ block convergence; the lazy chain $\tfrac12(I + P)$ fixes this.
</div>
