---
layout: post
title: "Matrix Powers and Recurrences"
chapter: '09'
order: 6
lang: en
categories:
- chapter09
lesson_type: required
excerpt: "Aᵏ = PDᵏP⁻¹; Binet's formula for Fibonacci numbers, long-term behavior from the dominant eigenvalue, and power iteration."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- compute $A^k$ by diagonalization, $A^k = PD^kP^{-1}$;
- write a linear recurrence as $x_{k+1} = Ax_k$ and find an explicit formula, such as Binet's formula for the Fibonacci numbers;
- predict the long-term behavior of $A^kx_0$ from the dominant eigenvalue, and implement power iteration.

</div>

## A motivating example

The Fibonacci sequence $0, 1, 1, 2, 3, 5, 8, \dots$ satisfies $F_{k+2} = F_{k+1} + F_k$. Computing $F_{100}$ by repeated addition takes 99 additions; is there a direct formula? Stack two consecutive terms into a vector:

$$
\begin{bmatrix} F_{k+2} \\ F_{k+1} \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix} \begin{bmatrix} F_{k+1} \\ F_k \end{bmatrix}, \quad\text{so}\quad \begin{bmatrix} F_{k+1} \\ F_k \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}^k \begin{bmatrix} 1 \\ 0 \end{bmatrix}.
$$

A question about a sequence becomes a question about matrix powers. And powers of diagonalizable matrices are easy.

## Powers via diagonalization

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $A = PDP^{-1}$ with $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$, then for every $k \ge 0$,

$$
A^k = PD^kP^{-1}, \qquad D^k = \operatorname{diag}(\lambda_1^k, \dots, \lambda_n^k).
$$

Equivalently: if $x_0 = c_1v_1 + \dots + c_nv_n$ in the eigenvector basis, then $A^kx_0 = c_1\lambda_1^kv_1 + \dots + c_n\lambda_n^kv_n$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $A^2 = PDP^{-1}PDP^{-1} = PD^2P^{-1}$, and by induction the inner pairs $P^{-1}P$ cancel. Second form: $Av_i = \lambda_iv_i$ gives $A^kv_i = \lambda_i^kv_i$; then use linearity.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** With $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix} = PDP^{-1}$ from Lesson 09-04:

$$
A^k = \begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix}\begin{bmatrix} 5^k & 0 \\ 0 & 2^k \end{bmatrix}\frac{1}{3}\begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix} = \frac{1}{3}\begin{bmatrix} 2 \cdot 5^k + 2^k & 5^k - 2^k \\ 2 \cdot 5^k - 2 \cdot 2^k & 5^k + 2 \cdot 2^k \end{bmatrix}.
$$

Check at $k = 2$: $\tfrac{1}{3}\begin{bmatrix} 54 & 21 \\ 42 & 33 \end{bmatrix} = \begin{bmatrix} 18 & 7 \\ 14 & 11 \end{bmatrix} = A^2$.
</div>

## Binet's formula

<div class="textbook-example" markdown="1">
**Example 2 (Fibonacci).** The matrix $F = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$ has $p(\lambda) = \lambda^2 - \lambda - 1$ and eigenvalues

$$
\varphi = \frac{1 + \sqrt{5}}{2} \approx 1.618, \qquad \psi = \frac{1 - \sqrt{5}}{2} \approx -0.618,
$$

with eigenvectors $(\varphi, 1)$ and $(\psi, 1)$ (since $F(\lambda, 1) = (\lambda + 1, \lambda) = \lambda(\lambda, 1)$ when $\lambda^2 = \lambda + 1$). Write $(1, 0) = \tfrac{1}{\sqrt{5}}\left[(\varphi, 1) - (\psi, 1)\right]$ (since $\varphi - \psi = \sqrt{5}$). By Theorem 1,

