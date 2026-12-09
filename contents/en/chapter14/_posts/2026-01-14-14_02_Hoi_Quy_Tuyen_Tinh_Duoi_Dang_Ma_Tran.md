---
layout: post
title: "Linear Regression in Matrix Form"
chapter: '14'
order: 2
lang: en
categories:
- chapter14
lesson_type: required
excerpt: "The model ŷ = Xw, the MSE loss, the gradient (2/n)Xᵀ(Xw − y), and two ways to find w: the normal equations or gradient descent, whose speed is set by the eigenvalues of XᵀX."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you should be able to:

- write the linear regression model and the MSE loss in matrix form;
- compute the gradient $\nabla L(w) = \tfrac2n X^T(Xw - y)$ and recognise $\nabla L = 0$ as the normal equations;
- run gradient descent, choose the learning rate from the eigenvalues of $X^TX$, and explain why conditioning affects the speed of convergence.

</div>

## 1. Opening Problem

Chapter 08 solved least squares with the normal equations and QR. In machine learning the same problem is seen as **training a model**: choose parameters $w$ to minimise a loss function, usually by gradient descent. With millions of samples and thousands of features, or with nonlinear models (Lesson 14-03), there is no tractable closed form; yet a gradient can always be computed.

Data used in this lesson: the four points $(x, y) = (0, 1), (1, 3), (2, 4), (3, 6)$.

**Question:** How do we formulate linear regression as minimising a matrix loss function, and what does linear algebra tell us about how fast gradient descent converges?

## 2. Intuition and Exploration

The mean squared error (MSE) loss $L(w) = \tfrac1n\lVert Xw - y \rVert^2$ forms a convex multidimensional "bowl" (a positive semidefinite quadratic form). The bottom of the bowl lies where the slope vanishes ($\nabla L(w) = 0$), which is precisely the normal equations $X^TXw = X^Ty$.

Instead of jumping straight to the bottom via matrix inversion, **gradient descent** takes small steps downhill opposite the local gradient. When the bowl is nearly circular (eigenvalues of the Hessian are close), steps head directly to the minimum; when the bowl is squashed into a long narrow canyon (large condition number $\kappa = \lambda_{\max}/\lambda_{\min}$), the iterates zig-zag across the canyon walls and progress slowly.

{% include interactive-frame.html path="interactives/chapter08/binh_phuong_toi_thieu.html?mode=fit&lang=en" title="Interactive: linear regression with matrices" description="Drag the data points, change the degree and see the solution of XᵀXβ = Xᵀy." height="680px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition (Linear model and MSE loss).** With a data matrix $X \in \mathbb{R}^{n \times d}$ (Lesson 14-01; for an intercept, add a column of ones) and labels $y \in \mathbb{R}^n$, the linear model predicts $\hat y = Xw$. The **mean squared error** (MSE) is

$$
L(w) = \frac1n \lVert Xw - y \rVert^2 = \frac1n\left(w^TX^TXw - 2y^TXw + y^Ty\right).
$$
</div>

This is a quadratic form in $w$ (Lesson 10-03) with positive semidefinite matrix $\tfrac1n X^TX$, so $L$ is convex and every stationary point is a global minimum.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Gradient and Hessian of the MSE).** $\nabla L(w) = \dfrac2n X^T(Xw - y)$ and the Hessian is $H = \dfrac2n X^TX$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** For any direction $h$, $L(w + h) = \tfrac1n\lVert (Xw - y) + Xh \rVert^2 = L(w) + \tfrac2n (Xw - y)^TXh + \tfrac1n \lVert Xh \rVert^2$. The part linear in $h$ is $\big(\tfrac2n X^T(Xw - y)\big)^T h$, so that is the gradient; the quadratic part is $\tfrac12 h^T\big(\tfrac2n X^TX\big)h$, giving the Hessian $H = \tfrac2n X^TX$. $\blacksquare$
</div>

