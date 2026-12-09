---
layout: post
title: "Polynomial and function spaces"
chapter: '05'
order: 7
lang: en
categories:
- chapter05
lesson_type: optional
excerpt: "Polynomials and functions as vectors: testing independence of functions, the Lagrange basis, and the matrix of differentiation on P_n."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- test whether a family of functions is linearly independent by plugging in points;
- use the Lagrange basis to write an interpolating polynomial immediately without solving a system;
- write the matrix of differentiation on $P_n$ and on the span of exponential functions;
- use that matrix to compute derivatives and antiderivatives.

</div>

## 1. Opening Problem

Differentiation sends $p(x) = 2 - x + 4x^2 + x^3 \in P_3$ to $p'(x) = -1 + 8x + 3x^2$. Recording coordinates in the standard basis $\{1, x, x^2, x^3\}$, differentiation sends $(2, -1, 4, 1) \mapsto (-1, 8, 3, 0)$. Moreover, the calculus rule $(ap + bq)' = ap' + bq'$ has the exact same linearity as matrix multiplication.

**Question:** Can differentiation on a finite-dimensional function space always be represented by a matrix $D$, and when can we use the inverse matrix $D^{-1}$ to compute antiderivatives instead of integrating by parts?

## 2. Intuition and Exploration

To turn a function space (such as $P_n$ or a span of exponentials) into matrix arithmetic, we need two tools:

1. **Testing linear independence of functions:** In $F(\mathbb{R})$, the identity $c_1 f_1 + \dots + c_k f_k = 0$ means zero *at every* $x$. If we can pick $k$ sample points $x_1, \dots, x_k$ so that the evaluation matrix $[f_j(x_i)]$ is invertible, the functions must be linearly independent.
2. **Choosing the right basis for the job:** The standard basis $\{1, x, \dots, x^n\}$ makes differentiation simple (each column of $D$ shifts degree down by $1$), whereas the **Lagrange basis** at $n + 1$ nodes lets us read off the interpolating polynomial through given data points without solving any linear system.

### Interactive Exploration

{% include interactive-frame.html path="interactives/chapter05/lagrange.html?lang=en" title="Interactive: the Lagrange basis of P₂" description="Drag p(0), p(1), p(2); see the interpolating polynomial and its coordinates in two bases." height="620px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Point-evaluation test for independence).** Let $f_1, \dots, f_k \in F(\mathbb{R})$. If there exist $k$ points $x_1, \dots, x_k \in \mathbb{R}$ such that the $k \times k$ matrix $M = [f_j(x_i)]$ is invertible ($\det M \ne 0$), then $f_1, \dots, f_k$ are linearly independent.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Suppose $c_1 f_1 + \dots + c_k f_k = 0$ identically on $\mathbb{R}$. Evaluating at $x = x_1, \dots, x_k$ yields the system $Mc = 0$. Since $M$ is invertible, $c = 0$.
</div>

The converse can fail if points are poorly chosen: $\sin x$ and $\sin 2x$ are linearly independent, yet at $x = 0$ and $x = \pi$ both vanish, giving the zero matrix.

<div class="textbook-definition" markdown="1">
**Definition 1 (Lagrange basis).** Given $n + 1$ distinct nodes $x_0, x_1, \dots, x_n$, the $i$-th Lagrange basis polynomial ($i = 0, \dots, n$) is

$$
L_i(x) = \prod_{j \ne i} \frac{x - x_j}{x_i - x_j} \in P_n,
$$

which satisfies $L_i(x_i) = 1$ and $L_i(x_j) = 0$ for all $j \ne i$. By Theorem 1 (with $M = I_{n+1}$), $\{L_0, \dots, L_n\}$ is a basis of $P_n$.
</div>

In the Lagrange basis, the coordinates of any $p \in P_n$ are simply its values $(p(x_0), p(x_1), \dots, p(x_n))$.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Matrix of differentiation).** If $V$ is a finite-dimensional subspace of differentiable functions with basis $B = \{b_1, \dots, b_n\}$ and $b_j' \in V$ for every $j$, then for every $f \in V$,

