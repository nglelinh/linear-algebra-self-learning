---
layout: post
title: "Least Squares via QR"
chapter: '08'
order: 4
lang: en
categories:
- chapter08
lesson_type: required
excerpt: "Solve least squares through Rx = Qᵀb without forming AᵀA; compare numerical stability with the normal equations."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- solve a least-squares problem with $A = QR$ via the triangular system $R\hat{x} = Q^Tb$;
- explain why forming $A^TA$ squares the condition number and loses accurate digits;
- choose a suitable method (normal equations, QR, `lstsq`) for a practical problem.

</div>

## A motivating example

Fit a degree-14 polynomial to 30 equally spaced points on $[0, 1]$, with data generated exactly by the polynomial whose coefficients are all $1$. In theory the least-squares solution is exactly those coefficients. On a computer, solving the normal equations with NumPy gives coefficients wrong by about $5$, which is useless; solving with QR gives errors of about $10^{-6}$. Same problem, same machine, very different results. This lesson explains why.

## Least squares via QR

<div class="textbook-theorem" markdown="1">
**Theorem 1.** Let $A$ be $m \times n$ with linearly independent columns and $A = QR$ its QR factorization (Lesson 07-06). The unique least-squares solution of $Ax = b$ solves the upper triangular system

$$
R\hat{x} = Q^Tb.
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Substitute $A = QR$ into the normal equations: $A^TA = R^TQ^TQR = R^TR$ and $A^Tb = R^TQ^Tb$. The normal equations become $R^TR\hat{x} = R^TQ^Tb$. Since $R$ is invertible (positive diagonal), multiplying on the left by $(R^T)^{-1}$ gives $R\hat{x} = Q^Tb$.
</div>

Geometric meaning: $QQ^Tb$ is the projection of $b$ onto $\operatorname{Col} A$, and $Q^Tb$ gives its coordinates in the orthonormal basis $q_1, \dots, q_n$. The system $R\hat{x} = Q^Tb$ just converts coordinates from the $q$ basis to the basis of columns of $A$.

<div class="textbook-example" markdown="1">
**Example 1.** Solve the least-squares problem $Ax = b$ with $A = \begin{bmatrix} 1 & 1 \\ 1 & 0 \\ 0 & 1 \end{bmatrix}$, $b = (1, 0, 0)$. From Exercise 1 of Lesson 07-06: $q_1 = \tfrac{1}{\sqrt{2}}(1, 1, 0)$, $q_2 = \tfrac{1}{\sqrt{6}}(1, -1, 2)$, $R = \begin{bmatrix} \sqrt{2} & 1/\sqrt{2} \\ 0 & \sqrt{3/2} \end{bmatrix}$. Then $Q^Tb = \left(\tfrac{1}{\sqrt{2}}, \tfrac{1}{\sqrt{6}}\right)$. Back substitution:

$$
\sqrt{\tfrac{3}{2}}\, x_2 = \tfrac{1}{\sqrt{6}} \Rightarrow x_2 = \tfrac{1}{3}, \qquad \sqrt{2}\, x_1 + \tfrac{1}{\sqrt{2}} \cdot \tfrac{1}{3} = \tfrac{1}{\sqrt{2}} \Rightarrow x_1 = \tfrac{1}{3}.
$$

Check with the normal equations: $A^TA = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, $A^Tb = (1, 1)$, solution $(\tfrac13, \tfrac13)$. The projection is $A\hat{x} = \tfrac{1}{3}(2, 1, 1)$, matching Exercise 2 of Lesson 07-06.
</div>

## Why the normal equations are less stable

The sensitivity of a system to errors is measured by its *condition number* $\kappa(A)$ (defined precisely via singular values in Chapter 11). Rule of thumb: solving a system with condition number $\kappa$ in floating point (about 16 digits) loses about $\log_{10}\kappa$ accurate digits.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (stated here, proved in Chapter 11).** If $A$ has linearly independent columns, then $\kappa(A^TA) = \kappa(A)^2$.
</div>

Forming $A^TA$ *squares* the condition number. In the motivating example, $\kappa(A) \approx 3 \times 10^{10}$: QR loses about 10 digits and keeps about 6, matching the $10^{-6}$ error. But $\kappa(A^TA) \approx 10^{17}$, beyond the 16 digits the machine has: the normal equations lose *all* accurate digits. QR works directly with $A$ and only multiplies by orthogonal matrices, which do not amplify errors (Lesson 07-07).

## Which method to choose

- **Normal equations**: fastest (forming $A^TA$ costs about $mn^2$ operations, then only an $n \times n$ solve), good enough when the columns of $A$ are "quite independent" ($\kappa(A)$ small, say below $10^4$). Suited to very large $m$ and small $n$.
- **QR (Householder)**: about twice as slow, but stable; the default in statistics libraries.
- **SVD** (`numpy.linalg.lstsq`): slowest, but handles nearly dependent or dependent columns (returning the minimum-norm solution, Chapter 11).