Setting $\nabla L = 0$ gives $X^TXw = X^Ty$: exactly the **normal equations** of Lesson 08-02. Both viewpoints (geometric: project $y$ onto $\operatorname{Col}(X)$; analytic: gradient equals $0$) give the same solution.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Convergence of gradient descent).** Starting from $w_0$, iterate $w_{k+1} = w_k - \eta\,\nabla L(w_k) = w_k - \frac{2\eta}{n} X^T(Xw_k - y)$ with learning rate $\eta > 0$. Let $w^{\star}$ be the solution and $0 < \lambda_{\min} \le \lambda_{\max}$ the eigenvalues of $H$ (assuming $X$ has full column rank). Then $w_{k+1} - w^{\star} = (I - \eta H)(w_k - w^{\star})$, and gradient descent converges if and only if $0 < \eta < 2/\lambda_{\max}$. The error shrinks by at least $\rho = \max(\lvert 1 - \eta\lambda_{\min}\rvert, \lvert 1 - \eta\lambda_{\max}\rvert)$ per step.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Since $\nabla L(w^{\star}) = 0$ and $\nabla L$ is affine, $\nabla L(w_k) = H(w_k - w^{\star})$; substituting into the iteration gives the first relation. $H$ is symmetric, hence orthogonally diagonalisable (Lesson 10-02); in the eigenbasis each component of the error is multiplied by $1 - \eta\lambda_i$ per step. The sequence tends to $0$ for every starting point if and only if $\lvert 1 - \eta\lambda_i \rvert < 1$ for all $i$, i.e. $0 < \eta < 2/\lambda_{\max}$. $\blacksquare$
</div>

This is the same argument as for matrix powers (Lesson 09-06) and Markov chains (Lesson 13-03). The optimal step $\eta = 2/(\lambda_{\min} + \lambda_{\max})$ gives $\rho = \dfrac{\kappa - 1}{\kappa + 1}$, where $\kappa = \lambda_{\max}/\lambda_{\min}$ is the condition number of $X^TX$ (Lesson 08-05). Features on very different scales make $\kappa$ large and gradient descent slow: that is why features are **standardised** before training.

**Stochastic gradient descent (SGD).** When $n$ is huge, each step uses only a small batch $B$ of a few dozen to a few hundred rows of $X$: $\nabla L \approx \tfrac{2}{\lvert B\rvert} X_B^T(X_Bw - y_B)$.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Closed form).** With a column of ones and a column of $x$ from the four data points:

$$
X = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \\ 1 & 3 \end{bmatrix}, \quad X^TX = \begin{bmatrix} 4 & 6 \\ 6 & 14 \end{bmatrix}, \quad X^Ty = \begin{bmatrix} 14 \\ 29 \end{bmatrix}.
$$

Solving gives $w = (1.1, 1.6)$, i.e. $\hat y = 1.1 + 1.6x$. The residual is $Xw - y = (0.1, -0.3, 0.3, -0.1)$, so $L(w) = 0.2/4 = 0.05$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Gradient descent on the sample data).** Here $n = 4$, and $H = \tfrac12 X^TX$ has eigenvalues $\lambda = \tfrac12(9 \pm \sqrt{61}) \approx 0.595$ and $8.405$. So we need $\eta < 2/8.405 \approx 0.238$.

With $\eta = 0.2$ and $w_0 = 0$: $\nabla L(w_0) = -\tfrac12 X^Ty = (-7, -14.5)$, so $w_1 = (1.4, 2.9)$ with $L(w_1) = 7.225$ (versus $L(w_0) = 15.5$). After 10 steps $w_{10} \approx (1.002, 1.601)$ with $L \approx 0.0595$; after about 100 steps $w$ agrees with $(1.1, 1.6)$ to four digits. The contraction factor is $\rho = \max(1 - 0.2 \cdot 0.595,\ 0.2 \cdot 8.405 - 1) \approx 0.881$.
</div>

## 5. Applications

**Predicting several outputs at once.** If each sample has $m$ labels (say temperature forecasts at $m$ stations), stack them as $Y \in \mathbb{R}^{n \times m}$ and find $W \in \mathbb{R}^{d \times m}$ minimising $\tfrac1n\lVert XW - Y \rVert_F^2$. The gradient is $\tfrac2n X^T(XW - Y)$ and the solution $W = (X^TX)^{-1}X^TY$: $m$ independent regressions sharing one matrix $X^TX$, which needs to be factorised only once (for example by Cholesky, Lesson 10-05). The last layer of many neural networks is exactly such a model on top of features the network has learned.

## 6. Exercises and Extensions

### Tier 1: Computational
**Problem 1.1.** Given $X = \begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix}$ and $y = \begin{bmatrix} 2 \\ 4 \end{bmatrix}$, compute the gradient $\nabla L(w)$ at $w_0 = (0, 0)^T$ and find $w_1$ after one gradient descent step with $\eta = 0.1$.