$$
[f']_B = D [f]_B, \qquad \text{where } D = \big[\, [b_1']_B \ \ \cdots \ \ [b_n']_B \,\big].
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Write $f = \sum c_j b_j$ with $[f]_B = (c_1, \dots, c_n)^T$. By linearity of differentiation, $f' = \sum c_j b_j'$, so by Theorem 1 of Lesson 5.6 we obtain $[f']_B = \sum c_j [b_j']_B = D [f]_B$.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Independence of functions).** $e^x$ and $e^{2x}$ are independent: at $x = 0$ and $x = 1$, $M = \begin{bmatrix} 1 & 1 \\ e & e^2 \end{bmatrix}$ has $\det M = e^2 - e \ne 0$. Likewise $\{1, \cos x, \sin x\}$ is independent: at $x = 0, \pi/2, \pi$ the matrix is $\begin{bmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 1 & -1 & 0 \end{bmatrix}$, with determinant $2 \ne 0$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Interpolation with the Lagrange basis).** For the three nodes $0, 1, 2$, set

$$
L_0 = \tfrac12 (x - 1)(x - 2), \qquad L_1 = -x(x - 2), \qquad L_2 = \tfrac12 x(x - 1) .
$$

Each $L_i$ equals $1$ at node $i$ and $0$ at the other two. The parabola through $(0, 1)$, $(1, 2)$, $(2, 5)$ is $L_0 + 2L_1 + 5L_2 = 1 + x^2$, matching Exercise 4 of Lesson 4.3, with no system to solve.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Differentiation matrices on $P_3$ and exponentials).** On $P_3$ with basis $\{1, x, x^2, x^3\}$: $D(1) = 0$, $D(x) = 1$, $D(x^2) = 2x$, $D(x^3) = 3x^2$. Putting the coordinates of the images in columns gives

$$
D = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 3 \\ 0 & 0 & 0 & 0 \end{bmatrix} .
$$

Check: $D(2, -1, 4, 1) = (-1, 8, 3, 0)$. Properties of differentiation appear directly in $D$: $\operatorname{rank} D = 3$, its $1$-dimensional null space is the constants (derivative $0$), $D^4 = 0$ because differentiating a cubic four times gives $0$, and $D$ is not invertible, reflecting that antiderivatives are only determined up to a constant.

By contrast, on $\operatorname{span}\{e^x, xe^x\}$: $D(e^x) = e^x$ and $D(xe^x) = e^x + xe^x$, so the matrix is $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, which is invertible! Its inverse $\begin{bmatrix} 1 & -1 \\ 0 & 1 \end{bmatrix}$ gives antiderivatives at once: the coordinates $(0, 1)$ of $xe^x$ map to $(-1, 1)$, i.e., $\int x e^x\,dx = xe^x - e^x + C$, with no integration by parts needed.
</div>

## 5. Applications

The space of trigonometric polynomials $\operatorname{span}\{1, \cos x, \sin x, \dots, \cos Nx, \sin Nx\}$ has dimension $2N + 1$. Approximating a periodic signal (audio, an ECG heartbeat) by an element of this space is the core idea of **Fourier series**: a complex signal is compressed into $2N + 1$ coordinates.

On this space, differentiation sends $\cos kx \mapsto -k \sin kx$ and $\sin kx \mapsto k \cos kx$, so its matrix consists of $2 \times 2$ blocks $\begin{bmatrix} 0 & k \\ -k & 0 \end{bmatrix}$ along the diagonal. Chapter 7 adds an inner product so that these $2N + 1$ coordinates can be computed rapidly by integration.

## 6. Exercises and Extensions

### 5-Tier Exercise System

**Tier 1 — Recognition & Quick Check.** In $P_2$ with the Lagrange basis $\{L_0, L_1, L_2\}$ at the nodes $x_0 = -1, x_1 = 0, x_2 = 1$, what are the coordinates of $p(x) = 3 - 2x + 5x^2$ in $\{L_0, L_1, L_2\}$?

<details markdown="1">
<summary>Answer</summary>

The coordinates in the Lagrange basis are simply $(p(-1), p(0), p(1)) = (10, 3, 6)$.

</details>

