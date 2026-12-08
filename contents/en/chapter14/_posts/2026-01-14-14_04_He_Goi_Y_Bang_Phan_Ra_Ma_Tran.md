---
layout: post
title: "Recommender Systems by Matrix Factorisation"
chapter: '14'
order: 4
lang: en
categories:
- chapter14
lesson_type: required
excerpt: "A user × item ratings matrix is often close to low rank: R ≈ UVᵀ. Learn U, V from the known entries by alternating least squares, then use u_iᵀv_j to predict the missing ones."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you should be able to:

- model a ratings matrix by a low-rank factorisation $R \approx UV^T$ and interpret the latent vectors;
- use the low-rank assumption to fill missing entries in a small example;
- write the optimisation problem over the observed entries and the alternating least squares (ALS) algorithm, recognising each step as a ridge regression;
- relate this to the truncated SVD and the Eckart–Young theorem.

</div>

## A motivating example

Four users rate four films (scale $1$–$5$; ? means not yet watched):

| | Film 1 | Film 2 | Film 3 | Film 4 |
|---|---|---|---|---|
| An | $5$ | $4$ | $1$ | ? |
| Bình | ? | $2$ | $5$ | $4$ |
| Chi | $3$ | $3$ | $3$ | $3$ |
| Dũng | $4.2$ | $3.6$ | ? | $2.4$ |

Should we recommend Film 3 to Dũng? If the entries had no relation to one another, there would be no way to guess. But human taste is not random: Films 1 and 2 look like action films, Films 3 and 4 like romances; An likes action, Bình likes romance. If each user and each film is described by **a few numbers**, the ratings matrix has **low rank**, and that is exactly what lets us fill the gaps.

## The latent factor model

<div class="textbook-definition" markdown="1">
**Definition.** For a ratings matrix $R \in \mathbb{R}^{m \times n}$ ($m$ users, $n$ items), a rank-$k$ **latent factor model** assigns user $i$ a vector $u_i \in \mathbb{R}^k$ and item $j$ a vector $v_j \in \mathbb{R}^k$, and predicts

$$
\hat r_{ij} = u_i^Tv_j, \qquad \text{i.e. } \hat R = UV^T,\ U \in \mathbb{R}^{m \times k},\ V \in \mathbb{R}^{n \times k}.
$$
</div>

Each coordinate of $v_j$ measures how much the item has some "property", and the matching coordinate of $u_i$ measures how much the user likes that property. The predicted rating is a dot product: when taste matches properties, the score is high (Lesson 14-01). The matrix $UV^T$ has rank $\le k$ (Lesson 14-03, Theorem 1). The model has $(m + n)k$ parameters instead of $mn$ entries, far fewer when $k \ll m, n$.

<div class="textbook-example" markdown="1">
**Example 1 (the full table).** The table in the motivating example was generated from $k = 2$ factors (action, romance):

$$
U = \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 0.5 & 0.5 \\ 0.8 & 0.2 \end{bmatrix}, \quad
V = \begin{bmatrix} 5 & 1 \\ 4 & 2 \\ 1 & 5 \\ 2 & 4 \end{bmatrix}, \quad
UV^T = \begin{bmatrix} 5 & 4 & 1 & 2 \\ 1 & 2 & 5 & 4 \\ 3 & 3 & 3 & 3 \\ 4.2 & 3.6 & 1.8 & 2.4 \end{bmatrix}.
$$

This matrix has rank $2$ (its nonzero singular values are $\approx 12.04$ and $4.75$). The missing entries are predicted as An–Film 4: $2$; Bình–Film 1: $1$; Dũng–Film 3: $1.8$. Film 3 should not be recommended to Dũng.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (a new user).** With $V$ as above, a new user rates Film 1 as $5$ and Film 3 as $2$. Find $u$ with $5u_1 + u_2 = 5$ and $u_1 + 5u_2 = 2$:

$$
\begin{bmatrix} 5 & 1 \\ 1 & 5 \end{bmatrix} u = \begin{bmatrix} 5 \\ 2 \end{bmatrix} \implies u = \tfrac1{24}\begin{bmatrix} 23 \\ 5 \end{bmatrix} \approx (0.958, 0.208).
$$

Predicted Film 2: $4 \cdot \tfrac{23}{24} + 2 \cdot \tfrac{5}{24} = 4.25$; Film 4: $2 \cdot \tfrac{23}{24} + 4 \cdot \tfrac{5}{24} = 2.75$. When the user has rated more than $k$ films, the system becomes a least-squares problem (Chapter 08).
</div>

## Learning $U$ and $V$ from incomplete data

Real data is very sparse (each user has seen a tiny fraction of the catalogue) and noisy. Let $\Omega$ be the set of known entries. We solve

$$
\min_{U, V}\ \sum_{(i, j) \in \Omega} \left(r_{ij} - u_i^Tv_j\right)^2 + \lambda\left(\lVert U \rVert_F^2 + \lVert V \rVert_F^2\right).
$$

This function is not convex in $(U, V)$ jointly, but it is least squares once either factor is fixed.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (one ALS step).** Fix $V$. For user $i$, let $V_i$ be the matrix of rows $v_j^T$ of the items user $i$ has rated, and $r_i$ the vector of those ratings. Then the optimal $u_i$ solves the ridge regression

$$
(V_i^TV_i + \lambda I)\,u_i = V_i^Tr_i.
$$

Similarly for each $v_j$ with $U$ fixed.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** With $V$ fixed, the objective splits into a sum of independent terms, one per $u_i$: $\lVert V_iu_i - r_i \rVert^2 + \lambda\lVert u_i \rVert^2$ (plus constants). This is ridge regression with design matrix $V_i$; setting the gradient to $0$ gives the equation above (Lesson 14-02, Exercise 3), and $V_i^TV_i + \lambda I$ is positive definite for $\lambda > 0$, so the solution is unique. $\blacksquare$
</div>

**The ALS algorithm:** initialise $V$ with small random values; repeat: solve for every $u_i$ (each a $k \times k$ system), then for every $v_j$. No step increases the objective, and the subproblems are independent, so they run in parallel. An alternative is stochastic gradient descent over the entries $(i, j) \in \Omega$.

**Relation to the SVD.** If every entry is known and $\lambda = 0$, the problem is $\min \lVert R - UV^T \rVert_F$ over rank $\le k$; by Eckart–Young (Lesson 11-03) the solution is the truncated SVD $R_k = U_k\Sigma_kV_k^T$, for instance with $U = U_k\Sigma_k^{1/2}$, $V = V_k\Sigma_k^{1/2}$. With missing data there is no closed form, but a simple approach is to fill missing entries with average ratings and take the truncated SVD.

## Application: the Netflix Prize

In 2006 Netflix released about 100 million ratings by 480 thousand users of 17 thousand films (only about 1% of the entries known) and offered a million dollars to anyone who could cut the prediction error by 10%. The leading teams all relied on matrix factorisation as above (plus per-user and per-film bias terms and time effects); the 2009 winning team blended hundreds of models whose core was latent factors. Today the user and item "embeddings" in commercial recommender systems are direct descendants of $u_i$ and $v_j$.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter14/goi_y.html?lang=en" title="Interactive: a recommender via matrix factorization" description="Click cells to edit ratings, drag rank k and λ, and see the predicted blanks." height="820px" %}

## Exercises

**Exercise 1.** In the motivating example, suppose the rows of An and Bình are fully known ($5, 4, 1, 2$ and $1, 2, 5, 4$) and the matrix has rank $2$. Without using $U, V$, deduce the Dũng–Film 3 entry from Dũng's first two columns alone.

<details>
<summary>Answer</summary>

The rows of An and Bình are independent, so every other row is a combination of them: Dũng $= a \cdot$ An $+ b \cdot$ Bình. From $5a + b = 4.2$ and $4a + 2b = 3.6$ we get $a = 0.8$, $b = 0.2$. The entry is $0.8 \cdot 1 + 0.2 \cdot 5 = 1.8$; check column 4: $0.8 \cdot 2 + 0.2 \cdot 4 = 2.4$, correct.

