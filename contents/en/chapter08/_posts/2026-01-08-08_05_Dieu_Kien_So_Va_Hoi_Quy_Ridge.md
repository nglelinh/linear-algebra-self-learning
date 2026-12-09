---
layout: post
title: "Conditioning and Ridge Regression"
chapter: '08'
order: 5
lang: en
categories:
- chapter08
lesson_type: optional
excerpt: "When AᵀA is nearly singular, least-squares solutions are sensitive to noise; ridge adds λI to stabilize them."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- recognize when the columns of $A$ are nearly dependent and why the least-squares solution is then sensitive to noise;
- state the ridge regression problem $\min_x \lVert Ax - b \rVert^2 + \lambda \lVert x \rVert^2$ and solve it via $(A^TA + \lambda I)x = A^Tb$ (or augmented QR);
- explain the trade-off between bias and variance/stability in choosing $\lambda$.

</div>

## 1. Opening Problem

A forecasting model uses two almost identical variables, for example temperatures from two sensors mounted side by side. The design matrix

$$
A = \begin{bmatrix} 1 & 1 \\ 1 & 1.001 \\ 1 & 0.999 \end{bmatrix}
$$

has two nearly equal columns. With $b = (2, 2.001, 1.999)^T$, the least-squares solution is $\hat{x} = (1, 1)^T$, which is very sensible. Yet changing the data by just one part in a thousand, $b' = (2.001, 2.001, 1.998)^T$, makes the solution jump to $\hat{x}' = (0.5, 1.5)^T$. A tiny change the size of measurement noise moves the coefficients by $50\%$!

**Question:** Why does a tiny perturbation in $b$ cause $\hat{x}$ to swing wildly even though both lines fit the data closely, and how can we stabilize the solution so the coefficients are trustworthy?

## 2. Intuition and Exploration

When the columns of $A$ are nearly dependent, there is a unit vector $z$ ($\lVert z \rVert = 1$) for which $\lVert Az \rVert$ is very small. Here $z \approx \tfrac{1}{\sqrt{2}}(1, -1)^T$ and $Az = \tfrac{1}{\sqrt{2}}(0, -0.001, 0.001)^T$. Adding $tz$ to a solution barely changes $Ax$, so the data can hardly tell $\hat{x}$ apart from $\hat{x} + tz$. A little noise in $b$ along $Az$ is enough to push the solution far along $z$. Algebraically, $A^TA = \begin{bmatrix} 3 & 3 \\ 3 & 3.000002 \end{bmatrix}$ has determinant only $6 \times 10^{-6}$; the condition number of $A$ is about $2.4 \times 10^3$, so a relative error of $10^{-3}$ in $b$ can become a relative error of order $1$ in $\hat{x}$.

To fix this, **ridge regression** adds a penalty $\lambda \lVert x \rVert^2$ ($\lambda > 0$) to the objective: among solutions that fit the data almost equally well, we prefer one with small norm $\lVert x \rVert$. This strongly shrinks the untrustworthy component along $z$ while leaving well-determined directions nearly untouched.

Choosing $\lambda$ involves a balance:
- $\lambda \to 0$: $x_\lambda$ approaches the ordinary least-squares solution, fitting the data best but sensitive to noise;
- $\lambda \to \infty$: $x_\lambda \to 0$, very stable but ignoring the data.

This is the *bias–variance trade-off*. In practice, $\lambda$ is chosen by *cross-validation*, and the columns of $A$ are standardized first so that the penalty $\lambda \lVert x \rVert^2$ treats variables with different units fairly.

{% include interactive-frame.html path="interactives/chapter08/binh_phuong_toi_thieu.html?mode=ridge&lang=en" title="Interactive: condition number and ridge regression" description="Increase λ: the curve smooths out, coefficients shrink and AᵀA + λI is easier to solve." height="680px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Ridge regression).** For a regularization parameter $\lambda > 0$, the *ridge solution* of $Ax \approx b$ is the vector $x_\lambda \in \mathbb{R}^n$ minimizing

$$
\lVert Ax - b \rVert^2 + \lambda \lVert x \rVert^2.
$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Existence and uniqueness of the ridge solution).** For every $m \times n$ matrix $A$ (even with linearly dependent columns or $m < n$) and every $\lambda > 0$, the matrix $A^T A + \lambda I$ is invertible and the ridge solution is unique:

$$
x_\lambda = (A^T A + \lambda I)^{-1} A^T b.
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Ridge regression is ordinary least squares for the augmented system

