---
layout: post
title: "k-Means Clustering and Dot Product Geometry"
chapter: '14'
order: 6
lang: en
categories:
- chapter14
lesson_type: optional
excerpt: "k-means clustering treats data points as vectors in ℝᵈ, using Euclidean distance and dot product geometry to minimize within-cluster sum of squares (WCSS)."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you should be able to:

- formulate clustering with data vectors in $\mathbb{R}^d$ and expand squared Euclidean distances using the dot product;
- state the within-cluster sum of squares (WCSS / inertia) objective and prove that the centroid is the unique optimal cluster representative;
- trace $k$-means by hand (assignment and centroid-update steps) and explain monotonic convergence, initialization sensitivity, and the elbow method for choosing $k$;
- connect $k$-means to practical applications: image color quantization, customer segmentation, and combining with PCA for high-dimensional data.

</div>

## 1. Opening Problem

A medical clinic stores patient records with measurements such as blood sugar, cholesterol, blood pressure, and body mass index, **without diagnostic labels**. When plotted, the points do not scatter haphazardly; instead, they tend to form tight groups. If a new patient falls into a high-risk group, clinicians can prioritize them for early screening.

Similarly, in customer analytics or sensor streams, when the dimension $d$ is large (dozens or hundreds of features), we cannot inspect the data visually to circle groups by hand.

| Point | $x_1$ | $x_2$ |
|---|---|---|
| $v_1$ | $-2$ | $1$ |
| $v_2$ | $1$ | $1$ |
| $v_3$ | $1$ | $2$ |
| $v_4$ | $3$ | $2$ |

**Question:** How can we automatically partition an unlabeled set of data vectors into $k$ natural clusters using distance and dot product geometry, and how can we tell whether one clustering is better than another?

## 2. Intuition and Exploration

Viewing each data point as a vector $x_i \in \mathbb{R}^d$, the distance between two points $x$ and $y$ is the length of their difference vector:

$$
\lVert x - y \rVert = \sqrt{(x - y)^T(x - y)}.
$$

$k$-means clustering alternates between two simple geometric ideas:

1. **Given $k$ cluster centers $\mu_1, \dots, \mu_k$:** each data point belongs to the nearest center. Geometrically, this partitions $\mathbb{R}^d$ into $k$ *Voronoi cells* separated by perpendicular bisector hyperplanes — whose equations are linear dot-product conditions $(\mu_j - \mu_\ell)^T x = \text{constant}$.
2. **Given clusters $C_1, \dots, C_k$:** the best representative for cluster $C_j$ should sit at its "center." The arithmetic mean of the vectors in the cluster — the **centroid** — acts like a center of mass and uniquely minimizes the sum of squared distances to all points in that cluster.

Repeating these two steps (assigning points to nearest centers, then recomputing centroids) tightens the clusters until no point changes membership. However, the final clustering can depend on the initial random choice of centers, and choosing $k$ requires balancing cluster tightness against model simplicity (increasing $k$ to $n$ makes every point its own cluster with zero error, which defeats the purpose of clustering).

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Centroid and WCSS / Inertia).** Given $n$ data vectors $x_1, \dots, x_n \in \mathbb{R}^d$ partitioned into $k$ nonempty disjoint clusters $C_1, \dots, C_k$, the **centroid** of cluster $C_j$ is the mean vector

$$
\mu_j = \frac{1}{\lvert C_j \rvert} \sum_{x_i \in C_j} x_i.
$$

The **within-cluster sum of squares** (**WCSS**, also called **inertia**) is the objective function

$$
J(C_1, \dots, C_k; \mu_1, \dots, \mu_k) = \sum_{j=1}^{k} \sum_{x_i \in C_j} \lVert x_i - \mu_j \rVert^2.
$$
</div>

