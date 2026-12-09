---
layout: post
title: "A Neural Network Layer Is a Linear Transformation"
chapter: '14'
order: 3
lang: en
categories:
- chapter14
lesson_type: required
excerpt: "A network layer is y = σ(Wx + b): an affine map followed by an activation. Without σ, any stack of layers is still one matrix; ReLU lets a network solve XOR."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you should be able to:

- write a neural network layer $y = \sigma(Wx + b)$ and its batched form $\sigma(XW^T + \mathbf{1}b^T)$, and count its parameters;
- prove that stacking linear layers (without activations) still gives an affine map;
- explain geometrically what the activation function does, through the XOR example;
- compute the gradient of the loss with respect to $W$ as an outer product.

</div>

## 1. Opening Problem

The XOR problem: the four points $(0, 0)$ and $(1, 1)$ have label $0$, while $(1, 0)$ and $(0, 1)$ have label $1$. No straight line separates the two groups, so every linear model $w^Tx + c$ (with a threshold) fails. Yet a neural network with just **two hidden neurons** solves it completely — provided we keep a tiny nonlinear activation function.

**Question:** Why is stacking arbitrarily many layers useless without a nonlinear activation, and how exactly does an activation like ReLU bend space?

## 2. Intuition and Exploration

Geometrically, the affine part $Wx + b$ turns the square grid into a grid of parallelograms (Lesson 06-06): it can rotate, stretch, shear, and shift, but it never bends a straight line. Composing two affine layers without an activation in between still yields a single affine map.

The activation $\operatorname{ReLU}(t) = \max(t, 0)$ acts like a paper-folding step: it preserves positive values and collapses negative coordinates to $0$. Alternating affine maps with ReLU folds distorts space repeatedly until tangled classes (like XOR) become separable by a straight line at the final layer.

{% include interactive-frame.html path="interactives/chapter14/lop_no_ron.html?lang=en" title="Interactive: one neural-network layer warps the plane" description="Drag W and b and pick an activation to see how the grid is transformed." height="660px" %}

### Short video: A neural network layer warps the coordinate grid

{% include reel.html src="layer-warps-grid.mp4" caption="XOR: two points labeled 0 and two labeled 1; no straight line separates them. Step 1, the affine part x ↦ Wx + b with W = [1 1; 1 1], b = (0; −1): the grid is squashed onto one line because W has rank 1. Step 2, ReLU = max(t, 0): space is folded. In the hidden space h, the line h₁ − 2h₂ = 1/2 separates the two labels. Without ReLU only the affine map remains. Silent version; on-screen text in Vietnamese." %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition (Fully connected layer).** A **fully connected layer** from $\mathbb{R}^n$ to $\mathbb{R}^m$ is the map

$$
x \mapsto \sigma(Wx + b), \qquad W \in \mathbb{R}^{m \times n},\ b \in \mathbb{R}^m,
$$

where the **activation function** $\sigma$ acts entrywise, for example $\operatorname{ReLU}(t) = \max(t, 0)$ or $\tanh t$. Row $i$ of $W$ together with $b_i$ holds the weights of **neuron** $i$.
</div>

The part $x \mapsto Wx + b$ is an **affine** map (linear $W$ from Chapter 06 followed by shift $b$; packable into $\begin{bmatrix} W & b \end{bmatrix}\begin{bmatrix} x \\ 1 \end{bmatrix}$ as in Lesson 12-01). The layer has $mn + m$ parameters; e.g., mapping a $28 \times 28 = 784$-pixel image to $128$ neurons takes $784 \cdot 128 + 128 = 100{,}480$ parameters.

**Batched form.** With a data matrix $X \in \mathbb{R}^{N \times n}$ (rows are samples, Lesson 14-01), the whole batch is computed at once: $H = \sigma(XW^T + \mathbf{1}b^T) \in \mathbb{R}^{N \times m}$. Libraries such as PyTorch store $W^T$ directly and add $b$ by broadcasting (Lesson 14-05).

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Composition of affine layers).** A composition of affine maps is affine:

$$
W_2(W_1x + b_1) + b_2 = (W_2W_1)x + (W_2b_1 + b_2).
$$

Moreover, if $W_1 \in \mathbb{R}^{k \times n}$ then $\operatorname{rank}(W_2W_1) \le k$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The identity follows by direct expansion. The image of $W_2W_1$ is the image under $W_2$ of $\operatorname{Col}(W_1) \subseteq \mathbb{R}^k$, a space of dimension $\le k$, so $\operatorname{rank}(W_2W_1) \le k$ (Lesson 05-05). $\blacksquare$
</div>

Thus a ten-layer deep network without $\sigma$ still represents only an affine function, drawing only straight decision boundaries; and a narrow hidden layer of $k$ neurons forces that function to have rank $\le k$ (the idea behind the linear autoencoder, equivalent to PCA, Lesson 11-05).

**Gradient with respect to weights.** With $z = Wx + b$ and $\delta = \partial L/\partial z \in \mathbb{R}^m$ (from backpropagation), since $z_i = \sum_j W_{ij}x_j + b_i$:

$$
\frac{\partial L}{\partial W} = \delta\, x^T, \qquad \frac{\partial L}{\partial b} = \delta, \qquad \frac{\partial L}{\partial x} = W^T\delta.
$$

The gradient with respect to $W$ is an **outer product** (rank $\le 1$); for a batch, $\partial L/\partial W = \Delta^TX$ is a sum of outer products. Backpropagating through the layer multiplies by the **transpose** $W^T$.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (XOR with two ReLU neurons).** Take

$$
W = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}, \quad b = \begin{bmatrix} 0 \\ -1 \end{bmatrix}, \quad h = \operatorname{ReLU}(Wx + b), \quad \hat y = h_1 - 2h_2.
$$

| $x$ | $Wx + b$ | $h$ | $\hat y$ |
|---|---|---|---|
| $(0, 0)$ | $(0, -1)$ | $(0, 0)$ | $0$ |
| $(1, 0)$ | $(1, 0)$ | $(1, 0)$ | $1$ |
| $(0, 1)$ | $(1, 0)$ | $(1, 0)$ | $1$ |
| $(1, 1)$ | $(2, 1)$ | $(2, 1)$ | $0$ |

The hidden layer sends the four points to three points $(0, 0)$, $(1, 0)$, $(2, 1)$ in $h$-space, where the line $h_1 - 2h_2 = \tfrac12$ separates the labels. Drop ReLU and $\hat y = (x_1 + x_2) - 2(x_1 + x_2 - 1) = 2 - x_1 - x_2$, giving $2, 1, 1, 0$: wrong at $(0, 0)$.
</div>

## 5. Applications

**Projection layers in Transformers.** In a Transformer (Deep Learning course, Chapter 07), each token is a vector $x \in \mathbb{R}^d$, multiplied by three learned matrices $W_Q, W_K, W_V$ to get query, key and value vectors. The attention score between two tokens is the dot product $q_i^Tk_j$ (Lesson 14-01), and the output is a linear combination of value vectors. Large language models have billions of parameters mostly inside such matrices $W$; LoRA fine-tuning learns only an extra low-rank matrix $\Delta W = BA$ (Lesson 11-03) per layer.

## 6. Exercises and Extensions

### Tier 1: Computational
**Problem 1.1.** For the layer $y = \operatorname{ReLU}(Wx + b)$ with $W = \begin{bmatrix} 2 & -1 \\ 0 & 3 \end{bmatrix}$, $b = \begin{bmatrix} -1 \\ -4 \end{bmatrix}$, and $x = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$, compute $y$ and count the layer's parameters.

<details markdown="1">
<summary>Answer</summary>

$Wx + b = \begin{bmatrix} 2(1) - 1(1) - 1 \\ 0(1) + 3(1) - 4 \end{bmatrix} = \begin{bmatrix} 0 \\ -1 \end{bmatrix} \implies y = \operatorname{ReLU}(0, -1)^T = (0, 0)^T$. Total parameters: $2 \cdot 2 + 2 = 6$.