$$
\begin{bmatrix} A \\ \sqrt{\lambda}\, I_n \end{bmatrix} x \approx \begin{bmatrix} b \\ 0 \end{bmatrix},
$$

since the squared norm of its residual is $\lVert Ax - b \rVert^2 + \lambda \lVert x \rVert^2$. The augmented matrix always has linearly independent columns (guaranteed by the $\sqrt{\lambda}\, I_n$ block for any $\lambda > 0$), so by Theorem 2 of Lesson 08-02 the solution is unique, and its normal equations are $(A^T A + \lambda I)x = A^T b$. Directly, for any $x \ne 0$, $x^T(A^T A + \lambda I)x = \lVert Ax \rVert^2 + \lambda \lVert x \rVert^2 > 0$, so $A^T A + \lambda I$ is positive definite and invertible.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Ridge shrinks).** If the columns of $A$ are orthonormal ($A^T A = I$), then $x_\lambda = \dfrac{1}{1 + \lambda}\, \hat{x}$, where $\hat{x} = A^T b$ is the ordinary least-squares solution.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Since $A^T A = I$, we have $x_\lambda = (I + \lambda I)^{-1} A^T b = \dfrac{1}{1 + \lambda} A^T b = \dfrac{1}{1 + \lambda}\hat{x}$.
</div>

In general (proved via the SVD in Chapter 11), ridge multiplies the $i$th singular component of the solution by the filter factor $\dfrac{\sigma_i^2}{\sigma_i^2 + \lambda}$: directions with large $\sigma_i$ (well determined by the data) have filter factor close to $1$, while directions with small $\sigma_i$ (like $z$ above) are shrunk strongly toward $0$.

<div class="content-box insight-box textbook-block" markdown="1">
**Numerically stable computation:** The augmented system $\begin{bmatrix} A \\ \sqrt{\lambda}\, I \end{bmatrix} x \approx \begin{bmatrix} b \\ 0 \end{bmatrix}$ in the proof of Theorem 1 can be solved directly by QR factorization (Lesson 08-04) instead of forming $A^T A + \lambda I$, avoiding squaring the condition number.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Stabilizing the opening problem).** Return to $A = \begin{bmatrix} 1 & 1 \\ 1 & 1.001 \\ 1 & 0.999 \end{bmatrix}$ with $\lambda = 0.01$:
- For data $b = (2, 2.001, 1.999)^T$, solving $(A^T A + 0.01 I) x_\lambda = A^T b$ gives $x_\lambda \approx (0.9983, 0.9983)^T$.
- For perturbed data $b' = (2.001, 2.001, 1.998)^T$, solving $(A^T A + 0.01 I) x_\lambda = A^T b'$ gives $x_\lambda \approx (0.9983, 0.9984)^T$.

The two solutions almost coincide: ridge has eliminated the sensitivity to noise! The price is that $x_\lambda$ is slightly smaller than the "true" $(1, 1)^T$ and the residual is slightly larger.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Completely dependent columns).** Let $A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ and $b = \begin{bmatrix} 2 \\ 4 \end{bmatrix}$. Here $\operatorname{rank} A = 1 < 2$, so ordinary least squares has infinitely many solutions $\hat{x}_1 + \hat{x}_2 = 3$. With ridge $\lambda = 1$, we solve

$$
(A^T A + I) x_\lambda = \left(\begin{bmatrix} 2 & 2 \\ 2 & 2 \end{bmatrix} + \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}\right) x_\lambda = \begin{bmatrix} 3 & 2 \\ 2 & 3 \end{bmatrix} x_\lambda = \begin{bmatrix} 6 \\ 6 \end{bmatrix},
$$

yielding the unique solution $x_\lambda = \left(\tfrac{6}{5}, \tfrac{6}{5}\right)^T = (1.2, 1.2)^T$: ridge automatically splits the weight evenly between the two identical columns to keep $\lVert x \rVert$ as small as possible.
</div>

## 5. Applications

- **Machine learning and deep neural networks:** In machine learning, ridge (also called *weight decay* or $L^2$ regularization) is the most common defense against overfitting when there are many features or collinearity, including when training deep neural networks.
- **Image deblurring and inverse problems (Tikhonov regularization):** Deblurring a photograph means solving $Ax = b$ where $A$ is the blur operator, a matrix with many singular values near $0$. Plain least squares amplifies sensor noise into severe streaks across the image, whereas Tikhonov regularization (another name for ridge) produces a sharp, clean image.

## 6. Exercises and Extensions

**Tier 1 (Concept Check).** Let $A$ be $3 \times 5$ (fewer equations than unknowns). Does the normal equations system $A^T A x = A^T b$ have a unique solution? What about the ridge system $(A^T A + \lambda I_5) x = A^T b$ for $\lambda > 0$?

