---
layout: post
title: "Tensors and the Shape of Data"
chapter: '14'
order: 5
lang: en
categories:
- chapter14
lesson_type: optional
excerpt: "In machine learning a tensor is a multidimensional array with a shape. Reading shapes, reshaping, broadcasting and einsum are the language for writing every matrix operation of the previous lessons over a whole batch of data."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you should be able to:

- read the shapes of common data tensors: batches of vectors, batches of images, batches of token sequences;
- use reshaping, axis permutation and broadcasting correctly;
- write matrix products, dot products, traces and batched products with the Einstein summation convention (`einsum`);
- check the shape at every step of an attention computation.

</div>

## 1. Opening Problem

The most common bug in machine-learning code is not a wrong formula but a **wrong shape**: `"shapes (32, 784) and (128, 784) not aligned"`. This error is really a linear algebra question: the product $AB$ is defined only when the number of columns of $A$ equals the number of rows of $B$ (Lesson 03-01). Here $X$ has $32$ samples of $784$ features, and $W$ has $128$ rows and $784$ columns, so we must write $XW^T$, not $XW$ (Lesson 14-03).

**Question:** How do we track data shapes beyond two-dimensional matrices, distinguish reshaping from permuting axes, and express batched matrix operations cleanly with Einstein summation?

## 2. Intuition and Exploration

A matrix is a 2D table of numbers indexed by `(row, column)`. When working with a batch of colour images (each having colour channels, height, and width) or a batch of sentences (each having tokens, each token an embedding vector), we simply add more index axes — yielding a **tensor** in the machine-learning sense of a multidimensional array.

Two operations are frequently confused: **reshape** keeps the underlying memory order intact and merely wraps entries into a new grid, whereas **permuting axes** (`transpose`/`permute`) swaps the roles of the indices themselves (like swapping rows and columns). Meanwhile, **broadcasting** automatically repeats a size-$1$ axis so you can add a bias vector across an entire batch without writing a loop.

{% include interactive-frame.html path="interactives/chapter14/tensor.html?lang=en" title="Interactive: tensors and data shapes" description="Change the shape, pick an element, fiber or slice, and see its memory position." height="760px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Tensor and shape).** In machine learning, a **tensor** of order $p$ is an array of numbers $T$ indexed by $p$ indices $T_{i_1 i_2 \dots i_p}$, with $1 \le i_k \le n_k$. The tuple $(n_1, \dots, n_p)$ is its **shape**, and each index is an **axis**. A scalar is an order-$0$ tensor, a vector order $1$, a matrix order $2$.
</div>

*(In physics and differential geometry "tensor" also means a multilinear map with a change-of-coordinates rule; here we use only the array meaning.)*

| Data | Typical shape | Meaning of the axes |
|---|---|---|
| Batch of feature vectors | $(N, d)$ | sample, feature (Lesson 14-01) |
| Colour image | $(3, H, W)$ | colour channel, row, column |
| Batch of images (PyTorch) | $(N, 3, H, W)$ | sample, channel, row, column |
| Batch of embedded sentences | $(N, T, d)$ | sample, token position, embedding dimension |
| Video | $(N, F, 3, H, W)$ | sample, frame, channel, row, column |

<div class="textbook-definition" markdown="1">
**Definition 2 (Reshape, axis permutation, and broadcasting).**
- **Reshape:** rearranges entries in storage order (row-major in NumPy and PyTorch) into a new shape with the same total count — corresponding to the isomorphism $\mathbb{R}^{28 \times 28} \cong \mathbb{R}^{784}$ (Lesson 06-04).
- **Permuting axes (`permute`/`transpose`):** generalises the transpose by reordering the axes, e.g. $(N, H, W, 3) \to (N, 3, H, W)$.
- **Broadcasting:** when adding two tensors of different shapes, compare from the last axis backwards; two axes are compatible if equal or one is $1$ (or missing), and size-$1$ axes are repeated. Algebraically, this is adding an outer product with $\mathbf{1}$: $A + \mathbf{1}b^T$ and $A + c\mathbf{1}^T$.
</div>

**The Einstein summation convention (`einsum`).** `einsum` specifies an operation by naming indices: any index appearing in the inputs but absent from the output is **summed over**:

| Expression | Formula | Meaning |
|---|---|---|
| `'ij,j->i'` | $y_i = \sum_j A_{ij}x_j$ | $Ax$ |
| `'ij,jk->ik'` | $C_{ik} = \sum_j A_{ij}B_{jk}$ | $AB$ |
| `'i,i->'` | $\sum_i x_iy_i$ | $x^Ty$ |
| `'i,j->ij'` | $x_iy_j$ | outer product $xy^T$ |
| `'ii->'` | $\sum_i A_{ii}$ | trace $\operatorname{tr}(A)$ |
| `'ij,ij->'` | $\sum_{ij} A_{ij}B_{ij}$ | $\operatorname{tr}(A^TB)$, Frobenius inner product |
| `'bij,bjk->bik'` | $C_{bik} = \sum_j A_{bij}B_{bjk}$ | batched matrix product |

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Broadcasting and `einsum`).** With $A = \begin{bmatrix} 0 & 1 & 2 \\ 3 & 4 & 5 \end{bmatrix}$ of shape $(2, 3)$:

- $b = (10, 20, 30)$ of shape $(3,)$ is added to **each row**: $A + b = \begin{bmatrix} 10 & 21 & 32 \\ 13 & 24 & 35 \end{bmatrix}$ (this is $XW^T + \mathbf{1}b^T$ from Lesson 14-03).
- $c$ of shape $(2, 1)$ with values $1, 2$ is added to **each column**: $A + c = \begin{bmatrix} 1 & 2 & 3 \\ 5 & 6 & 7 \end{bmatrix}$.
- Adding $A$ to a vector of shape $(2,)$ raises an error, since the last axes $3 \ne 2$.
- Using `einsum`: `einsum('ij,j->i', A, [1,1,1])` gives the row sums $(3, 12)$, and `einsum('ij,ij->', A, A)` gives $\lVert A \rVert_F^2 = 55$.
</div>

## 5. Applications

**Checking shapes in attention.** An attention layer takes $X$ of shape $(B, T, d)$ ($B$ sentences of $T$ tokens, each a $d$-dimensional vector). Track the shapes step by step:

1. $Q = XW_Q$, $K = XW_K$, $V = XW_V$ with $W$ of shape $(d, d_k)$: each tensor has shape $(B, T, d_k)$.
2. Scores $S = \text{einsum}(\text{'btd,bsd->bts'}, Q, K) / \sqrt{d_k}$: shape $(B, T, T)$, with $S_{bts} = q_{bt}^T k_{bs}$ a dot product (Lesson 14-01).
3. Softmax over the last axis, then $\text{einsum}(\text{'bts,bsd->btd'}, A, V)$: back to $(B, T, d_k)$, each output a convex combination of value vectors.

With $B = 8$ and $T = 1024$, the score tensor has $8 \cdot 1024^2 = 8{,}388{,}608$ entries for **each** attention head — the cost quadratic in sequence length $T$ is why more efficient attention variants are sought.

## 6. Exercises and Extensions

### Tier 1: Computational
**Problem 1.1.** A PyTorch batch of $32$ RGB images of resolution $224 \times 224$ has shape $(32, 3, 224, 224)$. How many scalar entries does it contain? If stored as 32-bit floats ($4$ bytes each), roughly how many MB does it occupy?

<details markdown="1">
<summary>Answer</summary>

Entries: $32 \cdot 3 \cdot 224 \cdot 224 = 4{,}816{,}896$. Memory: $4{,}816{,}896 \times 4 \approx 19.27 \times 10^6$ bytes $\approx 19.3$ MB (or $\approx 18.38$ MiB).

</details>

### Tier 2: Conceptual
**Problem 2.1.** Suppose $M$ has shape $(8, 1, 6, 1)$ and $N$ has shape $(7, 1, 5)$. Can $M + N$ be broadcast? If so, what is the output shape?

<details markdown="1">
<summary>Answer</summary>

Yes. Comparing from the last axis backwards:
- Last axis: $1$ and $5 \to 5$.
- Second-to-last: $6$ and $1 \to 6$.
- Third-to-last: $1$ and $7 \to 7$.
- Leading axis of $M$: $8$ (absent in $N$) $\to 8$.
Output shape: $(8, 7, 6, 5)$.

</details>

### Tier 3: Analytical & Proofs
**Problem 3.1.** Write the `einsum` expression for the squared Frobenius distance $\lVert A - B \rVert_F^2$, and use `einsum` index notation to prove $\operatorname{tr}(AB) = \operatorname{tr}(BA)$ for any $A \in \mathbb{R}^{m \times n}, B \in \mathbb{R}^{n \times m}$.

<details markdown="1">
<summary>Answer</summary>

- $\lVert A - B \rVert_F^2$: `einsum('ij,ij->', A - B, A - B)`.
- For the trace: $\operatorname{tr}(AB)$ corresponds to `einsum('ij,ji->', A, B)` $= \sum_i \sum_j A_{ij} B_{ji}$. Relabeling the dummy indices $i \leftrightarrow j$ gives $\sum_j \sum_i B_{ji} A_{ij}$, which is $\operatorname{tr}(BA)$.

</details>

### Tier 4: Comparative & Critical Thinking
**Problem 4.1.** A student wants to convert a batch of colour images from PyTorch layout $(N, C, H, W)$ to TensorFlow layout $(N, H, W, C)$ and calls `X.reshape(N, H, W, C)` instead of `X.permute(0, 2, 3, 1)`. Explain what happens to the resulting images.

<details markdown="1">
<summary>Answer</summary>

Because the total element count is unchanged, `reshape` succeeds without error, but it scrambles colour channels with spatial coordinates (e.g., grouping 3 consecutive red pixels into the $(R, G, B)$ channels of a single pixel!), producing severely garbled striped images. One must use `permute(0, 2, 3, 1)` to reorder the index axes properly.

</details>

