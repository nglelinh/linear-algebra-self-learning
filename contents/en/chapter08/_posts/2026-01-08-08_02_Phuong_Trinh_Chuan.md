---
layout: post
title: "The Normal Equations"
chapter: '08'
order: 2
lang: en
categories:
- chapter08
lesson_type: required
excerpt: "Least-squares solutions satisfy AᵀAx = Aᵀb; the solution is unique when the columns of A are independent."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- derive the normal equations $A^T A \hat{x} = A^T b$ geometrically and with derivatives;
- solve the normal equations to fit a line to data;
- know when the least-squares solution is unique, and describe the solution set when it is not.

</div>

## 1. Opening Problem

Lesson 08-01 found the best line by projecting $b$ onto $\operatorname{Col} A$. In practice, with hundreds of data points and many variables, we cannot draw pictures in $\mathbb{R}^m$: we have an $m \times n$ matrix $A$ and a vector $b \in \mathbb{R}^m$, and we need a concrete algebraic system for $\hat{x}$.

**Question:** How do we turn the geometric condition "the residual $b - A\hat{x}$ is perpendicular to every column of $A$" into a solvable $n \times n$ square system for $\hat{x}$, and when is that solution unique?

## 2. Intuition and Exploration

The condition "the residual $r = b - A\hat{x}$ is perpendicular to every column $a_1, \dots, a_n$ of $A$" means $a_j^T (b - A\hat{x}) = 0$ for every $j = 1, \dots, n$. Stacking these $n$ dot products into one vector gives a single matrix equation:

$$
A^T(b - A\hat{x}) = 0 \qquad \Longleftrightarrow \qquad A^T A \hat{x} = A^T b.
$$

The original system $Ax = b$ had $m$ equations ($m > n$) and no solution; the new system $A^T A \hat{x} = A^T b$ has only $n$ equations in $n$ unknowns, is symmetric, and **always has a solution**.

**The calculus view:** Let $f(x) = \lVert Ax - b \rVert^2 = x^T A^T A x - 2 b^T A x + b^T b$. Its gradient is $\nabla f(x) = 2A^T A x - 2A^T b$. Setting $\nabla f(x) = 0$ yields exactly $A^T A x = A^T b$. Since $f$ is a convex quadratic ($A^T A$ is positive semidefinite), every stationary point is a global minimum.

{% include interactive-frame.html path="interactives/chapter08/binh_phuong_toi_thieu.html?mode=fit&deg=1&lang=en" title="Interactive: the normal equations" description="Drag, add or remove points: the line solved from AᵀAx̂ = Aᵀb and the sum of squared errors." height="640px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Normal equations).** The least-squares solutions of $Ax = b$ are exactly the solutions of the *normal equations*

$$
A^T A\, \hat{x} = A^T b.
$$

The normal equations are always consistent.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** By Theorem 1 of Lesson 08-01, $\hat{x}$ is a least-squares solution exactly when $b - A\hat{x}$ is perpendicular to every column of $A$, i.e., $A^T(b - A\hat{x}) = 0$, or equivalently $A^T A \hat{x} = A^T b$. The equations are always consistent because the projection $\operatorname{proj}_{\operatorname{Col} A} b$ always exists and lies in $\operatorname{Col} A$, so it has the form $A\hat{x}$ for at least one $\hat{x} \in \mathbb{R}^n$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (When the solution is unique).** For an $m \times n$ matrix $A$, the following are equivalent:

1. $Ax = b$ has exactly one least-squares solution for every $b \in \mathbb{R}^m$;
2. the columns of $A$ are linearly independent ($\operatorname{rank} A = n$);
3. $A^T A$ is invertible.

When this holds, the unique solution is $\hat{x} = (A^T A)^{-1} A^T b$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (2) $\Leftrightarrow$ (3): $\operatorname{Null}(A^T A) = \operatorname{Null} A$ (Exercise 5, Lesson 07-03), and the square matrix $A^T A$ is invertible exactly when its null space is $\{0\}$. (3) $\Rightarrow$ (1): the normal equations have the unique solution $\hat{x} = (A^T A)^{-1} A^T b$. (1) $\Rightarrow$ (2): if $Az = 0$ with $z \ne 0$, then $\hat{x} + z$ is also a least-squares solution, since $A(\hat{x} + z) = A\hat{x}$.
</div>

**When the solution is not unique:** If the columns of $A$ are linearly dependent, the normal equations have infinitely many solutions of the form $\hat{x} + z$ with $z \in \operatorname{Null} A$. All of them give the same projection $A\hat{x}$ and the same least-squares error. For example, in a house-price model that uses both "area in $\text{m}^2$" and "area in $\text{ft}^2$" as features, the two columns are proportional, and only a combination of their coefficients is determined. One usually picks the solution of smallest norm, given by the *pseudoinverse* (Chapter 11), or uses ridge regression (Lesson 08-05).

<div class="content-box insight-box textbook-block" markdown="1">
**Geometric property of line fitting:** When a model includes an intercept $y = C + Dt$ (so the first column of $A$ is $\mathbf{1} = (1,\dots,1)^T$), the first row of $A^T A \hat{x} = A^T b$ reads $\mathbf{1}^T(A\hat{x}) = \mathbf{1}^T b$. Dividing by $m$ gives $C + D\bar{t} = \bar{y}$: the fitted line **always passes through the mean point** $(\bar{t}, \bar{y})$.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Fitting a line to 5 points).** Fit $y = C + Dt$ to the points $(0, 1)$, $(1, 3)$, $(2, 4)$, $(3, 4)$, $(4, 6)$. We have