</details>

### Tier 2: Conceptual
**Problem 2.1.** A network has architecture $100 \xrightarrow{\text{linear}} 5 \xrightarrow{\text{linear}} 100$ (no activation functions). Its overall map is a matrix $M \in \mathbb{R}^{100 \times 100}$. What is the maximum possible rank of $M$, and how does this relate to data compression?

<details markdown="1">
<summary>Answer</summary>

By Theorem 1, because the bottleneck layer has $5$ neurons, $\operatorname{rank}(M) \le 5$. Outputs are forced to lie in an at most $5$-dimensional subspace of $\mathbb{R}^{100}$ — analogous to projecting onto a $5$-dimensional subspace in PCA.

</details>

### Tier 3: Analytical & Proofs
**Problem 3.1.** Prove that for a batch $X \in \mathbb{R}^{N \times n}$ and $Z = XW^T + \mathbf{1}b^T \in \mathbb{R}^{N \times m}$, if $\Delta = \frac{\partial L}{\partial Z} \in \mathbb{R}^{N \times m}$, then $\frac{\partial L}{\partial W} = \Delta^T X$.

<details markdown="1">
<summary>Answer</summary>

By the chain rule, $\frac{\partial L}{\partial W_{ij}} = \sum_{k=1}^N \sum_{l=1}^m \frac{\partial L}{\partial Z_{kl}} \frac{\partial Z_{kl}}{\partial W_{ij}}$. Since $Z_{kl} = \sum_{r=1}^n X_{kr} W_{lr} + b_l$, we have $\frac{\partial Z_{kl}}{\partial W_{ij}} = X_{kj}$ if $l = i$ and $0$ otherwise. Hence
$$\frac{\partial L}{\partial W_{ij}} = \sum_{k=1}^N \Delta_{ki} X_{kj} = (\Delta^T X)_{ij}.$$

</details>

### Tier 4: Comparative & Critical Thinking
**Problem 4.1.** Compare $\operatorname{ReLU}(t) = \max(t, 0)$ with the identity $\sigma(t) = t$ and $\tanh(t)$ on two criteria: (a) nonlinearity for solving XOR, and (b) derivatives during backpropagation for $t > 0$ and $t < 0$.

<details markdown="1">
<summary>Answer</summary>

- (a) $\sigma(t) = t$ is linear and cannot solve XOR; both $\operatorname{ReLU}$ and $\tanh$ are nonlinear and can solve XOR.
- (b) For $t > 0$, $\operatorname{ReLU}$ has derivative $1$ (passing gradients through unchanged across many layers), whereas $\tanh'(t) \to 0$ for large $|t|$ (causing vanishing gradients). Conversely, for $t < 0$, $\operatorname{ReLU}$ has derivative $0$ (which can cause "dead neurons" if inputs stay negative).

</details>

### Tier 5: Exploratory
**Problem 5.1.** In LoRA (Low-Rank Adaptation) fine-tuning, instead of updating a huge weight matrix $W_0 \in \mathbb{R}^{4096 \times 4096}$, one freezes $W_0$ and trains $W = W_0 + BA$ with $B \in \mathbb{R}^{4096 \times 8}$ and $A \in \mathbb{R}^{8 \times 4096}$. Compute the parameter reduction ratio and explain the role of the rank $r = 8$.

---

**Additional Practice.** The exercises below reinforce collapsing linear layers, parameter counting, gradient computation, and the role of activations.

**Exercise 1.** Two linear layers $W_1 = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}$, $b_1 = (1, 0)$ and $W_2 = \begin{bmatrix} 1 & -1 \end{bmatrix}$, $b_2 = 3$. Write their composition as a single layer.

<details>
<summary>Answer</summary>

$W_2W_1 = \begin{bmatrix} 1 & 1 \end{bmatrix}$, $W_2b_1 + b_2 = 1 + 3 = 4$. The composition is $x \mapsto x_1 + x_2 + 4$.

</details>