### Tier 5: Exploratory
**Problem 5.1.** In Transformer **Multi-Head Attention**, instead of keeping $(B, T, d)$, one splits $d = h \cdot d_k$ into $h$ parallel heads by reshaping to $(B, T, h, d_k)$ and permuting to $(B, h, T, d_k)$. Write the single `einsum` expression that computes the $(B, h, T, T)$ score tensor across all $h$ heads at once.

---

**Additional Practice.** The exercises below reinforce shape tracking, broadcasting, `einsum`, and the Chapter 14 problem set.

**Exercise 1.** A batch of $16$ videos, each $8$ RGB frames of $112 \times 112$. Write its shape in the PyTorch convention $(N, F, C, H, W)$ and the number of entries. After reshaping to $(N \cdot F, C, H, W)$ to process each frame separately, what is the shape?

<details>
<summary>Answer</summary>

$(16, 8, 3, 112, 112)$, with $16 \cdot 8 \cdot 3 \cdot 112^2 = 4{,}816{,}896$ entries (the same as the batch of 32 images of $224 \times 224$, since $16 \cdot 8 \cdot 112^2 = 32 \cdot 224^2$). After reshaping: $(128, 3, 112, 112)$.

</details>

**Exercise 2.** With $A$ of shape $(5, 1, 3)$ and $B$ of shape $(4, 3)$, what is the shape of $A + B$? And of $A + C$ with $C$ of shape $(5, 4)$?

<details>
<summary>Answer</summary>

Comparing from the last axis: $(5, 1, 3)$ and $(\ , 4, 3)$ give $(5, 4, 3)$. With $C$: $(5, 1, 3)$ and $(\ , 5, 4)$; the last axes $3 \ne 4$, so it is an error.

</details>

**Exercise 3.** Write with `einsum`: (a) $x^TAy$; (b) the Gram matrix $XX^T$ (Lesson 14-01); (c) for a batch $X$ of shape $(B, N, d)$, the Gram matrix of each batch element.

<details>
<summary>Answer</summary>

(a) `einsum('i,ij,j->', x, A, y)`. (b) `einsum('id,jd->ij', X, X)`. (c) `einsum('bid,bjd->bij', X, X)`, of shape $(B, N, N)$.

</details>

**Exercise 4.** Explain, using $A$ from Example 1, why reshaping a $2 \times 3$ matrix to $3 \times 2$ differs from transposing it.

<details>
<summary>Answer</summary>

Reshape reads the entries row by row, $0, 1, 2, 3, 4, 5$, and refills: $\begin{bmatrix} 0 & 1 \\ 2 & 3 \\ 4 & 5 \end{bmatrix}$. Transposing swaps rows and columns: $A^T = \begin{bmatrix} 0 & 3 \\ 1 & 4 \\ 2 & 5 \end{bmatrix}$. The two matrices differ.

</details>

### Chapter 14 Problem Set (10 Problems)

1. Compute the cosine similarity between $u = (1, 2, 2)$ and $v = (2, 1, -2)$.
2. Why is cosine similarity often preferred over Euclidean distance for text embeddings?
3. A linear layer maps $\mathbb{R}^{128} \to \mathbb{R}^{64}$ via $y = Wx + b$. Find the shapes of $W, b$ and total trainable parameters.
4. Why does stacking two linear layers $W_2(W_1 x)$ without nonlinearity collapse to a single linear layer?
5. In matrix factorization $R \approx UV^T$ ($1000\times 500$, $k = 20$), compare entries of $R$ vs. total parameters in $U, V$.
6. How many scalars are in an image batch tensor of shape `(32, 224, 224, 3)`?
7. Compute $\nabla_w L$ for $L(w) = \tfrac{1}{2}\lVert Xw - y\rVert^2$.
8. Write one gradient descent step for Problem 7 with learning rate $\eta$.
9. In Transformer self-attention, why does $Q K^T$ have shape $T\times T$ when $Q, K$ are $T\times d_k$?
10. Why does feature standardization improve the condition number of $X^T X$?

<details markdown="1">
<summary>Answers & Hints (Chapter 14)</summary>

1. $0$ (orthogonal).
2. Invariant to document length; compares angle/topic direction.
3. $64\times 128$ and $64$; $8{,}256$ parameters.
4. $W_2 W_1$ is still a single matrix $W$.
5. $500{,}000$ vs. $30{,}000$.
6. $4{,}816{,}896$.
7. $X^T(Xw - y)$.
8. $w \leftarrow w - \eta X^T(Xw - y)$.
9. $(T\times d_k)(d_k\times T) = T\times T$ (pairwise token scores).
10. Equalizes feature scales, reducing spread between $\sigma_{\max}$ and $\sigma_{\min}$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- A tensor (in the machine-learning sense) is a multidimensional array; its shape gives the meaning and size of each axis.
- Reshape keeps storage order, permuting axes swaps the roles of indices; the two are different.
- Broadcasting compares shapes from the last axis and repeats size-$1$ axes; algebraically it adds an outer product with $\mathbf{1}$.
- `einsum` expresses every matrix product, dot product, trace and batched product; tracking shapes is a quick check on any formula.
</div>