Note that some textbooks (such as *Understanding Linear Algebra*) normalize the objective by dividing by $n$, considering $\frac{1}{n} J$ — the **average squared distance** from each point to its cluster centroid. Since $n$ is fixed for a given dataset, minimizing $J$ and minimizing $\frac{1}{n} J$ are completely equivalent.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Dot Product Geometry of Assignment and Centroid Optimality).**
1. **Dot-product assignment rule:** For fixed centers $\mu_1, \dots, \mu_k$, choosing $j$ to minimize $\lVert x_i - \mu_j \rVert^2$ is equivalent to minimizing $\lVert \mu_j \rVert^2 - 2\mu_j^T x_i$. The boundary between clusters $j$ and $\ell$ is the hyperplane $(\mu_j - \mu_\ell)^T x = \tfrac{1}{2}(\lVert \mu_j \rVert^2 - \lVert \mu_\ell \rVert^2)$.
2. **Unique optimality of the centroid:** For a fixed cluster $C_j$ with centroid $\mu_j = \tfrac{1}{\lvert C_j \rvert} \sum_{x_i \in C_j} x_i$, every vector $c \in \mathbb{R}^d$ satisfies

$$
\sum_{x_i \in C_j} \lVert x_i - c \rVert^2 = \sum_{x_i \in C_j} \lVert x_i - \mu_j \rVert^2 + \lvert C_j \rvert \lVert \mu_j - c \rVert^2.
$$

Hence $c = \mu_j$ is the **unique** vector minimizing the sum of squared distances to the points in $C_j$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.**
1. Expanding the squared norm via the dot product gives

$$
\lVert x_i - \mu_j \rVert^2 = (x_i - \mu_j)^T(x_i - \mu_j) = \lVert x_i \rVert^2 - 2\mu_j^T x_i + \lVert \mu_j \rVert^2.
$$

Since $\lVert x_i \rVert^2$ does not depend on $j$, minimizing over $j$ reduces to minimizing $\lVert \mu_j \rVert^2 - 2\mu_j^T x_i$. Setting $\lVert x - \mu_j \rVert^2 = \lVert x - \mu_\ell \rVert^2$ yields $2(\mu_j - \mu_\ell)^T x = \lVert \mu_j \rVert^2 - \lVert \mu_\ell \rVert^2$, which is the hyperplane perpendicular to $\mu_j - \mu_\ell$ passing through the midpoint of $\mu_j$ and $\mu_\ell$.

2. Write $x_i - c = (x_i - \mu_j) + (\mu_j - c)$ and expand the dot product:

$$
\sum_{x_i \in C_j} \lVert x_i - c \rVert^2 = \sum_{x_i \in C_j} \lVert x_i - \mu_j \rVert^2 + 2(\mu_j - c)^T \sum_{x_i \in C_j} (x_i - \mu_j) + \sum_{x_i \in C_j} \lVert \mu_j - c \rVert^2.
$$

By definition of the centroid, $\sum_{x_i \in C_j} (x_i - \mu_j) = \sum_{x_i \in C_j} x_i - \lvert C_j \rvert \mu_j = 0$, so the cross term vanishes. The identity follows, and the right-hand side is minimized if and only if $\lVert \mu_j - c \rVert^2 = 0$, i.e., $c = \mu_j$.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 ($k$-Means / Lloyd's Algorithm).** Given data $\{x_1, \dots, x_n\} \subset \mathbb{R}^d$ and the number of clusters $k \ge 1$:
- **Initialize:** Choose $k$ initial centers $c_1^{(0)}, \dots, c_k^{(0)}$ (typically by sampling $k$ data points at random, or using $k$-means++).
- **Repeat for $t = 1, 2, \dots$ until the clusters stop changing:**
  1. **Assignment step:** Assign each $x_i$ to the cluster $C_j^{(t)}$ whose center $c_j^{(t-1)}$ is closest to $x_i$ in Euclidean distance.
  2. **Centroid update step:** For each $j = 1, \dots, k$, set $c_j^{(t)} = \frac{1}{\lvert C_j^{(t)} \rvert} \sum_{x_i \in C_j^{(t)}} x_i$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Monotonicity and Finite Termination).** At every assignment step and every centroid update step, the objective $J$ **never increases**. Because there are only finitely many partitions of $n$ points into $k$ clusters, $k$-means always terminates in finitely many steps.
