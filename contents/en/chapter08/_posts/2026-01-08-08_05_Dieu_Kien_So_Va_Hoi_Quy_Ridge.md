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

- recognize when the columns of $A$ are nearly dependent and why the solution is then sensitive to noise;
- state the ridge problem $\min_x \lVert Ax - b \rVert^2 + \lambda \lVert x \rVert^2$ and solve it via $(A^TA + \lambda I)x = A^Tb$;
- explain the trade-off between bias and stability in choosing $\lambda$.

</div>

## A motivating example

A forecasting model uses two almost identical variables, for example temperatures from two sensors mounted side by side. The design matrix

$$
A = \begin{bmatrix} 1 & 1 \\ 1 & 1.001 \\ 1 & 0.999 \end{bmatrix}
$$

has two nearly equal columns. With $b = (2, 2.001, 1.999)$, the least-squares solution is $\hat{x} = (1, 1)$, which is very sensible. Change the data by one part in a thousand, $b' = (2.001, 2.001, 1.998)$, and the solution jumps to $\hat{x}' = (0.5, 1.5)$. A change the size of measurement noise moves the coefficients by $50\%$. Such coefficients cannot be trusted, even though both fits have tiny errors.

## Why the solution is sensitive

When the columns of $A$ are nearly dependent, there is a vector $z$ with $\lVert z \rVert = 1$ and $\lVert Az \rVert$ very small. Here $z \approx \tfrac{1}{\sqrt{2}}(1, -1)$ and $Az = \tfrac{1}{\sqrt{2}}(0, -0.001, 0.001)$. Adding $tz$ to a solution barely changes $Ax$, so the data can hardly "tell apart" $\hat{x}$ and $\hat{x} + tz$. A little noise in $b$ is enough to push the solution far along $z$. Algebraically, $A^TA = \begin{bmatrix} 3 & 3 \\ 3 & 3.000002 \end{bmatrix}$ has determinant only $6 \times 10^{-6}$; the condition number of $A$ is about $2.4 \times 10^3$, so a relative error of $10^{-3}$ in $b$ can become a relative error of order $1$ in $\hat{x}$.

## Ridge regression

<div class="textbook-definition" markdown="1">
**Definition 1 (Ridge regression).** For $\lambda > 0$, the *ridge solution* of $Ax \approx b$ is the vector $x_\lambda$ minimizing

$$
\lVert Ax - b \rVert^2 + \lambda \lVert x \rVert^2.
$$
</div>

The term $\lambda \lVert x \rVert^2$ "penalizes" solutions with large norm: among solutions that fit the data almost equally well, we prefer a small one.

<div class="textbook-theorem" markdown="1">
**Theorem 1.** For every $\lambda > 0$, the matrix $A^TA + \lambda I$ is invertible and the ridge solution is unique:

$$
x_\lambda = (A^TA + \lambda I)^{-1} A^Tb.
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Ridge is least squares for the augmented system

$$
\begin{bmatrix} A \\ \sqrt{\lambda}\, I \end{bmatrix} x \approx \begin{bmatrix} b \\ 0 \end{bmatrix},
$$

since the squared norm of its residual is $\lVert Ax - b \rVert^2 + \lambda \lVert x \rVert^2$. The augmented matrix has independent columns (the block $\sqrt{\lambda}\, I$ guarantees it), so by Lesson 08-02 the solution is unique, and the normal equations are $(A^TA + \lambda I)x = A^Tb$. Directly: $x^T(A^TA + \lambda I)x = \lVert Ax \rVert^2 + \lambda \lVert x \rVert^2 > 0$ for $x \ne 0$.
</div>

The augmented system in the proof is also a stable way to compute $x_\lambda$: solve it by QR (Lesson 08-04) instead of forming $A^TA + \lambda I$.

<div class="textbook-example" markdown="1">
**Example 1 (the motivating example).** With $\lambda = 0.01$: data $b$ gives $x_\lambda \approx (0.9983, 0.9983)$, and data $b'$ gives $x_\lambda \approx (0.9983, 0.9984)$. The two solutions almost coincide: ridge has removed the sensitivity. The price is that $x_\lambda$ is slightly smaller than the "true" $(1, 1)$ and the residual slightly larger.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Ridge shrinks).** If the columns of $A$ are orthonormal, then $x_\lambda = \dfrac{1}{1 + \lambda}\, \hat{x}$, where $\hat{x} = A^Tb$ is the least-squares solution.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $A^TA = I$, so $x_\lambda = ((1 + \lambda)I)^{-1} A^Tb = \tfrac{1}{1 + \lambda} A^Tb$.
</div>

In general (Chapter 11, via the SVD), ridge shrinks the component of the solution along the $i$th singular direction by the factor $\dfrac{\sigma_i^2}{\sigma_i^2 + \lambda}$. Directions with large $\sigma_i$ (well determined by the data) are barely affected; directions with small $\sigma_i$ (like $z$ above) are shrunk strongly toward $0$. Ridge switches off exactly the untrustworthy directions.

## Choosing $\lambda$

- $\lambda \to 0$: $x_\lambda$ tends to the least-squares solution, fitting the data best but sensitive to noise.
- $\lambda \to \infty$: $x_\lambda \to 0$, very stable but ignoring the data.

This is the *bias–variance* trade-off. In practice $\lambda$ is chosen by *cross-validation*: split the data into parts, fit on some, measure prediction error on the rest, and pick the $\lambda$ with the smallest error. Standardize the columns of $A$ first, so that the penalty $\lambda \lVert x \rVert^2$ treats variables with different units fairly.

## Application: machine learning and image deblurring

In machine learning, ridge (also called *weight decay* or $L^2$ regularization) is the most common defense against overfitting when there are more features than data, including when training deep neural networks. In image processing, deblurring means solving $Ax = b$ where $A$ is the blur, a matrix with many singular values near $0$; plain least squares amplifies the noise into streaks, while Tikhonov regularization (another name for ridge) gives a sharp, clean image.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter08/binh_phuong_toi_thieu.html?mode=ridge&lang=en" title="Interactive: condition number and ridge regression" description="Increase λ: the curve smooths out, coefficients shrink and AᵀA + λI is easier to solve." height="680px" %}

## Exercises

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

## Chapter 8 Problem Set (10 Problems)

1. Solve $A^T A \hat{x} = A^T b$ for $A = (1, 1, 1)^T$ and $b = (1, 3, 5)^T$.
2. Fit $y = ax + b$ by least squares to $(0, 0), (1, 2), (2, 2)$.
3. Compute the projection matrix $P = A(A^T A)^{-1}A^T$ for $A = (1, 2, 2)^T$.
4. Verify $P^2 = P$ and $P^T = P$ for any orthogonal projection matrix.
5. Compute the residual $e = b - A\hat{x}$ in Problem 1 and check $A^T e = 0$.
6. Why is $QR$ numerically preferable to normal equations $A^T A \hat{x} = A^T b$?
7. Find $\kappa_2(A)$ for $A = \text{diag}(10, 0.1)$.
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
