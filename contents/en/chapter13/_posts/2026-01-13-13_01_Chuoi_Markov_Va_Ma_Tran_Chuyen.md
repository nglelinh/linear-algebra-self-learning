---
layout: post
title: "Markov Chains and Transition Matrices"
chapter: '13'
order: 1
lang: en
categories:
- chapter13
lesson_type: required
excerpt: "Model a system jumping randomly between states with a transition matrix P whose columns sum to 1; the distribution after k steps is Pᵏx₀."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- define a finite-state Markov chain and its transition matrix (column-stochastic matrix);
- build the transition matrix for a simple model from a verbal description or a graph;
- compute the distribution after $k$ steps $x_k = P^kx_0$ and interpret the entries of $P^k$ as $k$-step transition probabilities;
- connect Markov chains to random walks on graphs and natural language modeling.

</div>

## 1. Opening Problem: Weather Forecast in 3 Days and in 30 Days

A simple weather model: each day is either **sunny** or **rainy**. If today is sunny, tomorrow is sunny with probability $0.8$ and rainy with probability $0.2$. If today is rainy, tomorrow is sunny with probability $0.4$ and rainy with probability $0.6$. Suppose today (day $0$) is sunny. What is the probability of sun after $3$ days? After $30$ days?

The key assumption of the model: tomorrow's weather **depends only on today**, not on earlier days.

**Question:** How does this "memoryless" property — called the **Markov property** — turn a multi-day probability problem into a clean linear algebra operation?

## 2. Intuition and Exploration: Transition Probabilities as Matrix Multiplication

Instead of drawing a probability tree that branches exponentially over $30$ days, package today's state into a **distribution vector** $x_k = \begin{bmatrix} \Pr(\text{sunny}) \\ \Pr(\text{rainy}) \end{bmatrix}$.

If today is certainly sunny, $x_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$, then tomorrow is $x_1 = \begin{bmatrix} 0.8 \\ 0.2 \end{bmatrix}$. If today is certainly rainy, $x_0 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, then tomorrow is $x_1 = \begin{bmatrix} 0.4 \\ 0.6 \end{bmatrix}$. Placing these two outcome columns side by side forms the **transition matrix** $P$:

$$
P = \begin{bmatrix} 0.8 & 0.4 \\ 0.2 & 0.6 \end{bmatrix}.
$$

Advancing one day is then a single matrix-vector product $x_1 = P x_0$, and advancing $k$ days is $x_k = P^k x_0$!

{% include interactive-frame.html path="interactives/chapter13/markov.html?mode=chain&lang=en" title="Interactive: the transition matrix" description="Edit P and drag step k to watch the probability of each state change." height="640px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition (Markov chain and transition matrix).** A **Markov chain** on $n$ states $1, \dots, n$ is a sequence of random states $S_0, S_1, S_2, \dots$ such that the transition probability $p_{ij} = \Pr(S_{k+1} = i \mid S_k = j)$ is independent of $k$ and of all states prior to $S_k$. The **transition matrix** is $P = [p_{ij}]$: column $j$ lists the probabilities of moving from state $j$ to each state.
</div>

Each column of $P$ is a probability distribution, so $p_{ij} \ge 0$ and **every column sums to $1$**. Such a matrix is called **column-stochastic**.

**Convention note.** Many probability textbooks use a **row-stochastic** matrix $Q = P^T$ (row $i$ is the distribution of the next step from state $i$) and write distributions as row vectors: $\pi_{k+1} = \pi_kQ$. This course uses the column convention, matching $x_{k+1} = Mx_k$ in Lesson 09-06. The two conventions differ only by a transpose.

Let $x_k$ be the distribution vector at step $k$: $(x_k)_i = \Pr(S_k = i)$, with $x_k \ge 0$ and entries summing to $1$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Distribution after $k$ steps).** $x_{k+1} = Px_k$, and hence $x_k = P^kx_0$. The entry $(P^k)_{ij}$ is the probability of moving from state $j$ to state $i$ in exactly $k$ steps.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** By the law of total probability, $\Pr(S_{k+1} = i) = \sum_j\Pr(S_{k+1} = i \mid S_k = j)\Pr(S_k = j) = \sum_jp_{ij}(x_k)_j = (Px_k)_i$. Induction yields $x_k = P^kx_0$. Taking $x_0 = e_j$ (starting at $j$ with certainty): $x_k = P^ke_j$ is column $j$ of $P^k$.
</div>