</details>

**Exercise 2.** The factorisation $R = UV^T$ is not unique. Show that for any invertible $A \in \mathbb{R}^{k \times k}$ the pair $(UA, VA^{-T})$ gives the same $R$. What does this say about "naming" the latent factors?

<details>
<summary>Answer</summary>

$(UA)(VA^{-T})^T = UAA^{-1}V^T = UV^T$. The factors are determined only up to a change of basis in $\mathbb{R}^k$ (Lesson 05-06), so "action/romance" axes do not appear by themselves; we can interpret them only after choosing a convenient basis (regularisation with $\lambda$ reduces but does not remove this freedom).

</details>

**Exercise 3.** With $V$ from Example 1 and $\lambda = 1$, a user has rated only Film 1, as $5$. Compute $u$ by Theorem 1 and predict the rating of Film 3. Compared with $\lambda = 0$, why is $\lambda > 0$ needed here?

<details>
<summary>Answer</summary>

$V_i = \begin{bmatrix} 5 & 1 \end{bmatrix}$, $V_i^TV_i + I = \begin{bmatrix} 26 & 5 \\ 5 & 2 \end{bmatrix}$, $V_i^Tr_i = (25, 5)$. Solving gives $u = \tfrac{1}{27}(25, 5) \approx (0.926, 0.185)$. Predicted Film 3: $(25 + 25)/27 \approx 1.85$. With $\lambda = 0$, $V_i^TV_i$ has rank $1$, so infinitely many $u$ fit the single rating exactly; $\lambda > 0$ penalises the norm of $u$, making the solution unique (shrinking it towards $0$ in the direction the data says nothing about).

</details>

**Exercise 4 (programming).** Download the MovieLens 100K dataset and hold out 20% of the ratings as a test set. Fill missing training entries with each film's mean, use `numpy.linalg.svd` to take a rank-$k$ approximation, and measure test RMSE for $k = 2, 5, 10, 20, 50$.

<details>
<summary>Answer</summary>

Hint: `U, s, Vt = np.linalg.svd(R_filled, full_matrices=False)`; `Rk = U[:, :k] * s[:k] @ Vt[:k]`; RMSE $= \sqrt{\operatorname{mean}((R_k[i, j] - r_{ij})^2)}$ over the test entries. RMSE usually falls and then rises again for large $k$ (overfitting the filled-in values), with the best $k$ between a few and a few dozen; regularised ALS usually does better.

</details>

**Exercise 5.** Given the user matrix $U = \begin{bmatrix} 2 & 1 \\ 0 & 3 \\ 1 & 2 \end{bmatrix}$ and item matrix $V = \begin{bmatrix} 1 & 0 \\ 2 & 1 \\ 0 & 2 \end{bmatrix}$, compute the predicted rating matrix $\hat{R} = UV^T$.

<details markdown="1">
<summary>Answer</summary>

$$\hat{R} = \begin{bmatrix} 2 & 1 \\ 0 & 3 \\ 1 & 2 \end{bmatrix}\begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 2 \end{bmatrix} = \begin{bmatrix} 2 & 5 & 2 \\ 0 & 3 & 6 \\ 1 & 4 & 4 \end{bmatrix}.$$

</details>

**Exercise 6.** In a $10{,}000 \times 2{,}000$ rating matrix, only $1\%$ of entries are observed ($200{,}000$ ratings). If we fit a rank-$k = 15$ factorization $\hat{R} = UV^T$, how many total parameters are in $U$ and $V$, and what is the ratio of observed ratings per parameter?

<details markdown="1">
<summary>Answer</summary>

$U$ has $10{,}000 \times 15 = 150{,}000$ parameters and $V$ has $2{,}000 \times 15 = 30{,}000$ parameters, totaling $180{,}000$ parameters. The ratio is $200{,}000 / 180{,}000 \approx 1.11$ observations per parameter (close to overfitting, which is why $\lambda > 0$ regularization is essential).

