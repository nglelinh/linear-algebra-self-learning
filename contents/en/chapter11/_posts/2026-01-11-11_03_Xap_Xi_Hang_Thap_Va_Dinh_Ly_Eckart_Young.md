---
layout: post
title: "Low-Rank Approximation and the Eckart–Young Theorem"
chapter: '11'
order: 3
lang: en
categories:
- chapter11
lesson_type: required
excerpt: "Keeping the k largest terms of the SVD gives the best rank-k approximation of A, with error equal to the discarded singular values."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- form the rank-$k$ approximation $A_k = \sum_{i \le k}\sigma_iu_iv_i^T$;
- state the Eckart–Young theorem and compute the error $\lVert A - A_k \rVert$ in the spectral and Frobenius norms;
- choose $k$ from the "energy" ratio $\sum_{i \le k}\sigma_i^2 / \sum\sigma_i^2$.

</div>

## A motivating example

A ratings table of $1000$ users $\times$ $500$ movies has $500{,}000$ numbers. If users' tastes depend on only about $20$ "factors" (action, romance, comedy...), the table is nearly a rank-$20$ matrix, and $20 \cdot (1000 + 500) = 30{,}000$ numbers suffice to store it. Question: among all rank-$k$ matrices, which one is **closest** to $A$? The SVD answers this completely.

## The rank-$k$ approximation

The SVD writes $A$ as a sum of rank-1 layers in decreasing order of importance:

$$
A = \sigma_1u_1v_1^T + \sigma_2u_2v_2^T + \dots + \sigma_ru_rv_r^T.
$$

Keep the first $k$ layers:

$$
A_k = \sigma_1u_1v_1^T + \dots + \sigma_ku_kv_k^T = U_k\Sigma_kV_k^T,
$$

where $U_k$, $V_k$ are the first $k$ columns of $U$, $V$ and $\Sigma_k = \operatorname{diag}(\sigma_1, \dots, \sigma_k)$. The matrix $A_k$ has rank $k$, and storing it takes $k(m + n + 1)$ numbers instead of $mn$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Eckart–Young–Mirsky).** For every matrix $B$ of rank at most $k$:

$$
\lVert A - B \rVert_2 \ge \lVert A - A_k \rVert_2 = \sigma_{k+1}, \qquad \lVert A - B \rVert_F \ge \lVert A - A_k \rVert_F = \sqrt{\sigma_{k+1}^2 + \dots + \sigma_r^2}.
$$

Here $\lVert M \rVert_2 = \max_{\lVert x \rVert = 1}\lVert Mx \rVert$ is the spectral norm.
</div>

<div class="textbook-proof" markdown="1">
**Proof (spectral norm).** $A - A_k = \sum_{i > k}\sigma_iu_iv_i^T$ has largest singular value $\sigma_{k+1}$, so $\lVert A - A_k \rVert_2 = \sigma_{k+1}$. Let $B$ have rank $\le k$; $\operatorname{Null}(B)$ has dimension $\ge n - k$, and $W = \operatorname{span}(v_1, \dots, v_{k+1})$ has dimension $k + 1$. The dimensions add up to more than $n$, so there is a unit vector $x \in \operatorname{Null}(B) \cap W$. Write $x = \sum_{i \le k+1}c_iv_i$ with $\sum c_i^2 = 1$:

$$
\lVert (A - B)x \rVert^2 = \lVert Ax \rVert^2 = \sum_{i \le k+1}\sigma_i^2c_i^2 \ge \sigma_{k+1}^2.
$$

So $\lVert A - B \rVert_2 \ge \sigma_{k+1}$. The Frobenius case uses a similar idea for each singular value; we omit it.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** For $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$ (Lesson 11-01), $\sigma_1 = 3\sqrt5$, $u_1 = \tfrac{1}{\sqrt{10}}(1, 3)$, $v_1 = \tfrac{1}{\sqrt2}(1, 1)$:

$$
A_1 = 3\sqrt5\cdot\frac{1}{\sqrt{20}}\begin{bmatrix} 1 & 1 \\ 3 & 3 \end{bmatrix} = \frac32\begin{bmatrix} 1 & 1 \\ 3 & 3 \end{bmatrix}, \qquad A - A_1 = \frac12\begin{bmatrix} 3 & -3 \\ -1 & 1 \end{bmatrix}.
$$

The error is $\lVert A - A_1 \rVert_F = \tfrac12\sqrt{9 + 9 + 1 + 1} = \sqrt5 = \sigma_2$. The share of "energy" kept: $\sigma_1^2/(\sigma_1^2 + \sigma_2^2) = 45/50 = 90\%$.
</div>

