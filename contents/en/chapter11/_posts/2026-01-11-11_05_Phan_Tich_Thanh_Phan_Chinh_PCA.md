---
layout: post
title: "Principal Component Analysis (PCA)"
chapter: '11'
order: 5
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

## 1. Opening Problem

Consider four data points in the plane: $(3, 2)$, $(2, 3)$, $(0, -1)$, $(-1, 0)$. They lie near the line in direction $(1, 1)$ passing through the center $(1, 1)$.

**Question:** If we may keep only **one** number per point, along which direction should we take coordinates to lose the least information, and how does the SVD compute that direction?

## 2. Intuition and Exploration

Lesson 10-06 answered this: the direction retaining the most information is the direction of largest variance, the top eigenvector of the covariance matrix. **PCA** (Principal Component Analysis) is the full procedure built on this idea, and the SVD computes it directly without forming the covariance matrix.

**The PCA procedure** for $n$ data points $x_1, \dots, x_n \in \mathbb{R}^d$:

1. **Center**: $\mu = \tfrac1n\sum x_j$; form the $n \times d$ matrix $X$ whose $j$-th row is $(x_j - \mu)^T$.
2. **Covariance**: $C = \dfrac{1}{n - 1}X^TX$ (symmetric, positive semidefinite).
3. **SVD**: $X = U\Sigma V^T$. Then $C = V\dfrac{\Sigma^T\Sigma}{n - 1}V^T$: the columns $v_1, \dots, v_d$ of $V$ are the **principal components**, and the variance along $v_i$ is $\lambda_i = \dfrac{\sigma_i^2}{n - 1}$.
4. **Project**: the new coordinates (scores) are $Z_k = XV_k = U_k\Sigma_k$, of size $n \times k$.

**Standardization.** PCA is sensitive to units: a feature in meters and one in millimeters give very different results. When features have different units, divide each column of $X$ by its standard deviation before PCA (equivalent to PCA on the correlation matrix).

{% include interactive-frame.html path="interactives/chapter11/pca.html?lang=en" title="Interactive: PCA on a point cloud" description="Drag the points and see the principal axes PC1, PC2 and the variance kept." height="660px" %}

### Short video: PCA: the direction of largest variance

{% include reel.html src="pca-rotating-axis.mp4" caption="Four points (3; 2), (2; 3), (0; −1), (−1; 0), mean μ = (1; 1). Rotate a trial axis and measure the variance of the projections: largest 6 at 45°, along v₁ = (1; 1)/√2; smallest 2/3 at 135°. v₁ explains 90% of the variance. Scores along v₁: (3; 3; −3; −3)/√2. Silent version; on-screen text in Vietnamese." %}

### Short video: PCA is the eigenvectors of the covariance matrix

{% include reel.html src="pca-covariance-eigen.mp4" caption="200 points with covariance matrix Σ = [10 6; 6 5]. Rotate a trial axis: the projected variance uᵀΣu is largest, 14, at 33.7° and smallest, 1, in the perpendicular direction. Σ maps the unit circle to an ellipse; only the directions (3; 2) and (2; −3) are not turned: they are the eigenvectors. λ² − 15λ + 14 = 0 gives λ = 14 and 1, so the main axis keeps 14/15 ≈ 93.3% of the variance. Compare regression of y on x (slope 0.6), x on y (5/6) and the principal axis (2/3). Rescaling y × 10 turns the axis to 83° (99.5%), so standardize first. Silent version; on-screen text in Vietnamese." %}

## 3. Formal Definitions and Main Results

<div class="textbook-theorem" markdown="1">
**Theorem 1.** The unit direction $u$ maximizing the variance of the projections $\tfrac{1}{n-1}\sum_j((x_j - \mu)^Tu)^2 = u^TCu$ is $v_1$; among directions orthogonal to $v_1, \dots, v_{k-1}$, the maximizer is $v_k$. The $k$-dimensional subspace $\operatorname{span}(v_1, \dots, v_k)$ minimizes the sum of squared distances from the (centered) points to it.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The first part is Theorems 1 and 2 of Lesson 10-06 applied to $C$. For the second: the sum of squared distances to a subspace $S$ is $\lVert X - XP_S \rVert_F^2$, where $XP_S$ has rank $\le k$. By Eckart–Young (Lesson 11-03), the minimum is attained when $XP_S = X_k = XV_kV_k^T$, i.e. $S = \operatorname{span}(v_1, \dots, v_k)$.
</div>

