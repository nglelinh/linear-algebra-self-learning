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

- test whether a family of functions is independent by plugging in points;
- use the Lagrange basis to write an interpolating polynomial;
- write the matrix of differentiation on $P_n$ and on the span of a few exponential functions;
- use that matrix to compute derivatives and antiderivatives.

</div>

## A motivating example

Differentiation sends $p(x) = 2 - x + 4x^2 + x^3$ to $p'(x) = -1 + 8x + 3x^2$. In coordinates for the basis $\{1, x, x^2, x^3\}$: $(2, -1, 4, 1) \mapsto (-1, 8, 3, 0)$. Differentiation satisfies $(ap + bq)' = ap' + bq'$, just like matrix multiplication. So there is a $4 \times 4$ matrix $D$ with $D(2, -1, 4, 1) = (-1, 8, 3, 0)$, and a calculus problem becomes a matrix product.

## Independence of functions

In $F(\mathbb{R})$, the equation $c_1 f_1 + \dots + c_k f_k = 0$ means zero *at every* $x$. To prove independence it is enough to choose $k$ points $x_1, \dots, x_k$ for which the system $\sum_j c_j f_j(x_i) = 0$ has only the trivial solution.

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If there are points $x_1, \dots, x_k$ such that the $k \times k$ matrix $M = [f_j(x_i)]$ is invertible, then $f_1, \dots, f_k$ are linearly independent.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $\sum c_j f_j = 0$, then in particular at the points $x_i$ we get $Mc = 0$, so $c = 0$ since $M$ is invertible.
</div>

The converse fails for badly chosen points: $\sin x$ and $\sin 2x$ are independent, but at $x = 0$ and $x = \pi$ both vanish.

<div class="textbook-example" markdown="1">
**Example 1.** $e^x$ and $e^{2x}$ are independent: at $x = 0$ and $x = 1$, $M = \begin{bmatrix} 1 & 1 \\ e & e^2 \end{bmatrix}$ has $\det M = e^2 - e \ne 0$. Likewise $\{1, \cos x, \sin x\}$ is independent: at $x = 0, \pi/2, \pi$ the matrix is $\begin{bmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 1 & -1 & 0 \end{bmatrix}$, with determinant $2 \ne 0$.
</div>

## The Lagrange basis

<div class="textbook-example" markdown="1">
**Example 2.** For the three nodes $0, 1, 2$, set

$$
L_0 = \tfrac12 (x - 1)(x - 2), \qquad L_1 = -x(x - 2), \qquad L_2 = \tfrac12 x(x - 1) .
$$

Each $L_i$ equals 1 at node $i$ and 0 at the other two. By Theorem 1 (with $M = I$) the three polynomials are independent, hence a basis of $P_2$. The coordinates of $p$ in this basis are exactly $(p(0), p(1), p(2))$. For instance, the parabola through $(0, 1)$, $(1, 2)$, $(2, 5)$ is $L_0 + 2L_1 + 5L_2 = 1 + x^2$, matching Exercise 4 of Lesson 4.3, with no system to solve.
</div>

## The matrix of differentiation

<div class="textbook-example" markdown="1">
**Example 3.** On $P_3$ with basis $\{1, x, x^2, x^3\}$: $D(1) = 0$, $D(x) = 1$, $D(x^2) = 2x$, $D(x^3) = 3x^2$. Put the coordinates of the images in columns:

$$
D = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 3 \\ 0 & 0 & 0 & 0 \end{bmatrix} .
$$

Check: $D(2, -1, 4, 1) = (-1, 8, 3, 0)$. Properties of differentiation can be read from the matrix: $D$ has rank 3, its 1-dimensional null space is the constants (derivative 0); $D^4 = 0$, since differentiating a cubic four times gives 0; $D$ is not invertible, reflecting that antiderivatives are only determined up to a constant.
</div>

On the span of $\{e^x, xe^x\}$: $D(e^x) = e^x$, $D(xe^x) = e^x + xe^x$, so the matrix is $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, which is invertible. Its inverse $\begin{bmatrix} 1 & -1 \\ 0 & 1 \end{bmatrix}$ gives antiderivatives: the coordinates $(0, 1)$ of $xe^x$ go to $(-1, 1)$, i.e. $\int x e^x\,dx = xe^x - e^x + C$. No integration by parts needed.

## Application: Fourier series and signal approximation

The space of trigonometric polynomials $\operatorname{span}\{1, \cos x, \sin x, \dots, \cos Nx, \sin Nx\}$ has dimension $2N + 1$. Approximating a periodic signal (sound, a heartbeat) by an element of this space is the idea behind Fourier series: each signal is described by $2N + 1$ coordinates. On this space differentiation sends $\cos kx \mapsto -k \sin kx$ and $\sin kx \mapsto k \cos kx$, so its matrix consists of $2 \times 2$ blocks on the diagonal. Chapter 7 adds an inner product so that these coordinates can be computed by integrals.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter05/lagrange.html?lang=en" title="Interactive: the Lagrange basis of P₂" description="Drag p(0), p(1), p(2); see the interpolating polynomial and its coordinates in two bases." height="620px" %}

## Exercises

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

## Chapter 5 Problem Set (10 Problems)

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
- Functions are vectors; to prove independence, plug in points and check that $[f_j(x_i)]$ is invertible.
- The Lagrange basis has the values at the nodes as coordinates, giving the interpolating polynomial at once.
- Differentiation has a matrix on $P_n$ (rank $n$, nilpotent) and on spans of exponentials (invertible, giving antiderivatives).
</div>