One simple measure helps every method: standardize the data (subtract the mean and divide by the standard deviation of each column) before fitting. For polynomials, replacing $t \in [0, 1]$ by $s = 2t - 1 \in [-1, 1]$, or using orthogonal polynomials (Legendre, Chebyshev), reduces $\kappa(A)$ dramatically.

## Application: Kalman filters and recursive least squares

In navigation for self-driving cars or aircraft, data arrives continuously and the least-squares solution must be updated hundreds of times per second. "Square-root" Kalman filters update the factor $R$ of a QR factorization directly instead of the matrix $A^TA$, precisely for the stability reason above: running for hours, rounding errors in $A^TA$ can destroy its positive definiteness and make the filter diverge.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter08/binh_phuong_toi_thieu.html?mode=qr&lang=en" title="Interactive: normal equations versus QR" description="Round to few digits and raise the degree: the normal equations lose accuracy faster than QR because cond(AᵀA) = cond(A)²." height="680px" %}

## Exercises

**Exercise 1.** Use the QR factorization of $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \\ 0 & 0 \end{bmatrix}$ to solve the least-squares problem $Ax = (3, 9, 2)$.

<details>
<summary>Answer</summary>

$q_1 = (\tfrac35, \tfrac45, 0)$, $q_2 = (-\tfrac45, \tfrac35, 0)$, $R = \begin{bmatrix} 5 & 4 \\ 0 & 3 \end{bmatrix}$ (as in Example 2 of Lesson 07-06). $Q^Tb = (9, 3)$, so $\hat{x} = (1, 1)$. The residual $(0, 0, 2)$ is perpendicular to the coordinate plane $x_3 = 0$ that contains $\operatorname{Col} A$.

</details>

**Exercise 2.** Prove: if $A = QR$, the least-squares error is $\lVert b \rVert^2 - \lVert Q^Tb \rVert^2$.

<details>
<summary>Answer</summary>

$A\hat{x} = QQ^Tb$, and $\lVert QQ^Tb \rVert = \lVert Q^Tb \rVert$ because the columns of $Q$ are orthonormal. By Pythagoras, $\lVert b - A\hat{x} \rVert^2 = \lVert b \rVert^2 - \lVert A\hat{x} \rVert^2 = \lVert b \rVert^2 - \lVert Q^Tb \rVert^2$.

</details>

**Exercise 3.** For $A = \begin{bmatrix} 1 & 1 \\ \varepsilon & 0 \\ 0 & \varepsilon \end{bmatrix}$ (the Läuchli matrix), compute $A^TA$. What happens on a computer when $\varepsilon = 10^{-8}$?

<details>
<summary>Answer</summary>

$A^TA = \begin{bmatrix} 1 + \varepsilon^2 & 1 \\ 1 & 1 + \varepsilon^2 \end{bmatrix}$. With $\varepsilon = 10^{-8}$, $\varepsilon^2 = 10^{-16}$ is below the unit roundoff, so the machine stores $1 + \varepsilon^2$ as $1$, and $A^TA$ becomes the singular matrix $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, although the columns of $A$ are independent. QR has no such problem.

</details>

**Exercise 4 (programming).** Compare `numpy.linalg.lstsq`, the normal equations and QR on the $30 \times (d+1)$ Vandermonde matrix with $t$ equally spaced on $[0, 1]$, $d = 5, 10, 14$, and data $b = A\mathbf{1}$. Measure $\max \lvert \hat{x} - \mathbf{1} \rvert$.

<details>
<summary>Answer</summary>

At $d = 5$ all three are close. As $d$ grows, the normal equations fail first (at $d = 14$ the error is of order $1$ or more, since $\kappa(A^TA) \approx 10^{17}$), while QR and `lstsq` keep errors around $10^{-6}$, as $\kappa(A) \approx 3 \times 10^{10}$ predicts.

</details>

**Exercise 5 (basic).** Use the QR factorization of $A = \begin{bmatrix} 1 & 1 \\ 1 & 0 \\ 0 & 1 \end{bmatrix}$ (with $q_1 = \frac{1}{\sqrt{2}}(1, 1, 0)^T$, $q_2 = \frac{1}{\sqrt{6}}(1, -1, 2)^T$, $R = \begin{bmatrix} \sqrt{2} & 1/\sqrt{2} \\ 0 & \sqrt{3/2} \end{bmatrix}$) to solve the least-squares problem $Ax = (2, 0, 2)^T$ via $R\hat{x} = Q^T b$.

<details markdown="1">
<summary>Answer</summary>

$Q^T b = \begin{bmatrix} 2/\sqrt{2} \\ 6/\sqrt{6} \end{bmatrix} = \begin{bmatrix} \sqrt{2} \\ \sqrt{6} \end{bmatrix}$. Back substitution gives $\sqrt{\frac{3}{2}}\,\hat{x}_2 = \sqrt{6} \implies \hat{x}_2 = 2$, and $\sqrt{2}\,\hat{x}_1 + \frac{1}{\sqrt{2}}(2) = \sqrt{2} \implies \hat{x}_1 = 0$. Thus $\hat{x} = (0, 2)^T$.

</details>