So PCA is both "the direction of largest variance" and "the best-fitting plane in perpendicular distance", unlike regression (Chapter 08), which measures distance only vertically.

The fraction of variance explained by the first $k$ components is $\dfrac{\sigma_1^2 + \dots + \sigma_k^2}{\sigma_1^2 + \dots + \sigma_d^2}$, exactly the "energy" ratio of Lesson 11-03. Pick the smallest $k$ reaching a threshold (say $90\%$ or $95\%$), or use the elbow of the scree plot.

<div class="textbook-statement" markdown="1">
**Remember (direction of largest variance).** The unit direction $u$ that maximizes the variance of the projections $u^TCu$ is the eigenvector $v_1$ for the largest eigenvalue $\lambda_1$ of the covariance matrix $C$, and the variance along it is exactly $\lambda_1$. Keeping only $v_1$ retains the fraction

$$
\frac{\lambda_1}{\lambda_1 + \lambda_2 + \dots + \lambda_d} = \frac{\lambda_1}{\operatorname{tr} C}
$$

of the variance. Example: $C = \begin{bmatrix} 10 & 6 \\ 6 & 5 \end{bmatrix}$ has $\lambda_1 = 14$, $\lambda_2 = 1$ (trace $15$, determinant $14$), so $v_1 \parallel (3, 2)$ keeps $14/15 \approx 93.3\%$ of the variance.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (the motivating example).** $\mu = (1, 1)$, and

$$
X = \begin{bmatrix} 2 & 1 \\ 1 & 2 \\ -1 & -2 \\ -2 & -1 \end{bmatrix}, \qquad X^TX = \begin{bmatrix} 10 & 8 \\ 8 & 10 \end{bmatrix}, \qquad C = \frac13\begin{bmatrix} 10 & 8 \\ 8 & 10 \end{bmatrix}.
$$

$X^TX$ has eigenvalues $18$ (direction $(1, 1)$) and $2$ (direction $(1, -1)$), so $\sigma_1 = 3\sqrt2$, $\sigma_2 = \sqrt2$, with variances $\lambda_1 = 6$, $\lambda_2 = \tfrac23$. The first principal component $v_1 = \tfrac{1}{\sqrt2}(1, 1)$ explains $18/20 = 90\%$ of the variance. Scores along $v_1$: $Xv_1 = \tfrac{1}{\sqrt2}(3, 3, -3, -3)$.
</div>

## 5. Applications

- **Visualization.** Project high-dimensional data (images, gene expression, embeddings) onto the first two principal components to plot it in the plane.
- **Eigenfaces.** Each $64 \times 64$ face image is a vector in $\mathbb{R}^{4096}$; a few dozen principal components suffice for recognition and decent reconstruction.
- **Analyzing multi-dimensional voting records (U.S. Supreme Court, 1994–2005).** Consider the $9 \times 911$ matrix $A$ recording how $9$ justices voted across $911$ cases ($+1$ with the majority, $-1$ in the minority). Its SVD reveals that just the first two left singular vectors ($\mathbf{u}_1, \mathbf{u}_2$) capture most of the structure: $\mathbf{u}_1$ reflects broad consensus, while projections onto $\mathbf{u}_2$ naturally order all $9$ justices along a one-dimensional ideological spectrum without any prior political labels.
- **Link to deep learning.** PCA is a *linear autoencoder*: encode $z = V_k^T(x - \mu)$, decode $\hat x = \mu + V_kz$, and Theorem 1 says this is the linear encoder–decoder pair with the smallest reconstruction error (Deep Learning course, Chapter 12).

```python
import numpy as np
X = np.array([[3., 2.], [2., 3.], [0., -1.], [-1., 0.]])
Xc = X - X.mean(axis=0)
U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
print(Vt[0], s**2 / (s**2).sum())      # ±[0.707, 0.707], [0.9, 0.1]
```

