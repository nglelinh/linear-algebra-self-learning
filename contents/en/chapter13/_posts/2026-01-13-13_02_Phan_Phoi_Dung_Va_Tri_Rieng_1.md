---
layout: post
title: "Stationary Distributions and the Eigenvalue 1"
chapter: '13'
order: 2
lang: en
categories:
- chapter13
lesson_type: required
excerpt: "A stationary distribution is an eigenvector of the transition matrix for eigenvalue 1; every stochastic matrix has eigenvalue 1, and for a regular chain the stationary distribution is unique (Perron–Frobenius)."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- prove that every column-stochastic matrix has eigenvalue $1$ and all eigenvalues satisfy $\lvert\lambda\rvert \le 1$;
- find a stationary distribution $\pi$ by solving $(P - I)\pi = 0$ with $\sum\pi_i = 1$;
- recognize when the stationary distribution is unique and when $P^kx_0$ converges to it (regular chains, Perron–Frobenius theorem);
- understand the reverse-engineering idea behind MCMC algorithms.

</div>

## 1. Opening Problem: The Equilibrium State of the Weather

In the weather chain of Lesson 13-01, $x_k$ approached $(\tfrac23, \tfrac13)$. What happens if today's probability of sun is already $\tfrac23$ and rain is $\tfrac13$?

$$
\begin{bmatrix} 0.8 & 0.4 \\ 0.2 & 0.6 \end{bmatrix}\begin{bmatrix} 2/3 \\ 1/3 \end{bmatrix} = \begin{bmatrix} 2/3 \\ 1/3 \end{bmatrix}.
$$

The distribution does not change at all! It is a **fixed point** of $x \mapsto Px$, meaning an eigenvector of $P$ for the eigenvalue $\lambda = 1$.

**Question:** Does *every* Markov transition matrix have eigenvalue $1$ and a stationary distribution? And when do all starting distributions $x_0$ converge to a single unique stationary distribution?

## 2. Intuition and Exploration: When Does Equilibrium Exist, Stay Unique, and Attract Everything?

Drag the starting distribution $x_0$ in the probability triangle below and watch the trajectory $x_k = P^k x_0$: for the weather chain, whether you start at $100\%$ sun or $100\%$ rain, every trajectory is pulled toward one equilibrium point $\pi$.

{% include interactive-frame.html path="interactives/chapter13/markov.html?mode=stat&lang=en" title="Interactive: every start converges to the stationary distribution" description="Drag x₀ in the probability triangle and watch xₖ run to π." height="640px" %}

### Short video: Markov chains converge to the stationary distribution

{% include reel.html src="markov-stationary.mp4" caption="Weather: P = [0.8 0.4; 0.2 0.6]. Starting from certainly sunny or certainly rainy, the probability of sun both tends to 2/3: the stationary distribution π = (2/3; 1/3), an eigenvector for eigenvalue 1. The error shrinks by a factor 0.4 each day. Simulation of 60 days: share of sunny days ≈ 0.67. Silent version; on-screen text in Vietnamese." %}

However, two phenomena can break this clean convergence:
- **Non-uniqueness:** For $P = I$ (nobody moves), every distribution is stationary! More generally, if a chain splits into two disconnected groups of states, each group has its own stationary distribution, and eigenvalue $1$ has multiplicity greater than $1$.
- **Non-convergence:** For $P = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, the unique stationary distribution is $(\tfrac12, \tfrac12)$, yet $x_0 = (1, 0)$ makes $x_k$ alternate $(0, 1), (1, 0), \dots$ forever. The culprit is the eigenvalue $-1$, which also has modulus $1$. The path $1 - 2 - 3$ behaves similarly (eigenvalues $1, 0, -1$).

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition (Stationary distribution).** A **stationary distribution** of a Markov chain with transition matrix $P$ is a vector $\pi$ with $\pi \ge 0$, $\sum_i\pi_i = 1$, and $P\pi = \pi$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Eigenvalues of a stochastic matrix).** If $P$ is column-stochastic, then $1$ is an eigenvalue of $P$, and every eigenvalue (real or complex) of $P$ satisfies $\lvert\lambda\rvert \le 1$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Column sums equal $1$ means $P^T\mathbf{1} = \mathbf{1}$, so $1$ is an eigenvalue of $P^T$; $P$ and $P^T$ share the same characteristic polynomial (Lesson 09-02), so $1$ is an eigenvalue of $P$.

If $P^Ty = \lambda y$ with $y \neq 0$, choose an index $i$ maximizing $\lvert y_i\rvert$. Then $\lvert\lambda\rvert\lvert y_i\rvert = \lvert\sum_jp_{ji}y_j\rvert \le \sum_jp_{ji}\lvert y_i\rvert = \lvert y_i\rvert$, so $\lvert\lambda\rvert \le 1$. Again $P$ and $P^T$ share the same eigenvalues.
</div>

