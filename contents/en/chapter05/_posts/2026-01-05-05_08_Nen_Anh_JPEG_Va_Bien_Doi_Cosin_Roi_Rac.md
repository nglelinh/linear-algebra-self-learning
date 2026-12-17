---
layout: post
title: "JPEG Image Compression and the Discrete Cosine Transform"
chapter: '05'
order: 8
lang: en
categories:
- chapter05
lesson_type: optional
excerpt: "Applying change of basis to JPEG compression: RGB to YCbCr color space conversion, 1D/2D Discrete Cosine Transform (DCT) on 8×8 blocks, quantization, and comparison with SVD compression."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- express the conversion between the $RGB$ and $YC_bC_r$ color models as a change of basis in $\mathbb{R}^3$;
- explain the intuitive meaning of the Discrete Cosine Transform (DCT) basis in terms of slowly to rapidly varying frequencies;
- compute 1D and 2D DCT coefficients on pixel blocks, apply quantization to compress data, and evaluate reconstruction error;
- compare the fixed-basis compression of JPEG (DCT) with the data-driven compression of SVD (Lesson 11-06).

</div>

This is an **optional** lesson illustrating how the theory of **coordinates and change of basis** (Lesson 5.6) powers the everyday JPEG image compression standard.

## 1. Opening Problem

A smartphone photograph is $1440 \times 1468$ pixels. Each pixel requires $3$ bytes to store its Red ($R$), Green ($G$), and Blue ($B$) intensities, each an integer from $0$ to $255$. The raw image therefore takes

$$
3 \times 1440 \times 1468 = 6\,341\,760 \text{ bytes} \approx 6{.}34\,\text{MB}.
$$

Storing or transmitting hundreds of raw photos quickly exhausts memory and mobile data. Yet when that desert canyon photograph is saved as a **JPEG**, it takes only $467\,359$ bytes—about $7\%$ of the original size—with virtually no visible loss to the human eye. How can we discard $93\%$ of the data and still reconstruct a sharp image? The secret lies in two consecutive **changes of basis**: one in $\mathbb{R}^3$ to separate brightness from color, and one in $\mathbb{R}^8$ to concentrate signal energy into a handful of low-frequency coordinates.

**Question:** How do a change of basis in $\mathbb{R}^3$ and a change of basis in $\mathbb{R}^8$ expose redundancy in natural images, allowing us to round and discard most coordinates while reconstructing a faithful image?

## 2. Intuition and Exploration

Natural photographs contain tremendous **visual and spatial redundancy**:

1. **Visual redundancy across color channels:** In the $RGB$ model, all three channels carry both brightness and color information and often change together. However, human vision is far more sensitive to *luminance* (brightness) than to *chrominance* (blue/red color tint). By changing to a basis of $\mathbb{R}^3$ whose first axis is pure luminance and whose other two axes are chrominance, we can compress the chrominance channels aggressively without the viewer noticing.
2. **Spatial redundancy within $8 \times 8$ blocks:** Partition the image into small $8 \times 8$ pixel blocks. Across most blocks (such as a canyon wall or blue sky), luminance varies smoothly from pixel to pixel. If we express a column of $8$ luminance values as a linear combination of basis vectors oscillating from slowest to fastest (constant, half-cosine, full-cosine, ..., rapid oscillation), the constant-vector coordinate equals the **average**, slowly varying coordinates are moderate, and rapidly varying coordinates are nearly $0$.

When we **quantize**—rounding coefficients to integers and setting small-magnitude coefficients to $0$—most of the $8 \times 8$ coefficient matrix becomes $0$. Storing only the few nonzero entries suffices to reconstruct the block accurately.

## 3. Formal Definitions and Main Results

### Color Basis Change $RGB \leftrightarrow YC_bC_r$