<details markdown="1">
<summary>Answer</summary>

With $n = 2$, $\nabla L(0) = \tfrac22 X^T(0 - y) = -X^T y = -\begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix}\begin{bmatrix} 2 \\ 4 \end{bmatrix} = \begin{bmatrix} -6 \\ -10 \end{bmatrix}$.
Thus $w_1 = w_0 - 0.1(-6, -10)^T = (0.6, 1.0)^T$.

</details>

### Tier 2: Conceptual
**Problem 2.1.** Why does gradient descent converge much more slowly when two features have vastly different scales (e.g., $x_1$ is house area in $\text{m}^2$ from $50$ to $200$, and $x_2$ is number of bedrooms from $1$ to $4$) than when features are standardised?

<details markdown="1">
<summary>Answer</summary>

Scale mismatch makes one eigenvalue $\lambda_{\max}$ of $X^T X$ huge and another $\lambda_{\min}$ tiny, inflating the condition number $\kappa = \lambda_{\max}/\lambda_{\min}$. The step size $\eta$ is capped by $2/\lambda_{\max}$, so progress along the $\lambda_{\min}$ direction is tiny (contraction factor $\rho = \frac{\kappa - 1}{\kappa + 1}$ stays close to $1$).

</details>

### Tier 3: Analytical & Proofs
**Problem 3.1.** Prove that for the optimal learning rate $\eta^{\star} = \frac{2}{\lambda_{\min} + \lambda_{\max}}$, the contraction factor in Theorem 2 achieves its minimum $\rho^{\star} = \frac{\kappa - 1}{\kappa + 1}$ (where $\kappa = \lambda_{\max}/\lambda_{\min}$).

<details markdown="1">
<summary>Answer</summary>

The function $f(\eta) = \max(\lvert 1 - \eta\lambda_{\min}\rvert, \lvert 1 - \eta\lambda_{\max}\rvert)$ is minimised where the two opposite-sign branches meet: $1 - \eta\lambda_{\min} = -(1 - \eta\lambda_{\max}) \iff \eta(\lambda_{\min} + \lambda_{\max}) = 2 \iff \eta^{\star} = \frac{2}{\lambda_{\min} + \lambda_{\max}}$. Substituting back gives $\rho^{\star} = 1 - \frac{2\lambda_{\min}}{\lambda_{\min} + \lambda_{\max}} = \frac{\lambda_{\max} - \lambda_{\min}}{\lambda_{\max} + \lambda_{\min}} = \frac{\kappa - 1}{\kappa + 1}$.

</details>

### Tier 4: Comparative & Critical Thinking
**Problem 4.1.** Compare solving linear regression via the **normal equations** ($w = (X^TX)^{-1}X^Ty$) versus **gradient descent** in computational cost when $n = 10^6$ samples and (a) $d = 20$ features, (b) $d = 50{,}000$ features.

<details markdown="1">
<summary>Answer</summary>

- (a) For $d = 20$, the normal equations take $O(nd^2 + d^3)$ — forming and solving a $20 \times 20$ system takes milliseconds and gives the exact answer faster than gradient descent.
- (b) For $d = 50{,}000$, forming and inverting a $50{,}000 \times 50{,}000$ matrix costs $O(d^3) \sim 10^{14}$ operations and tens of GB of RAM, which is infeasible. Gradient descent (especially mini-batch SGD) costs only $O(|B| d)$ per step and scales easily.

</details>

### Tier 5: Exploratory
**Problem 5.1.** In neural network training, **momentum** is often added to gradient descent: $v_{k+1} = \beta v_k - \eta \nabla L(w_k)$, $w_{k+1} = w_k + v_{k+1}$. Explain intuitively how momentum dampens cross-canyon oscillations and accelerates progress along the narrow valley when $\kappa$ is large.

---

**Additional Practice.** The exercises below reinforce gradient computation, convergence conditions, ridge regularisation, and SGD.

**Exercise 1.** With the data of Example 1, check that $X^T(Xw - y) = 0$ at $w = (1.1, 1.6)$ and explain its geometric meaning.

<details>
<summary>Answer</summary>

$r = Xw - y = (0.1, -0.3, 0.3, -0.1)$. The entries sum to $0$; $0 \cdot 0.1 + 1 \cdot (-0.3) + 2 \cdot 0.3 + 3 \cdot (-0.1) = 0$. The residual is orthogonal to both columns of $X$, so $Xw$ is the projection of $y$ onto $\operatorname{Col}(X)$.