Eigenvalue $1$ has an eigenvector; one can show a nonnegative eigenvector can always be chosen (weak Perron–Frobenius), and normalizing its sum to $1$ yields a stationary distribution. Thus **every finite-state Markov chain has at least one stationary distribution**.

<div class="textbook-definition" markdown="1">
**Definition (Regular chain).** A stochastic matrix $P$ is **regular** if there exists $k \ge 1$ such that every entry of $P^k$ is strictly positive: from any state, it is possible to reach any state in exactly $k$ steps.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Perron–Frobenius for stochastic matrices, stated without proof).** If $P$ is regular, then:

1. eigenvalue $1$ is simple and every other eigenvalue satisfies $\lvert\lambda\rvert < 1$;
2. there is a unique stationary distribution $\pi$, and $\pi > 0$;
3. for every initial distribution $x_0$, $P^kx_0 \to \pi$; equivalently, $P^k \to \pi\mathbf{1}^T$ (every column of $P^k$ converges to $\pi$).
</div>

The weather chain is regular ($P > 0$ already at $k = 1$). Part 3 explains why in Lesson 13-01 the distribution after $30$ days barely depends on today's weather.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (General two-state chain).** $P = \begin{bmatrix} 1 - a & b \\ a & 1 - b \end{bmatrix}$ with $0 < a, b \le 1$. The equation $(P - I)\pi = 0$ is $-a\pi_1 + b\pi_2 = 0$, so $\pi \propto (b, a)$ and

$$
\pi = \left(\frac{b}{a + b}, \frac{a}{a + b}\right).
$$

For the weather chain, $a = 0.2$, $b = 0.4$: $\pi = (\tfrac23, \tfrac13)$. In the long run, two thirds of days are sunny.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Random walk on an undirected graph).** For a connected undirected graph, $\pi_i = \dfrac{\deg(i)}{2\lvert E\rvert}$ is stationary: $(P\pi)_i = \sum_{j \sim i}\dfrac{1}{\deg(j)}\cdot\dfrac{\deg(j)}{2\lvert E\rvert} = \dfrac{\deg(i)}{2\lvert E\rvert}$. On the path $1 - 2 - 3$ (Example 2, Lesson 13-01): $\pi = (\tfrac14, \tfrac12, \tfrac14)$. Vertices with more edges are visited more often.
</div>

## 5. Applications: The Metropolis Algorithm and MCMC

In Bayesian statistics and statistical physics, we need to sample from a complex target distribution $\pi$ over an enormous state space. **MCMC** (Markov chain Monte Carlo) reverses this lesson: instead of being given $P$ and solving for $\pi$, we *design* a regular chain whose stationary distribution equals $\pi$ (the Metropolis–Hastings algorithm does this), and run the chain long enough. By Theorem 2, the state after many steps is distributed approximately as $\pi$.

## 6. Exercises and Extensions

**Tier 1 – Computational.**

1. Find the stationary distribution of the shop chain $P = \begin{bmatrix} 0.7 & 0.1 \\ 0.3 & 0.9 \end{bmatrix}$ (Exercise 9, Lesson 13-01).
2. Find the stationary distribution of $P = \begin{bmatrix} 0.5 & 0.25 & 0 \\ 0.5 & 0.5 & 0.5 \\ 0 & 0.25 & 0.5 \end{bmatrix}$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $a = 0.3$, $b = 0.1$: $\pi = (\tfrac{0.1}{0.4}, \tfrac{0.3}{0.4}) = (0.25,\ 0.75)$. In the long run, brand B holds $75\%$ of the market.
2. From row 1: $0.5\pi_1 = 0.25\pi_2 \implies \pi_2 = 2\pi_1$; from row 3: $0.5\pi_3 = 0.25\pi_2 \implies \pi_3 = \pi_1$. Normalizing: $\pi = (\tfrac14, \tfrac12, \tfrac14)$ (the "lazy" random walk on $1 - 2 - 3$).

</details>

**Tier 2 – Conceptual.**

3. In a city, $30\%$ of bus riders switch to train each year, while $10\%$ of train riders switch to bus. In the long run, what fraction of commuters ride the train?
4. For $P = \begin{pmatrix} 1 & 0.4 \\ 0 & 0.6 \end{pmatrix}$, find the stationary distribution and explain what state $1$ is called.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. $0.3 b = 0.1 t$ and $b + t = 1 \implies t = 75\%$.
4. $\pi = (1, 0)^T$; state $1$ is an absorbing state.
{: start="3"}

</details>

**Tier 3 – Analytical & Proofs.**