<div class="textbook-definition" markdown="1">
**Definition 1 ($RGB$ and $YC_bC_r$ color models).** Every digital color is a vector in $\mathbb{R}^3$:
- In the standard basis, its coordinates are $\begin{bmatrix} R \\ G \\ B \end{bmatrix}$ with $R, G, B \in [0, 255]$.
- Consider the basis $\mathcal{B} = \{v_1, v_2, v_3\}$ of $\mathbb{R}^3$ given by

$$
v_1 = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}, \qquad
v_2 = \begin{bmatrix} 0 \\ -0{.}34413 \\ 1{.}77200 \end{bmatrix}, \qquad
v_3 = \begin{bmatrix} 1{.}40200 \\ -0{.}71414 \\ 0 \end{bmatrix}.
$$

The coordinates of a color in $\mathcal{B}$ are denoted $\begin{bmatrix} R \\ G \\ B \end{bmatrix}_{\mathcal{B}} = \begin{bmatrix} Y \\ C_b \\ C_r \end{bmatrix}$, where $Y \in [0, 255]$ is **luminance**, and $C_b, C_r \in [-127{.}5,\, 127{.}5]$ are **blue chrominance** and **red chrominance**, respectively.
</div>

By the change-of-coordinates formula (Lesson 5.6), the matrix converting $YC_bC_r$ to $RGB$ is $P_{\mathcal{B}} = [v_1 \;\; v_2 \;\; v_3]$, and the matrix converting $RGB$ to $YC_bC_r$ is its inverse $P_{\mathcal{B}}^{-1}$:

$$
P_{\mathcal{B}} = \begin{bmatrix} 1 & 0 & 1{.}40200 \\ 1 & -0{.}34413 & -0{.}71414 \\ 1 & 1{.}77200 & 0 \end{bmatrix}, \qquad
P_{\mathcal{B}}^{-1} \approx \begin{bmatrix} 0{.}29900 & 0{.}58700 & 0{.}11400 \\ -0{.}16874 & -0{.}33126 & 0{.}50000 \\ 0{.}50000 & -0{.}41869 & -0{.}08131 \end{bmatrix}.
$$

Notice the first row of $P_{\mathcal{B}}^{-1}$: $Y = 0{.}299R + 0{.}587G + 0{.}114B$. Green carries the largest weight because human vision is most sensitive to green light, and the three weights sum to $1$ (so pure white $R=G=B=255$ yields $Y=255, C_b=C_r=0$).

### The Discrete Cosine Transform (DCT) Basis

<div class="textbook-definition" markdown="1">
**Definition 2 (1D DCT basis).** On $\mathbb{R}^8$ (with component index $i = 0, 1, \dots, 7$), the **Discrete Cosine Transform (DCT) basis** $\mathcal{C} = \{w_0, w_1, \dots, w_7\}$ is defined by

$$
(w_j)_i = \cos\!\left(\frac{(2i + 1)j\pi}{16}\right), \qquad i, j \in \{0, 1, \dots, 7\}.
$$

For any vector $x \in \mathbb{R}^8$, its coordinate vector $f = [x]_{\mathcal{C}} = (F_0, F_1, \dots, F_7)^T$ consists of the **DCT (discrete Fourier) coefficients** of $x$, satisfying $x = P f$ and $f = P^{-1} x$, where $P = [w_0 \;\; w_1 \;\; \cdots \;\; w_7]$.
</div>

A key algebraic property lets us compute $P^{-1}$ immediately without Gaussian elimination:

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Orthogonality of the DCT basis).** The basis vectors $w_0, w_1, \dots, w_7$ are mutually orthogonal in $\mathbb{R}^8$, and

$$
P^T P = \operatorname{diag}(8, 4, 4, 4, 4, 4, 4, 4).
$$

Hence $P$ is invertible with $P^{-1} = D^{-1} P^T$, where $D = \operatorname{diag}(8, 4, 4, 4, 4, 4, 4, 4)$. Explicitly:

