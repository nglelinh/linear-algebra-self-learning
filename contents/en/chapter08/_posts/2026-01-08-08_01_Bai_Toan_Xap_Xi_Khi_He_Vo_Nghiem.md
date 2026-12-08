---
layout: post
title: "Approximating When a System Has No Solution"
chapter: '08'
order: 1
lang: en
categories:
- chapter08
lesson_type: required
excerpt: "When Ax = b has no solution, find x minimizing ‖Ax − b‖; the answer is the projection of b onto the column space."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- explain why a system with more equations than unknowns usually has no solution;
- state the least-squares problem $\min_x \lVert Ax - b \rVert$ and read it in two ways: in terms of data and geometrically;
- recognize $A\hat{x}$ as the projection of $b$ onto $\operatorname{Col} A$, with residual perpendicular to $\operatorname{Col} A$.

</div>

## A motivating example

A sensor measures the temperature of a cooling object at three times $t = 0, 1, 2$ (minutes) and gets $6$, $0$, $0$ (degrees above room temperature). We want to describe the data by a line $y = C + Dt$. The points $(0, 6)$, $(1, 0)$, $(2, 0)$ are not collinear, so no line passes through all three. As a system:

$$
\begin{aligned}
C + 0D &= 6 \\
C + 1D &= 0 \\
C + 2D &= 0
\end{aligned}
\qquad\Longleftrightarrow\qquad
\begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix} \begin{bmatrix} C \\ D \end{bmatrix} = \begin{bmatrix} 6 \\ 0 \\ 0 \end{bmatrix}.
$$

The first two equations give $C = 6$, $D = -6$, but then the third becomes $-6 = 0$. The system is inconsistent. Measurements always carry noise, so this is the usual situation, not an exception. The right question is not "what is the solution" but "which line is *best*".

## The least-squares problem

For $A$ of size $m \times n$ and $b \in \mathbb{R}^m$, the system $Ax = b$ is solvable exactly when $b \in \operatorname{Col} A$ (Chapter 05). When $m > n$, $\operatorname{Col} A$ is a subspace of dimension at most $n < m$, a "thin slice" of $\mathbb{R}^m$, so a random $b$ almost never lies in it.

<div class="textbook-definition" markdown="1">
**Definition 1 (Least-squares solution).** Let $A$ be $m \times n$ and $b \in \mathbb{R}^m$. A *least-squares solution* of $Ax = b$ is a vector $\hat{x} \in \mathbb{R}^n$ such that

$$
\lVert A\hat{x} - b \rVert \le \lVert Ax - b \rVert \quad \text{for all } x \in \mathbb{R}^n.
$$

The vector $r = b - A\hat{x}$ is the *residual*, and $\lVert r \rVert$ is the *least-squares error*.
</div>

The name comes from $\lVert Ax - b \rVert^2 = \sum_{i=1}^m \left((Ax)_i - b_i\right)^2$, the sum of squared errors: we look for the $x$ making this sum smallest.

## Two views

**The data view** (in the $(t, y)$ plane). For the line $y = C + Dt$, the error at point $i$ is $e_i = b_i - (C + Dt_i)$, the vertical distance from the data point to the line. The problem: choose the line minimizing $e_1^2 + e_2^2 + e_3^2$. Geometrically: the total area of the squares built on the error segments is smallest.

**The geometric view** (in $\mathbb{R}^m$, here $\mathbb{R}^3$). As $x = (C, D)$ ranges over $\mathbb{R}^2$, $Ax = C(1,1,1) + D(0,1,2)$ ranges over the plane $\operatorname{Col} A$. The problem: find the point of this plane closest to $b = (6, 0, 0)$. By the best approximation theorem (Lesson 07-04), it is the orthogonal projection.

<div class="textbook-theorem" markdown="1">
**Theorem 1.** $\hat{x}$ is a least-squares solution of $Ax = b$ if and only if $A\hat{x} = \operatorname{proj}_{\operatorname{Col} A} b$, if and only if the residual $b - A\hat{x}$ is perpendicular to every column of $A$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The set of values $Ax$ is $\operatorname{Col} A$. By the best approximation theorem, the unique point of $\operatorname{Col} A$ closest to $b$ is $\hat{b} = \operatorname{proj}_{\operatorname{Col} A} b$; so $\hat{x}$ is optimal exactly when $A\hat{x} = \hat{b}$. By the orthogonal decomposition, $A\hat{x} = \hat{b}$ exactly when $b - A\hat{x} \in (\operatorname{Col} A)^\perp$.
</div>

<div class="textbook-example" markdown="1">
**Example 1 (the motivating example).** This is exactly the problem solved in Example 2 of Lesson 07-04: the projection of $b = (6, 0, 0)$ onto $\operatorname{Col} A$ is $\hat{b} = (5, 2, -1) = 5(1,1,1) - 3(0,1,2)$. So $\hat{C} = 5$, $\hat{D} = -3$, and the best line is

