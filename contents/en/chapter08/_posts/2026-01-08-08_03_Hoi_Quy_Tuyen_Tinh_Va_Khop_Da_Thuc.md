---
layout: post
title: "Linear Regression and Polynomial Fitting"
chapter: '08'
order: 3
lang: en
categories:
- chapter08
lesson_type: required
excerpt: "Design matrices for multiple regression, polynomial and periodic fits; reading residuals and the R² coefficient."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- build the design matrix for any model that is *linear in its parameters*: lines, polynomials, periodic functions, several variables;
- fit the model with the normal equations and read the residuals;
- compute the coefficient of determination $R^2$ and recognize overfitting when the polynomial degree is too high.

</div>

## A motivating example

A coffee shop's monthly revenue grows but curves upward; a city's electricity use rises and falls on a 24-hour cycle. A line cannot describe such data. But $y = a + bt + ct^2$ and $y = a + b\cos t + c\sin t$ are both *linear in the parameters* $a, b, c$, even though they are not linear in $t$. That is all least squares needs: every such model reduces to $A\hat{x} \approx b$ for a suitable matrix $A$.

## The design matrix

<div class="textbook-definition" markdown="1">
**Definition 1 (Linear model, design matrix).** A *linear model* (in the parameters) has the form

$$
y = x_1 f_1(t) + x_2 f_2(t) + \dots + x_n f_n(t),
$$

with given basis functions $f_1, \dots, f_n$ and unknown parameters $x_1, \dots, x_n$. For data $(t_1, y_1), \dots, (t_m, y_m)$, the *design matrix* is the $m \times n$ matrix with entries $a_{ij} = f_j(t_i)$. Fitting the model means solving the least-squares problem $Ax \approx y$.
</div>

Some common models:

- a line $y = x_1 + x_2 t$: columns $1$ and $t_i$;
- a polynomial of degree $d$: columns $1, t_i, t_i^2, \dots, t_i^d$ (a Vandermonde matrix);
- a periodic function: columns $1, \cos t_i, \sin t_i, \cos 2t_i, \dots$;
- multiple regression $y = x_0 + x_1 u + x_2 v$: columns $1$, $u_i$, $v_i$, where $u$, $v$ are two measured features.

The model $y = ae^{bt}$ is not linear in $b$, but taking logarithms gives $\ln y = \ln a + bt$, which is linear in $\ln a$ and $b$.

<div class="textbook-example" markdown="1">
**Example 1 (fitting a parabola).** Fit $y = x_1 + x_2 t + x_3 t^2$ to the points $(-1, 3)$, $(0, 1)$, $(1, 2)$, $(2, 5)$.

$$
A = \begin{bmatrix} 1 & -1 & 1 \\ 1 & 0 & 0 \\ 1 & 1 & 1 \\ 1 & 2 & 4 \end{bmatrix}, \quad A^TA = \begin{bmatrix} 4 & 2 & 6 \\ 2 & 6 & 8 \\ 6 & 8 & 18 \end{bmatrix}, \quad A^Tb = \begin{bmatrix} 11 \\ 9 \\ 25 \end{bmatrix}.
$$

Solving gives $\hat{x} = \left(\tfrac{23}{20}, -\tfrac{11}{20}, \tfrac{5}{4}\right)$, i.e. $y = 1.15 - 0.55t + 1.25t^2$. The residual is $r = \left(\tfrac{1}{20}, -\tfrac{3}{20}, \tfrac{3}{20}, -\tfrac{1}{20}\right)$, with sum of squares $\tfrac{1}{20} = 0.05$: the parabola passes very close to all four points.
</div>

## Reading residuals and $R^2$

Residuals show what the model captured and what it missed. If they look random, with no pattern, the model fits. If they curve or oscillate, the model is missing a basis function.

<div class="textbook-definition" markdown="1">
**Definition 2 (Coefficient of determination).** For a model with an intercept, let $\bar{y}$ be the mean of the $y_i$. The *coefficient of determination* is

$$
R^2 = 1 - \frac{\lVert y - A\hat{x} \rVert^2}{\lVert y - \bar{y}\mathbf{1} \rVert^2}.
$$
</div>

The denominator is the error of fitting just the constant $\bar{y}$ (Exercise 2, Lesson 08-01). So $R^2$ measures the share of "variation in $y$" explained by the model: $R^2 = 1$ is a perfect fit, $R^2 = 0$ is no better than the mean. For Example 1 of Lesson 08-02: $\lVert y - \bar{y}\mathbf{1} \rVert^2 = 2.6^2 + 0.6^2 + 0.4^2 + 0.4^2 + 2.4^2 = 13.2$ and $\lVert r \rVert^2 = 1.1$, so $R^2 = 1 - 1.1/13.2 \approx 0.917$.

## Overfitting