**Exercise 2.** How many parameters does a $784 \to 256 \to 64 \to 10$ network (three fully connected layers with biases) have? If all activations are removed, what is the largest possible rank of the equivalent map?

<details>
<summary>Answer</summary>

$784 \cdot 256 + 256 = 200{,}960$; $256 \cdot 64 + 64 = 16{,}448$; $64 \cdot 10 + 10 = 650$; total $218{,}058$. Without activations the network is $x \mapsto W_3W_2W_1x + c$ with a $10 \times 784$ matrix of rank $\le \min(784, 256, 64, 10) = 10$ (here limited by the number of outputs).

</details>

**Exercise 3.** Recheck Example 1 with $\hat y = h_1 - 2h_2$, and explain why $\sigma(t) = t$ (the identity) cannot solve XOR, whatever $W, b$ and output layer are chosen.

<details>
<summary>Answer</summary>

The table in Example 1 gives $0, 1, 1, 0$. With the identity $\sigma$, by Theorem 1 the network is an affine function $f(x) = a^Tx + c$. Then $f(0,0) + f(1,1) = 2c + a_1 + a_2 = f(1,0) + f(0,1)$, so the left side cannot be $0 + 0$ while the right side is $1 + 1$.

</details>

**Exercise 4.** For $L = \tfrac12\lVert Wx - t \rVert^2$, show that $\partial L/\partial W = (Wx - t)x^T$, and explain why one gradient step on a single sample changes $W$ by a rank-$1$ matrix.

<details>
<summary>Answer</summary>

Here $z = Wx$ and $\delta = \partial L/\partial z = Wx - t$, so $\partial L/\partial W = \delta x^T$. The update $W \leftarrow W - \eta\,\delta x^T$ adds an outer product $uv^T$ to $W$, which has rank $\le 1$.

</details>

**Exercise 5.** Compute the output $y = \operatorname{ReLU}(Wx + b)$ for $W = \begin{bmatrix} 1 & -2 \\ -1 & 1 \\ 2 & 1 \end{bmatrix}$, $b = \begin{bmatrix} 1 \\ 0 \\ -3 \end{bmatrix}$, and $x = \begin{bmatrix} 2 \\ 1 \end{bmatrix}$.

<details markdown="1">
<summary>Answer</summary>

$Wx + b = \begin{bmatrix} 2 - 2 + 1 \\ -2 + 1 + 0 \\ 4 + 1 - 3 \end{bmatrix} = \begin{bmatrix} 1 \\ -1 \\ 2 \end{bmatrix}$. Applying $\operatorname{ReLU}(t) = \max(0, t)$ entrywise yields $y = (1, 0, 2)^T$.

</details>

**Exercise 6.** Collapse three linear layers (no bias, no activation) $W_1 = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, $W_2 = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}$, $W_3 = \begin{bmatrix} 1 & 0 \end{bmatrix}$ into a single $1 \times 2$ weight matrix $W_{\text{eff}} = W_3 W_2 W_1$.

<details markdown="1">
<summary>Answer</summary>

$W_2 W_1 = \begin{bmatrix} 2 & 1 \\ 1 & 3 \end{bmatrix}$, so $W_{\text{eff}} = W_3(W_2 W_1) = \begin{bmatrix} 2 & 1 \end{bmatrix}$. The $3$-layer stack reduces to the linear map $x \mapsto 2x_1 + x_2$.

</details>

**Exercise 7.** A $2$-layer network with batch size $B = 32$, input dimension $d = 128$, hidden dimension $h = 64$, and output dimension $m = 10$ computes $H = \operatorname{ReLU}(XW_1^T + \mathbf{1}b_1^T)$ and $Y = HW_2^T + \mathbf{1}b_2^T$. State the shapes of $X, W_1, b_1, H, W_2, b_2, Y$ and the total number of trainable parameters.

<details markdown="1">
<summary>Answer</summary>