$$
y = 5 - 3t.
$$

The residual is $r = (1, -2, 1)$: the line passes $1$ below the first point, $2$ above the middle point, and $1$ below the last. The sum of squared errors is $1 + 4 + 1 = 6$, and no line does better.
</div>

The two views describe one problem: the three errors $e_1, e_2, e_3$ in the data plane are the three components of the residual vector $r$ in $\mathbb{R}^3$. Minimizing the total area of the squares is minimizing the length $\lVert r \rVert$, which happens when $r$ is perpendicular to the plane.

## Application: GPS positioning

A GPS receiver measures distances to four or more satellites to find four unknowns (three coordinates and the clock offset). After linearization, each satellite gives one linear equation. With 8 to 12 satellites in view, there are 8 to 12 equations in 4 unknowns, inconsistent because of noise. The receiver solves a least-squares problem several times per second; more satellites average out more noise and give a more accurate position.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter08/binh_phuong_toi_thieu.html?mode=col&lang=en" title="Interactive: projection in the column space and the fitted line" description="Drag three points: the fitted line (left) and the projection of b onto Col A in ℝ³ (right) move together." height="640px" %}

### Short video: Least squares: the line and the projection

{% include reel.html src="least-squares-two-views.mp4" caption="Four points (0; 1), (1; 2), (2; 2), (3; 4). Square each vertical gap into a square; slide the line until the total area is smallest, giving y = 0.9 + 0.9 t. In vector view: the four y-values form b in R⁴, each line is a point Ax on the plane C(A), and the closest one has its residual perpendicular to the plane: AᵀA x̂ = Aᵀb. One outlier pulls the whole line. Silent version; on-screen text in Vietnamese." %}

## Exercises

**Exercise 1.** Write (without solving) the system $Ax = b$ for fitting a line $y = C + Dt$ to the four points $(-1, 1)$, $(0, 1)$, $(1, 2)$, $(2, 4)$. Is it solvable?

<details>
<summary>Answer</summary>

$A = \begin{bmatrix} 1 & -1 \\ 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix}$, $b = (1, 1, 2, 4)$. The first two equations give $D = 0$, $C = 1$, but then the third gives $1 = 2$: inconsistent.

</details>

**Exercise 2.** With $A = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$ and $b = (b_1, b_2, b_3)$, find the least-squares solution of $Ax = b$. Interpret it statistically.

<details>
<summary>Answer</summary>

Project $b$ onto $a = (1,1,1)$: $\hat{x} = \dfrac{a \cdot b}{a \cdot a} = \dfrac{b_1 + b_2 + b_3}{3}$, the mean. Fitting a constant to data by least squares gives the average.

</details>

**Exercise 3.** Prove: if $b \in \operatorname{Col} A$, every least-squares solution is an exact solution of $Ax = b$.

<details>
<summary>Answer</summary>

When $b \in \operatorname{Col} A$, the projection of $b$ onto $\operatorname{Col} A$ is $b$ itself, so by Theorem 1, $A\hat{x} = b$. The least-squares error is $0$.

</details>

**Exercise 4.** In Example 1, check directly that the line $y = 5 - 3t$ beats $y = 4 - 3t$ and $y = 6 - 4t$.

<details>
<summary>Answer</summary>

$y = 4 - 3t$: errors $(2, -1, 2)$, sum of squares $9$. $y = 6 - 4t$: errors $(0, -2, 2)$, sum of squares $8$. Both exceed $6$.

</details>

**Exercise 5 (advanced).** Prove that if $\hat{x}$ is a least-squares solution, then $\lVert b \rVert^2 = \lVert A\hat{x} \rVert^2 + \lVert b - A\hat{x} \rVert^2$. Check it on Example 1.

<details>
<summary>Answer</summary>

$A\hat{x} \in \operatorname{Col} A$ and $b - A\hat{x} \perp \operatorname{Col} A$, so this is Pythagoras. Check: $\lVert (6,0,0) \rVert^2 = 36$, $\lVert (5, 2, -1) \rVert^2 = 30$, $\lVert (1, -2, 1) \rVert^2 = 6$, and $30 + 6 = 36$.

</details>

**Exercise 6 (basic).** Find the least-squares solution $\hat{x}$ of the inconsistent system $x_1 = 2$, $x_1 = 4$, $x_1 = 9$ (i.e., $A = [1, 1, 1]^T$, $b = (2, 4, 9)^T$), then compute the residual $r = b - A\hat{x}$ and $\lVert r \rVert^2$.

<details markdown="1">
<summary>Answer</summary>