## Choosing $k$

By Theorem 1, the relative Frobenius error is

$$
\frac{\lVert A - A_k \rVert_F}{\lVert A \rVert_F} = \sqrt{\frac{\sigma_{k+1}^2 + \dots + \sigma_r^2}{\sigma_1^2 + \dots + \sigma_r^2}}.
$$

In practice, plot the $\sigma_i$ (often on a log scale) and pick $k$ at the "elbow", where the plot changes from falling fast to flat; or pick the smallest $k$ that keeps, say, $95\%$ of the energy. Real data usually has fast-decaying singular values, so a small $k$ is enough.

## Application: recommender systems and LoRA

- **Recommender systems.** A user $\times$ item ratings table is approximated by a low-rank matrix $A_k = (U_k\Sigma_k^{1/2})(\Sigma_k^{1/2}V_k^T)$: each user and each item gets a $k$-dimensional vector, and the predicted rating is their dot product. The Netflix Prize (2006–2009) popularized this approach (Chapter 14).
- **Fine-tuning large language models (LoRA).** Instead of updating a whole $d \times d$ weight matrix $W$, we learn only a low-rank update $\Delta W = BA$ with $B$ of size $d \times k$, $A$ of size $k \times d$, $k \ll d$. The idea rests on the observation that useful updates have fast-decaying singular values.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter11/svd.html?mode=low&lang=en" title="Interactive: rank-1 approximation" description="Keep σ₁u₁v₁ᵀ: the ellipse flattens to a segment and the error is σ₂." height="640px" %}

## Exercises

**Exercise 1.** Find the best rank-1 approximation of $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \\ 1 & 0 \end{bmatrix}$ (Example 1, Lesson 11-02) and its Frobenius error.

<details>
<summary>Answer</summary>

$A_1 = \sqrt3\,u_1v_1^T = \sqrt3\cdot\tfrac{1}{\sqrt{12}}\begin{bmatrix} 2 & 2 \\ 1 & 1 \\ 1 & 1 \end{bmatrix} = \tfrac12\begin{bmatrix} 2 & 2 \\ 1 & 1 \\ 1 & 1 \end{bmatrix}$. The error is $\lVert A - A_1 \rVert_F = \sigma_2 = 1$.

</details>

**Exercise 2.** A $1000 \times 800$ grayscale image is approximated by $A_{50}$. What fraction of the original numbers must be stored?

<details>
<summary>Answer</summary>

$50(1000 + 800 + 1) = 90{,}050$ versus $800{,}000$, about $11.3\%$.

</details>

**Exercise 3.** The singular values of $A$ are $10, 5, 2, 1, 0.5$. Find the smallest $k$ for which $A_k$ keeps at least $95\%$ of the energy, and the relative Frobenius error.

<details>
<summary>Answer</summary>

$\sum\sigma_i^2 = 100 + 25 + 4 + 1 + 0.25 = 130.25$. $k = 1$: $76.8\%$; $k = 2$: $125/130.25 \approx 96.0\%$. So $k = 2$, with relative error $\sqrt{5.25/130.25} \approx 0.20$.

</details>

**Exercise 4.** Prove: if $A$ is square and invertible, the (spectral-norm) distance from $A$ to the set of singular matrices is $\sigma_n$.

<details>
<summary>Answer</summary>

Singular matrices have rank $\le n - 1$. By Theorem 1 with $k = n - 1$, the smallest distance is $\sigma_n$, attained at $A_{n-1}$. Consequently $1/\kappa(A) = \sigma_n/\sigma_1$ is the relative distance to singularity.

</details>

**Exercise 5.** Given $A = U\Sigma V^T$ with $U = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, $\Sigma = \begin{bmatrix} 5 & 0 & 0 \\ 0 & 2 & 0 \end{bmatrix}$, $V^T = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix}$, compute the best rank-$1$ approximation $A_1$, as well as $\|A - A_1\|_2$ and $\|A - A_1\|_F$.

<details markdown="1">
<summary>Answer</summary>

$A_1 = \sigma_1 u_1 v_1^T = 5 \cdot \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix}\begin{bmatrix} 1 & 0 & 0 \end{bmatrix} = \frac{5}{\sqrt{2}}\begin{bmatrix} 1 & 0 & 0 \\ 1 & 0 & 0 \end{bmatrix}$. By the Eckart–Young theorem, $\|A - A_1\|_2 = \sigma_2 = 2$ and $\|A - A_1\|_F = \sigma_2 = 2$.

</details>

**Exercise 6.** A $2000 \times 1500$ grayscale image is approximated by $A_k$. Find the largest integer $k$ such that the compressed storage $k(m + n + 1)$ is strictly less than $20\%$ of the original $mn$ entries.

