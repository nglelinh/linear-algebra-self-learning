---
layout: post
title: "Feature Vectors, Data Matrices and Cosine Similarity"
chapter: '14'
order: 1
lang: en
categories:
- chapter14
lesson_type: required
excerpt: "Represent n data samples as an n × d matrix X; the Gram matrix XXᵀ holds every dot product, and cosine similarity compares directions instead of lengths."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you should be able to:

- represent data as an $n \times d$ matrix $X$ (each row a sample, each column a feature);
- compute the Gram matrix $XX^T$ and the cosine-similarity matrix of the samples;
- explain when cosine similarity is preferable to Euclidean distance, and relate it to embedding search.

</div>

## 1. Opening Problem

Four short documents are described by how often three words appear: "vector", "matrix", "probability":

| Document | vector | matrix | probability |
|---|---|---|---|
| $a$ | $1$ | $2$ | $0$ |
| $b$ | $2$ | $4$ | $0$ |
| $c$ | $0$ | $1$ | $1$ |
| $d$ | $3$ | $0$ | $1$ |

Document $b$ is just $a$ written twice as long. In Euclidean distance, $\lVert a - b \rVert = \sqrt5 \approx 2.24$ while $\lVert a - c \rVert = \sqrt3 \approx 1.73$, making $c$ look "closer" to $a$ than $b$ is — contradicting our intuition about topic content.

**Question:** How do we organize a dataset into a clean matrix and measure similarity by **direction** rather than being misled by vector length?

## 2. Intuition and Exploration

When we stack $n$ data samples as the $n$ rows of a matrix $X \in \mathbb{R}^{n \times d}$, whole-dataset operations reduce to matrix multiplication: $X^T X$ compares **features** (columns), while $XX^T$ compares **samples** (rows) via every pairwise dot product.

To remove the effect of length (such as a document repeated twice), we project every sample vector onto the **unit sphere** by dividing by its Euclidean norm. The angle between two vectors then becomes a pure measure of topic similarity: vectors pointing in the same direction have cosine $1$, and orthogonal vectors have cosine $0$.

{% include interactive-frame.html path="interactives/chapter14/cosin.html?lang=en" title="Interactive: cosine similarity" description="Drag the document vectors and the query q; compare cosine with distance." height="640px" %}

### Short video: Cosine similarity between embedding vectors

{% include reel.html src="cosine-embedding.mp4" caption="Documents a = (1; 2; 0), b = (2; 4; 0) = 2a, c = (0; 1; 1), d = (3; 0; 1). By Euclidean distance, c is closer to a than b is (√3 < √5), against intuition. Normalizing onto the unit sphere: a and b coincide. Cosine: cos(a, b) = 1, cos(a, c) ≈ 0.63, cos(a, d) ≈ 0.42. Silent version; on-screen text in Vietnamese." %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Data matrix and Gram matrix).** For $n$ samples, each a **feature vector** $x_i \in \mathbb{R}^d$, the **data matrix** is $X \in \mathbb{R}^{n \times d}$ whose $i$-th row is $x_i^T$ (column $j$ holds feature $j$ across all samples). The **Gram matrix** of the samples is $K = XX^T \in \mathbb{R}^{n \times n}$, with $K_{ij} = x_i^Tx_j$.
</div>

The "rows are samples" convention is standard in NumPy, pandas, scikit-learn and PyTorch. Many whole-dataset operations become a single matrix product:
- $Xw$ is the vector of $n$ dot products $x_i^Tw$ (linear model predictions across all samples, Lesson 14-02);
- $\tfrac1n\mathbf{1}^TX$ is the vector of feature means;
- $X^TX$ ($d \times d$) compares **features**; after centring, dividing by $n - 1$ gives the covariance matrix (Lesson 11-05);
- $K = XX^T$ ($n \times n$) is symmetric positive semidefinite (Lesson 10-04) with $K_{ii} = \lVert x_i \rVert^2$.

<div class="textbook-definition" markdown="1">
**Definition 2 (Cosine similarity).** The **cosine similarity** of two nonzero vectors is

$$
\cos(x, y) = \frac{x^Ty}{\lVert x \rVert\,\lVert y \rVert} \in [-1, 1].
$$
</div>

By Lesson 01-02 this is the cosine of the angle between $x$ and $y$: $1$ for the same direction, $0$ for orthogonal, $-1$ for opposite, and **unchanged when a vector is scaled by a positive number**. If each row of $X$ is normalised to unit length (giving $\hat X$), the cosine-similarity matrix is exactly the Gram matrix $\hat X\hat X^T$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Gram matrix, distance, and cosine).**
1. Squared Euclidean distances read off the Gram matrix $K = XX^T$ as:
   $$\lVert x_i - x_j \rVert^2 = K_{ii} - 2K_{ij} + K_{jj}.$$