Consequently, $P^k$ is also column-stochastic, and $(P^{k+l})_{ij} = \sum_m(P^l)_{im}(P^k)_{mj}$: to travel from $j$ to $i$ in $k + l$ steps, first reach an intermediate state $m$ after $k$ steps and then move from $m$ to $i$ in $l$ steps (the Chapman–Kolmogorov equation).

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Solving the opening problem).** $x_0 = (1, 0)$.

$$
x_1 = \begin{bmatrix} 0.8 \\ 0.2 \end{bmatrix}, \quad x_2 = \begin{bmatrix} 0.72 \\ 0.28 \end{bmatrix}, \quad x_3 = \begin{bmatrix} 0.688 \\ 0.312 \end{bmatrix}, \quad \dots, \quad x_{10} \approx \begin{bmatrix} 0.66670 \\ 0.33330 \end{bmatrix}.
$$

The probability of sun after $3$ days is $0.688$. The sequence appears to approach $(\tfrac23, \tfrac13)$; Lessons 13-02 and 13-03 explain why and how fast.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Random walk on a graph).** An important source of Markov chains is a **random walk** on a graph: at each step, move from the current vertex to a uniformly chosen neighbour (or along a uniformly chosen outgoing edge in a directed graph). Then $p_{ij} = 1/\deg(j)$ if there is an edge $j \to i$, and $0$ otherwise.

Consider the three-vertex path $1 - 2 - 3$. From $1$ you move to $2$ with certainty; from $3$ you move to $2$ with certainty; from $2$ you move to $1$ or $3$ with probability $\tfrac12$ each:

$$
P = \begin{bmatrix} 0 & 0.5 & 0 \\ 1 & 0 & 1 \\ 0 & 0.5 & 0 \end{bmatrix}.
$$

Starting at $1$: $x_1 = (0, 1, 0)$, $x_2 = (0.5,\ 0,\ 0.5)$, $x_3 = (0, 1, 0)$, ... The distribution oscillates forever and never converges; Lesson 13-02 examines why.
</div>

## 5. Applications: Language Models and Data Science

Before large language models, the simplest way to generate text was a word-level Markov chain: the state is the current word, and $p_{ij}$ is the frequency with which word $i$ follows word $j$ in a corpus (a bigram model). Andrey Markov introduced this idea in 1913 to analyze the sequence of vowels and consonants in Pushkin's *Eugene Onegin*. Modern applications include queueing systems, biology (DNA sequences), finance (credit-rating transitions), and MCMC sampling in Bayesian statistics.

## 6. Exercises and Extensions

**Tier 1 – Computational.**