<details markdown="1">
<summary>Answer</summary>

The original image has $2000 \times 1500 = 3{,}000{,}000$ entries, so $20\%$ is $600{,}000$. Each rank-$1$ term stores $2000 + 1500 + 1 = 3501$ numbers. Solving $3501 k < 600{,}000$ gives $k < 171.38$, so the largest integer is $k = 171$.

</details>

**Exercise 7.** A matrix $A$ has singular values $8, 4, 2, 1$. Compute the relative error in both spectral norm $\|A - A_k\|_2 / \|A\|_2$ and Frobenius norm $\|A - A_k\|_F / \|A\|_F$ for $k = 1, 2, 3$.

<details markdown="1">
<summary>Answer</summary>

We have $\|A\|_2 = 8$ and $\|A\|_F^2 = 64 + 16 + 4 + 1 = 85$.
- $k = 1$: spectral $4/8 = 0.50$; Frobenius $\sqrt{21/85} \approx 0.497$.
- $k = 2$: spectral $2/8 = 0.25$; Frobenius $\sqrt{5/85} = 1/\sqrt{17} \approx 0.243$.
- $k = 3$: spectral $1/8 = 0.125$; Frobenius $\sqrt{1/85} \approx 0.108$.

</details>

**Exercise 8.** In a recommender system, a $5000 \times 1000$ user–item rating matrix is modeled by a rank-$20$ factorization $UV^T$ ($U$ is $5000 \times 20$, $V$ is $1000 \times 20$). Compare the number of stored parameters to the full matrix.

<details markdown="1">
<summary>Answer</summary>

The full matrix has $5{,}000{,}000$ entries, whereas the rank-$20$ factorization stores $20(5000 + 1000) = 120{,}000$ parameters, which is $2.4\%$ of the original size (over $41\times$ compression).

</details>

**Exercise 9.** Explain why for every $k \ge 1$, the approximation $A_k = \sum_{i=1}^k \sigma_i u_i v_i^T$ has the same spectral norm $\|A_k\|_2 = \sigma_1$ as $A$, and why $\sigma_1 / \sigma_k$ acts as the effective condition number on its row space.

<details markdown="1">
<summary>Answer</summary>

The nonzero singular values of $A_k$ are $\sigma_1 \ge \dots \ge \sigma_k > 0$, so $\|A_k\|_2 = \sigma_1 = \|A\|_2$. Restricted to its row space $\operatorname{span}\{v_1, \dots, v_k\}$, $A_k$ stretches unit vectors by at most $\sigma_1$ and at least $\sigma_k$, giving an effective condition number $\sigma_1 / \sigma_k$ (much smaller than $\sigma_1 / \sigma_r$ when tiny noisy singular values are truncated).

</details>

**Exercise 10 (advanced).** Let $B$ be any $m \times n$ matrix with $\operatorname{rank}(B) \le k < r$. Prove the spectral-norm Eckart–Young inequality $\|A - B\|_2 \ge \sigma_{k+1}$.

<details markdown="1">
<summary>Answer</summary>

Since $\operatorname{rank}(B) \le k$, $\dim \operatorname{Null}(B) \ge n - k$. Let $W = \operatorname{span}\{v_1, \dots, v_{k+1}\}$, which has dimension $k + 1$. Because $(n - k) + (k + 1) = n + 1 > n$, the intersection $\operatorname{Null}(B) \cap W$ contains a unit vector $x$ ($\|x\|_2 = 1$). Then $Bx = 0$ and $x = \sum_{i=1}^{k+1} c_i v_i$ with $\sum c_i^2 = 1$, so
$$\|(A - B)x\|_2^2 = \|Ax\|_2^2 = \sum_{i=1}^{k+1} \sigma_i^2 c_i^2 \ge \sigma_{k+1}^2 \sum_{i=1}^{k+1} c_i^2 = \sigma_{k+1}^2.$$
Hence $\|A - B\|_2 \ge \|(A - B)x\|_2 \ge \sigma_{k+1}$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $A_k = \sum_{i \le k}\sigma_iu_iv_i^T$ is the rank-$k$ approximation; storing it takes $k(m + n + 1)$ numbers.
- Eckart–Young: $A_k$ is the best among all matrices of rank $\le k$; $\lVert A - A_k \rVert_2 = \sigma_{k+1}$, $\lVert A - A_k \rVert_F = \sqrt{\sum_{i > k}\sigma_i^2}$.
- Choose $k$ at the elbow of the $\sigma_i$ plot or by the energy ratio.
- Applications: recommender systems, compression, LoRA.
</div>