$$
A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \\ 1 & 3 \\ 1 & 4 \end{bmatrix}, \quad b = \begin{bmatrix} 1 \\ 3 \\ 4 \\ 4 \\ 6 \end{bmatrix}, \quad A^T A = \begin{bmatrix} 5 & 10 \\ 10 & 30 \end{bmatrix}, \quad A^T b = \begin{bmatrix} 18 \\ 47 \end{bmatrix}.
$$

The entries have clear meanings: $5$ is the number of points, $10 = \sum t_i$, $30 = \sum t_i^2$, $18 = \sum y_i$, $47 = \sum t_i y_i$. Solving $5C + 10D = 18$, $10C + 30D = 47$: doubling the first and subtracting gives $10D = 11$, so $D = \tfrac{11}{10} = 1.1$ and $C = \tfrac{18 - 11}{5} = \tfrac{7}{5} = 1.4$. The best line is

$$
y = 1.4 + 1.1\, t.
$$

The residual is $r = b - A\hat{x} = \left(-\tfrac{2}{5}, \tfrac{1}{2}, \tfrac{2}{5}, -\tfrac{7}{10}, \tfrac{1}{5}\right)^T$. Check: the residuals sum to $0$ (orthogonal to $(1,\dots,1)^T$), and $\sum t_i r_i = 0 + \tfrac12 + \tfrac45 - \tfrac{21}{10} + \tfrac45 = 0$ (orthogonal to the $t$ column). The sum of squared errors is $\lVert r \rVert^2 = \tfrac{11}{10}$. Also, with $\bar{t} = 2$ and $\bar{y} = 3.6$, we have $1.4 + 1.1(2) = 3.6$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Dependent columns).** Let $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \\ 0 & 0 \end{bmatrix}$ and $b = \begin{bmatrix} 5 \\ 5 \\ 2 \end{bmatrix}$. Then

$$
A^T A = \begin{bmatrix} 5 & 10 \\ 10 & 20 \end{bmatrix}, \qquad A^T b = \begin{bmatrix} 15 \\ 30 \end{bmatrix}.
$$

The normal equations reduce to a single equation $5x_1 + 10x_2 = 15 \Longleftrightarrow x_1 + 2x_2 = 3$. Every least-squares solution has the form $\hat{x} = (3 - 2s, s)^T$ for $s \in \mathbb{R}$, and all of them yield the same projection $A\hat{x} = (3, 6, 0)^T$ with squared error $\lVert b - A\hat{x} \rVert^2 = 2^2 + (-1)^2 + 2^2 = 9$.
</div>

## 5. Applications

- **Calibrating a sensor:** A temperature sensor outputs a voltage $v$ that depends almost linearly on the temperature $T$. To calibrate it, an engineer places it in $m$ baths of known temperatures $T_1, \dots, T_m$, records voltages $v_1, \dots, v_m$, and fits $v = C + DT$ with the normal equations. The two numbers $C, D$ are loaded into the software that converts measured voltages to temperatures. Using more than two baths reduces the effect of noise in individual readings.
- **Parameter estimation in econometrics:** The normal equations $(X^T X)\hat{\beta} = X^T y$ form the classic Ordinary Least Squares (OLS) estimator in statistics and econometrics, allowing researchers to estimate the simultaneous effect of multiple explanatory variables on an outcome.

## 6. Exercises and Extensions