</div>

However, finding the globally minimum-$J$ partition is NP-hard; $k$-means is only guaranteed to reach a **local minimum** that depends on initialization. In practice, we run the algorithm multiple times with different initializations (or use $k$-means++) and keep the clustering with the smallest $J$. To choose $k$, we inspect an **elbow plot** of $J_{\min}(k)$ versus $k$: the "elbow" is the point where the curve bends from steep decline to relatively flat, indicating diminishing returns from adding more clusters.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Tracing 2 iterations of $k$-means by hand).** Consider the $4$ points in $\mathbb{R}^2$ from the opening table:

$$
v_1 = \begin{bmatrix} -2 \\ 1 \end{bmatrix}, \quad v_2 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}, \quad v_3 = \begin{bmatrix} 1 \\ 2 \end{bmatrix}, \quad v_4 = \begin{bmatrix} 3 \\ 2 \end{bmatrix},
$$

with $k = 2$ and initial centers $c_1^{(0)} = v_2 = (1, 1)^T$, $c_2^{(0)} = v_3 = (1, 2)^T$.

- **Iteration 1 — Assignment step:** Compute squared distances to $c_1^{(0)}$ and $c_2^{(0)}$:
  - $v_1$: $\lVert v_1 - c_1^{(0)} \rVert^2 = (-3)^2 + 0^2 = 9$, $\lVert v_1 - c_2^{(0)} \rVert^2 = (-3)^2 + (-1)^2 = 10 \implies v_1 \in C_1^{(1)}$.
  - $v_2$: $\lVert v_2 - c_1^{(0)} \rVert^2 = 0 < 1 \implies v_2 \in C_1^{(1)}$.
  - $v_3$: $\lVert v_3 - c_2^{(0)} \rVert^2 = 0 < 1 \implies v_3 \in C_2^{(1)}$.
  - $v_4$: $\lVert v_4 - c_1^{(0)} \rVert^2 = 2^2 + 1^2 = 5$, $\lVert v_4 - c_2^{(0)} \rVert^2 = 2^2 + 0^2 = 4 \implies v_4 \in C_2^{(1)}$.
  Thus $C_1^{(1)} = \{v_1, v_2\}$ and $C_2^{(1)} = \{v_3, v_4\}$.

- **Iteration 1 — Centroid update step:**

$$
c_1^{(1)} = \frac{1}{2}(v_1 + v_2) = \begin{bmatrix} -1/2 \\ 1 \end{bmatrix}, \qquad c_2^{(1)} = \frac{1}{2}(v_3 + v_4) = \begin{bmatrix} 2 \\ 2 \end{bmatrix}.
$$

- **Iteration 2 — Assignment step:** Recompute squared distances to $c_1^{(1)}$ and $c_2^{(1)}$:
  - $v_1$: $\lVert v_1 - c_1^{(1)} \rVert^2 = (-3/2)^2 + 0^2 = 2.25 < 17 = \lVert v_1 - c_2^{(1)} \rVert^2 \implies v_1 \in C_1^{(2)}$.
  - $v_2$: $\lVert v_2 - c_1^{(1)} \rVert^2 = (3/2)^2 + 0^2 = 2.25$, whereas $\lVert v_2 - c_2^{(1)} \rVert^2 = (-1)^2 + (-1)^2 = 2 \implies v_2 \in C_2^{(2)}$ ($v_2$ switches to cluster $2$).
  - $v_3$: $\lVert v_3 - c_1^{(1)} \rVert^2 = 3.25 > 1 = \lVert v_3 - c_2^{(1)} \rVert^2 \implies v_3 \in C_2^{(2)}$.
  - $v_4$: $\lVert v_4 - c_1^{(1)} \rVert^2 = 13.25 > 1 = \lVert v_4 - c_2^{(1)} \rVert^2 \implies v_4 \in C_2^{(2)}$.
  Thus $C_1^{(2)} = \{v_1\}$ and $C_2^{(2)} = \{v_2, v_3, v_4\}$.

- **Iteration 2 — Centroid update step:**

