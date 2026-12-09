---
layout: post
title: "The Singular Value Decomposition: A Geometric View"
chapter: '11'
order: 1
lang: en
categories:
- chapter11
lesson_type: required
excerpt: "Every matrix is a rotation, a stretch along the axes, and another rotation: A = UΣVᵀ maps the unit circle to an ellipse with semi-axes σᵢuᵢ."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- state the singular value decomposition (SVD) $A = U\Sigma V^T$ for any real matrix;
- explain the SVD as three steps: rotate ($V^T$), stretch along the axes ($\Sigma$), rotate ($U$);
- read off from the SVD the image of the unit circle, the rank, and the norm $\max_{\lVert x \rVert = 1}\lVert Ax \rVert$.

</div>

## 1. Opening Problem

The matrix $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$ is not symmetric, so it has no orthonormal eigenbasis. Yet if we apply $A$ to the entire unit circle $\lVert x \rVert = 1$ in $\mathbb{R}^2$, the image is an ellipse—and every ellipse has two perpendicular axes.

**Question:** Which perpendicular unit vectors on the unit circle are sent to the ends of the ellipse's perpendicular axes, and more generally, can every $m \times n$ matrix $A$ be decomposed into rotations and axis-aligned stretches?

## 2. Intuition and Exploration

For $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$, the two **perpendicular** unit vectors $v_1 = \tfrac{1}{\sqrt2}(1, 1)$ and $v_2 = \tfrac{1}{\sqrt2}(1, -1)$ are sent to:

$$
Av_1 = \tfrac{1}{\sqrt2}(3, 9) = 3\sqrt5\cdot\tfrac{1}{\sqrt{10}}(1, 3), \qquad Av_2 = \tfrac{1}{\sqrt2}(3, -1) = \sqrt5\cdot\tfrac{1}{\sqrt{10}}(3, -1),
$$

which are also **perpendicular**! So $A$ maps one pair of perpendicular directions to another pair of perpendicular directions, stretching by $\sigma_1 = 3\sqrt5 \approx 6.71$ and $\sigma_2 = \sqrt5 \approx 2.24$.

Reading $Ax = U(\Sigma(V^Tx))$ from right to left reveals the geometry of any linear map:

1. **$V^Tx$ (rotate/reflect in the domain):** rotate so that the special input directions $v_1, \dots, v_n$ line up with the standard coordinate axes $e_1, \dots, e_n$.
2. **$\Sigma$ (stretch along axes):** stretch along the $i$-th axis by $\sigma_i$ (and delete the axes $i > r$, changing dimension from $n$ to $m$).
3. **$U$ (rotate/reflect in the codomain):** rotate the coordinate axes $e_i$ to the output directions $u_i$.

So the image of the unit sphere under $A$ is always an **ellipse** (ellipsoid) with semi-axes $\sigma_1u_1, \dots, \sigma_ru_r$. For a rank-1 matrix, the ellipse collapses to a line segment.

Compare with diagonalization: $A = PDP^{-1}$ uses **one** basis (usually not orthogonal) for both input and output, and does not always exist. The SVD uses **two** different orthonormal bases, and always exists, even for rectangular matrices.

{% include interactive-frame.html path="interactives/chapter11/svd.html?mode=geo&t=0&lang=en" title="Interactive: SVD as rotate, stretch, rotate" description="Drag the step slider to watch Vᵀ, Σ and U turn the circle into an ellipse." height="640px" %}

### Short video: SVD: from a circle to an ellipse in three steps

{% include reel.html src="svd-three-steps.mp4" caption="A = [3 0; 4 5] = U Σ Vᵀ. Step 1: Vᵀ rotates by −45°, bringing v₁, v₂ onto the coordinate axes. Step 2: Σ stretches along the two axes by 3√5 and √5. Step 3: U rotates by about 71.6°, bringing the ellipse axes to the directions u₁, u₂. The semi-axes of the ellipse are the singular values. Silent version; on-screen text in Vietnamese." %}

## 3. Formal Definitions and Main Results

<div class="textbook-theorem" markdown="1">
**Theorem 1 (SVD).** Every real $m \times n$ matrix $A$ of rank $r$ can be written as

$$
A = U\Sigma V^T,
$$

where $U$ ($m \times m$) and $V$ ($n \times n$) are orthogonal and $\Sigma$ ($m \times n$) has entries $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0$ in positions $(i, i)$ and zeros elsewhere. The $\sigma_i$ are the **singular values**; the columns $v_i$ of $V$ and $u_i$ of $U$ are the **right** and **left singular vectors**, and