1. Consider a $3$-state Markov chain with transition matrix $P = \begin{bmatrix} 0.5 & 0.2 & 0 \\ 0.5 & 0.5 & 0.4 \\ 0 & 0.3 & 0.6 \end{bmatrix}$. Verify that $P$ is column-stochastic and compute $x_1, x_2$ starting from $x_0 = (1, 0, 0)^T$.
2. Write the transition matrix $P$ for a random walk on the $4$-cycle $1 - 2 - 3 - 4 - 1$ (moving to either adjacent vertex with equal probability), and compute $P^2$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. All entries are nonnegative and each column sums to $1$: $0.5+0.5+0 = 1$, $0.2+0.5+0.3 = 1$, $0+0.4+0.6 = 1$. From $x_0 = (1, 0, 0)^T$: $x_1 = (0.5,\ 0.5,\ 0)^T$, $x_2 = (0.35,\ 0.5,\ 0.15)^T$.
2. $P = \frac{1}{2}\begin{bmatrix} 0 & 1 & 0 & 1 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 1 & 0 & 1 & 0 \end{bmatrix}$, $P^2 = \frac{1}{2}\begin{bmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \end{bmatrix}$. After $2$ steps, starting at vertex $1$ leaves you at vertex $1$ or $3$ (each with probability $1/2$).

</details>

**Tier 2 – Conceptual.**

3. What probability does the entry $(P^3)_{ij}$ represent? Using $P$ from Exercise 2, find the probability of returning to vertex $1$ after exactly $3$ steps when starting at vertex $1$.
4. A **doubly stochastic** transition matrix is both column-stochastic and symmetric ($P^T = P$). Prove that its row sums also equal $1$, and that the uniform distribution $\pi = (\frac{1}{n}, \dots, \frac{1}{n})^T$ always satisfies $P\pi = \pi$.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. $(P^3)_{ij}$ is the probability of moving from state $j$ to state $i$ in exactly $3$ steps. Computing $P^3 = P^2 P = P$ gives $(P^3)_{11} = P_{11} = 0$ (the graph is bipartite, so an odd number of steps can never return to the starting vertex).
4. Since $\mathbf{1}^T P = \mathbf{1}^T$ and $P^T = P$, transposing gives $P\mathbf{1} = \mathbf{1}$ (every row sums to $1$). Dividing by $n$: $P\pi = \frac{1}{n}P\mathbf{1} = \pi$.
{: start="3"}

</details>

**Tier 3 – Analytical & Proofs.**

5. Prove: if $P$ is column-stochastic and $x \ge 0$ has entries summing to $1$, then so does $Px$. Deduce that $P^k$ is column-stochastic for all $k \ge 1$.
6. Prove that for every column-stochastic matrix $P$, $\lambda = 1$ is an eigenvalue of $P$, and every eigenvalue $\lambda$ of $P$ satisfies $\lvert\lambda\rvert \le 1$.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. $Px \ge 0$ since all entries are nonnegative. With $\mathbf{1} = (1, \dots, 1)^T$: column sums equal $1$ means $\mathbf{1}^TP = \mathbf{1}^T$, so $\mathbf{1}^T(Px) = \mathbf{1}^Tx = 1$. Each column of $P^k$ is $P^ke_j$.
6. Since $P^T \mathbf{1} = \mathbf{1}$, $1$ is an eigenvalue of $P^T$ and hence of $P$. If $Pv = \lambda v$ ($v \ne 0$), taking the $\ell_1$ norm gives $\lvert\lambda\rvert \sum_i \lvert v_i \rvert = \sum_i \lvert \sum_j p_{ij} v_j \rvert \le \sum_j (\sum_i p_{ij}) \lvert v_j \rvert = \sum_j \lvert v_j \rvert \implies \lvert\lambda\rvert \le 1$.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. Compare the random walk on a triangle ($3$ mutually connected vertices) with the random walk on the $4$-cycle $1-2-3-4-1$: why can you return to your starting vertex on the triangle in $2$, $3$, or $4$ steps, whereas on the $4$-cycle you can *never* return in an odd number of steps? What graph property causes this difference?
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. The $4$-cycle is **bipartite** (only even cycles exist; vertices split into $\{1,3\}$ and $\{2,4\}$, and every step jumps between the two sets), creating **periodicity** of period $2$. The triangle has an odd cycle of length $3$, making it **aperiodic** with $P^k > 0$ for all $k \ge 2$.
{: start="7"}

</details>

**Tier 5 – Exploratory.**

8. Suppose a Markov chain has an **absorbing state** $s$ (once entered, it is never left: $p_{ss} = 1$ and $p_{is} = 0$ for $i \ne s$). What does column $s$ of $P^k$ look like for all $k \ge 1$? If a chain has two absorbing states (such as going broke or reaching a target in a gambler's ruin game), can the limiting distribution $P^k x_0$ still be independent of the starting state $x_0$?
{: start="8"}

**Additional Practice.**

9. A shop: a customer buying brand A this week buys A next week with probability $0.7$ and switches to B with $0.3$; a customer buying B buys A next week with $0.1$ and B with $0.9$. Write $P$. If $50\%$ buy A this week, find the distribution two weeks later.
10. Write the transition matrix for a random walk on a triangle (three vertices, each joined to the other two) and compute $P^2$.
11. *(Programming)* Simulate $10\,000$ days of the weather chain from the opening problem and compare the fraction of sunny days with $\tfrac23$.
{: start="9"}

<details markdown="1">
<summary>Answers & Hints (Additional Practice)</summary>

9. $P = \begin{bmatrix} 0.7 & 0.1 \\ 0.3 & 0.9 \end{bmatrix}$. $x_1 = P(0.5,\ 0.5) = (0.4,\ 0.6)$, $x_2 = (0.34,\ 0.66)$.
10. $P = \tfrac12\begin{bmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{bmatrix}$, $P^2 = \tfrac14\begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$: after two steps, you return to the start with probability $\tfrac12$.
11. At each step draw `rng.random() < P[0, s]` for tomorrow being sunny ($s$ is today's state). The fraction of sunny days is around $0.667$, within about $0.01$.
{: start="9"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Markov chain: the next step depends only on the current state; $p_{ij} = \Pr(\text{to } i \mid \text{from } j)$.
- Column-stochastic transition matrix: nonnegative entries, $\mathbf{1}^TP = \mathbf{1}^T$.
- $x_k = P^kx_0$; $(P^k)_{ij}$ is the $k$-step transition probability.
- Random walk on a graph: $p_{ij} = 1/\deg(j)$ whenever there is an edge $j \to i$.
</div>