$$
c_1^{(2)} = v_1 = \begin{bmatrix} -2 \\ 1 \end{bmatrix}, \qquad c_2^{(2)} = \frac{1}{3}(v_2 + v_3 + v_4) = \begin{bmatrix} 5/3 \\ 5/3 \end{bmatrix}.
$$

Checking iteration 3: $\lVert v_2 - c_2^{(2)} \rVert^2 = \tfrac{8}{9} < 9 = \lVert v_2 - c_1^{(2)} \rVert^2$, and $v_3, v_4$ are also much closer to $c_2^{(2)}$, so the clusters no longer change — the algorithm has converged!
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Comparing two initializations via the objective).** For the clustering $C_1 = \{v_1\}, C_2 = \{v_2, v_3, v_4\}$ with centroids $(-2, 1)^T$ and $(5/3, 5/3)^T$:

$$
J = 0 + \left(\frac{4}{9} + \frac{4}{9}\right) + \left(\frac{4}{9} + \frac{1}{9}\right) + \left(\frac{16}{9} + \frac{1}{9}\right) = \frac{30}{9} = \frac{10}{3} \approx 3.33, \qquad \frac{J}{4} = \frac{5}{6} \approx 0.83.
$$

If instead we initialize with $c_1^{(0)} = v_3$ and $c_2^{(0)} = v_4$, the algorithm converges to $C_1' = \{v_1, v_2, v_3\}$ (centroid $(0, 4/3)^T$) and $C_2' = \{v_4\}$ (centroid $(3, 2)^T$), whose objective is:

$$
J' = \left(4 + \frac{1}{9}\right) + \left(1 + \frac{1}{9}\right) + \left(1 + \frac{4}{9}\right) + 0 = \frac{60}{9} = \frac{20}{3} \approx 6.67, \qquad \frac{J'}{4} = \frac{5}{3} \approx 1.67.
$$

Since $J < J'$, the first clustering — grouping $(1,1), (1,2), (3,2)$ together and isolating the distant point $(-2,1)$ — is tighter and superior.
</div>

## 5. Applications

- **Image Color Quantization:** Each pixel in a color image is a vector in $\mathbb{R}^3$ with channels $(R, G, B)$. A photograph can contain millions of distinct colors. Running $k$-means on the pixel vectors (say with $k = 16$ or $k = 32$) and replacing every pixel with its nearest centroid compresses the palette down to $k$ representative colors while preserving visual clarity.
- **Customer Segmentation:** Each customer is represented by a feature vector such as purchase recency, frequency, and monetary spend (RFM). $k$-means automatically groups customers with similar buying patterns (e.g., loyal buyers, new users, churn-risk accounts) for targeted marketing or risk screening.
- **Combining with PCA for High-Dimensional Data:** When dimension $d$ is very large (such as raw images or text features), computing distances in $\mathbb{R}^d$ is slow and noisy. Projecting the data onto the top $r \ll d$ principal components via **PCA** (Chapter 13) before running $k$-means preserves most of the variance, suppresses noise in minor directions, and speeds up clustering.

## 6. Exercises and Extensions

### Tier 1: Computational
**Problem 1.1.** Given a cluster of three vectors $u_1 = (2, 0, 1)^T$, $u_2 = (4, 3, -1)^T$, $u_3 = (0, 3, 3)^T$, compute the centroid $\mu$ and the within-cluster sum of squares $\sum_{i=1}^3 \lVert u_i - \mu \rVert^2$.

<details markdown="1">
<summary>Answer</summary>

Centroid: $\mu = \frac{1}{3}(u_1 + u_2 + u_3) = (2, 2, 1)^T$.
Squared distances to $\mu$:
- $\lVert u_1 - \mu \rVert^2 = 0^2 + (-2)^2 + 0^2 = 4$.
- $\lVert u_2 - \mu \rVert^2 = 2^2 + 1^2 + (-2)^2 = 9$.
- $\lVert u_3 - \mu \rVert^2 = (-2)^2 + 1^2 + 2^2 = 9$.
Total WCSS: $4 + 9 + 9 = 22$.

