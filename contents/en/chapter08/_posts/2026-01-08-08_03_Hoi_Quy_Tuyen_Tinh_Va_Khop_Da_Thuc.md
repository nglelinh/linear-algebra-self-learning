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
- fit the model with the normal equations and read residuals to spot missing components;
- compute the coefficient of determination $R^2$ and recognize overfitting when the polynomial degree is too high.

</div>

## 1. Opening Problem

A coffee shop's monthly revenue grows over time but curves upward; a city's electricity use rises and falls on a 24-hour cycle. A straight line cannot describe such data. Yet $y = a + bt + ct^2$ and $y = a + b\cos t + c\sin t$ are both *linear in the parameters* $a, b, c$, even though they are nonlinear in $t$.

**Question:** How do we use the exact same linear algebra machinery $A\hat{x} \approx y$ to fit curves (polynomials, trigonometric functions, exponentials) or multivariable data, and how do we tell when a model fits well without overfitting?

## 2. Intuition and Exploration

Least squares only requires one thing: the model must be **linear in the unknown parameters** $x_1, \dots, x_n$, while the basis functions $f_1(t), \dots, f_n(t)$ can be any nonlinear functions of the input $t$ (such as $t^2$, $\cos t$, $\sin t$, $\ln t$). Plugging in the data points $t_i$ turns each basis function $f_j$ into a fixed column of numbers in the **design matrix** $A$.

Some common models:
- a line $y = x_1 + x_2 t$: columns $1$ and $t_i$;
- a polynomial of degree $d$: columns $1, t_i, t_i^2, \dots, t_i^d$ (a Vandermonde matrix);
- a periodic function: columns $1, \cos t_i, \sin t_i, \cos 2t_i, \dots$;
- multiple regression $y = x_0 + x_1 u + x_2 v$: columns $1$, $u_i$, $v_i$, where $u, v$ are two measured features.

The model $y = ae^{bt}$ is not linear in $b$, but taking logarithms gives $\ln y = \ln a + bt$, which is linear in $\ln a$ and $b$.

After fitting, **reading the residuals** reveals what the model captured and what it missed: if residuals look random with no pattern, the model fits well; if they curve or oscillate, a basis function is missing. However, raising the polynomial degree too high ($d = m - 1$ for $m$ distinct points) forces the curve through every point with zero residual and $R^2 = 1$, yet causes wild oscillations between points and poor predictions on new data—this is **overfitting**.

{% include interactive-frame.html path="interactives/chapter08/binh_phuong_toi_thieu.html?mode=fit&deg=2&lang=en" title="Interactive: linear regression and polynomial fitting" description="Change the polynomial degree to see the error drop and overfitting appear." height="640px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Linear model, design matrix).** A *linear model* (in the parameters) has the form

$$
y = x_1 f_1(t) + x_2 f_2(t) + \dots + x_n f_n(t),
$$

with given basis functions $f_1, \dots, f_n$ and unknown parameters $x_1, \dots, x_n$. For data $(t_1, y_1), \dots, (t_m, y_m)$, the *design matrix* is the $m \times n$ matrix $A$ with entries $a_{ij} = f_j(t_i)$. Fitting the model means solving the least-squares problem $Ax \approx y$.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Coefficient of determination $R^2$).** For a model with an intercept, let $\bar{y}$ be the mean of the $y_i$. The *coefficient of determination* is

$$
R^2 = 1 - \frac{\lVert y - A\hat{x} \rVert^2}{\lVert y - \bar{y}\mathbf{1} \rVert^2}.
$$
</div>

The denominator is the squared error of fitting just the constant $\bar{y}$ (Exercise 2, Lesson 08-01). Thus $R^2$ measures the fraction of "variation in $y$" explained by the model: $R^2 = 1$ is a perfect fit, and $R^2 = 0$ is no better than predicting the mean.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Monotonicity of error and $R^2$ when adding features).** If we append a new column $f_{n+1}(t)$ to the design matrix $A$ to form $\tilde{A} = [A \;\; f_{n+1}]$, the minimum sum of squared residuals never increases ($\min \lVert \tilde{A}\tilde{x} - y \rVert^2 \le \min \lVert Ax - y \rVert^2$) and $R^2$ never decreases.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Because $\operatorname{Col} A \subseteq \operatorname{Col} \tilde{A}$, the projection of $y$ onto the larger subspace $\operatorname{Col} \tilde{A}$ is at least as close to $y$ as the projection onto $\operatorname{Col} A$ (setting the new coefficient to $0$ recovers the old fit). Hence $\lVert y - \tilde{A}\hat{\tilde{x}} \rVert^2 \le \lVert y - A\hat{x} \rVert^2$, so $R^2$ cannot decrease.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Practical warning:** Because adding parameters always increases $R^2$ on the training data, a high $R^2$ alone does not guarantee a good model. A standard check is *hold-out validation*: keep part of the data out of the fit and measure prediction error on it.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Fitting a parabola).** Fit $y = x_1 + x_2 t + x_3 t^2$ to the points $(-1, 3)$, $(0, 1)$, $(1, 2)$, $(2, 5)$. The design matrix and normal equations are

$$
A = \begin{bmatrix} 1 & -1 & 1 \\ 1 & 0 & 0 \\ 1 & 1 & 1 \\ 1 & 2 & 4 \end{bmatrix}, \quad A^T A = \begin{bmatrix} 4 & 2 & 6 \\ 2 & 6 & 8 \\ 6 & 8 & 18 \end{bmatrix}, \quad A^T b = \begin{bmatrix} 11 \\ 9 \\ 25 \end{bmatrix}.
$$

