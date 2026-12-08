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

**Learning objectives.** After this lesson, you should be able to:

- define a finite-state Markov chain and its transition matrix (a column-stochastic matrix);
- build the transition matrix of a simple model from a verbal description or a graph;
- compute the distribution after $k$ steps, $x_k = P^kx_0$, and read the entries of $P^k$ as $k$-step transition probabilities.

</div>

## A motivating example

A simple weather model: each day is either **sunny** or **rainy**. If today is sunny, tomorrow is sunny with probability $0.8$ and rainy with probability $0.2$. If today is rainy, tomorrow is sunny with probability $0.4$ and rainy with probability $0.6$. Today (day $0$) is sunny. What is the probability of sun in $3$ days? In $30$ days?

The key point: tomorrow's weather depends only on today, not on earlier days. This is the **Markov property**, and it turns the probability problem into matrix multiplication.

## Transition matrices

<div class="textbook-definition" markdown="1">
**Definition.** A **Markov chain** on $n$ states $1, \dots, n$ is a sequence of random states $S_0, S_1, S_2, \dots$ such that the transition probabilities $p_{ij} = \Pr(S_{k+1} = i \mid S_k = j)$ depend neither on $k$ nor on the states before $S_k$. The **transition matrix** is $P = [p_{ij}]$: column $j$ lists the probabilities of moving from state $j$ to each state.
</div>

Each column of $P$ is a probability distribution, so $p_{ij} \ge 0$ and **every column sums to $1$**. Such a matrix is called **column-stochastic**.

For the motivating example, with state $1$ = sunny, $2$ = rainy:

$$
P = \begin{bmatrix} 0.8 & 0.4 \\ 0.2 & 0.6 \end{bmatrix}.
$$

**A note on conventions.** Many probability books use the **row-stochastic** matrix $Q = P^T$ (row $i$ is the next-step distribution from state $i$) and write distributions as row vectors: $\pi_{k+1} = \pi_kQ$. This course uses the column convention, matching $x_{k+1} = Mx_k$ in Lesson 09-06. The two conventions differ only by a transpose.

## The distribution after $k$ steps

Let $x_k$ be the distribution vector at step $k$: $(x_k)_i = \Pr(S_k = i)$, with $x_k \ge 0$ and entries summing to $1$.

<div class="textbook-theorem" markdown="1">
**Theorem 1.** $x_{k+1} = Px_k$, hence $x_k = P^kx_0$. The entry $(P^k)_{ij}$ is the probability of going from state $j$ to state $i$ in exactly $k$ steps.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** By the law of total probability, $\Pr(S_{k+1} = i) = \sum_j\Pr(S_{k+1} = i \mid S_k = j)\Pr(S_k = j) = \sum_jp_{ij}(x_k)_j = (Px_k)_i$. Induction gives $x_k = P^kx_0$. Taking $x_0 = e_j$ (starting surely at $j$): $x_k = P^ke_j$ is column $j$ of $P^k$.
</div>

Consequently $P^k$ is also column-stochastic, and $(P^{k+l})_{ij} = \sum_m(P^l)_{im}(P^k)_{mj}$: to go from $j$ to $i$ in $k + l$ steps, reach an intermediate state $m$ after $k$ steps and then go from $m$ to $i$ in $l$ steps (the Chapman–Kolmogorov equation).

<div class="textbook-example" markdown="1">
**Example 1 (the motivating example).** $x_0 = (1, 0)$.

$$
x_1 = \begin{bmatrix} 0.8 \\ 0.2 \end{bmatrix}, \quad x_2 = \begin{bmatrix} 0.72 \\ 0.28 \end{bmatrix}, \quad x_3 = \begin{bmatrix} 0.688 \\ 0.312 \end{bmatrix}, \quad \dots, \quad x_{10} \approx \begin{bmatrix} 0.66670 \\ 0.33330 \end{bmatrix}.
$$

The probability of sun in $3$ days is $0.688$. The sequence seems to approach $(\tfrac23, \tfrac13)$; Lessons 13-02 and 13-03 explain why, and how fast.
</div>

## Random walks on graphs

An important source of Markov chains is the **random walk** on a graph. At each step, move from the current vertex to a neighbor chosen uniformly at random. On a directed graph, follow an outgoing edge chosen uniformly. Then $p_{ij} = 1/\deg(j)$ if there is an edge $j \to i$, and $0$ otherwise.

