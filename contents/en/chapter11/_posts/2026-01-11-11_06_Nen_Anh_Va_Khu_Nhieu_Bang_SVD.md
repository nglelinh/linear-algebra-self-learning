---
layout: post
title: "Image Compression and Denoising with the SVD"
chapter: '11'
order: 6
lang: en
categories:
- chapter11
lesson_type: optional
excerpt: "Compress a grayscale image with its k largest singular values, measure storage and error as functions of k, and discard small singular values to remove noise."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- compress a grayscale image with a rank-$k$ approximation and compute the compression ratio;
- estimate the reconstruction error as a function of $k$ from the singular values;
- explain why discarding small singular values removes noise, and choose a cutoff.

</div>

This lesson is **optional** and is mostly programming practice on the results of Lesson 11-03.

## A motivating example

A $512 \times 512$ grayscale image is a matrix $A$ of $262{,}144$ numbers (brightness from $0$ to $255$). Natural images have structure: smooth regions, edges, repeated patterns. So the singular values of $A$ decay very fast, and the low-rank approximation $A_k$ (Lesson 11-03) with a few dozen terms already looks close to the original.

## Compression with the SVD

Storing $A_k = \sum_{i \le k}\sigma_iu_iv_i^T$ takes $k$ singular values, $k$ vectors $u_i \in \mathbb{R}^m$ and $k$ vectors $v_i \in \mathbb{R}^n$:

$$
\text{storage ratio} = \frac{k(m + n + 1)}{mn}.
$$

For $m = n = 512$, $k = 50$: $50 \cdot 1025 = 51{,}250$ numbers, about $19.6\%$ of the original. Compression only pays off when $k(m + n + 1) < mn$, i.e. $k < 255.75$ here.

The relative error (Eckart–Young):

$$
\frac{\lVert A - A_k \rVert_F}{\lVert A \rVert_F} = \sqrt{\frac{\sum_{i > k}\sigma_i^2}{\sum_i\sigma_i^2}}.
$$

In practice JPEG compresses much better than the SVD (it uses the discrete cosine transform on $8 \times 8$ blocks plus entropy coding). The SVD is still the clearest way to *see* low-rank approximation, and it underlies compression in other settings (neural network weight matrices, scientific data).

<div class="textbook-example" markdown="1">
**Example 1 (reading a singular value spectrum).** Suppose an image has $\sigma_i \approx 10^4 \cdot i^{-1}$ for $i = 1, \dots, 512$. The total is $\sum\sigma_i^2 \approx 10^8 \cdot \sum i^{-2} \approx 10^8 \cdot 1.64$, and the discarded part for $k = 50$ is $\sum_{i > 50}\sigma_i^2 \approx 10^8 \cdot 0.018$ (close to $\tfrac{1}{50}$). The relative error is $\approx\sqrt{0.018/1.64} \approx 10\%$. The faster the spectrum decays (the smoother the image), the smaller the error for the same $k$.
</div>

## Denoising by truncation

Suppose we observe $\tilde A = A + E$, where $A$ is the clean image (low rank or nearly so) and $E$ is independent random noise with standard deviation $s$ per pixel. Two facts:

- Noise has **no structure**: the energy of $E$ is spread evenly over all directions, so all singular values of $E$ are of similar size. Random matrix theory says the largest singular value of an $m \times n$ noise matrix is about $s(\sqrt m + \sqrt n)$.
- Signal **has structure**: the energy of $A$ is concentrated in a few large singular values.

So singular values of $\tilde A$ well above $s(\sqrt m + \sqrt n)$ are mostly signal; those below are mostly noise. **Truncation**, keeping only $\tilde A_k$ with $\sigma_k$ above the threshold, removes most of the noise while keeping most of the signal.

<div class="textbook-theorem" markdown="1">
**Remark (error after truncation).** If $A$ has rank $k$, then $\lVert \tilde A_k - A \rVert_F \le 2\sqrt{2k}\,\lVert E \rVert_2$ (by Eckart–Young and the triangle inequality). Meanwhile $\lVert \tilde A - A \rVert_F = \lVert E \rVert_F$, which is about $s\sqrt{mn}$. For small $k$, $\sqrt{k}\,\lVert E \rVert_2 \approx s\sqrt k(\sqrt m + \sqrt n)$ is far smaller.
</div>

<div class="textbook-proof" markdown="1">
**Sketch.** $\tilde A_k - A$ has rank $\le 2k$, so $\lVert \tilde A_k - A \rVert_F \le \sqrt{2k}\,\lVert \tilde A_k - A \rVert_2$. And $\lVert \tilde A_k - A \rVert_2 \le \lVert \tilde A_k - \tilde A \rVert_2 + \lVert \tilde A - A \rVert_2 = \sigma_{k+1}(\tilde A) + \lVert E \rVert_2 \le 2\lVert E \rVert_2$, since by Eckart–Young $\sigma_{k+1}(\tilde A) \le \lVert \tilde A - A \rVert_2$ ($A$ has rank $k$).
</div>

## Application: surveillance video and scientific data

