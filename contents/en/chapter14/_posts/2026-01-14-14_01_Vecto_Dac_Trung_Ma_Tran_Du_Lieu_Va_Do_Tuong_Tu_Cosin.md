---
layout: post
title: "Feature Vectors, Data Matrices and Cosine Similarity"
chapter: '14'
order: 1
owner: Nguyen Le Linh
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

## A motivating example

Four short documents are described by how often three words appear: "vector", "matrix", "probability":

| Document | vector | matrix | probability |
|---|---|---|---|
| $a$ | $1$ | $2$ | $0$ |
| $b$ | $2$ | $4$ | $0$ |
| $c$ | $0$ | $1$ | $1$ |
| $d$ | $3$ | $0$ | $1$ |

Document $b$ is just $a$ written twice as long. In Euclidean distance, $\lVert a - b \rVert = \sqrt5 \approx 2.24$ but $\lVert a - c \rVert = \sqrt3 \approx 1.73$, so $c$ is "closer" to $a$ than $b$ is. That contradicts our sense of content. We need a measure that only cares about the **direction** of a vector.

## The data matrix

<div class="textbook-definition" markdown="1">
**Definition.** For $n$ samples, each a **feature vector** $x_i \in \mathbb{R}^d$, the **data matrix** is $X \in \mathbb{R}^{n \times d}$ whose $i$-th row is $x_i^T$. Column $j$ of $X$ holds the value of feature $j$ across all samples.
</div>

The "rows are samples" convention is standard in NumPy, pandas, scikit-learn and PyTorch. Many whole-dataset operations become a single matrix product:

- $Xw$ is the vector of the $n$ dot products $x_i^Tw$ (the predictions of a linear model on every sample, Lesson 14-02);
- $\tfrac1n\mathbf{1}^TX$ is the vector of feature means;
- $X^TX$ ($d \times d$) compares **features**; after centring, dividing by $n - 1$ gives the covariance matrix (Lesson 11-05);
- $XX^T$ ($n \times n$) compares **samples**.

<div class="textbook-definition" markdown="1">
**Definition.** The **Gram matrix** of the samples is $K = XX^T$, with $K_{ij} = x_i^Tx_j$.
</div>

$K$ is symmetric positive semidefinite (Lesson 10-04), and $K_{ii} = \lVert x_i \rVert^2$. Euclidean distances can also be read off $K$: $\lVert x_i - x_j \rVert^2 = K_{ii} - 2K_{ij} + K_{jj}$.

## Cosine similarity

<div class="textbook-definition" markdown="1">
**Definition.** The **cosine similarity** of two nonzero vectors is

$$
\cos(x, y) = \frac{x^Ty}{\lVert x \rVert\,\lVert y \rVert} \in [-1, 1].
$$
</div>

By Lesson 01-02 this is the cosine of the angle between $x$ and $y$. It equals $1$ when the vectors point the same way, $0$ when they are orthogonal, $-1$ when opposite, and it is **unchanged when a vector is scaled by a positive number**. If each row of $X$ is normalised to a unit vector (giving $\hat X$), the cosine-similarity matrix is exactly the Gram matrix $\hat X\hat X^T$.

<div class="textbook-example" markdown="1">
**Example 1 (the motivating example).** With $X$ the table above,

$$
XX^T = \begin{bmatrix} 5 & 10 & 2 & 3 \\ 10 & 20 & 4 & 6 \\ 2 & 4 & 2 & 1 \\ 3 & 6 & 1 & 10 \end{bmatrix}, \qquad \hat X\hat X^T \approx \begin{bmatrix} 1 & 1 & 0.632 & 0.424 \\ 1 & 1 & 0.632 & 0.424 \\ 0.632 & 0.632 & 1 & 0.224 \\ 0.424 & 0.424 & 0.224 & 1 \end{bmatrix}.
$$

For instance $\cos(a, c) = \tfrac{2}{\sqrt5\sqrt2} = \tfrac{2}{\sqrt{10}} \approx 0.632$. By cosine, $b$ is identical to $a$ (cosine $1$), then comes $c$, and finally $d$. This ordering matches our sense of content.
</div>

**Relation to distance.** For unit vectors, $\lVert \hat x - \hat y \rVert^2 = 2 - 2\cos(x, y)$: on the unit sphere, ranking by cosine and by Euclidean distance agree. That is why many systems normalise embeddings and then use dot products.

## Application: semantic search with embeddings

Modern language models turn each sentence, passage or image into an **embedding** vector $e \in \mathbb{R}^d$ (typically $d$ from a few hundred to a few thousand) such that similar content gives vectors pointing in nearly the same direction. Semantic search (and RAG systems that supply context to a chatbot) works like this: form the matrix $\hat E$ of normalised embeddings of all documents, compute the embedding $\hat q$ of the query, and return the documents with the largest entries of $\hat E\hat q$, that is, the largest cosines. One matrix–vector product replaces keyword matching. The attention mechanism in Transformers (Deep Learning course, Chapter 07) is also built on dot products between query and key vectors.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter14/cosin.html?lang=en" title="Interactive: cosine similarity" description="Drag the document vectors and the query q; compare cosine with distance." height="640px" %}

### Short video: Cosine similarity between embedding vectors

{% include reel.html src="cosine-embedding.mp4" caption="Documents a = (1; 2; 0), b = (2; 4; 0) = 2a, c = (0; 1; 1), d = (3; 0; 1). By Euclidean distance, c is closer to a than b is (√3 < √5), against intuition. Normalizing onto the unit sphere: a and b coincide. Cosine: cos(a, b) = 1, cos(a, c) ≈ 0.63, cos(a, d) ≈ 0.42. Silent version; on-screen text in Vietnamese." %}

## Exercises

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

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Data matrix $X \in \mathbb{R}^{n \times d}$: rows are samples, columns are features.
- The Gram matrix $XX^T$ holds all dot products between samples; $\lVert x_i - x_j \rVert^2 = K_{ii} - 2K_{ij} + K_{jj}$.
- Cosine $x^Ty/(\lVert x \rVert\lVert y \rVert)$ compares directions, independent of length; with normalised rows the cosine matrix is $\hat X\hat X^T$.
- Embedding search: one product $\hat E\hat q$, then take the largest entries.
</div>