$$
Av_i = \sigma_iu_i \quad (i \le r), \qquad Av_i = 0 \quad (i > r).
$$
</div>

The proof (and how to compute it) is in Lesson 11-02: the $v_i$ are eigenvectors of the symmetric matrix $A^TA$, and the $\sigma_i^2$ are its eigenvalues.

Written column by row, the SVD is a sum of rank-1 matrices:

$$
A = \sigma_1u_1v_1^T + \sigma_2u_2v_2^T + \dots + \sigma_ru_rv_r^T.
$$

From the SVD, you can read off key matrix invariants at once:

- **Rank**: $r$ = the number of nonzero singular values.
- **Norm**: $\max_{\lVert x \rVert = 1}\lVert Ax \rVert = \sigma_1$, attained at $x = v_1$ (Exercise 4, Lesson 10-06). The smallest stretch (for a square matrix) is $\sigma_n$.
- **The four subspaces**: $u_1, \dots, u_r$ is an orthonormal basis of $\operatorname{Col}(A)$; $v_{r+1}, \dots, v_n$ of $\operatorname{Null}(A)$; likewise $v_1, \dots, v_r$ for $\operatorname{Row}(A)$ and $u_{r+1}, \dots, u_m$ for $\operatorname{Null}(A^T)$.
- **Determinant** (square matrices): $\lvert\det A\rvert = \sigma_1\sigma_2\cdots\sigma_n$, the area (volume) of the image ellipse divided by that of the unit circle.
- **Condition number**: $\kappa(A) = \sigma_1/\sigma_n$ (Lesson 08-05).

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (the motivating example).** For $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$:

$$
A = \underbrace{\frac{1}{\sqrt{10}}\begin{bmatrix} 1 & 3 \\ 3 & -1 \end{bmatrix}}_{U}\underbrace{\begin{bmatrix} 3\sqrt5 & 0 \\ 0 & \sqrt5 \end{bmatrix}}_{\Sigma}\underbrace{\frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}}_{V^T}.
$$

Check: $\det A = 15 = \sigma_1\sigma_2 \cdot \det U \cdot \det V = 15 \cdot (-1)(-1)$. The image ellipse has long semi-axis $3\sqrt5$ along $(1, 3)$ and short semi-axis $\sqrt5$ along $(3, -1)$.
</div>

## 5. Applications

In **continuum mechanics**, the deformation gradient $F$ at a point tells what a tiny ball of material is turned into. The SVD $F = U\Sigma V^T$ separates the deformation into rotations (which do not change the material) and a stretch along the **principal directions** by the factors $\sigma_i$; only the stretch creates stress. Soft-body simulators in **computer graphics** (cloth, character bodies) compute an SVD per element every frame to isolate rigid rotation from elastic strain.

## 6. Exercises and Extensions

### Tier 1: Computational

1. Find the singular values $\sigma_1, \sigma_2$ and spectral norm $\lVert A \rVert_2$ of the diagonal matrix $A = \begin{bmatrix} -5 & 0 \\ 0 & 2 \end{bmatrix}$.

<details markdown="1">
<summary>Answer</summary>

The singular values are the absolute values of the diagonal entries in decreasing order: $\sigma_1 = 5$, $\sigma_2 = 2$. The spectral norm is $\lVert A \rVert_2 = \sigma_1 = 5$.

</details>

### Tier 2: Conceptual

2. If a $4 \times 3$ matrix $A$ has exactly two nonzero singular values ($\sigma_1 = 7, \sigma_2 = 3, \sigma_3 = 0$), what are the dimensions of the four fundamental subspaces $\operatorname{Col}(A)$, $\operatorname{Row}(A)$, $\operatorname{Null}(A)$, and $\operatorname{Null}(A^T)$?

<details markdown="1">
<summary>Answer</summary>

The rank of $A$ is $r = 2$. Therefore $\dim \operatorname{Col}(A) = \dim \operatorname{Row}(A) = 2$, $\dim \operatorname{Null}(A) = n - r = 3 - 2 = 1$, and $\dim \operatorname{Null}(A^T) = m - r = 4 - 2 = 2$.

</details>

### Tier 3: Analytical & Proofs

3. Prove that for every $n \times n$ orthogonal matrix $Q$, all singular values of $Q$ equal $1$.

<details markdown="1">
<summary>Answer</summary>

