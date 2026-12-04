---
layout: post
title: "Eigenvalues and Eigenvectors"
chapter: '09'
order: 1
owner: Nguyen Le Linh
lang: en
categories:
- chapter09
lesson_type: required
excerpt: "An eigenvector is a direction a map keeps, and the eigenvalue is the stretch factor along it: Av = λv."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- state the definition $Av = \lambda v$ and check whether a given vector is an eigenvector;
- find eigenvalues and eigenvectors of geometric transformations (projections, reflections, rotations, scalings) by geometry, without computation;
- recognize that $\lambda$ is an eigenvalue exactly when $A - \lambda I$ is singular.

</div>

## A motivating example

Let $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ act on vectors in the plane. Most vectors get turned: $Ae_1 = (2, 1)$ is not parallel to $e_1 = (1, 0)$. But two directions are special:

$$
A\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \end{bmatrix} = 3\begin{bmatrix} 1 \\ 1 \end{bmatrix}, \qquad A\begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} 1 \\ -1 \end{bmatrix} = 1 \cdot \begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

On the diagonal $y = x$, $A$ just stretches by 3; on the line $y = -x$, $A$ does nothing. Knowing these two directions is knowing all of $A$: every vector is a combination $c_1(1,1) + c_2(1,-1)$, and $A$ sends it to $3c_1(1,1) + c_2(1,-1)$. This chapter is about finding such directions.

## Definition

<div class="textbook-definition" markdown="1">
**Definition 1 (Eigenvalue, eigenvector).** Let $A$ be a square $n \times n$ matrix. A number $\lambda$ is an *eigenvalue* of $A$ if there is a vector $v \ne 0$ with

$$
Av = \lambda v.
$$

Then $v$ is an *eigenvector* for $\lambda$. The same definition works for a linear map $T : V \to V$.
</div>

The condition $v \ne 0$ is essential: $A0 = \lambda 0$ holds for every $\lambda$. But $\lambda = 0$ is allowed: $Av = 0v = 0$ with $v \ne 0$ means $v \in \operatorname{Null} A$.

If $v$ is an eigenvector, so is every $cv$ ($c \ne 0$), with the same $\lambda$: an eigenvector is really a *direction* (a line through the origin), not one vector.

<div class="textbook-theorem" markdown="1">
**Theorem 1.** $\lambda$ is an eigenvalue of $A$ if and only if $A - \lambda I$ is singular, if and only if $\det(A - \lambda I) = 0$. The eigenvectors for $\lambda$ are the nonzero vectors of $\operatorname{Null}(A - \lambda I)$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $Av = \lambda v \iff (A - \lambda I)v = 0$. Such a $v \ne 0$ exists exactly when $\operatorname{Null}(A - \lambda I) \ne \{0\}$, exactly when $A - \lambda I$ is not invertible, exactly when its determinant is $0$ (Chapter 04).
</div>

## Eigenvalues of geometric transformations

<div class="textbook-example" markdown="1">
**Example 1.**

- *Projection* $P$ onto a line $L$ in $\mathbb{R}^2$: vectors on $L$ stay put ($\lambda = 1$); vectors perpendicular to $L$ go to $0$ ($\lambda = 0$).
- *Reflection* across $L$: vectors on $L$ stay put ($\lambda = 1$); vectors perpendicular to $L$ flip ($\lambda = -1$).
- *Scaling* $\begin{bmatrix} 3 & 0 \\ 0 & 1/2 \end{bmatrix}$: $e_1$ with $\lambda = 3$, $e_2$ with $\lambda = \tfrac{1}{2}$.
- *Rotation* by $90^\circ$: every nonzero vector is turned, so there are no real eigenvalues (there will be complex ones, $\pm i$, Lesson 09-05).
- *Shear* $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$: only the $x$-axis is kept ($\lambda = 1$); every other direction is tilted.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2.** The eigenvalues of a triangular matrix (upper or lower) are its diagonal entries.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $A - \lambda I$ is triangular too, with diagonal $a_{ii} - \lambda$. The determinant of a triangular matrix is the product of its diagonal, so $\det(A - \lambda I) = \prod_i (a_{ii} - \lambda)$, which is $0$ exactly when $\lambda$ equals some $a_{ii}$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3.** Eigenvectors $v_1, \dots, v_k$ for *distinct* eigenvalues $\lambda_1, \dots, \lambda_k$ are linearly independent.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Suppose not, and let $j$ be the smallest index such that $v_j$ is a combination of the (independent) $v_1, \dots, v_{j-1}$: $v_j = \sum_{i<j} c_i v_i$. Multiply by $A$: $\lambda_j v_j = \sum_{i<j} c_i \lambda_i v_i$. Subtract $\lambda_j$ times the first identity: $0 = \sum_{i<j} c_i(\lambda_i - \lambda_j)v_i$. Since $v_1, \dots, v_{j-1}$ are independent and $\lambda_i \ne \lambda_j$, every $c_i = 0$, so $v_j = 0$, a contradiction.
</div>