With $m$ points at distinct $t_i$, a polynomial of degree $m - 1$ always passes through every point (the square Vandermonde matrix is invertible): the residual is $0$ and $R^2 = 1$. But such a polynomial usually oscillates wildly between the points and predicts new data badly. This is *overfitting*: the model has learned the noise. Adding parameters always increases $R^2$ (a new column only enlarges $\operatorname{Col} A$), so a high $R^2$ does not by itself mean a good model. A standard check: hold back part of the data from the fit and measure the error on it.

## Application: Hooke's law and multiple regression

An engineer measures a spring's extension under different masses, fits a line, and reads off the slope to get the stiffness. In economics, house prices are modeled by $y = x_0 + x_1 \cdot \text{area} + x_2 \cdot \text{rooms} + x_3 \cdot \text{distance to center}$: the design matrix has four columns, one row per house. Every statistics package (R, `statsmodels`, `scikit-learn`) solves exactly this least-squares problem, usually by QR (Lesson 08-04).

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter08/binh_phuong_toi_thieu.html?mode=fit&deg=2&lang=en" title="Interactive: linear regression and polynomial fitting" description="Change the polynomial degree to see the error drop and overfitting appear." height="640px" %}

## Exercises

**Exercise 1.** Write the design matrix for fitting $y = a + bt + ct^2$ to 5 points with $t = -2, -1, 0, 1, 2$.

<details>
<summary>Answer</summary>

$A = \begin{bmatrix} 1 & -2 & 4 \\ 1 & -1 & 1 \\ 1 & 0 & 0 \\ 1 & 1 & 1 \\ 1 & 2 & 4 \end{bmatrix}$. Note that the $t$ column is orthogonal to the other two because the $t_i$ are symmetric about $0$.

</details>

**Exercise 2.** Fit $y = a + b\cos t + c\sin t$ to the data $t = 0, \tfrac{\pi}{2}, \pi, \tfrac{3\pi}{2}$ with $y = 4, 2, 0, 1$.

<details>
<summary>Answer</summary>

The columns $(1,1,1,1)$, $(1,0,-1,0)$, $(0,1,0,-1)$ are pairwise orthogonal, so each coefficient is a projection: $a = \tfrac{7}{4}$, $b = \tfrac{4 - 0}{2} = 2$, $c = \tfrac{2 - 1}{2} = \tfrac{1}{2}$. Fitted values $(3.75, 2.25, -0.25, 1.25)$, residual $(0.25, -0.25, 0.25, -0.25)$.

</details>

**Exercise 3.** Bacterial growth data $(t, N)$: $(0, 2)$, $(1, 5)$, $(2, 15)$. Fit $N = ae^{bt}$ by taking logarithms (use $\ln 2 \approx 0.693$, $\ln 5 \approx 1.609$, $\ln 15 \approx 2.708$).

<details>
<summary>Answer</summary>

Fit $\ln N = \alpha + bt$ with $\alpha = \ln a$. With $t = 0, 1, 2$: $b = \tfrac{2.708 - 0.693}{2} \approx 1.008$ and $\alpha = \overline{\ln N} - b\bar{t} \approx 1.670 - 1.008 \approx 0.662$, so $a \approx 1.94$. The model is $N \approx 1.94\, e^{1.008t}$. (This is least squares for $\ln N$, not for $N$.)

</details>

**Exercise 4.** Explain why adding a column to the design matrix never increases the sum of squared residuals.

<details>
<summary>Answer</summary>

The new column space contains the old one, so the smallest distance from $b$ to it can only decrease or stay the same (setting the new coefficient to $0$ recovers the old solution).

</details>

**Exercise 5 (programming).** Generate 10 points $y_i = \sin(\pi t_i) + \varepsilon_i$ with $t_i$ equally spaced on $[0, 1]$ and small noise. Fit polynomials of degree $1, 3, 9$ with `numpy.polyfit` and plot them. Which degree predicts new points best?

<details>
<summary>Answer</summary>

Degree 1 is too simple (underfitting). Degree 9 passes through all 10 points with zero residual but oscillates between them (overfitting). Degree 3 usually gives the smallest error on new points.

</details>

**Exercise 6 (basic).** Fit a line $y = a + bt$ by least squares to the points $(-1, 0)$, $(0, 1)$, $(1, 3)$, $(2, 4)$, and compute the fitted values $\hat{y}$ and residuals $r = y - \hat{y}$.

<details markdown="1">
<summary>Answer</summary>

$A = \begin{bmatrix} 1 & -1 \\ 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix}$, $A^T A = \begin{bmatrix} 4 & 2 \\ 2 & 6 \end{bmatrix}$, $A^T y = \begin{bmatrix} 8 \\ 11 \end{bmatrix}$. Solving gives $a = 1.3$ and $b = 1.4$ (line $y = 1.3 + 1.4t$). Thus $\hat{y} = (-0.1,\ 1.3,\ 2.7,\ 4.1)$ and $r = (0.1,\ -0.3,\ 0.3,\ -0.1)$.