- **Background subtraction.** Stack each frame of a fixed camera as a column of a matrix. The static background is nearly the same in every frame, so it is a very low-rank approximation (often rank $1$ to $3$); the residual $\tilde A - \tilde A_k$ contains the moving people and cars.
- **Denoising electron microscopy, MRI and spectral data.** Methods such as the optimal hard threshold of Gavish and Donoho (2014) choose the cutoff automatically from the matrix size and the estimated noise level.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter11/nen_anh.html?lang=en" title="Interactive: image compression and denoising with SVD" description="Drag k to keep the k largest singular values; add noise to see SVD denoising." height="600px" %}

## Exercises

**Exercise 1.** For a $1200 \times 800$ image, what is the largest $k$ for which compression pays off? What is the storage ratio for $k = 100$?

<details>
<summary>Answer</summary>

$k(2001) < 960{,}000$, i.e. $k \le 479$. For $k = 100$: $200{,}100/960{,}000 \approx 20.8\%$.

</details>

**Exercise 2.** An image has (rounded) singular values $\sigma_1 = 100$, $\sigma_2 = 40$, $\sigma_3 = 20$, and the rest have squared sum $100$. Compute the relative errors of $A_1$, $A_2$, $A_3$.

<details>
<summary>Answer</summary>

$\sum\sigma_i^2 = 10{,}000 + 1600 + 400 + 100 = 12{,}100$, $\lVert A \rVert_F = 110$. $A_1$: $\sqrt{2100}/110 \approx 0.42$; $A_2$: $\sqrt{500}/110 \approx 0.20$; $A_3$: $\sqrt{100}/110 \approx 0.09$.

</details>

**Exercise 3.** A $400 \times 400$ noise matrix $E$ has independent entries with standard deviation $s = 2$. Estimate $\lVert E \rVert_F$ and $\lVert E \rVert_2$.

<details>
<summary>Answer</summary>

$\lVert E \rVert_F^2 \approx 160{,}000 \cdot 4$, so $\lVert E \rVert_F \approx 800$. $\lVert E \rVert_2 \approx 2(\sqrt{400} + \sqrt{400}) = 80$. The noise energy is spread over $400$ directions, each with only $\sigma_i \le 80$.

</details>

**Exercise 4 (programming).** Take any grayscale image (or build a synthetic one from a few rectangles and a gradient), add Gaussian noise, and compare the error $\lVert \tilde A_k - A \rVert_F$ as a function of $k$. Is the best $k$ close to the number of singular values of $\tilde A$ above the threshold $s(\sqrt m + \sqrt n)$?

<details>
<summary>Answer</summary>

Use `U, s_, Vt = np.linalg.svd(At, full_matrices=False)` and `Ak = (U[:, :k] * s_[:k]) @ Vt[:k]`. The error falls as $k$ grows up to about the number of singular values above the threshold, then rises again as noise starts coming back in. For a low-rank synthetic image, the best $k$ usually equals or is very close to that count.

</details>

## Chapter 11 Problem Set (10 Problems)

1. Find the singular values of $A = \begin{pmatrix} 3 & 0 \\ 0 & -2 \end{pmatrix}$.
2. Compute an SVD of $A = \begin{pmatrix} 3 & 4 \end{pmatrix}$.
3. Compute the compact SVD of the rank-$1$ matrix $A = \begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}$.
4. Find the best rank-$1$ approximation to $A = \text{diag}(5, 2, 0.5)$ and its Frobenius error.
5. Compute the Moore–Penrose pseudoinverse $A^+$ of $A = (3, 4)^T$.
6. Find the minimum-norm solution to $x + 2y = 5$.
7. Prove nonzero singular values of $A$ are square roots of nonzero eigenvalues of $A^T A$.
8. Prove $\lVert A\rVert_F^2 = \sum_i \sigma_i^2$.
9. A $1000\times 1000$ image is compressed with rank-$50$ SVD. What fraction of storage is used?
10. Explain how right singular vectors $V$ of centered data $X$ equal the principal directions of $\tfrac{1}{n-1}X^T X$.

<details markdown="1">
<summary>Answers & Hints (Chapter 11)</summary>

1. $3, 2$.
2. $\sigma_1 = 5$, $u_1 = (1)$, $v_1 = (3/5, 4/5)^T$.
3. $\sigma_1 = 5$, $u_1 = v_1 = \tfrac{1}{\sqrt{5}}(1, 2)^T$.
4. $\text{diag}(5, 0, 0)$, error $\sqrt{4.25}$.
5. $\tfrac{1}{25}(3, 4)$.
6. $(1, 2)^T$.
7. From $A^T A = V(\Sigma^T\Sigma)V^T$.
8. Orthogonal invariance of $\lVert\cdot\rVert_F$.
9. $\approx 10\%$.
10. $X^T X v_i = \sigma_i^2 v_i$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Compression: storing $A_k$ takes $k(m + n + 1)$ numbers; the relative error is $\sqrt{\sum_{i > k}\sigma_i^2/\sum\sigma_i^2}$.
- Natural images have fast-decaying singular value spectra, so a small $k$ suffices.
- Noise is spread over all directions, with largest singular value about $s(\sqrt m + \sqrt n)$; signal is concentrated in a few.
- Denoising: keep the singular values above the noise threshold and drop the rest.
</div>