2. For unit vectors $\hat x, \hat y$, $\lVert \hat x - \hat y \rVert^2 = 2 - 2\cos(x, y)$. Thus, on the unit sphere, ranking by largest cosine similarity and by smallest Euclidean distance agree.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Expanding the inner product gives $\lVert x_i - x_j \rVert^2 = (x_i - x_j)^T(x_i - x_j) = x_i^Tx_i - 2x_i^Tx_j + x_j^Tx_j = K_{ii} - 2K_{ij} + K_{jj}$. When $\lVert \hat x \rVert = \lVert \hat y \rVert = 1$, $K_{ii} = K_{jj} = 1$ and $K_{ij} = \cos(x, y)$, yielding $\lVert \hat x - \hat y \rVert^2 = 2 - 2\cos(x, y)$. Since $c \mapsto 2 - 2c$ is decreasing, minimising distance is equivalent to maximising cosine.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (The opening document table).** With $X$ from the table of documents $a, b, c, d$:

$$
XX^T = \begin{bmatrix} 5 & 10 & 2 & 3 \\ 10 & 20 & 4 & 6 \\ 2 & 4 & 2 & 1 \\ 3 & 6 & 1 & 10 \end{bmatrix}, \qquad \hat X\hat X^T \approx \begin{bmatrix} 1 & 1 & 0.632 & 0.424 \\ 1 & 1 & 0.632 & 0.424 \\ 0.632 & 0.632 & 1 & 0.224 \\ 0.424 & 0.424 & 0.224 & 1 \end{bmatrix}.
$$

For instance, $\cos(a, c) = \tfrac{2}{\sqrt5\sqrt2} = \tfrac{2}{\sqrt{10}} \approx 0.632$. By cosine, $b$ is identical to $a$ (cosine $1$), followed by $c$ and then $d$ — matching our sense of content.
</div>

## 5. Applications

**Semantic search with embeddings.** Modern language models turn each sentence, passage or image into an **embedding** vector $e \in \mathbb{R}^d$ (typically $d$ from a few hundred to a few thousand) such that similar content gives vectors pointing in nearly the same direction. Semantic search (and RAG systems supplying context to a chatbot) forms the matrix $\hat E$ of normalised document embeddings, computes the normalised query embedding $\hat q$, and returns the documents with the largest entries of $\hat E\hat q$ (the largest cosines). One matrix–vector product replaces keyword matching. The attention mechanism in Transformers (Deep Learning course, Chapter 07) is also built on dot products between query and key vectors.

## 6. Exercises and Extensions

### Tier 1: Computational
**Problem 1.1.** Given $u = (1, -2, 2)^T$ and $v = (2, 1, -2)^T$, compute $u^Tv$, the norms $\lVert u \rVert, \lVert v \rVert$, and the cosine similarity $\cos(u, v)$.

<details markdown="1">
<summary>Answer</summary>

$u^Tv = 1(2) + (-2)(1) + 2(-2) = -4$. $\lVert u \rVert = \sqrt{1 + 4 + 4} = 3$, $\lVert v \rVert = \sqrt{4 + 1 + 4} = 3$. Thus $\cos(u, v) = -4/9$.

</details>

### Tier 2: Conceptual
**Problem 2.1.** For a data matrix $X \in \mathbb{R}^{1000 \times 50}$ of $1000$ documents and $50$ keywords, what are the dimensions of the Gram matrix $XX^T$ and the feature matrix $X^TX$? What does each matrix compare?

<details markdown="1">
<summary>Answer</summary>

$XX^T$ is $1000 \times 1000$ and holds pairwise dot products between **documents (samples)**. $X^TX$ is $50 \times 50$ and measures relationships between pairs of **keywords (features)**.

</details>

### Tier 3: Analytical & Proofs
**Problem 3.1.** Prove that every diagonal entry of the cosine similarity matrix $S = \hat{X}\hat{X}^T$ equals $1$, and every off-diagonal entry lies in $[-1, 1]$.

<details markdown="1">
<summary>Answer</summary>