$\hat{x} = \frac{2 + 4 + 9}{3} = 5$. The residual is $r = (2, 4, 9) - (5, 5, 5) = (-3, -1, 4)$, and $\lVert r \rVert^2 = 9 + 1 + 16 = 26$.

</details>

**Exercise 7 (basic).** Set up the system $Ax = b$ for fitting a line $y = C + Dt$ through $(0, 1)$, $(1, 3)$, $(2, 4)$, $(3, 4)$, and verify that $b \notin \operatorname{Col} A$ (inconsistent).

<details markdown="1">
<summary>Answer</summary>

$A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \\ 1 & 3 \end{bmatrix}$, $b = (1, 3, 4, 4)^T$. The first two equations give $C = 1$ and $D = 2$, but the third equation gives $1 + 2(2) = 5 \ne 4$, so the system is inconsistent and $b \notin \operatorname{Col} A$.

</details>

**Exercise 8 (applied).** Let $A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix}$ and $b = (1, 1, 4)^T$. Verify directly that for $\hat{x} = (\tfrac{1}{2}, \tfrac{3}{2})^T$, the residual $b - A\hat{x}$ is orthogonal to $\operatorname{Col} A$, proving $\hat{x}$ is the least-squares solution.

<details markdown="1">
<summary>Answer</summary>

$A\hat{x} = (\tfrac{1}{2}, 2, \tfrac{7}{2})^T$, so $r = b - A\hat{x} = (\tfrac{1}{2}, -1, \tfrac{1}{2})^T$. Its dot product with column 1 of $A$ is $\tfrac{1}{2} - 1 + \tfrac{1}{2} = 0$, and with column 2 is $0 - 1 + 2(\tfrac{1}{2}) = 0$. Since $r \perp \operatorname{Col} A$, $\hat{x}$ is the least-squares solution.

</details>

**Exercise 9 (applied).** In a 1D positioning problem, three beacons at $x_1 = 0$, $x_2 = 10$, $x_3 = 20$ measure distances $4$, $5$, and $15$ to a receiver at $p \in (0, 20)$ (giving $p \approx 4$, $10 - p \approx 5$, $20 - p \approx 15$). Write this as $Ap = b$ and find the least-squares estimate $\hat{p}$.

<details markdown="1">
<summary>Answer</summary>

Rewriting gives $p = 4$, $-p = -5$, $-p = -5$, i.e., $A = [1, -1, -1]^T$ and $b = (4, -5, -5)^T$. Then $\hat{p} = \frac{A^T b}{A^T A} = \frac{4 + 5 + 5}{3} = \frac{14}{3} \approx 4.67$.

</details>

**Exercise 10 (applied).** Suppose $A$ is $m \times n$ with $\operatorname{rank} A < n$ (linearly dependent columns). Explain why the least-squares solution $\hat{x}$ is not unique, even though the projection $\hat{b} = A\hat{x}$ onto $\operatorname{Col} A$ is unique.

<details markdown="1">
<summary>Answer</summary>

The orthogonal projection $\hat{b}$ of $b$ onto the subspace $\operatorname{Col} A$ is always unique. However, since $\operatorname{Nul} A \ne \{0\}$, if $A\hat{x} = \hat{b}$ then $A(\hat{x} + z) = \hat{b}$ for every $z \in \operatorname{Nul} A$, giving infinitely many least-squares solutions.

</details>

**Exercise 11 (advanced).** Prove that if $\hat{x}$ satisfies $A^T(b - A\hat{x}) = 0$, then $\lVert b - Ax \rVert^2 = \lVert b - A\hat{x} \rVert^2 + \lVert A(\hat{x} - x) \rVert^2$ for every $x \in \mathbb{R}^n$, and conclude that $\hat{x}$ minimizes $\lVert b - Ax \rVert$.

<details markdown="1">
<summary>Answer</summary>

Write $b - Ax = (b - A\hat{x}) + A(\hat{x} - x)$. The dot product of these two terms is $(b - A\hat{x})^T A(\hat{x} - x) = (A^T(b - A\hat{x}))^T (\hat{x} - x) = 0$. By Pythagoras, $\lVert b - Ax \rVert^2 = \lVert b - A\hat{x} \rVert^2 + \lVert A(\hat{x} - x) \rVert^2 \ge \lVert b - A\hat{x} \rVert^2$ for all $x$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- A system with more equations than unknowns is usually inconsistent because $\operatorname{Col} A$ is a thin slice of $\mathbb{R}^m$.
- Least squares: find $\hat{x}$ minimizing $\lVert Ax - b \rVert^2$ (the sum of squared errors).
- $A\hat{x}$ is the projection of $b$ onto $\operatorname{Col} A$; the residual $b - A\hat{x}$ is perpendicular to every column of $A$.
- Two views: squares of errors in the data plane, and a perpendicular residual vector in $\mathbb{R}^m$.
</div>