</details>

**Exercise 2.** With $H$ from Example 2, what happens when gradient descent runs with $\eta = 0.25$? Which learning rate gives the best speed, and what is the contraction factor then?

<details>
<summary>Answer</summary>

$\eta = 0.25 > 0.238$: $\lvert 1 - 0.25 \cdot 8.405 \rvert \approx 1.10 > 1$, so the component along the eigenvector of $\lambda_{\max}$ oscillates and grows; the method diverges. The best is $\eta = 2/(0.595 + 8.405) = 2/9 \approx 0.222$, with $\rho = (8.405 - 0.595)/9 \approx 0.868$.

</details>

**Exercise 3.** Add ridge regularisation: $L_\lambda(w) = \tfrac1n\lVert Xw - y \rVert^2 + \lambda \lVert w \rVert^2$. Compute the gradient and the solution, and compare with Lesson 08-05.

<details>
<summary>Answer</summary>

$\nabla L_\lambda = \tfrac2n X^T(Xw - y) + 2\lambda w$. Setting it to $0$: $(X^TX + n\lambda I)w = X^Ty$. This is ridge regression with parameter $n\lambda$; the Hessian $\tfrac2n X^TX + 2\lambda I$ has all eigenvalues raised by $2\lambda$, so the condition number drops and gradient descent speeds up.

</details>

**Exercise 4 (programming).** Implement gradient descent in NumPy for the data of Example 1, run it with $\eta = 0.05$, $0.2$, $0.25$ and plot $L(w_k)$ against $k$ (log scale on the vertical axis).

<details>
<summary>Answer</summary>

`for k in range(K): w -= eta * 2/n * X.T @ (X @ w - y)`. With $0.05$ convergence is slow ($\rho \approx 0.97$); with $0.2$ about 100 steps; with $0.25$ the curve blows up (divergence). On the log scale the tail is nearly a straight line with slope $2\log\rho$ (since $L - L^{\star}$ is proportional to the squared error).

</details>

### Extra Practice: Matrix Linear Regression (10 Problems)

1. Write $y_i = w_0 + w_1 x_i + \varepsilon_i$ ($i=1,\dots,n$) in matrix form $y = Xw + \varepsilon$.
2. Fit $y = w_0 + w_1 x$ to $(1, 3), (2, 5), (3, 7)$ via $(X^T X)^{-1} X^T y$.
3. Prove $\text{tr}(H) = p$ for the hat matrix $H = X(X^T X)^{-1} X^T$ ($p$ independent columns).
4. How do you extend $X$ to fit a degree-$2$ polynomial?
5. Why does Ridge penalty $\lambda\lVert w\rVert^2$ mitigate multicollinearity?
6. Differentiate $\tfrac{1}{2}(Xw - y)^T W (Xw - y)$ with respect to $w$ ($W = W^T$).
7. Write the closed-form weighted least squares estimator.
8. Why is $(X^T X)$ singular when $d \gg n$? What is the minimum-norm solution?
9. Why does $R^2 \in [0, 1]$ hold when an intercept column is included?
10. Write the single-sample SGD update rule for $(x_i, y_i)$.

<details markdown="1">
<summary>Answers & Hints</summary>

1. $X = [\mathbf{1}, x]$.
2. $w_0 = 1, w_1 = 2$.
3. Cyclic property of trace gives $\text{tr}(I_p) = p$.
4. Append column $x^2$.
5. Shifts eigenvalues of $X^T X$ by $+\lambda$ and shrinks unstable weights.
6. $X^T W (Xw - y)$.
7. $(X^T W X)^{-1} X^T W y$.
8. $\text{rank}(X^T X) \le n < d$; minimum-norm solution is $X^T(XX^T)^{-1}y$.
9. Orthogonal decomposition of centered $y$.
10. $w \leftarrow w - \eta(x_i^T w - y_i)x_i$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Linear regression: $\hat y = Xw$, $L(w) = \tfrac1n\lVert Xw - y \rVert^2$, a convex quadratic form.
- $\nabla L = \tfrac2n X^T(Xw - y)$; $\nabla L = 0$ is the normal equations.
- Gradient descent multiplies the error by $I - \eta H$ each step; it converges for $\eta < 2/\lambda_{\max}$, at a speed set by the condition number $\kappa$.
- Several outputs: $W = (X^TX)^{-1}X^TY$, sharing one factorisation.
</div>