## Application: PageRank

Google ranks web pages by viewing the web as a matrix $M$: the entry $m_{ij}$ is the probability that a surfer goes from page $j$ to page $i$. The "importance" vector $r$ of the pages satisfies $Mr = r$: it is an eigenvector for the eigenvalue $1$. The matrix has billions of rows, but only one eigenvector is needed, found by power iteration (Lesson 09-06). Chapter 13 gives the details.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=eig&lang=en" title="Interactive: eigenvalues and eigenvectors" description="Drag x around the unit circle: when Ax lines up with x, x is an eigenvector." height="660px" %}

### Short video: Which directions don't turn?

{% include reel.html src="eigen-directions.mp4" caption="24 unit vectors under A = [2 1; 1 2]: most of them turn, only the directions (1; 1) and (1; −1) keep their direction, stretched by 3 and by 1. Eigenvalues from det(A − λ I) = λ² − 4λ + 3 = 0. A shear has only one eigendirection; a 60° rotation has no real eigendirection. Silent version; on-screen text in Vietnamese." %}

## Exercises

**Exercise 1.** Check that $(1, 2)$ and $(1, -1)$ are eigenvectors of $A = \begin{bmatrix} 1 & 2 \\ 4 & 3 \end{bmatrix}$ and find their eigenvalues. Is $(1, 0)$ an eigenvector?

<details>
<summary>Answer</summary>

$A(1,2) = (5, 10) = 5(1, 2)$ and $A(1,-1) = (-1, 1) = -1 \cdot (1, -1)$: eigenvalues $5$ and $-1$. $A(1,0) = (1, 4)$ is not parallel to $(1, 0)$, so no.

</details>

**Exercise 2.** Without computing, find the eigenvalues and eigenvectors of the reflection across the plane $z = 0$ in $\mathbb{R}^3$.

<details>
<summary>Answer</summary>

Every vector in the plane $z = 0$ stays put: $\lambda = 1$ with eigenspace $\operatorname{span}\{e_1, e_2\}$. The $z$-axis flips: $\lambda = -1$ with eigenvector $e_3$.

</details>

**Exercise 3.** Prove: if $Av = \lambda v$ then $A^2v = \lambda^2v$, and if $A$ is invertible then $A^{-1}v = \lambda^{-1}v$.

<details>
<summary>Answer</summary>

$A^2v = A(\lambda v) = \lambda Av = \lambda^2 v$. If $A$ is invertible then $\lambda \ne 0$ (otherwise $Av = 0$ with $v \ne 0$); multiplying $Av = \lambda v$ by $\lambda^{-1}A^{-1}$ gives $\lambda^{-1}v = A^{-1}v$.

</details>

**Exercise 4.** Prove that $A$ and $A^T$ have the same eigenvalues.

<details>
<summary>Answer</summary>

$\det(A^T - \lambda I) = \det((A - \lambda I)^T) = \det(A - \lambda I)$. (The eigenvectors are generally different.)

</details>

**Exercise 5 (advanced).** On the space of infinitely differentiable functions, find all "eigenvectors" of the derivative $D(f) = f'$.

<details>
<summary>Answer</summary>

$f' = \lambda f$ has solutions $f(x) = ce^{\lambda x}$. Every number $\lambda$ is an eigenvalue, with eigenvector $e^{\lambda x}$. This is why exponentials appear when solving linear differential equations (Lesson 09-07).

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $Av = \lambda v$, $v \ne 0$: $v$ is a direction that is kept, $\lambda$ the stretch factor (possibly negative or $0$).
- $\lambda$ is an eigenvalue $\iff$ $\det(A - \lambda I) = 0$; eigenvectors are the nonzero vectors of $\operatorname{Null}(A - \lambda I)$.
- Triangular matrices: eigenvalues on the diagonal. Projection: $1, 0$; reflection: $1, -1$; rotation: no real eigenvalues.
- Eigenvectors for distinct eigenvalues are linearly independent.
</div>