</details>

### Tier 2: Conceptual
**Problem 2.1.** Why does the minimum objective $J_{\min}(k)$ always decrease monotonically as $k$ increases from $1$ to $n$ (the number of data points), reaching $0$ at $k = n$? Why do we not simply choose $k = n$?

<details markdown="1">
<summary>Answer</summary>

Adding one more center always allows isolating one point as its own singleton cluster (reducing its contribution to $0$) while leaving all other clusters unchanged, so $J_{\min}(k+1) \le J_{\min}(k)$. At $k = n$, every point is its own center and $J_{\min}(n) = 0$. However, $k = n$ performs no grouping or summarization at all, defeating the purpose of clustering.

</details>

### Tier 3: Analytical & Proofs
**Problem 3.1.** Prove that the within-cluster sum of squared distances to the centroid $\mu_j$ equals the average of all pairwise squared distances within the cluster:

$$
\sum_{x \in C_j} \lVert x - \mu_j \rVert^2 = \frac{1}{2\lvert C_j \rvert} \sum_{x \in C_j} \sum_{y \in C_j} \lVert x - y \rVert^2.
$$

<details markdown="1">
<summary>Answer</summary>

Let $m = \lvert C_j \rvert$. Expanding the right-hand side gives

$$
\sum_{x \in C_j} \sum_{y \in C_j} (\lVert x \rVert^2 - 2x^T y + \lVert y \rVert^2) = 2m \sum_{x \in C_j} \lVert x \rVert^2 - 2 \left(\sum_{x \in C_j} x\right)^T \left(\sum_{y \in C_j} y\right) = 2m \sum_{x \in C_j} \lVert x \rVert^2 - 2m^2 \lVert \mu_j \rVert^2.
$$

Dividing by $2m$ yields $\sum_{x \in C_j} \lVert x \rVert^2 - m \lVert \mu_j \rVert^2 = \sum_{x \in C_j} \lVert x - \mu_j \rVert^2$ (since $\sum (x - \mu_j)^T \mu_j = 0$).

</details>

### Tier 4: Comparative & Critical Thinking
**Problem 4.1.** Suppose a customer dataset has two features: age (ranging from $18$ to $70$) and annual income in dollars (ranging from $20{,}000$ to $200{,}000$). What goes wrong if we run $k$-means directly with Euclidean distance without standardizing the features first?

<details markdown="1">
<summary>Answer</summary>

Differences along the income axis (order $10^5$) completely dwarf differences in age (order $10^1$), so $\lVert x - \mu \rVert^2$ effectively measures only income differences and ignores age. Before running $k$-means on features with different units or scales, we should standardize each feature (e.g., zero mean and unit standard deviation).

</details>

### Tier 5: Exploratory
**Problem 5.1.** If every data vector is normalized to unit length ($\lVert x_i \rVert = 1$) and each updated centroid is also re-normalized to unit length, we obtain **spherical $k$-means**. Using the identity $\lVert \hat{x} - \hat{\mu} \rVert^2 = 2 - 2\hat{x}^T \hat{\mu}$, analyze what quantity the assignment and update steps maximize, and explain what kinds of data (such as text or embeddings) suit this variant.

---

**Additional Practice.** The exercises below reinforce hand calculations, Voronoi boundaries, and NumPy implementation of $k$-means.

**Exercise 1.** Perform $1$ iteration of $k$-means (assignment and centroid update) on the $4$ points $x_1 = (0, 0)^T$, $x_2 = (0, 2)^T$, $x_3 = (4, 0)^T$, $x_4 = (4, 2)^T$ with $k = 2$ and initial centers $c_1^{(0)} = (0, 1)^T$, $c_2^{(0)} = (3, 1)^T$. Has the algorithm converged?

<details markdown="1">
<summary>Answer</summary>