We can write $Q = Q \cdot I_n \cdot I_n^T$ directly. Since $Q$ and $I_n$ are orthogonal and $\Sigma = I_n$ has non-negative decreasing diagonal entries all equal to $1$, this is an SVD of $Q$, so $\sigma_1 = \dots = \sigma_n = 1$.

</details>

### Tier 4: Comparative & Critical Thinking

4. Compare eigendecomposition $A = PDP^{-1}$ and the singular value decomposition $A = U\Sigma V^T$ in terms of: existence conditions, applicable matrix shapes, orthogonality of bases, and geometric interpretation.

<details markdown="1">
<summary>Answer</summary>

Diagonalization applies only to square matrices with $n$ linearly independent eigenvectors (and $P$ is usually not orthogonal), using the same basis for both input and output. The SVD exists for **every** real $m \times n$ matrix, always uses **two** orthonormal bases ($V$ in the domain and $U$ in the codomain), and always decomposes the map into rotate–stretch–rotate.

</details>

### Tier 5: Exploratory

5. When a matrix $A$ is scaled by a nonzero scalar $c \ne 0$, how do its singular values and its left and right singular vectors change (especially when $c < 0$)? Explain the geometric effect on the image ellipse.

---

**Additional Practice.**

**Exercise 1.** Write the SVD of $\begin{bmatrix} 3 & 0 \\ 0 & -2 \end{bmatrix}$.

<details>
<summary>Answer</summary>

$\sigma_1 = 3$, $\sigma_2 = 2$. Take $V = I$, $\Sigma = \operatorname{diag}(3, 2)$, $U = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$: the minus sign goes into $U$ because singular values are always nonnegative.

</details>

**Exercise 2.** Write the SVD of the rank-1 matrix $\begin{bmatrix} 2 & 2 \\ 1 & 1 \end{bmatrix}$ as $\sigma_1u_1v_1^T$. What is the image of the unit circle?

<details>
<summary>Answer</summary>

$A = (2, 1)(1, 1)^T$, so $\sigma_1 = \lVert(2, 1)\rVert\,\lVert(1, 1)\rVert = \sqrt{10}$, $u_1 = \tfrac{1}{\sqrt5}(2, 1)$, $v_1 = \tfrac{1}{\sqrt2}(1, 1)$, $\sigma_2 = 0$. The image of the circle is the segment from $-\sqrt{10}\,u_1$ to $\sqrt{10}\,u_1$.

</details>

**Exercise 3.** For a symmetric positive definite $A$, show that the SVD coincides with the orthogonal diagonalization $A = Q\Lambda Q^T$. What if $A$ is symmetric with a negative eigenvalue?

<details>
<summary>Answer</summary>

With $\lambda_i > 0$, take $U = V = Q$, $\Sigma = \Lambda$. If some $\lambda_i < 0$: $\sigma_i = \lvert\lambda_i\rvert$, with $u_i = -q_i$, $v_i = q_i$ (then reorder in decreasing order).

</details>

**Exercise 4.** Prove: for square $A$, $\lvert\det A\rvert = \sigma_1\cdots\sigma_n$.

<details>
<summary>Answer</summary>

$\det A = \det U\det\Sigma\det V^T$ with $\det U, \det V = \pm1$ (orthogonal matrices), so $\lvert\det A\rvert = \det\Sigma = \prod\sigma_i$.

</details>

**Exercise 5.** Write a full SVD $A = U\Sigma V^T$ of $A = \begin{bmatrix} 0 & 4 \\ -3 & 0 \end{bmatrix}$.

<details markdown="1">
<summary>Answer</summary>

Notice $Ae_2 = 4e_1$ and $Ae_1 = -3e_2$. Thus $\sigma_1 = 4$, $\sigma_2 = 3$, right singular vectors $v_1 = e_2 = (0, 1)$, $v_2 = e_1 = (1, 0)$, and left singular vectors $u_1 = e_1 = (1, 0)$, $u_2 = -e_2 = (0, -1)$. Hence
$$U = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}, \quad \Sigma = \begin{bmatrix} 4 & 0 \\ 0 & 3 \end{bmatrix}, \quad V = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}.$$

</details>

**Exercise 6.** Write the SVD of the rank-$1$ matrix $A = \begin{bmatrix} 3 & 4 \\ 6 & 8 \end{bmatrix}$ in the form $\sigma_1 u_1 v_1^T$, and describe the image of the unit circle under $A$.