## 6. Exercises and Extensions

### Tier 1: Computational

1. Find the sample mean $\mu$ and the centered matrix $X$ for the three points $(2, 4)$, $(4, 2)$, $(6, 6)$.

<details markdown="1">
<summary>Answer</summary>

The mean is $\mu = \left(\frac{2+4+6}{3}, \frac{4+2+6}{3}\right) = (4, 4)$. Subtracting $\mu$ from each point gives the centered matrix $X = \begin{bmatrix} -2 & 0 \\ 0 & -2 \\ 2 & 2 \end{bmatrix}$.

</details>

### Tier 2: Conceptual

2. Why must we subtract the mean $\mu$ (center the data at the origin) before running PCA? What happens if we apply SVD directly to an uncentered data matrix whose point cloud sits far from the origin?

<details markdown="1">
<summary>Answer</summary>

Without centering, the first singular vector $v_1$ tries to find the line **through the origin** $(0, 0)$ closest to the cloud—meaning it points from the origin toward the mean $\mu$, rather than capturing the direction of largest spread within the data cloud itself.

</details>

### Tier 3: Analytical & Proofs

3. Prove that the principal components $v_1, \dots, v_d$ are orthogonal, and that the projected score vectors $z_i = X v_i$ and $z_j = X v_j$ ($i \ne j$) are uncorrelated (i.e., $z_i^T z_j = 0$).

<details markdown="1">
<summary>Answer</summary>

Since $X = U \Sigma V^T$ with $V$ orthogonal, the columns $v_1, \dots, v_d$ are orthonormal ($v_i^T v_j = 0$ for $i \ne j$). Moreover, $z_i = X v_i = \sigma_i u_i$ and $z_j = X v_j = \sigma_j u_j$. Because $U$ is orthogonal, $z_i^T z_j = \sigma_i \sigma_j u_i^T u_j = 0$ whenever $i \ne j$.

</details>

### Tier 4: Comparative & Critical Thinking

4. Compare the least-squares regression line (minimizing vertical squared residuals in $y$) with the first principal component PC1 (minimizing perpendicular squared distances to the line) on the same 2D dataset $(x, y)$. When do these two lines differ noticeably?

<details markdown="1">
<summary>Answer</summary>

Linear regression minimizes $\sum (y_i - \hat y_i)^2$ vertically, treating $x$ as noiseless and breaking symmetry between $x$ and $y$. PC1 minimizes $\sum d_\perp(x_i, y_i)^2$ perpendicularly, treating both axes symmetrically (though depending on unit scales). When the scatter is wide and the axes have different scales (or the slope is not near zero), the two lines diverge substantially.

</details>

### Tier 5: Exploratory

5. When reducing dimension from $d = 1000$ to $k = 50$ via PCA before feeding data into a classifier, you lose $5\%$ of the variance while gaining speed and reducing overfitting. Describe a realistic scenario where that discarded $5\%$ variance actually contains the most important signal for separating two classes.

---

**Additional Practice.**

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

**Exercise 5.** Perform PCA on the four centered points $(-2, -2)$, $(-1, 1)$, $(1, -1)$, $(2, 2)$: compute $X^T X$, both principal directions, and the proportion of variance explained by the first principal component.

<details markdown="1">
<summary>Answer</summary>

With $X = \begin{bmatrix} -2 & -2 \\ -1 & 1 \\ 1 & -1 \\ 2 & 2 \end{bmatrix}$, we get $X^T X = \begin{bmatrix} 10 & 6 \\ 6 & 10 \end{bmatrix}$. Its eigenvalues are $\lambda_1 = 16$ with $v_1 = \frac{1}{\sqrt{2}}(1, 1)$ and $\lambda_2 = 4$ with $v_2 = \frac{1}{\sqrt{2}}(1, -1)$. The first principal component is $v_1 = \frac{1}{\sqrt{2}}(1, 1)$, explaining $16 / (16 + 4) = 80\%$ of the total variance.

</details>

**Exercise 6.** A centered dataset of $n = 10$ samples in $\mathbb{R}^3$ has data matrix $X$ with singular values $\sigma_1 = 6$, $\sigma_2 = 3$, $\sigma_3 = 1$. Find the sample variances along the three principal components and the total sample variance.