<details markdown="1">
<summary>Answer</summary>

For a $3 \times 5$ matrix $A$, $\operatorname{rank}(A^T A) \le 3 < 5$, so $A^T A$ is singular and the normal equations have **infinitely many solutions**. By contrast, by Theorem 1, $A^T A + \lambda I_5$ is always invertible for $\lambda > 0$, so the ridge solution is **unique**.

</details>

**Tier 2 (Basic Computation).** Compute the ridge solution $x_\lambda$ for $A = \begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$, $b = \begin{bmatrix} 4 \\ 5 \end{bmatrix}$, and $\lambda = 1$.

<details markdown="1">
<summary>Answer</summary>

$A^T A + \lambda I = \begin{bmatrix} 1 + 1 & 0 \\ 0 & 4 + 1 \end{bmatrix} = \begin{bmatrix} 2 & 0 \\ 0 & 5 \end{bmatrix}$ and $A^T b = \begin{bmatrix} 4 \\ 10 \end{bmatrix}$. Thus $x_\lambda = (4/2, 10/5)^T = (2, 2)^T$.

</details>

**Tier 3 (Applied).** Two nearly identical sensors give $A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ and $b = (4, 6)^T$. Solve the ridge system for $\lambda = 2$, and determine which vector in the infinite set of least-squares solutions $x_\lambda$ converges to as $\lambda \to 0^+$.

<details markdown="1">
<summary>Answer</summary>

We have $A^T A + \lambda I = \begin{bmatrix} 2 + \lambda & 2 \\ 2 & 2 + \lambda \end{bmatrix}$ and $A^T b = \begin{bmatrix} 10 \\ 10 \end{bmatrix}$. For $\lambda = 2$, $(4 + 2) x_1 = 10 \implies x_2 = (5/3, 5/3)^T$. In general, $x_\lambda = \left(\frac{10}{4 + \lambda}, \frac{10}{4 + \lambda}\right)^T$. As $\lambda \to 0^+$, $x_\lambda \to (2.5, 2.5)^T$, which is the minimum-norm solution among all solutions to $x_1 + x_2 = 5$.

</details>

**Tier 4 (Proof and Analysis).** Prove that for every $\lambda > 0$, the ridge solution $x_\lambda$ satisfies $\lVert x_\lambda \rVert \le \lVert \hat{x} \rVert$, where $\hat{x}$ is any least-squares solution of $Ax = b$.

<details markdown="1">
<summary>Answer</summary>

Since $x_\lambda$ minimizes $J(x) = \lVert Ax - b \rVert^2 + \lambda \lVert x \rVert^2$, we have $J(x_\lambda) \le J(\hat{x})$, i.e.,

$$
\lVert A x_\lambda - b \rVert^2 + \lambda \lVert x_\lambda \rVert^2 \le \lVert A\hat{x} - b \rVert^2 + \lambda \lVert \hat{x} \rVert^2.
$$

Because $\hat{x}$ minimizes $\lVert Ax - b \rVert^2$, we have $\lVert A x_\lambda - b \rVert^2 \ge \lVert A\hat{x} - b \rVert^2$. Subtracting and dividing by $\lambda > 0$ yields $\lVert x_\lambda \rVert^2 \le \lVert \hat{x} \rVert^2$, so $\lVert x_\lambda \rVert \le \lVert \hat{x} \rVert$.

</details>

**Tier 5 (Extension and Challenge).** *Lasso* regression replaces the $L^2$ penalty ($\lambda \lVert x \rVert_2^2$) with an $L^1$ penalty ($\lambda \lVert x \rVert_1 = \lambda \sum \lvert x_j \rvert$). Why does ridge regression typically shrink all coefficients toward zero without setting them to zero, whereas Lasso tends to set some coefficients to *exact* zero (performing feature selection)?

---

**Additional Practice.**

**Exercise 1.** Compute the ridge solution for $A = I_2$, $b = (2, 4)$, $\lambda = 1$. Explain with Theorem 2.

<details>
<summary>Answer</summary>

$(I + I)x = b$ gives $x_\lambda = (1, 2)$, exactly $\tfrac{1}{1 + 1}\hat{x}$ with $\hat{x} = (2, 4)$.

</details>

**Exercise 2.** With $A = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$ and $b = (b_1, b_2)$, find $x_\lambda$. What happens as $\lambda \to 0$ and $\lambda \to \infty$?

<details>
<summary>Answer</summary>