<div class="textbook-example" markdown="1">
**Example 2.** The path with three vertices $1 - 2 - 3$. From $1$ we surely go to $2$; from $3$ surely to $2$; from $2$ to $1$ or $3$ with probability $\tfrac12$ each:

$$
P = \begin{bmatrix} 0 & 0.5 & 0 \\ 1 & 0 & 1 \\ 0 & 0.5 & 0 \end{bmatrix}.
$$

Starting at $1$: $x_1 = (0, 1, 0)$, $x_2 = (0.5, 0, 0.5)$, $x_3 = (0, 1, 0)$, ... The distribution oscillates forever and does not converge; Lesson 13-02 looks at this phenomenon.
</div>

## Application: the simplest language model

Before large language models, the simplest way to generate text was a Markov chain on words: the state is the current word, and $p_{ij}$ is the frequency with which word $i$ follows word $j$ in a corpus (a bigram model). Andrey Markov himself used this idea in 1913 to analyze sequences of vowels and consonants in Pushkin's *Eugene Onegin*. Modern applications include queueing models, biology (DNA sequences), finance (credit rating transitions), and MCMC sampling in Bayesian statistics.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter13/markov.html?mode=chain&lang=en" title="Interactive: the transition matrix" description="Edit P and drag step k to watch the probability of each state change." height="640px" %}

## Exercises

**Exercise 1.** At a store, a customer who buys brand A this week buys A again next week with probability $0.7$ and switches to B with $0.3$; a B customer buys A next week with $0.1$ and B with $0.9$. Build $P$. If $50\%$ buy A this week, find the distribution two weeks later.

<details>
<summary>Answer</summary>

$P = \begin{bmatrix} 0.7 & 0.1 \\ 0.3 & 0.9 \end{bmatrix}$. $x_1 = P(0.5, 0.5) = (0.4, 0.6)$, $x_2 = (0.28 + 0.06, 0.12 + 0.54) = (0.34, 0.66)$.

</details>

**Exercise 2.** Prove: if $P$ is column-stochastic and $x \ge 0$ has entries summing to $1$, then so does $Px$. Deduce that $P^k$ is column-stochastic.

<details>
<summary>Answer</summary>

$Px \ge 0$ since all entries are nonnegative. With $\mathbf{1} = (1, \dots, 1)$: columns summing to $1$ means $\mathbf{1}^TP = \mathbf{1}^T$, so $\mathbf{1}^T(Px) = \mathbf{1}^Tx = 1$. Each column of $P^k$ is $P^ke_j$; apply this $k$ times.

</details>

**Exercise 3.** Build the transition matrix of the random walk on a triangle (three vertices, each joined to the other two) and compute $P^2$.

<details>
<summary>Answer</summary>