- Shapes: $X: 32 \times 128$; $W_1: 64 \times 128$; $b_1: 64$; $H: 32 \times 64$; $W_2: 10 \times 64$; $b_2: 10$; $Y: 32 \times 10$.
- Total parameters: $(64 \cdot 128 + 64) + (10 \cdot 64 + 10) = 8256 + 650 = 8906$.

</details>

**Exercise 8.** For a linear layer $z = Wx + b$ with loss $L(z)$, backpropagation gives $\frac{\partial L}{\partial W} = \delta x^T$, $\frac{\partial L}{\partial b} = \delta$, and $\frac{\partial L}{\partial x} = W^T \delta$, where $\delta = \frac{\partial L}{\partial z}$. Verify that all matrix dimensions match when $W \in \mathbb{R}^{m \times d}$, $x \in \mathbb{R}^d$, and $\delta \in \mathbb{R}^m$.

<details markdown="1">
<summary>Answer</summary>

- $\delta x^T$: $(m \times 1)(1 \times d) = m \times d$, matching $W$.
- $\delta$: $m \times 1$, matching $b$.
- $W^T \delta$: $(d \times m)(m \times 1) = d \times 1$, matching $x$.

</details>

**Exercise 9.** Consider the $1$D ReLU network with $2$ hidden neurons: $f(x) = \operatorname{ReLU}(x) - 2\operatorname{ReLU}(x - 1)$. Write explicit formulas for $f(x)$ on $x < 0$, $0 \le x < 1$, and $x \ge 1$, and identify the fold points.

<details markdown="1">
<summary>Answer</summary>

- $x < 0$: $f(x) = 0$.
- $0 \le x < 1$: $f(x) = x$.
- $x \ge 1$: $f(x) = x - 2(x - 1) = 2 - x$.
The fold points are $x = 0$ and $x = 1$ (where each ReLU neuron's pre-activation crosses $0$), producing a non-monotonic tent shape.

</details>

**Exercise 10 (advanced).** During backpropagation through a layer $W \in \mathbb{R}^{m \times d}$ ($m \ge d$) with singular values $\sigma_1 \ge \dots \ge \sigma_d > 0$, the gradient passed backward is $\nabla_x L = W^T \delta$. Prove that for $\delta \in \operatorname{Col}(W)$, $\sigma_d \|\delta\|_2 \le \|W^T \delta\|_2 \le \sigma_1 \|\delta\|_2$, and explain how $\sigma_1 \ll 1$ or $\sigma_1 \gg 1$ across $L$ layers leads to vanishing or exploding gradients.

<details markdown="1">
<summary>Answer</summary>

Write the SVD $W = U\Sigma V^T$, so $W^T = V\Sigma^T U^T$. For $\delta \in \operatorname{Col}(W) = \operatorname{span}\{u_1, \dots, u_d\}$, let $c = U^T \delta$; then $\|c\|_2 = \|\delta\|_2$ with only the first $d$ entries nonzero, giving
$$\sigma_d^2 \|\delta\|_2^2 = \sigma_d^2 \sum_{i=1}^d c_i^2 \le \sum_{i=1}^d \sigma_i^2 c_i^2 = \|W^T \delta\|_2^2 \le \sigma_1^2 \sum_{i=1}^d c_i^2 = \sigma_1^2 \|\delta\|_2^2.$$
Across $L$ layers, gradient norms scale roughly as $\sigma^L$: if $\sigma_1 < 1$, $\sigma_1^L \to 0$ (vanishing gradients); if $\sigma_1 > 1$, components along top singular vectors grow as $\sigma_1^L \to \infty$ (exploding gradients).

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- One layer: $y = \sigma(Wx + b)$, an affine map followed by an entrywise activation; batched, $\sigma(XW^T + \mathbf{1}b^T)$.
- Compositions of affine layers are affine: $(W_2W_1)x + (W_2b_1 + b_2)$; without $\sigma$ a deep network is no stronger than one layer.
- ReLU folds space; two ReLU neurons suffice for XOR.
- $\partial L/\partial W = \delta x^T$ (an outer product); backpropagation multiplies by $W^T$.
</div>