$A^TA = 2$, $A^Tb = b_1 + b_2$, so $x_\lambda = \dfrac{b_1 + b_2}{2 + \lambda}$. As $\lambda \to 0$ we get the mean $\tfrac{b_1 + b_2}{2}$; as $\lambda \to \infty$, $x_\lambda \to 0$.

</details>

**Exercise 3.** Prove that $\lVert x_\lambda \rVert$ decreases as $\lambda$ increases when the columns of $A$ are orthonormal.

<details>
<summary>Answer</summary>

By Theorem 2, $\lVert x_\lambda \rVert = \dfrac{\lVert \hat{x} \rVert}{1 + \lambda}$, a decreasing function of $\lambda$. (The conclusion holds for every $A$; the proof via the SVD is in Chapter 11.)

</details>

**Exercise 4.** Prove that ridge with *dependent* columns in $A$ still has a unique solution, and that it lies in $\operatorname{Row} A$.

<details>
<summary>Answer</summary>

Theorem 1 does not assume independence, so the solution is unique. From $(A^TA + \lambda I)x_\lambda = A^Tb$ we get $x_\lambda = \tfrac{1}{\lambda}A^T(b - Ax_\lambda)$, a combination of the columns of $A^T$, i.e. in $\operatorname{Row} A$.

</details>

**Exercise 5 (programming).** For the motivating example, plot both components of $x_\lambda$ against $\lambda$ on a log scale from $10^{-8}$ to $10^{2}$, for both $b$ and $b'$. From roughly which $\lambda$ do the curves nearly coincide?

<details>
<summary>Answer</summary>

For very small $\lambda$, the solution for $b'$ stays near $(0.5, 1.5)$. The two solutions start approaching each other when $\lambda$ reaches the square of the small singular value of $A$ (about $10^{-6}$), and nearly coincide from about $\lambda \approx 10^{-4}$. Once $\lambda$ exceeds about $1$, both shrink visibly toward $0$.

</details>

### Chapter 8 Problem Set (10 Problems)

1. Solve $A^T A \hat{x} = A^T b$ for $A = (1, 1, 1)^T$ and $b = (1, 3, 5)^T$.
2. Fit $y = ax + b$ by least squares to $(0, 0), (1, 2), (2, 2)$.
3. Compute the projection matrix $P = A(A^T A)^{-1}A^T$ for $A = (1, 2, 2)^T$.
4. Verify $P^2 = P$ and $P^T = P$ for any orthogonal projection matrix.
5. Compute the residual $e = b - A\hat{x}$ in Problem 1 and check $A^T e = 0$.
6. Why is $QR$ numerically preferable to normal equations $A^T A \hat{x} = A^T b$?
7. Find $\kappa_2(A)$ for $A = \operatorname{diag}(10, 0.1)$.
8. Derive the closed-form solution to Ridge regression $\min_x \lVert Ax - b\rVert^2 + \lambda \lVert x\rVert^2$.
9. Prove $A^T A + \lambda I$ is always invertible for $\lambda > 0$.
10. Fit $y = c_0 + c_1 x + c_2 x^2$ to $(-1, 2), (0, 1), (1, 2), (2, 5)$.

<details markdown="1">
<summary>Answers & Hints (Chapter 8)</summary>

1. $\hat{x} = 3$.
2. $y = x + 1/3$.
3. $\tfrac{1}{9} A A^T$.
4. Expand $(A(A^TA)^{-1}A^T)^2$.
5. $e = (-2, 0, 2)^T$, $A^T e = 0$.
6. Normal equations square the condition number: $\kappa(A^T A) = \kappa(A)^2$.
7. $100$.
8. $(A^T A + \lambda I)^{-1} A^T b$.
9. $x^T(A^T A + \lambda I)x = \lVert Ax\rVert^2 + \lambda\lVert x\rVert^2 > 0$ for $x \ne 0$.
10. $y = 1 + x^2$ (exact fit).

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Nearly dependent columns make $A^TA$ nearly singular; the least-squares solution is then sensitive to noise along directions $z$ with small $\lVert Az \rVert$.
- Ridge: $\min \lVert Ax - b \rVert^2 + \lambda\lVert x \rVert^2$, with solution $x_\lambda = (A^TA + \lambda I)^{-1}A^Tb$, always unique.
- Ridge is least squares for the augmented system $\begin{bmatrix} A \\ \sqrt{\lambda} I \end{bmatrix}$; it strongly shrinks untrustworthy directions and keeps well-determined ones.
- Choose $\lambda$ by cross-validation; standardize columns before using ridge.
</div>
