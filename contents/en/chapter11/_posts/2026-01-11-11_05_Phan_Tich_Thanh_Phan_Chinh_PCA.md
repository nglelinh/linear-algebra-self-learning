---
layout: post
title: "Principal Component Analysis (PCA)"
chapter: '11'
order: 5
owner: Nguyen Le Linh
lang: en
categories:
- chapter11
lesson_type: required
excerpt: "Subtract the mean and take the SVD of the data matrix: the right singular vectors are the directions of largest variance, and σᵢ²/(n−1) is the variance along each."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- perform PCA: subtract the mean, compute the SVD (or diagonalize the covariance), project the data onto $k$ principal components;
- explain principal components as directions of largest variance and compute the explained variance ratio;
- recognize when features must be standardized before PCA.

</div>

## A motivating example

Four data points in the plane: $(3, 2)$, $(2, 3)$, $(0, -1)$, $(-1, 0)$. They lie near the line in direction $(1, 1)$ through the center $(1, 1)$. If we may keep only **one** number per point, along which direction should we take coordinates to lose the least information? Lesson 10-06 answered: the direction of largest variance, the top eigenvector of the covariance matrix. PCA is the full procedure built on this idea, and the SVD is how to compute it.

## The PCA procedure

Given $n$ data points $x_1, \dots, x_n \in \mathbb{R}^d$:

1. **Center**: $\mu = \tfrac1n\sum x_j$; form the $n \times d$ matrix $X$ whose $j$-th row is $(x_j - \mu)^T$.
2. **Covariance**: $C = \dfrac{1}{n - 1}X^TX$ (symmetric, positive semidefinite).
3. **SVD**: $X = U\Sigma V^T$. Then $C = V\dfrac{\Sigma^T\Sigma}{n - 1}V^T$: the columns $v_1, \dots, v_d$ of $V$ are the **principal components**, and the variance along $v_i$ is $\lambda_i = \dfrac{\sigma_i^2}{n - 1}$.
4. **Project**: the new coordinates (scores) are $Z_k = XV_k = U_k\Sigma_k$, of size $n \times k$.

<div class="textbook-theorem" markdown="1">
**Theorem 1.** The unit direction $u$ maximizing the variance of the projections $\tfrac{1}{n-1}\sum_j((x_j - \mu)^Tu)^2 = u^TCu$ is $v_1$; among directions orthogonal to $v_1, \dots, v_{k-1}$, the maximizer is $v_k$. The $k$-dimensional subspace $\operatorname{span}(v_1, \dots, v_k)$ minimizes the sum of squared distances from the (centered) points to it.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The first part is Theorems 1 and 2 of Lesson 10-06 applied to $C$. For the second: the sum of squared distances to a subspace $S$ is $\lVert X - XP_S \rVert_F^2$, where $XP_S$ has rank $\le k$. By Eckart–Young (Lesson 11-03), the minimum is attained when $XP_S = X_k = XV_kV_k^T$, i.e. $S = \operatorname{span}(v_1, \dots, v_k)$.
</div>

So PCA is both "the direction of largest variance" and "the best-fitting plane in perpendicular distance", unlike regression (Chapter 08), which measures distance only vertically.

<div class="textbook-example" markdown="1">
**Example 1 (the motivating example).** $\mu = (1, 1)$, and

$$
X = \begin{bmatrix} 2 & 1 \\ 1 & 2 \\ -1 & -2 \\ -2 & -1 \end{bmatrix}, \qquad X^TX = \begin{bmatrix} 10 & 8 \\ 8 & 10 \end{bmatrix}, \qquad C = \frac13\begin{bmatrix} 10 & 8 \\ 8 & 10 \end{bmatrix}.
$$

$X^TX$ has eigenvalues $18$ (direction $(1, 1)$) and $2$ (direction $(1, -1)$), so $\sigma_1 = 3\sqrt2$, $\sigma_2 = \sqrt2$, with variances $\lambda_1 = 6$, $\lambda_2 = \tfrac23$. The first principal component $v_1 = \tfrac{1}{\sqrt2}(1, 1)$ explains $18/20 = 90\%$ of the variance. Scores along $v_1$: $Xv_1 = \tfrac{1}{\sqrt2}(3, 3, -3, -3)$.
</div>

## Explained variance and choosing $k$

The fraction of variance explained by the first $k$ components is $\dfrac{\sigma_1^2 + \dots + \sigma_k^2}{\sigma_1^2 + \dots + \sigma_d^2}$, exactly the "energy" ratio of Lesson 11-03. Pick the smallest $k$ reaching a threshold (say $90\%$ or $95\%$), or use the elbow of the scree plot.

<div class="textbook-statement" markdown="1">
**Remember (direction of largest variance).** The unit direction $u$ that maximizes the variance of the projections $u^TCu$ is the eigenvector $v_1$ for the largest eigenvalue $\lambda_1$ of the covariance matrix $C$, and the variance along it is exactly $\lambda_1$. Keeping only $v_1$ retains the fraction

$$
\frac{\lambda_1}{\lambda_1 + \lambda_2 + \dots + \lambda_d} = \frac{\lambda_1}{\operatorname{tr} C}
$$

of the variance. Example: $C = \begin{bmatrix} 10 & 6 \\ 6 & 5 \end{bmatrix}$ has $\lambda_1 = 14$, $\lambda_2 = 1$ (trace $15$, determinant $14$), so $v_1 \parallel (3, 2)$ keeps $14/15 \approx 93.3\%$ of the variance.
</div>