<details markdown="1">
<summary>Answer</summary>

The sample variance along the $i$-th principal component is $\lambda_i = \frac{\sigma_i^2}{n - 1} = \frac{\sigma_i^2}{9}$. Thus $\lambda_1 = 36/9 = 4$, $\lambda_2 = 9/9 = 1$, $\lambda_3 = 1/9$, and the total sample variance is $4 + 1 + 1/9 = 46/9 \approx 5.11$.

</details>

**Exercise 7.** Two features have sample covariance matrix $C = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$. Find the first principal component $v_1$ and the percentage of variance it explains.

<details markdown="1">
<summary>Answer</summary>

$\operatorname{tr} C = 7$ and $\det C = 6$, so the eigenvalues of $C$ are $\lambda_1 = 6$ and $\lambda_2 = 1$. The unit eigenvector for $\lambda_1 = 6$ is $v_1 = \frac{1}{\sqrt{5}}(2, 1)^T$, capturing $6 / (6 + 1) = 6/7 \approx 85.7\%$ of the variance.

</details>

**Exercise 8.** For the $4$ points in Exercise 5, compute the $1$D projections $z = Xv_1$, the $2$D reconstructions $\hat{X} = z v_1^T$, and the total squared reconstruction error $\|X - \hat{X}\|_F^2$.

<details markdown="1">
<summary>Answer</summary>

With $v_1 = \frac{1}{\sqrt{2}}(1, 1)^T$, $z = Xv_1 = (-2\sqrt{2},\, 0,\, 0,\, 2\sqrt{2})^T$. The reconstructions $\hat{X} = z v_1^T$ are $(-2, -2)$, $(0, 0)$, $(0, 0)$, $(2, 2)$. The residual rows of $X - \hat{X}$ are $(0, 0)$, $(-1, 1)$, $(1, -1)$, $(0, 0)$, so $\|X - \hat{X}\|_F^2 = 2 + 2 = 4 = \sigma_2^2$.

</details>

**Exercise 9.** Suppose a dataset with two equal-variance features $(x_1, x_2)$ has $x_1$ accidentally duplicated into a third column $(x_1, x_2, x_1)$. How does this affect the total variance and the first principal component?

<details markdown="1">
<summary>Answer</summary>

The total variance increases by $\operatorname{Var}(x_1)$, and $x_1$ receives double weight in $X^T X$, pulling the first principal component toward the duplicated feature even though no new information was added.

</details>

**Exercise 10 (advanced).** Prove that among all unit vectors $v \in \mathbb{R}^d$, the direction maximizing the projected sample variance $\frac{1}{n-1}\|Xv\|_2^2$ is the first right singular vector $v_1$ of the centered data matrix $X$, with maximum variance $\frac{\sigma_1^2}{n-1}$.

<details markdown="1">
<summary>Answer</summary>

Write $X = U\Sigma V^T$. Since $U$ and $V = [v_1\ \dots\ v_d]$ are orthogonal, let $c = V^T v$, so $\|c\|_2 = \|v\|_2 = 1$ and
$$\|Xv\|_2^2 = \|U\Sigma V^T v\|_2^2 = \|\Sigma c\|_2^2 = \sum_{i=1}^r \sigma_i^2 c_i^2 \le \sigma_1^2 \sum_{i=1}^d c_i^2 = \sigma_1^2.$$
Equality holds at $c = (\pm 1, 0, \dots, 0)^T$, i.e., $v = \pm v_1$, giving maximum projected variance $\frac{\sigma_1^2}{n-1}$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- PCA: center, $X = U\Sigma V^T$; the principal components are the columns of $V$, with variances $\sigma_i^2/(n - 1)$.
- $v_1$ is the direction of largest variance; $\operatorname{span}(v_1, \dots, v_k)$ is the best-fitting $k$-dimensional subspace in perpendicular distance.
- Explained variance ratio $\sum_{i \le k}\sigma_i^2/\sum\sigma_i^2$; standardize when features have different units.
- PCA is the optimal linear autoencoder.
</div>