Each row $\hat{x}_i$ of $\hat{X}$ has $\lVert \hat{x}_i \rVert = 1$, so $S_{ii} = \hat{x}_i^T \hat{x}_i = \lVert \hat{x}_i \rVert^2 = 1$. For $i \neq j$, by Cauchy–Schwarz, $\lvert S_{ij} \rvert = \lvert \hat{x}_i^T \hat{x}_j \rvert \le \lVert \hat{x}_i \rVert \lVert \hat{x}_j \rVert = 1$, so $S_{ij} \in [-1, 1]$.

</details>

### Tier 4: Comparative & Critical Thinking
**Problem 4.1.** When is Euclidean distance preferable to cosine similarity? Give a real-world data example where the absolute magnitude of a vector carries essential meaning.

<details markdown="1">
<summary>Answer</summary>

Euclidean distance is preferable when **absolute magnitude** matters — for instance, segmenting customers by spending (`($10, $20)` vs. `($1000, $2000)` share the same ratio but differ 100-fold in value), or comparing physical sensor readings (temperature, pressure) where scaling should not be ignored.

</details>

### Tier 5: Exploratory
**Problem 5.1.** In many text classification pipelines, one subtracts the mean vector $\mu = \tfrac{1}{n}\sum_{i=1}^n x_i$ from every row before taking cosine similarity (*centered cosine similarity* or **Pearson correlation**). Explain the geometric meaning of this centering step for two feature vectors.

---

**Additional Practice.** The exercises below reinforce computing Gram matrices, normalising embeddings, and proving properties of cosine similarity.

**Exercise 1.** With $X$ from Example 1, use the Gram matrix to compute $\lVert c - d \rVert$.

<details>
<summary>Answer</summary>

$\lVert c - d \rVert^2 = K_{33} - 2K_{34} + K_{44} = 2 - 2 + 10 = 10$, so $\lVert c - d \rVert = \sqrt{10}$. Direct check: $c - d = (-3, 1, 0)$.

</details>

**Exercise 2.** Show that $\cos(x, y)$ is unchanged when $x$ is replaced by $tx$ with $t > 0$, and changes sign when $t < 0$.

<details>
<summary>Answer</summary>

$\cos(tx, y) = \dfrac{t\,x^Ty}{\lvert t\rvert\,\lVert x \rVert\,\lVert y \rVert} = \operatorname{sign}(t)\cos(x, y)$.

</details>

**Exercise 3.** Show that for unit $x, y$, $\lVert x - y \rVert^2 = 2 - 2\cos(x, y)$. Deduce that among unit vectors, the one nearest to $q$ in Euclidean distance is also the one with the largest cosine with $q$.

<details>
<summary>Answer</summary>

$\lVert x - y \rVert^2 = \lVert x \rVert^2 - 2x^Ty + \lVert y \rVert^2 = 2 - 2x^Ty$, and $x^Ty = \cos(x, y)$. The map $c \mapsto 2 - 2c$ is decreasing, so minimising distance is maximising cosine.

</details>

**Exercise 4 (programming).** For an $n \times d$ NumPy array $X$, write one line computing the $n \times n$ cosine matrix, and a function returning the indices of the $k$ samples most similar to a query vector $q$.

<details>
<summary>Answer</summary>

`Xh = X / np.linalg.norm(X, axis=1, keepdims=True)`; `S = Xh @ Xh.T`. For a query: `s = Xh @ (q / np.linalg.norm(q))`, then `np.argsort(-s)[:k]`.

</details>

**Exercise 5.** Given the data matrix $X = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 4 & 0 \\ 0 & 1 & 1 \end{bmatrix}$, compute the Gram matrix $K = XX^T$ and the cosine similarity matrix $S = \hat{X}\hat{X}^T$. Which pair of samples is most similar?

<details markdown="1">
<summary>Answer</summary>

$$K = XX^T = \begin{bmatrix} 5 & 10 & 2 \\ 10 & 20 & 4 \\ 2 & 4 & 2 \end{bmatrix}.$$
The row norms are $\sqrt{5}, 2\sqrt{5}, \sqrt{2}$, so
$$S = \begin{bmatrix} 1 & 1 & 2/\sqrt{10} \\ 1 & 1 & 2/\sqrt{10} \\ 2/\sqrt{10} & 2/\sqrt{10} & 1 \end{bmatrix}.$$
Samples $1$ and $2$ have identical direction ($S_{12} = 1$) because row $2$ is twice row $1$.

</details>

**Exercise 6.** Compute the cosine similarity and Euclidean distance between $x = (3, 4)$ and $y = (6, 8)$, and compare with $z = (4, -3)$. Explain why $\cos(x, y) = 1$ even though $\|x - y\|_2 = 5$.