$P = \tfrac12\begin{bmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{bmatrix}$, $P^2 = \tfrac14\begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$: after two steps you are back where you started with probability $\tfrac12$.

</details>

**Exercise 4 (programming).** Simulate $10{,}000$ days of the weather chain from the motivating example and compare the fraction of sunny days with $\tfrac23$.

<details>
<summary>Answer</summary>

At each step, use `rng.random() < P[0, s]` to decide whether tomorrow is sunny ($s$ is today's state). The fraction of sunny days is about $0.667$, off by about $0.01$.

</details>

**Exercise 5.** Consider the $3$-state Markov chain with transition matrix $P = \begin{bmatrix} 0.5 & 0.2 & 0 \\ 0.5 & 0.5 & 0.4 \\ 0 & 0.3 & 0.6 \end{bmatrix}$. Verify that $P$ is column-stochastic and compute $x_1, x_2$ starting from $x_0 = (1, 0, 0)^T$.

<details markdown="1">
<summary>Answer</summary>

All entries are nonnegative and every column sums to $1$: $0.5+0.5+0 = 1$, $0.2+0.5+0.3 = 1$, $0+0.4+0.6 = 1$. From $x_0 = (1, 0, 0)^T$:
- $x_1 = P x_0 = (0.5,\, 0.5,\, 0)^T$.
- $x_2 = P x_1 = (0.35,\, 0.5,\, 0.15)^T$.

</details>

**Exercise 6.** Write the transition matrix $P$ for a random walk on the $4$-cycle graph $1 - 2 - 3 - 4 - 1$ (moving to either neighbor with equal probability), and compute $P^2$.

<details markdown="1">
<summary>Answer</summary>

$$P = \frac{1}{2}\begin{bmatrix} 0 & 1 & 0 & 1 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 1 & 0 & 1 & 0 \end{bmatrix}, \quad P^2 = \frac{1}{2}\begin{bmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \end{bmatrix}.$$
After $2$ steps from vertex $1$, the walk can only be at vertex $1$ or $3$ (each with probability $1/2$).

</details>

**Exercise 7.** What probability does the entry $(P^3)_{ij}$ represent? Use $P$ from Exercise 6 to find the probability of returning to vertex $1$ after exactly $3$ steps starting at vertex $1$.

<details markdown="1">
<summary>Answer</summary>

$(P^3)_{ij}$ is the probability of moving from state $j$ to state $i$ in exactly $3$ steps. For the $4$-cycle in Exercise 6, $P^3 = P^2 P = P$, so $(P^3)_{11} = P_{11} = 0$ (the graph is bipartite, so an odd number of steps can never return to the starting vertex).

</details>

**Exercise 8.** Suppose a column-stochastic matrix $P$ is symmetric ($P^T = P$). Show that its row sums are also $1$, and that the uniform distribution $\pi = (\frac{1}{n}, \dots, \frac{1}{n})^T$ satisfies $P\pi = \pi$.

<details markdown="1">
<summary>Answer</summary>

Since $\mathbf{1}^T P = \mathbf{1}^T$ and $P^T = P$, transposing gives $P\mathbf{1} = \mathbf{1}$, so every row sums to $1$. Dividing by $n$ with $\pi = \frac{1}{n}\mathbf{1}$ gives $P\pi = \frac{1}{n}P\mathbf{1} = \frac{1}{n}\mathbf{1} = \pi$.

</details>

**Exercise 9.** Suppose a Markov chain has an absorbing state $s$ ($p_{ss} = 1$ and $p_{is} = 0$ for $i \ne s$). What is column $s$ of $P^k$ for all $k \ge 1$? Give a $2 \times 2$ example.

<details markdown="1">
<summary>Answer</summary>

Column $s$ of $P$ is $e_s$, so $Pe_s = e_s$ and by induction $P^k e_s = e_s$ for all $k \ge 1$: column $s$ of $P^k$ is always $e_s$. For example, $P = \begin{bmatrix} 1 & 0.3 \\ 0 & 0.7 \end{bmatrix}$ has state $1$ as an absorbing state.

</details>

**Exercise 10 (advanced).** Prove that for any column-stochastic matrix $P$, $\lambda = 1$ is always an eigenvalue of $P$, and every eigenvalue $\lambda$ of $P$ satisfies $\lvert\lambda\rvert \le 1$.

<details markdown="1">
<summary>Answer</summary>

Since $\mathbf{1}^T P = \mathbf{1}^T \iff P^T \mathbf{1} = \mathbf{1}$, $1$ is an eigenvalue of $P^T$, hence also an eigenvalue of $P$. Now let $Pv = \lambda v$ with $v \ne 0$ (possibly complex). Taking the $\ell_1$ norm:
$$\lvert\lambda\rvert \sum_i \lvert v_i \rvert = \sum_i \left\lvert \sum_j p_{ij} v_j \right\rvert \le \sum_i \sum_j p_{ij} \lvert v_j \rvert = \sum_j \left(\sum_i p_{ij}\right)\lvert v_j \rvert = \sum_j \lvert v_j \rvert.$$
Dividing by $\sum_j \lvert v_j \rvert > 0$ yields $\lvert\lambda\rvert \le 1$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Markov chain: the next step depends only on the current state; $p_{ij} = \Pr(\text{to } i \mid \text{from } j)$.
- A column-stochastic transition matrix: nonnegative entries, $\mathbf{1}^TP = \mathbf{1}^T$.
- $x_k = P^kx_0$; $(P^k)_{ij}$ is the $k$-step transition probability.
- Random walk on a graph: $p_{ij} = 1/\deg(j)$ when there is an edge $j \to i$.
</div>