$$
\begin{bmatrix} F_{k+1} \\ F_k \end{bmatrix} = \frac{1}{\sqrt{5}}\left[\varphi^k\begin{bmatrix} \varphi \\ 1 \end{bmatrix} - \psi^k\begin{bmatrix} \psi \\ 1 \end{bmatrix}\right], \quad\text{so}\quad F_k = \frac{\varphi^k - \psi^k}{\sqrt{5}}.
$$

Since $\lvert\psi\rvert < 1$, the term $\psi^k$ quickly becomes negligible: $F_k$ is the integer nearest to $\varphi^k/\sqrt{5}$, and $F_{k+1}/F_k \to \varphi$, the golden ratio.
</div>

## Long-term behavior and the dominant eigenvalue

Suppose $\lvert\lambda_1\rvert > \lvert\lambda_2\rvert \ge \dots \ge \lvert\lambda_n\rvert$ ($\lambda_1$ is the *dominant eigenvalue*) and $c_1 \ne 0$. Then

$$
A^kx_0 = \lambda_1^k\left[c_1v_1 + c_2\left(\tfrac{\lambda_2}{\lambda_1}\right)^kv_2 + \dots\right] \approx c_1\lambda_1^kv_1 \quad (k \text{ large}).
$$

Every starting vector (with $c_1 \ne 0$) turns toward the direction $v_1$, and its length grows (or shrinks) like $\lvert\lambda_1\rvert^k$. The rate of alignment with $v_1$ depends on the ratio $\lvert\lambda_2/\lambda_1\rvert$.

**Power iteration.** This idea gives an algorithm for the dominant eigenvalue: start from any $x_0$ and iterate $x_{k+1} = Ax_k / \lVert Ax_k \rVert$. At convergence, $x_k \approx v_1$ (normalized) and $x_k^TAx_k \approx \lambda_1$.

```python
import numpy as np

def power_iteration(A, steps=50):
    x = np.random.rand(A.shape[0])
    for _ in range(steps):
        x = A @ x
        x /= np.linalg.norm(x)
    return x @ A @ x, x
```

For $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, six steps from $x_0 = e_1$ already estimate $\lambda_1 \approx 5.003$; the error shrinks like $(2/5)^k$.

## Application: long-term distribution

Each year, $10\%$ of city residents move to the countryside and $20\%$ of country residents move to the city. With $x_k = (\text{city}, \text{country})$: $x_{k+1} = Mx_k$, $M = \begin{bmatrix} 0.9 & 0.2 \\ 0.1 & 0.8 \end{bmatrix}$. The eigenvalues are $1$ with eigenvector $(2, 1)$ and $0.7$ with eigenvector $(1, -1)$. Since $0.7^k \to 0$, every initial distribution tends to the ratio $2 : 1$: in the long run, two thirds of the population lives in the city, whatever the start. This is an example of a Markov chain (Chapter 13).

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=power&lang=en" title="Interactive: matrix powers converge to the dominant eigenvector" description="Press +1 repeatedly: the direction of Aᵏx approaches the eigenvector with the largest ∣λ∣." height="660px" %}

### Short video: Matrix powers and the golden ratio

{% include reel.html src="fibonacci-power.mp4" caption="The Fibonacci sequence packed into vectors (Fₖ₊₁; Fₖ) = Aᵏ (1; 0) with A = [1 1; 1 0]. The points crowd toward the eigendirection (φ; 1), alternating on either side and getting closer; the ratio Fₖ₊₁/Fₖ → φ ≈ 1.618. Characteristic equation λ² − λ − 1 = 0; power iteration; Binet's formula Fₖ = (φᵏ − ψᵏ)/√5. Silent version; on-screen text in Vietnamese." %}

## Exercises

**Exercise 1.** Compute $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}^k$.

<details>
<summary>Answer</summary>

From Exercise 1 of Lesson 09-04: $A^k = \tfrac{1}{2}\begin{bmatrix} 3^k + (-1)^k & 3^k - (-1)^k \\ 3^k - (-1)^k & 3^k + (-1)^k \end{bmatrix}$.

</details>