**Tier 2 — Computation & Core Technique.** On $V = \operatorname{span}\{e^{-x} \cos x, e^{-x} \sin x\}$, write the matrix $D$ of differentiation in the basis $B = \{e^{-x} \cos x, e^{-x} \sin x\}$, and use $D^{-1}$ to find $\int e^{-x} \cos x\,dx$.

<details markdown="1">
<summary>Answer & Hint</summary>

We have $(e^{-x}\cos x)' = -e^{-x}\cos x - e^{-x}\sin x$ and $(e^{-x}\sin x)' = e^{-x}\cos x - e^{-x}\sin x$, so
$$
D = \begin{bmatrix} -1 & 1 \\ -1 & -1 \end{bmatrix}, \qquad D^{-1} = \frac{1}{2} \begin{bmatrix} -1 & -1 \\ 1 & -1 \end{bmatrix}.
$$
The coordinates of $e^{-x}\cos x$ are $(1, 0)$, so $D^{-1}(1, 0) = (-\tfrac{1}{2}, \tfrac{1}{2})$, giving $\int e^{-x}\cos x\,dx = \tfrac{1}{2} e^{-x}(\sin x - \cos x) + C$.

</details>

**Tier 3 — Analysis & Conceptual Connection.** Explain why the differentiation matrix $D$ on $P_n$ always satisfies $D^{n+1} = 0$ and is non-invertible, whereas on $\operatorname{span}\{\cos kx, \sin kx\}$ ($k \ne 0$) the differentiation matrix is invertible and satisfies $D^2 = -k^2 I_2$.

<details markdown="1">
<summary>Answer & Hint</summary>

On $P_n$, each differentiation drops the degree by at least $1$, so after $n + 1$ applications every polynomial of degree $\le n$ vanishes ($D^{n+1} = 0$); moreover, nonzero constants lie in $\operatorname{Nul} D$, so $D$ is not invertible. On $\operatorname{span}\{\cos kx, \sin kx\}$ ($k \ne 0$), no nonzero constant lies in the space, so $\operatorname{Nul} D = \{0\}$ and $D = \begin{bmatrix} 0 & k \\ -k & 0 \end{bmatrix}$ is invertible; direct multiplication gives $D^2 = -k^2 I_2$, corresponding to the differential equation $y'' + k^2 y = 0$.

</details>

**Tier 4 — Proof & Rigorous Reasoning.** Given $n + 1$ distinct nodes $x_0, x_1, \dots, x_n \in \mathbb{R}$ and arbitrary values $y_0, y_1, \dots, y_n \in \mathbb{R}$, prove that there exists a *unique* polynomial $p \in P_n$ such that $p(x_i) = y_i$ for all $i = 0, \dots, n$.

<details markdown="1">
<summary>Answer & Hint</summary>

By Definition 1, the Lagrange polynomials $\{L_0, \dots, L_n\}$ form a basis of $P_n$. The polynomial $p(x) = \sum_{i=0}^n y_i L_i(x) \in P_n$ satisfies $p(x_k) = \sum_{i=0}^n y_i L_i(x_k) = y_k$ for every $k$ (existence). If $q \in P_n$ also satisfies $q(x_k) = y_k$, then $p - q \in P_n$ has coordinate vector $(0, \dots, 0)$ in the Lagrange basis, so $p - q = 0$ by uniqueness of basis coordinates (uniqueness).

</details>

**Tier 5 — Exploration & Extension (Open-Ended).** For pairwise distinct real numbers $\lambda_1, \dots, \lambda_k$, prove that the exponential functions $\{e^{\lambda_1 x}, \dots, e^{\lambda_k x}\}$ are linearly independent in $F(\mathbb{R})$ (hint: use induction on $k$ with differentiation, or a Vandermonde determinant at $x = 0, 1, \dots, k - 1$). Deduce why the solution space of a homogeneous linear differential equation $y^{(k)} + a_{k-1} y^{(k-1)} + \dots + a_0 y = 0$ (when the characteristic equation has $k$ distinct real roots) is a $k$-dimensional vector space.

---

**Additional Practice.**

**Exercise 1 (basic).** Prove that $1, x, x^2$ are independent by plugging in three points.

<details>
<summary>Answer</summary>