$$
F_0 = \frac{1}{8}\sum_{i=0}^{7} x_i, \qquad F_j = \frac{1}{4}\sum_{i=0}^{7} x_i \cos\!\left(\frac{(2i+1)j\pi}{16}\right) \quad (j \ge 1).
$$
</div>

Thus $F_0$ (the DC coefficient) is literally the **arithmetic mean** of the $8$ entries, while $F_1, \dots, F_7$ (AC coefficients) measure variation at increasing frequencies.

<div class="textbook-definition" markdown="1">
**Definition 3 (2D DCT and Quantization).** Let $X$ be an $8 \times 8$ block (e.g., luminance $Y$).
1. **2D DCT:** Applying $P^{-1}$ to every column of $X$ and then to every row of the result gives the $8 \times 8$ coefficient matrix:

$$
F = P^{-1} X (P^{-1})^T, \qquad X = P F P^T.
$$

2. **Quantization:** Round entries $F_{uv}$ to integers (or divide by quantization steps $Q_{uv}$ and round) and set to $0$ any coefficient with $\lvert F_{uv} \rvert$ below a quality threshold $\tau$. This yields a sparse matrix $\widehat{F}$, and the reconstructed block is $\widehat{X} = P \widehat{F} P^T$.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 ($RGB \leftrightarrow YC_bC_r$ coordinate conversion).**
1. Find the $YC_bC_r$ coordinates of **pure red** $(R, G, B) = (255, 0, 0)$ and **pure white** $(255, 255, 255)$.
   Multiplying $P_{\mathcal{B}}^{-1}$ by $(255, 0, 0)^T$:

$$
\begin{bmatrix} Y \\ C_b \\ C_r \end{bmatrix}
= \begin{bmatrix} 0{.}29900 \times 255 \\ -0{.}16874 \times 255 \\ 0{.}50000 \times 255 \end{bmatrix}
\approx \begin{bmatrix} 76{.}25 \\ -43{.}03 \\ 127{.}50 \end{bmatrix}.
$$

   For pure white $(255, 255, 255)^T = 255\,v_1$, since $v_1$ is the first basis vector of $\mathcal{B}$, we immediately get $(Y, C_b, C_r) = (255, 0, 0)$.

2. Conversely, convert $(Y, C_b, C_r) = (128, 60, 0)$ back to $RGB$:

$$
\begin{bmatrix} R \\ G \\ B \end{bmatrix}
= 128\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} + 60\begin{bmatrix} 0 \\ -0{.}34413 \\ 1{.}77200 \end{bmatrix}
= \begin{bmatrix} 128{.}00 \\ 107{.}35 \\ 234{.}32 \end{bmatrix}.
$$

   Check: multiplying $P_{\mathcal{B}}^{-1}$ by $(128,\, 107{.}352,\, 234{.}320)^T$ recovers $(128{.}00;\, 60{.}00;\, 0{.}00)$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Hand-computed 4-point 1D DCT and 8-point image column).**
1. **By hand in $\mathbb{R}^4$:** Consider $x = (100, 102, 98, 100)^T$. The 4-point DCT basis has $(w_j)_i = \cos\big(\tfrac{(2i+1)j\pi}{8}\big)$ ($i, j = 0,1,2,3$) and $P_4^T P_4 = \operatorname{diag}(4, 2, 2, 2)$.
   - $F_0 = \frac{1}{4}(100 + 102 + 98 + 100) = 100$.
   - Since $w_1 = (\cos\tfrac{\pi}{8},\, \cos\tfrac{3\pi}{8},\, -\cos\tfrac{3\pi}{8},\, -\cos\tfrac{\pi}{8})^T$:

$$
F_1 = \frac{1}{2}\big((100 - 100)\cos\tfrac{\pi}{8} + (102 - 98)\cos\tfrac{3\pi}{8}\big) = 2\cos\tfrac{3\pi}{8} \approx 0{.}7654.
$$

   - Similarly $F_2 = \frac{1}{2}(100 - 102 - 98 + 100)\cos\tfrac{\pi}{4} = 0$, and $F_3 = 2\cos\tfrac{9\pi}{8} = -2\cos\tfrac{\pi}{8} \approx -1{.}8478$.
   Keeping only $F_0, F_1$ ($F_2 = F_3 = 0$) gives $\hat{x} = 100 w_0 + 0{.}7654 w_1 \approx (100{.}71;\, 100{.}29;\, 99{.}71;\, 99{.}29)^T$, with a maximum error of $1{.}71$.

2. **First luminance column of the $8 \times 8$ canyon block:** Let

$$
x = (176, 181, 165, 139, 131, 131, 140, 150)^T.
$$

   Computing $f = P^{-1} x$ yields:

$$
f \approx (151{.}625;\; 20{.}010;\; 15{.}326;\; -6{.}043;\; -3{.}712;\; -3{.}121;\; -0{.}417;\; 0{.}679)^T.
$$

   Notice $F_0 = 151{.}625$ is the exact average of $x$, and magnitudes decay rapidly with frequency. Rounding to integers and setting $F_6 = F_7 = 0$ gives $\hat{f} = (152, 20, 15, -6, -4, -3, 0, 0)^T$, and reconstructing $\hat{x} = P\hat{f}$ produces:

$$
\hat{x} \approx (175{.}99;\; 181{.}31;\; 165{.}50;\; 140{.}05;\; 130{.}57;\; 132{.}68;\; 139{.}83;\; 150{.}07)^T.
$$

   Every entry of $x - \hat{x}$ lies between $-1{.}68$ and $0{.}43$ on a $0\text{--}255$ scale—completely imperceptible.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (2D DCT and Quantization on an $8 \times 8$ block).**
Applying $F = P^{-1} X (P^{-1})^T$ to the full $8 \times 8$ luminance block of the canyon photo and rounding to the nearest integer gives:

$$
F_{\text{round}} = \begin{bmatrix}
161 & -4 & -5 & -2 & 0 & 1 & 1 & 0 \\
3 & 15 & 4 & 1 & -2 & 0 & 0 & 0 \\
4 & 7 & 2 & 3 & 1 & 0 & 0 & 0 \\
-2 & -4 & -2 & 0 & 1 & 1 & 1 & 0 \\
-1 & -1 & -1 & -1 & 0 & 1 & 0 & 0 \\
-1 & -2 & 0 & -1 & 0 & 0 & 0 & 0 \\
0 & -1 & 0 & 1 & 0 & -1 & 0 & 1 \\
0 & 0 & 0 & 0 & 0 & 0 & 0 & 0
\end{bmatrix}.
$$

- **High quality (threshold $\tau = 2$, zeroing $\lvert F_{uv} \rvert < 2$):** Only **$12$ nonzero coefficients** remain out of $64$ (clustered in the top-left low-frequency corner), keeping $12/64 = 18{.}75\%$ of the data. The reconstruction error $X - \widehat{X}$ stays within $[-7, +5]$.
- **Low quality (threshold $\tau = 4$, zeroing $\lvert F_{uv} \rvert < 4$):** Only **$5$ nonzero coefficients** remain ($161, -4, -5, 15, 7$), saving just $5/64 \approx 7{.}81\%$ of the data. Errors widen to $[-15, +14]$, and aggressive compression reveals $8 \times 8$ blocking artifacts.
</div>

## 5. Applications

Through basis changes and coefficient truncation, JPEG became the dominant image format on the web and mobile devices. Comparing **JPEG compression (DCT)** with **SVD image compression** (Lesson 11-06) highlights two distinct linear-algebraic philosophies:

| Criterion | JPEG (DCT Change of Basis) | SVD Image Compression (Lesson 11-06) |
|---|---|---|
| **Representation basis** | **Fixed** cosine basis, independent of the image | **Data-adaptive** basis ($u_i, v_i$ tailored to each image) |
| **Basis storage overhead** | **Zero** overhead (the decoder already knows $P$) | Must store $k$ singular vector pairs ($k(m + n + 1)$ numbers) |
| **Processing scope** | Local on $8 \times 8$ blocks ($\mathbb{R}^8$), extremely fast | Global on the full $m \times n$ matrix, expensive SVD computation |
| **Optimality** | Tailored to locally smooth natural images | Optimal rank-$k$ Frobenius approximation (Eckart–Young) |
| **Practical domain** | Photographs, video (MPEG/H.264), audio (MP3/AAC) | Neural-network weight compression, denoising, background subtraction |

## 6. Exercises and Extensions

### Tier 1: Basic Computation

1. Using $P_{\mathcal{B}}$ and $P_{\mathcal{B}}^{-1}$ from Section 3, convert pure blue $(R, G, B) = (0, 0, 255)$ to $(Y, C_b, C_r)$ coordinates, and convert $(Y, C_b, C_r) = (128, 0, 60)$ back to $(R, G, B)$.

<details markdown="1">
<summary>Answer</summary>

- For $(0, 0, 255)^T$: $Y = 0{.}114 \times 255 = 29{.}07$, $C_b = 0{.}5 \times 255 = 127{.}50$, $C_r = -0{.}08131 \times 255 \approx -20{.}73$.
- For $(128, 0, 60)^T$: $R = 128 + 60(1{.}40200) = 212{.}12$, $G = 128 + 60(-0{.}71414) \approx 85{.}15$, $B = 128$.

</details>

### Tier 2: Conceptual Understanding

2. Why does keeping $C_b = C_r = 0$ and varying $Y$ from $0$ to $255$ in the $YC_bC_r$ model always produce shades of gray (from black to white)?

<details markdown="1">
<summary>Answer</summary>

When $C_b = C_r = 0$, we have $(R, G, B)^T = Y v_1 = (Y, Y, Y)^T$. Because all three channels $R, G, B$ are equal, the resulting color is neutral gray ranging from black $(0,0,0)$ to white $(255,255,255)$.

</details>

### Tier 3: Application and Analysis

3. A luminance column $x = (103, 94, 91, 92, 103, 105, 105, 108)^T$ has rounded DCT coefficients $\hat{f} = (100, -6, 4, 4, 2, -1, 1, 1)^T$.
   a) Use $F_0 = \frac{1}{8}\sum x_i$ to verify $F_0$ before rounding.
   b) If we apply a threshold $\tau = 5$ (setting all coefficients with $\lvert F_j \rvert < 5$ to $0$), how many nonzero coefficients remain and what percentage of the data is kept?

<details markdown="1">
<summary>Answer</summary>

a) The entries of $x$ sum to $103 + 94 + 91 + 92 + 103 + 105 + 105 + 108 = 801$, so $F_0 = 801/8 = 100{.}125$, which rounds to $100$.
b) With $\tau = 5$, only $F_0 = 100$ and $F_1 = -6$ satisfy $\lvert F_j \rvert \ge 5$, leaving $2$ nonzero coefficients out of $8$ ($2/8 = 25\%$ of the data).

</details>

### Tier 4: Proof and Rigorous Reasoning

4. For the 4-point DCT matrix $P_4$ on $\mathbb{R}^4$ (Definition 2 with denominator $8$ instead of $16$), prove that the first two columns $w_0 = (1, 1, 1, 1)^T$ and $w_1$ are orthogonal, and verify $w_0 \cdot w_0 = 4$.

<details markdown="1">
<summary>Answer</summary>

We have $w_0 \cdot w_0 = 1^2 + 1^2 + 1^2 + 1^2 = 4$. For $w_1 = \big(\cos\tfrac{\pi}{8},\, \cos\tfrac{3\pi}{8},\, \cos\tfrac{5\pi}{8},\, \cos\tfrac{7\pi}{8}\big)^T$, using $\cos(\pi - \alpha) = -\cos\alpha$ gives $\cos\tfrac{7\pi}{8} = -\cos\tfrac{\pi}{8}$ and $\cos\tfrac{5\pi}{8} = -\cos\tfrac{3\pi}{8}$. Therefore:

$$
w_0 \cdot w_1 = \cos\tfrac{\pi}{8} + \cos\tfrac{3\pi}{8} - \cos\tfrac{3\pi}{8} - \cos\tfrac{\pi}{8} = 0.
$$

Hence $w_0 \perp w_1$.

</details>

### Tier 5: Exploration and Extension

5. (Open-ended) If an $8 \times 8$ block contains a sharp edge (left half completely black $Y = 0$, right half completely white $Y = 255$), what happens to the high-frequency DCT coefficients? What visual artifact appears around the edge when those high-frequency coefficients are truncated (Gibbs / ringing effect)?

---

**Additional Practice.**

**Exercise 1 (basic).** Compute the $(Y, C_b, C_r)$ coordinates of pure green $(0, 255, 0)$ and verify that the first row of $P_{\mathcal{B}}^{-1}$ sums to $1$.

<details markdown="1">
<summary>Answer</summary>

Multiplying the middle column of $P_{\mathcal{B}}^{-1}$ by $255$: $Y = 0{.}58700 \times 255 \approx 149{.}69$, $C_b = -0{.}33126 \times 255 \approx -84{.}47$, $C_r = -0{.}41869 \times 255 \approx -106{.}77$. Row sum: $0{.}29900 + 0{.}58700 + 0{.}11400 = 1$.

</details>

**Exercise 2 (applied).** Using the rounded 2D DCT matrix $F_{\text{round}}$ from Example 3, if we set the threshold to $\tau = 3$ (zeroing entries with $\lvert F_{uv} \rvert < 3$), how many nonzero coefficients remain and what fraction of the block is stored?

<details markdown="1">
<summary>Answer</summary>

Counting entries in $F_{\text{round}}$ with $\lvert F_{uv} \rvert \ge 3$: row 0 has $161, -4, -5$ ($3$); row 1 has $3, 15, 4$ ($3$); row 2 has $4, 7, 3$ ($3$); row 3 has $-4$ ($1$); all remaining rows have none. In total $10$ nonzero entries remain, storing $10/64 \approx 15{.}63\%$ of the data.

</details>

**Exercise 3 (advanced).** Explain why the 2D DCT in Definition 3 is written $F = P^{-1} X (P^{-1})^T$ (noting the transpose on the right factor) and verify that the inverse transform is $X = P F P^T$.

<details markdown="1">
<summary>Answer</summary>

Multiplying $P^{-1} X$ transforms each column of $X$. To transform each row of $Y = P^{-1} X$, we transpose $Y^T$, left-multiply by $P^{-1}$, and transpose back: $\big(P^{-1} Y^T\big)^T = Y (P^{-1})^T = P^{-1} X (P^{-1})^T$. Reconstructing gives $P F P^T = P (P^{-1} X (P^{-1})^T) P^T = (P P^{-1}) X (P P^{-1})^T = I X I^T = X$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Color basis change ($RGB \to YC_bC_r$):** Separates luminance $Y$ (most critical to human vision) from chrominance channels $C_b, C_r$ via a change of basis in $\mathbb{R}^3$.
- **DCT basis on $\mathbb{R}^8$:** Eight mutually orthogonal cosine vectors ($P^T P = \operatorname{diag}(8,4,\dots,4)$) ordered from constant (average $F_0$) to rapid oscillation.
- **JPEG pipeline:** Splits the image into $8 \times 8$ blocks, applies 2D DCT $F = P^{-1} X (P^{-1})^T$, quantizes, and zeroes small coefficients to drastically reduce file size.
- **JPEG vs. SVD:** JPEG uses a fixed basis on $8 \times 8$ blocks with zero basis-storage overhead and high speed, whereas SVD (Lesson 11-06) builds a data-adaptive optimal rank-$k$ basis for the full image.
</div>