**Exercise 2.** For $M$ in the Application, find $\lim_{k \to \infty} M^k$.

<details>
<summary>Answer</summary>

$M^k = P\operatorname{diag}(1, 0.7^k)P^{-1}$ with $P = \begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix}$, so $M^k \to P\operatorname{diag}(1, 0)P^{-1} = \tfrac{1}{3}\begin{bmatrix} 2 & 2 \\ 1 & 1 \end{bmatrix}$. Every column is the steady state $(\tfrac23, \tfrac13)$.

</details>

**Exercise 3.** Find an explicit formula for $a_0 = 0$, $a_1 = 1$, $a_{k+2} = 5a_{k+1} - 6a_k$.

<details>
<summary>Answer</summary>

The matrix $\begin{bmatrix} 5 & -6 \\ 1 & 0 \end{bmatrix}$ has $p(\lambda) = \lambda^2 - 5\lambda + 6$, eigenvalues $3$, $2$. So $a_k = \alpha 3^k + \beta 2^k$; $a_0 = 0$, $a_1 = 1$ give $\alpha = 1$, $\beta = -1$: $a_k = 3^k - 2^k$.

</details>

**Exercise 4 (programming).** Implement power iteration and compare with `numpy.linalg.eig` on $\begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$. How fast does it converge, and why?

<details>
<summary>Answer</summary>

It converges to $\lambda_1 = 4$, $v_1 = \tfrac{1}{\sqrt3}(1,1,1)$, matching `eig`. The direction error shrinks like $(1/4)^k$ because $\lambda_2 = 1$: very fast, about 25 steps for 15 digits.

</details>

**Exercise 5 (advanced).** Prove $F_{k+1}F_{k-1} - F_k^2 = (-1)^k$ (Cassini's identity) using determinants.

<details>
<summary>Answer</summary>

By induction, $F^k = \begin{bmatrix} F_{k+1} & F_k \\ F_k & F_{k-1} \end{bmatrix}$. Taking determinants: $F_{k+1}F_{k-1} - F_k^2 = (\det F)^k = (-1)^k$.

</details>

**Exercise 6.** Compute $A^k$ for $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ using diagonalization.

<details markdown="1">
<summary>Answer</summary>

From Exercise 6 of Lesson 09-02: $\lambda_1 = 5$ with $v_1 = (1, 1)$ and $\lambda_2 = 2$ with $v_2 = (1, -2)$. With $P = \begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix}$ and $P^{-1} = \frac{1}{3}\begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix}$,
$$A^k = P\begin{bmatrix} 5^k & 0 \\ 0 & 2^k \end{bmatrix}P^{-1} = \frac{1}{3}\begin{bmatrix} 2\cdot 5^k + 2^k & 5^k - 2^k \\ 2\cdot 5^k - 2\cdot 2^k & 5^k + 2\cdot 2^k \end{bmatrix}.$$

</details>

**Exercise 7.** Find a closed-form formula for the recurrence $x_0 = 2$, $x_1 = 5$, $x_{k+2} = 3x_{k+1} - 2x_k$ using a matrix.

<details markdown="1">
<summary>Answer</summary>

The transition matrix is $A = \begin{bmatrix} 3 & -2 \\ 1 & 0 \end{bmatrix}$ with $p_A(\lambda) = \lambda^2 - 3\lambda + 2 = (\lambda - 2)(\lambda - 1)$. Hence $x_k = \alpha 2^k + \beta 1^k$. Solving $x_0 = \alpha + \beta = 2$ and $x_1 = 2\alpha + \beta = 5$ gives $\alpha = 3, \beta = -1$, so $x_k = 3 \cdot 2^k - 1$.

</details>

**Exercise 8.** Let $M = \begin{bmatrix} 0.8 & 0.3 \\ 0.2 & 0.7 \end{bmatrix}$ and $x_0 = \begin{bmatrix} 100 \\ 0 \end{bmatrix}$. Find $x_k = M^k x_0$ and $\lim_{k \to \infty} x_k$.