At $0, 1, 2$ the matrix is the Vandermonde matrix $\begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 1 \\ 1 & 2 & 4 \end{bmatrix}$ with determinant $2 \ne 0$.

</details>

**Exercise 2 (basic).** Write the matrix of differentiation on $P_2$ with basis $\{1, x, x^2\}$ and find its rank.

<details>
<summary>Answer</summary>

$\begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{bmatrix}$, rank 2.

</details>

**Exercise 3 (applied).** Is $\{1, \cos^2 x, \sin^2 x\}$ independent?

<details>
<summary>Answer</summary>

No: $\cos^2 x + \sin^2 x - 1 = 0$ for all $x$.

</details>

**Exercise 4 (applied).** On the span of $\{e^{2x}, xe^{2x}\}$, write the matrix of $D$ and use its inverse to find $\int x e^{2x}\,dx$.

<details>
<summary>Answer</summary>

$D = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$, $D^{-1} = \tfrac14 \begin{bmatrix} 2 & -1 \\ 0 & 2 \end{bmatrix}$. Coordinates $(0, 1) \mapsto (-\tfrac14, \tfrac12)$: $\int x e^{2x}\,dx = \tfrac12 x e^{2x} - \tfrac14 e^{2x} + C$.

</details>

**Exercise 5 (programming).** With SymPy, write a function that takes a list of polynomials in $P_n$ and returns their coordinate matrix and rank. Try $\{1 + x, x + x^2, 1 - x^2\}$.

<details>
<summary>Answer</summary>

Use `Poly(p, x).all_coeffs()` (reversed) to get coordinates. This family is dependent: $(1 + x) - (x + x^2) = 1 - x^2$, rank 2.

</details>

### Chapter 5 Problem Set (10 Problems)

1. Is $W = \{(x, y, z) \in \mathbb{R}^3 : 2x - y + z = 0\}$ a subspace of $\mathbb{R}^3$? Find $\dim W$.
2. Is $\{(x, y) \in \mathbb{R}^2 : xy = 0\}$ a subspace?
3. Find bases for $C(A)$ and $N(A)$ where $A = \begin{pmatrix} 1 & 2 & 0 & 1 \\ 2 & 4 & 1 & 3 \end{pmatrix}$.
4. If $A$ is $5\times 8$ with rank $3$, find $\dim N(A)$ and $\dim N(A^T)$.
5. Find the coordinates of $v = (5, 7)$ in the basis $B = \{(1, 1), (1, -1)\}$.
6. Find the change-of-basis matrix from $B = \{(1, 1), (1, -1)\}$ to the standard basis $E$.
7. Test $\{1 + x, x + x^2, 1 + x^2\}$ for linear independence in $\mathcal{P}_2$.
8. Find a basis for $\{p \in \mathcal{P}_2 : p(1) = 0\}$.
9. Explain why the solution space of $y'' + y = 0$ has dimension $2$.
10. State and outline the proof of $\dim(U + W) = \dim U + \dim W - \dim(U \cap W)$.

<details markdown="1">
<summary>Answers & Hints (Chapter 5)</summary>

1. Yes; $\dim W = 2$.
2. No: $(1,0) + (0,1) = (1,1)$ fails $xy = 0$.
3. $C(A)$: $\{(1,2)^T, (0,1)^T\}$; $N(A)$: $\{(-2,1,0,0)^T, (-1,0,-1,1)^T\}$.
4. $5$ and $2$.
5. $(6, -1)^T$.
6. $\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$.
7. Linearly independent.
8. $\{x - 1, x^2 - 1\}$.
9. Spanned by linearly independent $\{\cos x, \sin x\}$.
10. Extend a basis of $U \cap W$ separately to $U$ and $W$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Functions are vectors; to prove independence, plug in $k$ points and check that $[f_j(x_i)]$ is invertible.
- The Lagrange basis has the values at the nodes as coordinates, yielding the unique interpolating polynomial at once.
- Differentiation has a matrix on $P_n$ (rank $n$, nilpotent with $D^{n+1} = 0$) and on spans of exponentials or trigonometric functions (invertible, giving antiderivatives directly).
</div>