</details>

**Exercise 7 (basic).** Compute the coefficient of determination $R^2 = 1 - \frac{\lVert y - \hat{y} \rVert^2}{\lVert y - \bar{y}\mathbf{1} \rVert^2}$ for the fit in Exercise 6.

<details markdown="1">
<summary>Answer</summary>

$\lVert y - \hat{y} \rVert^2 = 0.1^2 + (-0.3)^2 + 0.3^2 + (-0.1)^2 = 0.2$. With $\bar{y} = 2$, $\lVert y - \bar{y}\mathbf{1} \rVert^2 = (-2)^2 + (-1)^2 + 1^2 + 2^2 = 10$. Hence $R^2 = 1 - \frac{0.2}{10} = 0.98$.

</details>

**Exercise 8 (applied).** In a Hooke's law experiment, spring extensions $x = (1, 2, 3, 4)\text{ cm}$ correspond to forces $F = (2.1,\ 3.9,\ 6.2,\ 7.8)\text{ N}$. Fit the zero-intercept model $F = kx$ by least squares to estimate the spring constant $k$.

<details markdown="1">
<summary>Answer</summary>

$\hat{k} = \frac{x \cdot F}{x \cdot x} = \frac{1(2.1) + 2(3.9) + 3(6.2) + 4(7.8)}{1 + 4 + 9 + 16} = \frac{59.7}{30} = 1.99\text{ N/cm}$.

</details>

**Exercise 9 (applied).** Write the $4 \times 3$ design matrix for the two-variable linear model $y = \beta_0 + \beta_1 x_1 + \beta_2 x_2$ on data $(x_1, x_2, y)$: $(1, 0, 3)$, $(0, 1, 2)$, $(1, 1, 5)$, $(2, 1, 7)$, and set up the normal equations $A^T A \hat{\beta} = A^T y$.

<details markdown="1">
<summary>Answer</summary>

$A = \begin{bmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 1 & 1 & 1 \\ 1 & 2 & 1 \end{bmatrix}$, $y = \begin{bmatrix} 3 \\ 2 \\ 5 \\ 7 \end{bmatrix}$. Then $A^T A = \begin{bmatrix} 4 & 4 & 3 \\ 4 & 6 & 3 \\ 3 & 3 & 3 \end{bmatrix}$ and $A^T y = \begin{bmatrix} 17 \\ 22 \\ 14 \end{bmatrix}$.

</details>

**Exercise 10 (applied).** Explain why centering the predictor $t$ around its mean $\bar{t}$ (using $t - \bar{t}$ instead of $t$) makes the two columns of the simple linear regression design matrix orthogonal, and how this simplifies solving for the slope and intercept.

<details markdown="1">
<summary>Answer</summary>

The first column is $\mathbf{1} = (1, \dots, 1)^T$ and the second is $t - \bar{t}\mathbf{1}$. Their dot product is $\sum_{i=1}^m (t_i - \bar{t}) = 0$, making $A^T A$ diagonal: the intercept decouples as $\bar{y}$ and the slope is just the 1D projection $\hat{b} = \frac{(t - \bar{t}\mathbf{1}) \cdot y}{\lVert t - \bar{t}\mathbf{1} \rVert^2}$.

</details>

**Exercise 11 (advanced).** Prove that in any linear regression model containing an intercept column $\mathbf{1}$, the residuals sum to zero ($\sum_{i=1}^m r_i = 0$), and for simple linear regression $y = a + bt$ the point $(\bar{t}, \bar{y})$ lies on the fitted line.

<details markdown="1">
<summary>Answer</summary>

Since $\mathbf{1}$ is the first column of $A$ and $r = y - \hat{y} \perp \operatorname{Col} A$, we have $\mathbf{1} \cdot r = \sum_{i=1}^m r_i = 0$. Hence $\sum \hat{y}_i = \sum y_i$, and dividing by $m$ gives $\bar{y} = \frac{1}{m}\sum (\hat{a} + \hat{b} t_i) = \hat{a} + \hat{b}\bar{t}$, so $(\bar{t}, \bar{y})$ lies on the fitted line.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- A model linear in its parameters, $y = \sum x_j f_j(t)$, gives the design matrix $a_{ij} = f_j(t_i)$; fit it by least squares.
- Polynomials: Vandermonde matrix; periodic functions: columns $\cos kt$, $\sin kt$; exponentials: take logarithms.
- Patterned residuals signal a missing component; $R^2 = 1 - \lVert r \rVert^2 / \lVert y - \bar{y}\mathbf{1} \rVert^2$.
- More parameters always shrink the residual; too many lead to overfitting.
</div>