**Tier 1 (Concept Check).** Let $Ax = b$ be a $5 \times 3$ system. What is the size of the normal equations $A^T A \hat{x} = A^T b$, and can they ever be inconsistent?

<details markdown="1">
<summary>Answer</summary>

The matrix $A^T A$ is $3 \times 3$, so the normal equations form a $3 \times 3$ square system. By Theorem 1, the normal equations are **always consistent** (whether or not the columns of $A$ are linearly independent).

</details>

**Tier 2 (Basic Computation).** Set up and solve the normal equations to find the least-squares solution of $Ax = b$ for $A = \begin{bmatrix} 1 & 1 \\ 1 & -1 \\ 1 & 0 \end{bmatrix}$ and $b = \begin{bmatrix} 4 \\ 0 \\ 5 \end{bmatrix}$.

<details markdown="1">
<summary>Answer</summary>

$A^T A = \begin{bmatrix} 3 & 0 \\ 0 & 2 \end{bmatrix}$ and $A^T b = \begin{bmatrix} 9 \\ 4 \end{bmatrix}$. Since $A^T A$ is diagonal, $\hat{x}_1 = 9/3 = 3$ and $\hat{x}_2 = 4/2 = 2$, so $\hat{x} = (3, 2)^T$.

</details>

**Tier 3 (Applied).** A pressure sensor outputs voltage $v$ (V) at pressures $p$ (bar) as $(p, v)$: $(1, 2.1)$, $(2, 3.9)$, $(3, 6.1)$, $(4, 7.9)$. Use the normal equations to fit the line $v = C + Dp$.

<details markdown="1">
<summary>Answer</summary>

We have $\sum p_i = 10$, $\sum p_i^2 = 30$, $\sum v_i = 20.0$, $\sum p_i v_i = 2.1 + 7.8 + 18.3 + 31.6 = 59.8$. The normal equations are $\begin{bmatrix} 4 & 10 \\ 10 & 30 \end{bmatrix} \begin{bmatrix} C \\ D \end{bmatrix} = \begin{bmatrix} 20 \\ 59.8 \end{bmatrix}$. Multiplying row 1 by $2.5$ and subtracting gives $5D = 9.8 \implies D = 1.96$, and $C = \frac{20 - 19.6}{4} = 0.1$. Thus $v = 0.1 + 1.96p$.

</details>

**Tier 4 (Proof and Analysis).** Let $A$ be $m \times n$ with linearly independent columns, and define $P = A(A^T A)^{-1} A^T$. Prove that $P$ is symmetric ($P^T = P$) and idempotent ($P^2 = P$), and explain the geometric meaning of $Pb$.

<details markdown="1">
<summary>Answer</summary>

Since $(A^T A)^{-1}$ is symmetric, $P^T = (A^T)^T ((A^T A)^{-1})^T A^T = A(A^T A)^{-1} A^T = P$. Furthermore, $P^2 = A(A^T A)^{-1} (A^T A) (A^T A)^{-1} A^T = A(A^T A)^{-1} A^T = P$. Geometrically, $Pb = A\hat{x} = \operatorname{proj}_{\operatorname{Col} A} b$ is the orthogonal projection from $\mathbb{R}^m$ onto $\operatorname{Col} A$.

</details>

**Tier 5 (Extension and Challenge).** Suppose we assign positive *weights* $w_i > 0$ to each equation in $Ax \approx b$ (for example, when measurements have different precisions), minimizing $\sum_{i=1}^m w_i \left((Ax)_i - b_i\right)^2$. Let $W = \operatorname{diag}(w_1, \dots, w_m)$ and derive the **weighted normal equations** $A^T W A \hat{x} = A^T W b$ by reducing the problem to ordinary least squares for the matrix $W^{1/2} A$.

---

**Additional Practice.**

**Exercise 1.** Fit the line $y = C + Dt$ to the four points $(-1, 1)$, $(0, 1)$, $(1, 2)$, $(2, 4)$ using the normal equations.

<details>
<summary>Answer</summary>

$A^TA = \begin{bmatrix} 4 & 2 \\ 2 & 6 \end{bmatrix}$, $A^Tb = (8, 9)$. Solving $4C + 2D = 8$, $2C + 6D = 9$ gives $D = 1$, $C = 1.5$. The line is $y = 1.5 + t$; residual $(0.5, -0.5, -0.5, 0.5)$.

</details>

**Exercise 2.** Fit a line *through the origin* $y = Dt$ to the points $(1, 2)$, $(2, 3)$, $(3, 7)$.