- Assignment: $x_1, x_2$ are closer to $c_1^{(0)}$ ($1 < 10$), while $x_3, x_4$ are closer to $c_2^{(0)}$ ($2 < 17$). Thus $C_1 = \{x_1, x_2\}$, $C_2 = \{x_3, x_4\}$.
- Centroid update: $c_1^{(1)} = (0, 1)^T$, $c_2^{(1)} = (4, 1)^T$.
- Next-step check: the clusters remain $C_1 = \{x_1, x_2\}$ and $C_2 = \{x_3, x_4\}$, so the algorithm has converged with $J = 1 + 1 + 1 + 1 = 4$.

</details>

**Exercise 2.** Find the equation of the hyperplane (line in $\mathbb{R}^2$) forming the Voronoi boundary between $\mu_1 = (1, 3)^T$ and $\mu_2 = (5, 1)^T$.

<details markdown="1">
<summary>Answer</summary>

By Theorem 1: $(\mu_1 - \mu_2)^T x = \frac{1}{2}(\lVert \mu_1 \rVert^2 - \lVert \mu_2 \rVert^2)$.
With $\mu_1 - \mu_2 = (-4, 2)^T$, $\lVert \mu_1 \rVert^2 = 10$, and $\lVert \mu_2 \rVert^2 = 26$, we get $-4x_1 + 2x_2 = \frac{1}{2}(10 - 26) = -8$, or $2x_1 - x_2 = 4$.

</details>

**Exercise 3.** For the $4$ points in Example 1, compute the objective $J$ when all $4$ points are placed in a single cluster ($k = 1$). Compare with $J(2) = 10/3$ and $J(4) = 0$.

<details markdown="1">
<summary>Answer</summary>

For $k = 1$, the centroid is $\mu = \frac{1}{4}(v_1 + v_2 + v_3 + v_4) = (3/4, 3/2)^T$.
Squared distances to $\mu$:
- $\lVert v_1 - \mu \rVert^2 = (-11/4)^2 + (-1/2)^2 = 121/16 + 4/16 = 125/16$.
- $\lVert v_2 - \mu \rVert^2 = (1/4)^2 + (-1/2)^2 = 5/16$.
- $\lVert v_3 - \mu \rVert^2 = (1/4)^2 + (1/2)^2 = 5/16$.
- $\lVert v_4 - \mu \rVert^2 = (9/4)^2 + (1/2)^2 = 85/16$.
Total $J(1) = \frac{220}{16} = 13.75$, dropping sharply to $J(2) = 3.33$ and then to $J(4) = 0$.

</details>

**Exercise 4 (programming).** Write a short NumPy snippet that computes the $n \times k$ matrix of squared distances between a data matrix $X \in \mathbb{R}^{n \times d}$ and a centroid matrix $M \in \mathbb{R}^{k \times d}$ using the dot-product expansion (without loops), and assigns each sample to its nearest cluster.

<details markdown="1">
<summary>Answer</summary>

Using $\lVert x_i - \mu_j \rVert^2 = \lVert x_i \rVert^2 + \lVert \mu_j \rVert^2 - 2x_i^T\mu_j$:
```python
x_sq = np.sum(X ** 2, axis=1, keepdims=True)   # (n, 1)
m_sq = np.sum(M ** 2, axis=1, keepdims=True).T # (1, k)
dist_sq = x_sq + m_sq - 2 * (X @ M.T)          # (n, k)
labels = np.argmin(dist_sq, axis=1)            # (n,)
```

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Squared Euclidean distances in $k$-means expand via the dot product: $\lVert x - \mu \rVert^2 = \lVert x \rVert^2 - 2\mu^T x + \lVert \mu \rVert^2$, partitioning space into Voronoi cells bounded by perpendicular bisector hyperplanes.
- The centroid (arithmetic mean $\mu_j = \frac{1}{\lvert C_j \rvert}\sum_{x_i \in C_j} x_i$) is the unique representative minimizing the within-cluster sum of squares (WCSS / inertia).
- $k$-means alternates **cluster assignment** and **centroid updates**; the objective decreases monotonically and terminates in finitely many steps, though multiple restarts (or $k$-means++) and the elbow method are needed to handle initialization sensitivity and choose $k$.
</div>
