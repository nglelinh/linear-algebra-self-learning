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

**Learning objectives.** After this lesson, you should be able to:

- prove that every column-stochastic matrix has eigenvalue $1$ and that every eigenvalue satisfies $\lvert\lambda\rvert \le 1$;
- find a stationary distribution $\pi$ by solving $(P - I)\pi = 0$ with $\sum\pi_i = 1$;
- recognize when the stationary distribution is unique and when $P^kx_0$ converges to it (regular chains, the Perron–Frobenius theorem).

</div>

## A motivating example

In the weather chain of Lesson 13-01, $x_k$ approached $(\tfrac23, \tfrac13)$. If today's probability of sun is exactly $\tfrac23$, what about tomorrow?

$$
\begin{bmatrix} 0.8 & 0.4 \\ 0.2 & 0.6 \end{bmatrix}\begin{bmatrix} 2/3 \\ 1/3 \end{bmatrix} = \begin{bmatrix} 2/3 \\ 1/3 \end{bmatrix}.
$$

The distribution does not change: it is a **fixed point** of $x \mapsto Px$, that is, an eigenvector of $P$ with eigenvalue $1$.

## Stationary distributions

<div class="textbook-definition" markdown="1">
**Definition.** A **stationary distribution** of a Markov chain with transition matrix $P$ is a vector $\pi$ with $\pi \ge 0$, $\sum_i\pi_i = 1$ and $P\pi = \pi$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $P$ is column-stochastic, then $1$ is an eigenvalue of $P$, and every (real or complex) eigenvalue of $P$ satisfies $\lvert\lambda\rvert \le 1$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Columns summing to $1$ means $P^T\mathbf{1} = \mathbf{1}$, so $1$ is an eigenvalue of $P^T$; $P$ and $P^T$ have the same characteristic polynomial (Lesson 09-02), so $1$ is an eigenvalue of $P$.

For $P^Ty = \lambda y$ with $y \neq 0$, choose $i$ with $\lvert y_i\rvert$ largest. Then $\lvert\lambda\rvert\lvert y_i\rvert = \lvert\sum_jp_{ji}y_j\rvert \le \sum_jp_{ji}\lvert y_i\rvert = \lvert y_i\rvert$, so $\lvert\lambda\rvert \le 1$. Again, $P$ and $P^T$ have the same eigenvalues.
</div>

The eigenvalue $1$ has an eigenvector; one can prove that a nonnegative eigenvector can always be chosen (a weak form of the Perron–Frobenius theorem), and normalizing it to sum $1$ gives a stationary distribution. So **every finite-state Markov chain has at least one stationary distribution**.

<div class="textbook-example" markdown="1">
**Example 1 (the general two-state chain).** $P = \begin{bmatrix} 1 - a & b \\ a & 1 - b \end{bmatrix}$ with $0 < a, b \le 1$. The equation $(P - I)\pi = 0$ reads $-a\pi_1 + b\pi_2 = 0$, so $\pi \propto (b, a)$ and

$$
\pi = \left(\frac{b}{a + b}, \frac{a}{a + b}\right).
$$

For the weather chain, $a = 0.2$, $b = 0.4$: $\pi = (\tfrac23, \tfrac13)$. In the long run, two thirds of the days are sunny.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (random walk on an undirected graph).** For a connected undirected graph, $\pi_i = \dfrac{\deg(i)}{2\lvert E\rvert}$ is a stationary distribution: $(P\pi)_i = \sum_{j \sim i}\dfrac{1}{\deg(j)}\cdot\dfrac{\deg(j)}{2\lvert E\rvert} = \dfrac{\deg(i)}{2\lvert E\rvert}$. For the path $1 - 2 - 3$ (Example 2, Lesson 13-01): $\pi = (\tfrac14, \tfrac12, \tfrac14)$. The more edges a vertex has, the more often it is visited.
</div>

## When unique, when convergent?

Two phenomena can spoil the story:

- **Non-uniqueness.** With $P = I$ (nobody moves), every distribution is stationary. More generally, if the chain splits into two groups of states that never communicate, each group has its own stationary distribution, and the eigenvalue $1$ has multiplicity greater than $1$.
- **Non-convergence.** With $P = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, the unique stationary distribution is $(\tfrac12, \tfrac12)$, but $x_0 = (1, 0)$ gives $x_k$ alternating $(0, 1), (1, 0), \dots$ forever. The reason: $P$ has the eigenvalue $-1$, also of modulus $1$. The path $1 - 2 - 3$ behaves the same way (eigenvalues $1, 0, -1$).

<div class="textbook-definition" markdown="1">
**Definition.** A stochastic matrix $P$ is **regular** if some power $P^k$ has all entries positive: every state can reach every state in exactly $k$ steps.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Perron–Frobenius for stochastic matrices, stated without proof).** If $P$ is regular, then:

1. the eigenvalue $1$ is simple and every other eigenvalue has $\lvert\lambda\rvert < 1$;
2. there is a unique stationary distribution $\pi$, and $\pi > 0$;
3. for every initial distribution $x_0$, $P^kx_0 \to \pi$; equivalently, $P^k \to \pi\mathbf{1}^T$ (every column of $P^k$ tends to $\pi$).
</div>

The weather chain is regular ($P > 0$ already for $k = 1$). Part 3 explains why in Lesson 13-01 the distribution after $30$ days hardly depends on today's weather.

## Application: the Metropolis algorithm and MCMC

In Bayesian statistics and statistical physics we need samples from a complicated distribution $\pi$ on a huge state space. The idea of **MCMC** (Markov chain Monte Carlo) reverses this lesson: instead of being given $P$ and finding $\pi$, we *design* a regular chain whose stationary distribution is exactly $\pi$ (the Metropolis–Hastings algorithm does this), and run it long enough. By Theorem 2, the state after many steps is distributed approximately as $\pi$.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter13/markov.html?mode=stat&lang=en" title="Interactive: every start converges to the stationary distribution" description="Drag x₀ in the probability triangle and watch xₖ run to π." height="640px" %}