5. Consider a four-state chain where $\{1, 2\}$ and $\{3, 4\}$ do not communicate with each other. Prove that the stationary distribution is not unique.
6. Is $P = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}$ (cycling $1 \to 2 \to 3 \to 1$) regular? Find its eigenvalues and stationary distribution.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. $P = \begin{bmatrix} A & 0 \\ 0 & B \end{bmatrix}$ with $A, B$ $2 \times 2$ stochastic. If $\alpha, \beta$ are stationary for $A, B$, then $(\alpha, 0)$, $(0, \beta)$, and every convex combination $t(\alpha, 0) + (1 - t)(0, \beta)$ are stationary.
6. Not regular: $P^3 = I$, so every power of $P$ has zeros. Eigenvalues are the cube roots of unity $1, e^{\pm 2\pi i/3}$ (all of modulus $1$). The stationary distribution $\pi = (\tfrac13, \tfrac13, \tfrac13)$ is unique, yet $P^kx_0$ never converges if $x_0 \ne \pi$.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. How do these two conditions differ: *(a)* $P$ has a **unique** stationary distribution $\pi$; and *(b)* $P^k x_0 \to \pi$ for **every** starting point $x_0$? Use the $3$-state cycle matrix from Exercise 6 to exhibit a matrix satisfying *(a)* but not *(b)*!
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. *(a)* only requires eigenvalue $\lambda = 1$ to be simple (the chain does not split into separate closed components). *(b)* additionally requires no other eigenvalues on the unit circle $\lvert\lambda\rvert = 1$ (aperiodicity). The $3$-cycle has unique $\pi = (\tfrac13,\tfrac13,\tfrac13)$ yet has eigenvalues $e^{\pm 2\pi i/3}$ of modulus $1$, so $P^k x_0$ cycles forever without converging.
{: start="7"}

</details>

**Tier 5 – Exploratory.**

8. In Example 2 (random walk on an undirected graph), we saw $\pi_i = \frac{\deg(i)}{2\lvert E\rvert}$. What does this imply about the long-run stationary distribution of a random walker wandering through a city whose street grid is $d$-regular (every intersection has exactly $d$ streets)?
{: start="8"}

**Additional Practice (Stationary Distributions & Eigenvalue 1).**

9. Find the stationary distribution of $P = \begin{pmatrix} 0.5 & 0.2 \\ 0.5 & 0.8 \end{pmatrix}$.
10. Find the stationary distribution of the $3$-state chain $P = \begin{pmatrix} 0.5 & 0.5 & 0 \\ 0.5 & 0 & 0.5 \\ 0 & 0.5 & 0.5 \end{pmatrix}$.
11. If $P$ is symmetric and column-stochastic ($P^T = P$, columns sum to $1$), prove that the uniform distribution $\pi = (\tfrac{1}{n}, \dots, \tfrac{1}{n})^T$ is always stationary.
12. Prove that every eigenvalue $\lambda$ of a Markov transition matrix $P$ satisfies $\lvert\lambda\rvert \le 1$.
13. Give an example of a Markov matrix with two distinct stationary distributions (disconnected components).
14. Verify the Perron–Frobenius theorem on $P = \begin{pmatrix} 0.9 & 0.1 \\ 0.1 & 0.9 \end{pmatrix}$: find $\pi$ and $\lambda_2$.
15. Compute the probability of being in state $1$ after $2$ steps when starting in state $1$, for $P$ from Exercise 9.
16. Explain why the sum of the entries of $p_k = P^k p_0$ stays equal to $1$ at every step $k$.
{: start="9"}

<details markdown="1">
<summary>Answers & Hints (Additional Practice)</summary>

9. $\pi = (2/7, 5/7)^T$.
10. Doubly stochastic $\implies \pi = (1/3, 1/3, 1/3)^T$.
11. $P \mathbf{1} = \mathbf{1} \implies P(\tfrac{1}{n}\mathbf{1}) = \tfrac{1}{n}\mathbf{1}$.
12. Use the norm $\lVert P^T\rVert_\infty = 1$.
13. $I_2 = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$.
14. $\pi = (0.5, 0.5)^T$; $\lambda_2 = 0.8$.
15. $0.5\cdot 0.5 + 0.2\cdot 0.5 = 0.35$.
16. $\mathbf{1}^T p_{k+1} = (\mathbf{1}^T P) p_k = \mathbf{1}^T p_k = 1$.
{: start="9"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Stationary distribution: $P\pi = \pi$, $\pi \ge 0$, $\sum\pi_i = 1$; an eigenvector for eigenvalue $1$.
- Every stochastic matrix has eigenvalue $1$ and $\lvert\lambda\rvert \le 1$; at least one stationary distribution always exists.
- Two states: $\pi = (b, a)/(a + b)$; random walk on an undirected graph: $\pi_i = \deg(i)/2\lvert E\rvert$.
- Regular chains (Perron–Frobenius): $\pi$ is unique, positive, and $P^kx_0 \to \pi$ for every $x_0$.
</div>