<details markdown="1">
<summary>Answer</summary>

- $\cos(x, y) = \frac{18 + 32}{5 \cdot 10} = 1$, while $\|x - y\|_2 = \|(3, 4)\|_2 = 5$.
- $\cos(x, z) = \frac{12 - 12}{5 \cdot 5} = 0$, while $\|x - z\|_2 = \|(-1, 7)\|_2 = \sqrt{50} = 5\sqrt{2}$.
Cosine similarity measures only the angle (invariant to positive scaling), whereas Euclidean distance depends on magnitude as well.

</details>

**Exercise 7.** Use the Gram matrix $K = XX^T$ from Exercise 5 to compute $\|x_1 - x_3\|_2^2$ and $\|x_2 - x_3\|_2^2$ via $K_{ii} - 2K_{ij} + K_{jj}$.

<details markdown="1">
<summary>Answer</summary>

- $\|x_1 - x_3\|_2^2 = K_{11} - 2K_{13} + K_{33} = 5 - 2(2) + 2 = 3$.
- $\|x_2 - x_3\|_2^2 = K_{22} - 2K_{23} + K_{33} = 20 - 2(4) + 2 = 14$.

</details>

**Exercise 8.** Three normalized document embeddings are stored: $\hat{e}_1 = (1, 0, 0)$, $\hat{e}_2 = (\frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}, 0)$, $\hat{e}_3 = (0, 0, 1)$. For query $q = (3, 1, 2)$, rank the documents by cosine similarity without normalizing $q$, and explain why this ranking is exact.

<details markdown="1">
<summary>Answer</summary>

Compute $\hat{E}q$: $\hat{e}_1^T q = 3$, $\hat{e}_2^T q = \frac{4}{\sqrt{2}} = 2\sqrt{2} \approx 2.828$, $\hat{e}_3^T q = 2$. Because each $\hat{e}_i$ has unit norm and $\|q\|_2 > 0$ is a common positive constant across all three items, the ordering of $\hat{e}_i^T q$ is identical to that of $\cos(\hat{e}_i, q)$: rank $1 > 2 > 3$.

</details>

**Exercise 9.** Prove that for any nonzero $x, y \in \mathbb{R}^d$, $-1 \le \cos(x, y) \le 1$, and $\cos(x, y) = 1$ if and only if $y = tx$ for some $t > 0$.

<details markdown="1">
<summary>Answer</summary>

By the Cauchy–Schwarz inequality (Lesson 07-02), $\lvert x^T y \rvert \le \|x\|_2 \|y\|_2$; dividing by $\|x\|_2 \|y\|_2 > 0$ gives $-1 \le \cos(x, y) \le 1$. Equality $\cos(x, y) = 1$ holds iff $x^T y = \|x\|_2 \|y\|_2 > 0$, which holds iff $x$ and $y$ point in the same direction ($y = tx$ with $t = \|y\|_2 / \|x\|_2 > 0$).

</details>

**Exercise 10 (advanced).** Let $X \in \mathbb{R}^{n \times d}$, $K = XX^T$, and $C = X^T X$. Prove that $K$ and $C$ are both symmetric positive semidefinite and have the exact same nonzero eigenvalues.

<details markdown="1">
<summary>Answer</summary>

For any $u \in \mathbb{R}^n$, $u^T K u = \|X^T u\|_2^2 \ge 0$; for any $v \in \mathbb{R}^d$, $v^T C v = \|Xv\|_2^2 \ge 0$, so both are symmetric positive semidefinite. If $Cv = \lambda v$ with $\lambda \ne 0$ and $v \ne 0$, set $u = Xv$. Then $u \ne 0$ (otherwise $\lambda v = X^T Xv = 0$, impossible) and $Ku = X(X^T Xv) = X(\lambda v) = \lambda u$. Conversely, $Ku = \lambda u$ implies $C(X^T u) = \lambda(X^T u)$. Hence $K$ and $C$ share the exact same nonzero eigenvalues.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Data matrix $X \in \mathbb{R}^{n \times d}$: rows are samples, columns are features.
- The Gram matrix $XX^T$ holds all dot products between samples; $\lVert x_i - x_j \rVert^2 = K_{ii} - 2K_{ij} + K_{jj}$.
- Cosine $x^Ty/(\lVert x \rVert\lVert y \rVert)$ compares directions, independent of length; with normalised rows the cosine matrix is $\hat X\hat X^T$.
- Embedding search: one product $\hat E\hat q$, then take the largest entries.
</div>