### Short video: Markov chains converge to the stationary distribution

{% include reel.html src="markov-stationary.mp4" caption="Weather: P = [0.8 0.4; 0.2 0.6]. Starting from certainly sunny or certainly rainy, the probability of sun both tends to 2/3: the stationary distribution π = (2/3; 1/3), an eigenvector for eigenvalue 1. The error shrinks by a factor 0.4 each day. Simulation of 60 days: share of sunny days ≈ 0.67. Silent version; on-screen text in Vietnamese." %}

## Exercises

**Exercise 1.** Find the stationary distribution of the store chain $P = \begin{bmatrix} 0.7 & 0.1 \\ 0.3 & 0.9 \end{bmatrix}$ (Exercise 1, Lesson 13-01).

<details>
<summary>Answer</summary>

$a = 0.3$, $b = 0.1$: $\pi = (\tfrac{0.1}{0.4}, \tfrac{0.3}{0.4}) = (0.25, 0.75)$. In the long run brand B has a $75\%$ market share.

</details>

**Exercise 2.** Find the stationary distribution of $P = \begin{bmatrix} 0.5 & 0.25 & 0 \\ 0.5 & 0.5 & 0.5 \\ 0 & 0.25 & 0.5 \end{bmatrix}$.

<details>
<summary>Answer</summary>

Row 1: $0.5\pi_1 = 0.25\pi_2$, so $\pi_2 = 2\pi_1$; row 3: $0.5\pi_3 = 0.25\pi_2$, so $\pi_3 = \pi_1$. Normalizing: $\pi = (\tfrac14, \tfrac12, \tfrac14)$. (This is the "lazy" random walk on the path $1 - 2 - 3$: $P = \tfrac12(I + P_{\text{path}})$.)

</details>

**Exercise 3.** Take a four-state chain in which $\{1, 2\}$ and $\{3, 4\}$ never communicate. Show that the stationary distribution is not unique.

<details>
<summary>Answer</summary>

$P = \begin{bmatrix} A & 0 \\ 0 & B \end{bmatrix}$ with $A$, $B$ stochastic $2 \times 2$. If $\alpha$, $\beta$ are stationary for $A$, $B$, then $(\alpha, 0)$ and $(0, \beta)$ are both stationary, and so is every convex combination $t(\alpha, 0) + (1 - t)(0, \beta)$.

</details>

**Exercise 4.** Is $P = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}$ (the cycle $1 \to 2 \to 3 \to 1$) regular? Find its eigenvalues and stationary distribution.

<details>
<summary>Answer</summary>

Not regular: $P^3 = I$, so the powers of $P$ always contain zeros. The eigenvalues are the three cube roots of $1$: $1$, $e^{\pm 2\pi i/3}$, all of modulus $1$. The unique stationary distribution is $(\tfrac13, \tfrac13, \tfrac13)$, but $P^kx_0$ does not converge unless $x_0$ is uniform.

</details>

## Extra Practice: Stationary Distributions (10 Problems)

1. Find the stationary distribution of $P = \begin{pmatrix} 0.5 & 0.2 \\ 0.5 & 0.8 \end{pmatrix}$.
2. Find $\pi$ for the doubly-stochastic matrix $P = \begin{pmatrix} 0.5 & 0.5 & 0 \\ 0.5 & 0 & 0.5 \\ 0 & 0.5 & 0.5 \end{pmatrix}$.
3. Prove the uniform vector $\tfrac{1}{n}\mathbf{1}$ is stationary for any doubly-stochastic matrix.
4. Each year $30\%$ of bus riders switch to train, and $10\%$ of train riders switch to bus. Find the long-run train share.
5. Prove $\lvert\lambda\rvert \le 1$ for every eigenvalue of a stochastic matrix.
6. Give an example of a stochastic matrix with infinitely many stationary distributions.
7. Find $\pi$ for $P = \begin{pmatrix} 1 & 0.4 \\ 0 & 0.6 \end{pmatrix}$ and identify the absorbing state.
8. Find $\pi$ and $\lambda_2$ for $P = \begin{pmatrix} 0.9 & 0.1 \\ 0.1 & 0.9 \end{pmatrix}$.
9. Find the 2-step return probability to state $1$ in Problem 1.
10. Prove $\mathbf{1}^T p_k = 1$ for all $k \ge 0$.

<details markdown="1">
<summary>Answers & Hints</summary>

1. $(2/7, 5/7)^T$.
2. $(1/3, 1/3, 1/3)^T$.
3. $P\mathbf{1} = \mathbf{1}$.
4. $75\%$.
5. $\lVert P^T\rVert_\infty = 1$.
6. $I_2$.
7. $(1, 0)^T$; state $1$ is absorbing.
8. $(0.5, 0.5)^T$, $\lambda_2 = 0.8$.
9. $0.35$.
10. $\mathbf{1}^T P = \mathbf{1}^T$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Stationary distribution: $P\pi = \pi$, $\pi \ge 0$, $\sum\pi_i = 1$; an eigenvector for eigenvalue $1$.
- Every stochastic matrix has eigenvalue $1$ and $\lvert\lambda\rvert \le 1$; there is always at least one stationary distribution.
- Two states: $\pi = (b, a)/(a + b)$; random walk on an undirected graph: $\pi_i = \deg(i)/2\lvert E\rvert$.
- Regular chains (Perron–Frobenius): $\pi$ is unique and positive, and $P^kx_0 \to \pi$ for every $x_0$.
</div>