**Standardization.** PCA is sensitive to units: a feature in meters and one in millimeters give very different results. When features have different units, divide each column of $X$ by its standard deviation before PCA (equivalent to PCA on the correlation matrix).

## Application: dimensionality reduction and visualization

- **Visualization.** Project high-dimensional data (images, gene expression, embeddings) onto the first two principal components to plot it in the plane.
- **Eigenfaces.** Each $64 \times 64$ face image is a vector in $\mathbb{R}^{4096}$; a few dozen principal components suffice for recognition and decent reconstruction.
- **Link to deep learning.** PCA is a *linear autoencoder*: encode $z = V_k^T(x - \mu)$, decode $\hat x = \mu + V_kz$, and Theorem 1 says this is the linear encoder–decoder pair with the smallest reconstruction error (Deep Learning course, Chapter 12).

```python
import numpy as np
X = np.array([[3., 2.], [2., 3.], [0., -1.], [-1., 0.]])
Xc = X - X.mean(axis=0)
U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
print(Vt[0], s**2 / (s**2).sum())      # ±[0.707, 0.707], [0.9, 0.1]
```

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter11/pca.html?lang=en" title="Interactive: PCA on a point cloud" description="Drag the points and see the principal axes PC1, PC2 and the variance kept." height="660px" %}

### Short video: PCA: the direction of largest variance

{% include reel.html src="pca-rotating-axis.mp4" caption="Four points (3; 2), (2; 3), (0; −1), (−1; 0), mean μ = (1; 1). Rotate a trial axis and measure the variance of the projections: largest 6 at 45°, along v₁ = (1; 1)/√2; smallest 2/3 at 135°. v₁ explains 90% of the variance. Scores along v₁: (3; 3; −3; −3)/√2. Silent version; on-screen text in Vietnamese." %}

### Short video: PCA is the eigenvectors of the covariance matrix

{% include reel.html src="pca-covariance-eigen.mp4" caption="200 points with covariance matrix Σ = [10 6; 6 5]. Rotate a trial axis: the projected variance uᵀΣu is largest, 14, at 33.7° and smallest, 1, in the perpendicular direction. Σ maps the unit circle to an ellipse; only the directions (3; 2) and (2; −3) are not turned: they are the eigenvectors. λ² − 15λ + 14 = 0 gives λ = 14 and 1, so the main axis keeps 14/15 ≈ 93.3% of the variance. Compare regression of y on x (slope 0.6), x on y (5/6) and the principal axis (2/3). Rescaling y × 10 turns the axis to 83° (99.5%), so standardize first. Silent version; on-screen text in Vietnamese." %}

## Exercises

**Exercise 1.** Do PCA on the three points $(1, 0)$, $(0, 1)$, $(2, 2)$: find the mean, the first principal component and the explained variance ratio.

<details>
<summary>Answer</summary>

$\mu = (1, 1)$, $X = \begin{bmatrix} 0 & -1 \\ -1 & 0 \\ 1 & 1 \end{bmatrix}$, $X^TX = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ with eigenvalues $3$ (direction $(1, 1)$) and $1$ (direction $(1, -1)$). $v_1 = \tfrac{1}{\sqrt2}(1, 1)$ explains $3/4 = 75\%$ of the variance.

</details>

**Exercise 2.** Prove that the total variance $\operatorname{tr} C = \sum_i\lambda_i$ does not change under a rotation of the axes, and equals the sum of the variances of the original features.

<details>
<summary>Answer</summary>

$\operatorname{tr} C = \sum_i C_{ii}$ is the sum of the feature variances. The trace equals the sum of the eigenvalues, and $\operatorname{tr}(Q^TCQ) = \operatorname{tr}(C)$ for every orthogonal $Q$.

</details>

**Exercise 3.** Two features: height (m, variance $0.01$) and weight (kg, variance $100$), with correlation $0.7$. Without standardization, which direction does the first principal component nearly match? Why standardize?

<details>
<summary>Answer</summary>

Almost the weight axis, because its variance is $10^4$ times larger: the result reflects the units, not the structure. After standardization, the correlation matrix $\begin{bmatrix} 1 & 0.7 \\ 0.7 & 1 \end{bmatrix}$ gives $v_1 = \tfrac{1}{\sqrt2}(1, 1)$ explaining $85\%$.

</details>

**Exercise 4 (programming).** Run PCA on the Iris data set ($150$ points, $4$ features, in cm), plot the explained variance ratios and the projection onto the first two components, colored by species.

<details>
<summary>Answer</summary>

Without standardization the explained variance ratios are about $92\%, 5\%, 2\%, 0.5\%$: the first two components keep about $98\%$. In the projection, *setosa* is clearly separated, and the other two species partly overlap.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- PCA: center, $X = U\Sigma V^T$; the principal components are the columns of $V$, with variances $\sigma_i^2/(n - 1)$.
- $v_1$ is the direction of largest variance; $\operatorname{span}(v_1, \dots, v_k)$ is the best-fitting $k$-dimensional subspace in perpendicular distance.
- Explained variance ratio $\sum_{i \le k}\sigma_i^2/\sum\sigma_i^2$; standardize when features have different units.
- PCA is the optimal linear autoencoder.
</div>