Solving gives $\hat{x} = \left(\tfrac{23}{20}, -\tfrac{11}{20}, \tfrac{5}{4}\right)^T$, i.e.,

$$
y = 1.15 - 0.55t + 1.25t^2.
$$

The residual is $r = \left(\tfrac{1}{20}, -\tfrac{3}{20}, \tfrac{3}{20}, -\tfrac{1}{20}\right)^T$, with sum of squares $\lVert r \rVert^2 = \tfrac{1}{20} = 0.05$: the parabola passes very close to all four points. With $\bar{y} = \tfrac{11}{4} = 2.75$, we have $\lVert y - \bar{y}\mathbf{1} \rVert^2 = 0.25^2 + (-1.75)^2 + (-0.75)^2 + 2.25^2 = 8.75$, so $R^2 = 1 - \tfrac{0.05}{8.75} \approx 0.994$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Computing $R^2$ for the line fit in Lesson 08-02).** In Example 1 of Lesson 08-02, the data $y = (1, 3, 4, 4, 6)^T$ has mean $\bar{y} = 3.6$. The total sum of squares around the mean is

$$
\lVert y - \bar{y}\mathbf{1} \rVert^2 = (-2.6)^2 + (-0.6)^2 + 0.4^2 + 0.4^2 + 2.4^2 = 13.2.
$$

The fitted line $y = 1.4 + 1.1t$ had $\lVert r \rVert^2 = 1.1$. Thus $R^2 = 1 - \dfrac{1.1}{13.2} \approx 0.917$: the linear model explains $91.7\%$ of the variation in $y$.
</div>

## 5. Applications

- **Hooke's law in physics:** An engineer measures a spring's extension under different masses, fits a line $F = kx$ or $F = F_0 + kx$, and reads off the slope to obtain the spring stiffness $k$.
- **Multiple regression in economics:** House prices are modeled by $y = x_0 + x_1 \cdot \text{area} + x_2 \cdot \text{rooms} + x_3 \cdot \text{distance to center}$. The design matrix has four columns, one row per house. Every statistics package (R, `statsmodels`, `scikit-learn`) solves exactly this least-squares problem, usually by QR factorization (Lesson 08-04).

## 6. Exercises and Extensions

**Tier 1 (Concept Check).** Which of the following models is *linear in the parameters* $a, b, c$? (i) $y = a + b\ln t + c\sqrt{t}$; (ii) $y = a \sin(bt + c)$.

<details markdown="1">
<summary>Answer</summary>

Model (i) is linear in $a, b, c$ with basis functions $1, \ln t, \sqrt{t}$. Model (ii) is **not** linear in $b$ and $c$ because they appear inside the $\sin$ function.

</details>

**Tier 2 (Basic Computation).** Write the design matrix $A$ for fitting the periodic model $y = a + b\cos t + c\sin t$ at the four times $t = 0, \frac{\pi}{2}, \pi, \frac{3\pi}{2}$.

<details markdown="1">
<summary>Answer</summary>

$$
A = \begin{bmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 1 & -1 & 0 \\ 1 & 0 & -1 \end{bmatrix}.
$$

</details>

**Tier 3 (Applied).** A linear fit to 4 data points yields a residual sum of squares $\lVert y - \hat{y} \rVert^2 = 2.4$. Given $y = (2, 4, 6, 8)^T$, compute the coefficient of determination $R^2$.

<details markdown="1">
<summary>Answer</summary>

The mean is $\bar{y} = 5$, so $\lVert y - \bar{y}\mathbf{1} \rVert^2 = (-3)^2 + (-1)^2 + 1^2 + 3^2 = 20$. Therefore $R^2 = 1 - \frac{2.4}{20} = 0.88$.

</details>

**Tier 4 (Proof and Analysis).** Prove that for any linear regression model with an intercept column $\mathbf{1}$, the variance decomposition $\lVert y - \bar{y}\mathbf{1} \rVert^2 = \lVert \hat{y} - \bar{y}\mathbf{1} \rVert^2 + \lVert y - \hat{y} \rVert^2$ holds, and deduce that $0 \le R^2 \le 1$.

<details markdown="1">
<summary>Answer</summary>

Write $y - \bar{y}\mathbf{1} = (\hat{y} - \bar{y}\mathbf{1}) + (y - \hat{y})$. Since $\mathbf{1} \in \operatorname{Col} A$ and $\hat{y} \in \operatorname{Col} A$, the vector $\hat{y} - \bar{y}\mathbf{1}$ lies in $\operatorname{Col} A$, while the residual $y - \hat{y} \perp \operatorname{Col} A$. By Pythagoras, $\lVert y - \bar{y}\mathbf{1} \rVert^2 = \lVert \hat{y} - \bar{y}\mathbf{1} \rVert^2 + \lVert y - \hat{y} \rVert^2$. Since both terms are nonnegative, $0 \le \lVert y - \hat{y} \rVert^2 \le \lVert y - \bar{y}\mathbf{1} \rVert^2$, giving $0 \le R^2 \le 1$.

</details>

**Tier 5 (Extension and Challenge).** To guard against overfitting while keeping models flexible, practitioners use $k$-fold cross-validation or *adjusted $R^2$*, defined as $R^2_{\text{adj}} = 1 - \frac{\lVert r \rVert^2 / (m - n)}{\lVert y - \bar{y}\mathbf{1} \rVert^2 / (m - 1)}$. Explain why $R^2_{\text{adj}}$ can *decrease* when an unhelpful predictor is added, unlike ordinary $R^2$.

---

**Additional Practice.**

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