<details>
<summary>Answer</summary>

$A = (1, 2, 3)^T$, $A^TA = 14$, $A^Tb = 2 + 6 + 21 = 29$, so $D = \tfrac{29}{14}$.

</details>

**Exercise 3.** Prove: if the columns of $A$ are linearly independent, then $A^TA$ is invertible.

<details>
<summary>Answer</summary>

If $A^TAx = 0$ then $0 = x^TA^TAx = \lVert Ax \rVert^2$, so $Ax = 0$, and since the columns are independent, $x = 0$. A square matrix with null space $\{0\}$ is invertible.

</details>

**Exercise 4.** With $A = \begin{bmatrix} 1 & 2 \\ 1 & 2 \\ 1 & 2 \end{bmatrix}$ and $b = (1, 2, 6)$, find all least-squares solutions.

<details>
<summary>Answer</summary>

$\operatorname{Col} A = \operatorname{span}\{(1,1,1)\}$, and the projection of $b$ is $3(1,1,1)$. We need $x_1 + 2x_2 = 3$: the solutions are $(3 - 2s, s)$, $s \in \mathbb{R}$. The normal equations $\begin{bmatrix} 3 & 6 \\ 6 & 12 \end{bmatrix} x = (9, 18)$ give the same result.

</details>

**Exercise 5 (advanced).** For the model $y = C + Dt$, prove that the optimal slope is $\hat{D} = \dfrac{\sum (t_i - \bar{t})(y_i - \bar{y})}{\sum (t_i - \bar{t})^2}$.

<details>
<summary>Answer</summary>

Substitute $s_i = t_i - \bar{t}$: the model becomes $y = C' + Ds$, with columns $(1,\dots,1)$ and $s$ orthogonal (since $\sum s_i = 0$). Then $A^TA$ is diagonal and $\hat{D} = \dfrac{s \cdot y}{s \cdot s} = \dfrac{\sum s_i y_i}{\sum s_i^2}$. Since $\sum s_i \bar{y} = 0$, the numerator equals $\sum s_i (y_i - \bar{y})$.

</details>

### Extra Practice: Normal Equations (10 Problems)

1. Set up and solve $A^T A \hat{x} = A^T b$ for $A = \begin{pmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{pmatrix}$, $b = \begin{pmatrix} 1 \\ 2 \\ 2 \end{pmatrix}$.
2. Compute the minimum squared error $\lVert b - A\hat{x}\rVert^2$ in Problem 1.
3. Find the least-squares solution to $x = 2, \; 2x = 5, \; 3x = 6$.
4. Fit $y = mx$ through the origin to $(1, 2), (2, 3), (3, 7)$.
5. Prove $\hat{x}$ is unique iff $A$ has linearly independent columns.
6. Project $b = (1, 0, 0)^T$ onto $\operatorname{span}\{(1, 1, 0)^T, (0, 1, 1)^T\}$.
7. Show $(A^T A)^{-1}A^T b = A^{-1}b$ when $A$ is square invertible.
8. If $A$ has orthogonal columns $a_1, a_2$, show $A^T A$ is diagonal and write $\hat{x}_i$.
9. Find the distance from $b = (1, 2, 3)^T$ to $\operatorname{span}\{(1, 1, 1)^T\}$.
10. What is $\lVert b - A\hat{x}\rVert$ when $b \in C(A)$?

<details markdown="1">
<summary>Answers & Hints</summary>

1. $(7/6, 1/2)^T$.
2. $1/6$.
3. $15/7$.
4. $29/14$.
5. $A^T A$ invertible $\iff \operatorname{rank}(A) = n$.
6. $\tfrac{1}{3}(2, 1, -1)^T$.
7. $A^{-1}(A^T)^{-1}A^T b = A^{-1}b$.
8. $\hat{x}_i = (a_i^T b)/(a_i^T a_i)$.
9. $\sqrt{2}$.
10. $0$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- The normal equations $A^TA\hat{x} = A^Tb$ express "the residual is perpendicular to the columns of $A$", and also "the gradient is $0$".
- They are always consistent; the solution is unique exactly when the columns of $A$ are independent, and then $\hat{x} = (A^TA)^{-1}A^Tb$.
- For a line fit, $A^TA$ and $A^Tb$ contain $\sum t_i$, $\sum t_i^2$, $\sum y_i$, $\sum t_iy_i$; the line passes through the mean point.
- Dependent columns: infinitely many solutions $\hat{x} + \operatorname{Null} A$, all with the same projection.
</div>