<details markdown="1">
<summary>Answer</summary>

$\operatorname{tr} M = 1.5$ and $\det M = 0.5$, giving eigenvalues $\lambda_1 = 1$ with $v_1 = (3, 2)$ and $\lambda_2 = 0.5$ with $v_2 = (1, -1)$. Writing $x_0 = 20 v_1 + 40 v_2$, we obtain
$$x_k = 20\begin{bmatrix} 3 \\ 2 \end{bmatrix} + 40(0.5)^k\begin{bmatrix} 1 \\ -1 \end{bmatrix} \xrightarrow{k \to \infty} \begin{bmatrix} 60 \\ 40 \end{bmatrix}.$$

</details>

**Exercise 9.** For $A = \begin{bmatrix} 5 & 2 \\ 2 & 5 \end{bmatrix}$, find the dominant eigenvalue and the convergence rate $\lvert \lambda_2 / \lambda_1 \rvert$ of power iteration. What happens if you start at $x_0 = (1, -1)$?

<details markdown="1">
<summary>Answer</summary>

The eigenvalues are $\lambda_1 = 7$ with $v_1 = (1, 1)$ and $\lambda_2 = 3$ with $v_2 = (1, -1)$. The dominant eigenvalue is $7$ and the convergence rate is $\lvert\lambda_2/\lambda_1\rvert = 3/7$. Starting at $x_0 = (1, -1) = v_2$ (zero component along $v_1$), $A^k x_0 = 3^k(1, -1)$ stays along $v_2$ and does not converge to $v_1$ (in exact arithmetic).

</details>

**Exercise 10.** Write $x_{k+1} = 2x_k + 3y_k$, $y_{k+1} = x_k + 4y_k$ in matrix form $v_{k+1} = Av_k$, and find $\lim_{k \to \infty} x_k / y_k$ when $v_0 = (1, 0)$.

<details markdown="1">
<summary>Answer</summary>

$A = \begin{bmatrix} 2 & 3 \\ 1 & 4 \end{bmatrix}$ has $\operatorname{tr} A = 6$ and $\det A = 5$, so $\lambda_1 = 5$ with $v_1 = (1, 1)$ and $\lambda_2 = 1$ with $v_2 = (-3, 1)$. Since $v_0 = \frac{1}{4}v_1 - \frac{1}{4}v_2$ has a nonzero $v_1$-component, $v_k \approx \frac{1}{4} 5^k (1, 1)$ for large $k$, so $\lim_{k \to \infty} x_k / y_k = 1$.

</details>

**Exercise 11 (advanced).** Suppose $A$ is diagonalizable with all eigenvalues satisfying $\lvert \lambda_i \rvert < 1$. Prove that $\lim_{k \to \infty} A^k = 0$ and $\sum_{k=0}^\infty A^k = (I - A)^{-1}$.

<details markdown="1">
<summary>Answer</summary>

Write $A = PDP^{-1}$ with $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Then $A^k = PD^kP^{-1} \to 0$ because $\lambda_i^k \to 0$ for each $i$. Moreover, $I - A = P(I - D)P^{-1}$ is invertible (since $1 - \lambda_i \ne 0$), and
$$\sum_{k=0}^{m-1} A^k = P\left(\sum_{k=0}^{m-1} D^k\right)P^{-1} \xrightarrow{m \to \infty} P(I - D)^{-1}P^{-1} = (I - A)^{-1}.$$

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $A^k = PD^kP^{-1}$; in the eigenvector basis, $A^kx_0 = \sum c_i\lambda_i^kv_i$.
- Linear recurrences can be written as $x_{k+1} = Ax_k$; Fibonacci gives Binet's formula $F_k = (\varphi^k - \psi^k)/\sqrt5$.
- In the long run, $A^kx_0$ aligns with the dominant eigenvector at rate $\lvert\lambda_2/\lambda_1\rvert^k$.
- Power iteration finds the dominant eigenvalue using only matrix–vector products.
</div>