</details>

**Exercise 7.** Suppose user $i$ rated only items $1$ and $2$ with item feature matrix $V_i = \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}$, ratings $r_i = \begin{bmatrix} 4 \\ 3 \end{bmatrix}$, and regularization $\lambda = 1$. Solve the ALS normal equation $(V_i^T V_i + \lambda I)u_i = V_i^T r_i$ for $u_i$.

<details markdown="1">
<summary>Answer</summary>

$V_i^T V_i + I = \begin{bmatrix} 4 & 0 \\ 0 & 1 \end{bmatrix} + \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}$, and $V_i^T r_i = \begin{bmatrix} 8 \\ 3 \end{bmatrix}$. Hence $u_i = \left(\frac{8}{5},\, \frac{3}{2}\right)^T = (1.6,\, 1.5)^T$.

</details>

**Exercise 8.** Compare $u_i$ from Exercise 7 ($\lambda = 1$) with the unregularized solution ($\lambda = 0$). Which coordinate shrinks proportionally more, and why?

<details markdown="1">
<summary>Answer</summary>

With $\lambda = 0$, $(V_i^T V_i)u_i = V_i^T r_i$ gives $u_i = (2, 3)^T$. With $\lambda = 1$:
- The first coordinate shrinks from $2$ to $1.6$ (retaining $80\% = \frac{4}{4+1}$).
- The second coordinate shrinks from $3$ to $1.5$ (retaining $50\% = \frac{1}{1+1}$).
The second coordinate shrinks more because the evidence along that axis is weaker ($1$ vs. $4$ in $V_i^T V_i$), so regularization pulls under-observed directions toward $0$ more strongly.

</details>

**Exercise 9.** Suppose a brand-new item $j$ is added to the catalog with zero ratings (the *cold-start* problem). What does the regularized ALS update $(U_j^T U_j + \lambda I)v_j = U_j^T r_{\cdot j}$ produce for $v_j$ when $\lambda > 0$?

<details markdown="1">
<summary>Answer</summary>

With no ratings, $U_j$ and $r_{\cdot j}$ are empty, so $U_j^T U_j = 0$ and $U_j^T r_{\cdot j} = 0$. The equation becomes $\lambda I v_j = 0 \implies v_j = 0$, so predictions default to $0$ (or to the global baseline bias if bias terms are included).

</details>

**Exercise 10 (advanced).** Compute the gradient with respect to $u_i$ of the regularized objective
$$J(u_i) = \frac{1}{2}\|V_i u_i - r_i\|_2^2 + \frac{\lambda}{2}\|u_i\|_2^2,$$
set $\nabla_{u_i} J = 0$ to derive $(V_i^T V_i + \lambda I)u_i = V_i^T r_i$, and explain why the system matrix is always positive definite for any $\lambda > 0$.

<details markdown="1">
<summary>Answer</summary>

Expanding $J(u_i) = \frac{1}{2}(u_i^T V_i^T V_i u_i - 2 r_i^T V_i u_i + r_i^T r_i) + \frac{\lambda}{2}u_i^T u_i$ and differentiating gives
$$\nabla_{u_i} J = V_i^T V_i u_i - V_i^T r_i + \lambda u_i = (V_i^T V_i + \lambda I)u_i - V_i^T r_i = 0.$$
For any $x \ne 0$ and $\lambda > 0$, $x^T(V_i^T V_i + \lambda I)x = \|V_i x\|_2^2 + \lambda \|x\|_2^2 > 0$, so the matrix is always symmetric positive definite and the solution is unique.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Recommenders assume the ratings matrix is close to low rank: $\hat r_{ij} = u_i^Tv_j$, $\hat R = UV^T$.
- Low rank lets us fill gaps: a new row is a linear combination of known rows.
- Train on the known entries; ALS alternates small ridge regressions $(V_i^TV_i + \lambda I)u_i = V_i^Tr_i$.
- Complete data with $\lambda = 0$: the solution is the truncated SVD (Eckart–Young).
</div>