**Exercise 6 (basic).** Given $A = QR$ with $Q = \frac{1}{3}\begin{bmatrix} 2 & 1 \\ 2 & -2 \\ 1 & 2 \end{bmatrix}$, $R = \begin{bmatrix} 3 & 3 \\ 0 & 3 \end{bmatrix}$, and $b = (3, 3, 6)^T$, find $\hat{x}$ from $R\hat{x} = Q^T b$ and compute the least-squares error $\lVert b - A\hat{x} \rVert$.

<details markdown="1">
<summary>Answer</summary>

$Q^T b = \frac{1}{3}(18, 9)^T = (6, 3)^T$. Solving $3\hat{x}_2 = 3 \implies \hat{x}_2 = 1$ and $3\hat{x}_1 + 3(1) = 6 \implies \hat{x}_1 = 1$ gives $\hat{x} = (1, 1)^T$. The error is $\lVert b - A\hat{x} \rVert = \sqrt{\lVert b \rVert^2 - \lVert Q^T b \rVert^2} = \sqrt{54 - 45} = 3$.

</details>

**Exercise 7 (applied).** Let $A = QR$ where $Q$ is $m \times n$ with orthonormal columns and $R$ is $n \times n$ invertible. Show that the normal equations $A^T A \hat{x} = A^T b$ reduce algebraically to $R\hat{x} = Q^T b$.

<details markdown="1">
<summary>Answer</summary>

Substituting $A = QR$ into the normal equations gives $R^T Q^T Q R \hat{x} = R^T Q^T b$. Since $Q^T Q = I_n$, this simplifies to $R^T R \hat{x} = R^T Q^T b$. Because $R$ is invertible, $R^T$ is invertible; multiplying both sides by $(R^T)^{-1}$ yields $R\hat{x} = Q^T b$.

</details>

**Exercise 8 (applied).** In recursive least squares (RLS), suppose we already have $A_k = Q_k R_k$ and $c_k = Q_k^T b_k$. When a new row $a_{k+1}^T$ and measurement $b_{k+1}$ arrive, we form $\begin{bmatrix} R_k \\ a_{k+1}^T \end{bmatrix}$ and apply orthogonal rotations to restore an upper-triangular $R_{k+1}$. Explain why we do not need to store the past rows $A_k$.

<details markdown="1">
<summary>Answer</summary>

All projection and norm information from the $k$ previous measurements is summarized in the $n \times n$ upper-triangular matrix $R_k$ and the length-$n$ vector $c_k$. Since orthogonal transformations preserve Euclidean norms, updating QR on the $(n+1) \times n$ matrix produces the exact new least-squares solution using only $O(n^2)$ memory instead of $O(kn)$.

</details>

**Exercise 9 (applied).** Consider fitting $y = a + bt$ at $t = 1000, 1001, 1002$. Write the original matrix $A$ and explain why centering $t' = t - 1001$ dramatically reduces the condition number $\kappa(A)$ and prevents accuracy loss in the normal equations.

<details markdown="1">
<summary>Answer</summary>

For $t = 1000, 1001, 1002$, the two columns of $A$ are $(1, 1, 1)^T$ and $(1000, 1001, 1002)^T$, which are nearly parallel, giving $\kappa(A) \approx 3 \times 10^6$ and $\kappa(A^T A) \approx 10^{13}$. Centering to $t' = (-1, 0, 1)^T$ makes the columns orthogonal with norms $\sqrt{3}$ and $\sqrt{2}$, reducing the condition number to $\kappa(A') = \sqrt{3/2} \approx 1.22$.

</details>

**Exercise 10 (advanced).** Prove that for any $m \times n$ matrix $A$ with full column rank, $\kappa(A^T A) = \kappa(A)^2$, and explain why in IEEE 64-bit floating point ($\epsilon_{\text{mach}} \approx 2.2 \times 10^{-16}$), QR succeeds when $\kappa(A) \approx 10^8$ whereas the normal equations lose all digits.

<details markdown="1">
<summary>Answer</summary>

If $A$ has singular values $\sigma_1 \ge \dots \ge \sigma_n > 0$, then $A^T A$ has eigenvalues (and singular values) $\sigma_1^2 \ge \dots \ge \sigma_n^2 > 0$. Thus $\kappa_2(A^T A) = \frac{\sigma_1^2}{\sigma_n^2} = \kappa_2(A)^2$. When $\kappa(A) \approx 10^8$, QR loses roughly $8$ digits (leaving $\approx 8$ accurate digits), whereas the normal equations face $\kappa(A^T A) \approx 10^{16} \approx 1/\epsilon_{\text{mach}}$, losing all $16$ digits.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- With $A = QR$, the least-squares solution satisfies $R\hat{x} = Q^Tb$, solved by back substitution; $Q^Tb$ gives the coordinates of the projection in the orthonormal basis.
- $\kappa(A^TA) = \kappa(A)^2$: the normal equations lose twice as many digits as QR.
- Normal equations are fast and fine for well-conditioned $A$; QR is the stable default; the SVD handles nearly dependent columns.
- Standardizing data and using orthogonal bases reduce the condition number.
</div>