<details markdown="1">
<summary>Answer</summary>

Since $A = \begin{bmatrix} 1 \\ 2 \end{bmatrix}\begin{bmatrix} 3 & 4 \end{bmatrix}$, we have $\sigma_1 = \sqrt{1^2+2^2}\,\sqrt{3^2+4^2} = 5\sqrt{5}$, $u_1 = \frac{1}{\sqrt{5}}(1, 2)^T$, $v_1 = \frac{1}{5}(3, 4)^T$, and $\sigma_2 = 0$. The image of the unit circle is the line segment from $-5\sqrt{5}\,u_1$ to $5\sqrt{5}\,u_1$, i.e. from $(-5, -10)$ to $(5, 10)$.

</details>

**Exercise 7.** A $3 \times 3$ matrix $A$ has singular values $\sigma_1 = 6$, $\sigma_2 = 2$, $\sigma_3 = 0$. Find $\operatorname{rank}(A)$, the spectral norm $\|A\|_2$, the Frobenius norm $\|A\|_F$, and state whether $A$ is invertible.

<details markdown="1">
<summary>Answer</summary>

- $\operatorname{rank}(A) = 2$ (number of positive singular values).
- $\|A\|_2 = \sigma_1 = 6$.
- $\|A\|_F = \sqrt{\sigma_1^2 + \sigma_2^2 + \sigma_3^2} = \sqrt{36 + 4 + 0} = \sqrt{40} = 2\sqrt{10}$.
- Since $\sigma_3 = 0$, $\lvert\det A\rvert = \sigma_1\sigma_2\sigma_3 = 0$, so $A$ is singular (not invertible).

</details>

**Exercise 8.** Prove that if $A = U\Sigma V^T$ is an SVD of $A$, then $V\Sigma^T U^T$ is an SVD of $A^T$. Deduce that $A$ and $A^T$ have the same nonzero singular values.

<details markdown="1">
<summary>Answer</summary>

Taking transposes gives $A^T = (U\Sigma V^T)^T = V\Sigma^T U^T$. Since $V$ and $U$ are orthogonal and $\Sigma^T$ is diagonal with the same nonnegative entries $\sigma_1 \ge \dots \ge \sigma_r > 0$ on its main diagonal, $V\Sigma^T U^T$ is an SVD of $A^T$.

</details>

**Exercise 9.** Let $Q_1 \in \mathbb{R}^{m \times m}$ and $Q_2 \in \mathbb{R}^{n \times n}$ be orthogonal matrices. Prove that $Q_1 A Q_2$ has the exact same singular values as $A$.

<details markdown="1">
<summary>Answer</summary>

If $A = U\Sigma V^T$ is an SVD of $A$, then $Q_1 A Q_2 = (Q_1 U)\Sigma(Q_2^T V)^T$. Because products of orthogonal matrices are orthogonal, $Q_1 U$ and $Q_2^T V$ are orthogonal, so this is an SVD of $Q_1 A Q_2$ with the same $\Sigma$ (and hence the same singular values).

</details>

**Exercise 10 (advanced).** Use the SVD $A = U\Sigma V^T$ to prove that $\|A\|_F^2 = \operatorname{tr}(A^T A) = \sum_{i=1}^r \sigma_i^2$.

<details markdown="1">
<summary>Answer</summary>

We have $A^T A = (V\Sigma^T U^T)(U\Sigma V^T) = V(\Sigma^T \Sigma)V^T$. Because trace is invariant under orthogonal similarity,
$$\|A\|_F^2 = \sum_{i,j} a_{ij}^2 = \operatorname{tr}(A^T A) = \operatorname{tr}(V(\Sigma^T \Sigma)V^T) = \operatorname{tr}(\Sigma^T \Sigma) = \sum_{i=1}^r \sigma_i^2.$$

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Every matrix: $A = U\Sigma V^T = \sum_{i \le r}\sigma_iu_iv_i^T$, with $U, V$ orthogonal and $\sigma_1 \ge \dots \ge \sigma_r > 0$.
- $Av_i = \sigma_iu_i$: perpendicular directions $v_i$ go to perpendicular directions $u_i$.
- Geometry: rotate, stretch along axes, rotate; the unit circle becomes an ellipse with semi-axes $\sigma_iu_i$.
- The SVD gives the rank, the norm $\sigma_1$, $\lvert\det A\rvert$, the condition number, and orthonormal bases of the four subspaces.
</div>
