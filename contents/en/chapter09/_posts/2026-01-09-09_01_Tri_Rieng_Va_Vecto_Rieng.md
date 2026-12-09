---
layout: post
title: "Eigenvalues and Eigenvectors"
chapter: '09'
order: 1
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

## 1. Opening Problem

Let $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ act on vectors in the plane $\mathbb{R}^2$. Most vectors get turned away from their original direction: $Ae_1 = (2, 1)$ is not parallel to $e_1 = (1, 0)$. Yet two directions are special:

$$
A\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \end{bmatrix} = 3\begin{bmatrix} 1 \\ 1 \end{bmatrix}, \qquad A\begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} 1 \\ -1 \end{bmatrix} = 1 \cdot \begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

**Question:** Why are the directions $(1, 1)$ and $(1, -1)$ so special, and how does knowing these two unrotated directions let us understand the action of $A$ on *every* vector in the plane?

On the diagonal $y = x$, $A$ just stretches by $3$; on the line $y = -x$, $A$ leaves vectors untouched. Knowing these two directions is knowing all of $A$: every vector $x \in \mathbb{R}^2$ is a combination $c_1(1, 1) + c_2(1, -1)$, and $A$ sends it to $3c_1(1, 1) + c_2(1, -1)$ without multiplying matrices step by step. This chapter is about finding and using such invariant directions.

## 2. Intuition and Exploration

### Directions that do not turn under a matrix

When a matrix $A$ transforms space, a typical vector $x$ both **rotates** and **changes length**. A nonzero vector is an *eigenvector* if $Ax$ still lies on the exact same line through the origin as $x$: the transformation does not turn that direction, it only scales it by a scalar $\lambda$:

- $\lambda > 1$: stretches along the same direction;
- $0 < \lambda < 1$: shrinks along the same direction;
- $\lambda < 0$: flips to the opposite direction and scales by $|\lambda|$;
- $\lambda = 0$: collapses the vector to the origin (it lies in $\operatorname{Null} A$).

### Interactive: Visualizing eigenvalues and eigenvectors

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=eig&lang=en" title="Interactive: eigenvalues and eigenvectors" description="Drag x around the unit circle: when Ax lines up with x, x is an eigenvector." height="660px" %}

### Short video: Which directions don't turn?

{% include reel.html src="eigen-directions.mp4" caption="24 unit vectors under A = [2 1; 1 2]: most of them turn, only the directions (1; 1) and (1; −1) keep their direction, stretched by 3 and by 1. Eigenvalues from det(A − λ I) = λ² − 4λ + 3 = 0. A shear has only one eigendirection; a 60° rotation has no real eigendirection. Silent version; on-screen text in Vietnamese." %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Eigenvalue, eigenvector).** Let $A$ be a square $n \times n$ matrix. A number $\lambda$ is an *eigenvalue* of $A$ if there is a vector $v \ne 0$ with

$$
Av = \lambda v.
$$

Then $v$ is an *eigenvector* for $\lambda$. The same definition works for a linear map $T : V \to V$.
</div>

The condition $v \ne 0$ is essential: $A0 = \lambda 0$ holds for every $\lambda$. But $\lambda = 0$ is allowed: $Av = 0v = 0$ with $v \ne 0$ means $v \in \operatorname{Null} A$.

If $v$ is an eigenvector, so is every $cv$ ($c \ne 0$), with the same $\lambda$: an eigenvector is really a *direction* (a line through the origin), not a single vector.

<div class="textbook-theorem" markdown="1">
**Theorem 1.** $\lambda$ is an eigenvalue of $A$ if and only if $A - \lambda I$ is singular, if and only if $\det(A - \lambda I) = 0$. The eigenvectors for $\lambda$ are the nonzero vectors of $\operatorname{Null}(A - \lambda I)$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $Av = \lambda v \iff (A - \lambda I)v = 0$. Such a $v \ne 0$ exists exactly when $\operatorname{Null}(A - \lambda I) \ne \{0\}$, exactly when $A - \lambda I$ is not invertible, exactly when its determinant is $0$ (Chapter 04).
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

<div class="content-box insight-box textbook-block" markdown="1">
**Remark.** Theorem 3 implies that an $n \times n$ matrix can have at most $n$ distinct eigenvalues, since $\mathbb{R}^n$ cannot contain more than $n$ linearly independent vectors.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Eigenvalues of geometric transformations).**

- *Projection* $P$ onto a line $L$ in $\mathbb{R}^2$: vectors on $L$ stay put ($\lambda = 1$); vectors perpendicular to $L$ go to $0$ ($\lambda = 0$).
- *Reflection* across $L$: vectors on $L$ stay put ($\lambda = 1$); vectors perpendicular to $L$ flip ($\lambda = -1$).
- *Scaling* $\begin{bmatrix} 3 & 0 \\ 0 & 1/2 \end{bmatrix}$: $e_1$ with $\lambda = 3$, $e_2$ with $\lambda = \tfrac{1}{2}$.
- *Rotation* by $90^\circ$: every nonzero vector is turned, so there are no real eigenvalues (there will be complex ones, $\pm i$, Lesson 09-05).
- *Shear* $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$: only the $x$-axis is kept ($\lambda = 1$); every other direction is tilted.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Reading eigenvalues of a triangular matrix and checking a vector).** Consider the upper triangular matrix

$$
U = \begin{bmatrix} 4 & -2 & 5 \\ 0 & -1 & 3 \\ 0 & 0 & 2 \end{bmatrix}.
$$

By Theorem 2, the eigenvalues of $U$ are $4, -1, 2$. To check whether $v = (2, 5, 0)$ is an eigenvector of $U$, compute

$$
Uv = \begin{bmatrix} 4(2) - 2(5) + 5(0) \\ -1(5) + 3(0) \\ 0 \end{bmatrix} = \begin{bmatrix} -2 \\ -5 \\ 0 \end{bmatrix} = (-1)\begin{bmatrix} 2 \\ 5 \\ 0 \end{bmatrix},
$$

so $v$ is an eigenvector with eigenvalue $\lambda = -1$.
</div>

## 5. Applications

**Google PageRank.** Google ranks web pages by viewing the web as a matrix $M$: the entry $m_{ij}$ is the probability that a surfer goes from page $j$ to page $i$. The "importance" vector $r$ of the pages satisfies $Mr = r$: it is an eigenvector for the eigenvalue $1$. The matrix has billions of rows, but only one eigenvector is needed, found by power iteration (Lesson 09-06). Chapter 13 gives the details.

**Mechanical vibrations and normal modes.** In structural and mechanical engineering, the eigenvectors of the stiffness matrix describe *normal modes* of vibration—shapes in which the entire structure oscillates harmonically at the same frequency without phase distortion—while the eigenvalues give the squared natural frequencies, which engineers compute to prevent destructive resonance.

## 6. Exercises and Extensions

### Tier 1: Computational

1. Check which of the vectors $u = (1, 1)$, $v = (2, -1)$, $w = (-3, 2)$ is an eigenvector of $A = \begin{bmatrix} 4 & 2 \\ 1 & 3 \end{bmatrix}$, and find the corresponding eigenvalue.
2. Find all eigenvalues of the lower triangular matrix $L = \begin{bmatrix} -3 & 0 & 0 \\ 7 & 5 & 0 \\ 1 & -4 & 2 \end{bmatrix}$ and determine an eigenvector for $\lambda = 2$.

<details markdown="1">
<summary>Answers & Hints (Tier 1)</summary>

1. $Au = (6, 4)$ is not parallel to $(1, 1)$, so $u$ is not an eigenvector. $Av = (6, -1)$ is not parallel to $(2, -1)$, so $v$ is not an eigenvector. $Aw = (-6, 4) = 2(-3, 2)$, so $w$ is an eigenvector with $\lambda = 2$.
2. By Theorem 2, the eigenvalues are $-3, 5, 2$. For $\lambda = 2$, solving $(L - 2I)x = 0$: the third row is $0 = 0$, so choose $x_3 = 1$; back-substitution gives $-5x_1 = 0 \implies x_1 = 0$ and $3x_2 = 0 \implies x_2 = 0$, yielding the eigenvector $e_3 = (0, 0, 1)$.

</details>

### Tier 2: Conceptual

3. Why does Definition 1 require $v \ne 0$, while allowing $\lambda = 0$?
4. A linear transformation $T : \mathbb{R}^2 \to \mathbb{R}^2$ reflects every vector across the line $y = x$. Without writing down a matrix, state two linearly independent eigendirections and their corresponding eigenvalues.

<details markdown="1">
<summary>Answers & Hints (Tier 2)</summary>

3. Allowing $v = 0$ would make $A \cdot 0 = \lambda \cdot 0$ true for every $\lambda$, making the definition useless for distinguishing matrices. In contrast, $\lambda = 0$ has a clear geometric meaning: there is a nonzero vector $v$ collapsed to $0$ ($Av = 0$), meaning $A$ is singular.
4. Vectors along the reflection axis $y = x$ stay fixed: $v_1 = (1, 1)$ has $\lambda_1 = 1$. Vectors along the perpendicular line $y = -x$ flip sign: $v_2 = (1, -1)$ has $\lambda_2 = -1$.

</details>

### Tier 3: Analytical & Proofs

5. Prove that if $\lambda$ is an eigenvalue of $A$ and $A$ is nilpotent of index $k$ (meaning $A^k = 0$), then necessarily $\lambda = 0$.
6. Let $A$ be an $n \times n$ matrix whose row sums all equal $s$. Prove that $s$ is an eigenvalue of $A$ and find a corresponding eigenvector.

<details markdown="1">
<summary>Answers & Hints (Tier 3)</summary>

5. Suppose $Av = \lambda v$ with $v \ne 0$. Applying $A$ repeatedly $k$ times gives $A^k v = \lambda^k v$. Since $A^k = 0$, we have $\lambda^k v = 0$. Because $v \ne 0$, $\lambda^k = 0$, hence $\lambda = 0$.
6. Consider the all-ones vector $\mathbf{1} = (1, 1, \dots, 1)^T \ne 0$. The $i$-th entry of $A\mathbf{1}$ is $\sum_{j=1}^n a_{ij} = s$, so $A\mathbf{1} = s\mathbf{1}$. Thus $s$ is an eigenvalue with eigenvector $\mathbf{1}$.

</details>

### Tier 4: Comparative & Critical Thinking

7. A student claims: *"If $v_1$ is an eigenvector of $A$ for $\lambda_1 = 2$ and $v_2$ is an eigenvector of $A$ for $\lambda_2 = 3$, then $v_1 + v_2$ is also an eigenvector of $A$ with eigenvalue $2 + 3 = 5$."* Is this claim true or false? Prove your answer or give a counterexample.

<details markdown="1">
<summary>Answers & Hints (Tier 4)</summary>

The claim is **false**. We have $A(v_1 + v_2) = Av_1 + Av_2 = 2v_1 + 3v_2$. If $v_1 + v_2$ were an eigenvector for some eigenvalue $\mu$, then $2v_1 + 3v_2 = \mu(v_1 + v_2) \implies (2 - \mu)v_1 + (3 - \mu)v_2 = 0$. By Theorem 3, $v_1$ and $v_2$ are linearly independent (since $2 \ne 3$), forcing $2 - \mu = 0$ and $3 - \mu = 0$, which is impossible. The sum of two eigenvectors is an eigenvector only when they share the **same** eigenvalue.

</details>

### Tier 5: Exploratory

8. Consider the matrix $A = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ and a rotation $R_\theta = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$ with $\theta \in (0, \pi)$. Investigate whether the product $R_\theta A$ is always a reflection, and whether it always has two real eigenvalues $\pm 1$ regardless of $\theta$.

**Additional Practice.**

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

**Exercise 6.** Check which of the vectors $(1, 1, 1)$, $(1, 0, 1)$, and $(2, 1, 0)$ are eigenvectors of $A = \begin{bmatrix} 3 & -2 & 0 \\ 0 & 1 & 0 \\ 1 & -2 & 2 \end{bmatrix}$, and find the corresponding eigenvalues.

<details markdown="1">
<summary>Answer</summary>

- $A(1, 1, 1) = (1, 1, 1) = 1 \cdot (1, 1, 1)$: eigenvector with $\lambda = 1$.
- $A(1, 0, 1) = (3, 0, 3) = 3 \cdot (1, 0, 1)$: eigenvector with $\lambda = 3$.
- $A(2, 1, 0) = (4, 1, 0)$ is not parallel to $(2, 1, 0)$, so it is not an eigenvector.

</details>

**Exercise 7.** Without computing determinants, find all eigenvalues and corresponding eigenspaces of the orthogonal projection $P$ onto the line $y = 2x$ in $\mathbb{R}^2$.

<details markdown="1">
<summary>Answer</summary>

Every vector on the line $y = 2x$ stays fixed: $\lambda = 1$ with eigenspace $\operatorname{span}\{(1, 2)\}$. Every vector perpendicular to the line projects to $0$: $\lambda = 0$ with eigenspace $\operatorname{span}\{(2, -1)\}$.

</details>

**Exercise 8.** Prove that if $v$ is an eigenvector of $A$ with eigenvalue $\lambda$, then for any polynomial $p(t) = c_0 + c_1 t + \dots + c_m t^m$, $v$ is also an eigenvector of $p(A)$ with eigenvalue $p(\lambda)$.

<details markdown="1">
<summary>Answer</summary>

By induction, $A^k v = \lambda^k v$ for all $k \ge 0$ (with $A^0 = I$). Hence
$$p(A)v = (c_0 I + c_1 A + \dots + c_m A^m)v = c_0 v + c_1 \lambda v + \dots + c_m \lambda^m v = p(\lambda)v.$$
Since $v \ne 0$, $v$ is an eigenvector of $p(A)$ with eigenvalue $p(\lambda)$.

</details>

**Exercise 9.** Prove that if a matrix $A$ has a zero row or a zero column, then $\lambda = 0$ is an eigenvalue of $A$. Give an example of a $2 \times 2$ matrix with no zero entries that still has $\lambda = 0$ as an eigenvalue.

<details markdown="1">
<summary>Answer</summary>

If $A$ has a zero row or column, then $\det(A) = 0$, so $A$ is singular and there exists $v \ne 0$ with $Av = 0 = 0 \cdot v$. For example, $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ has no zero entries, yet $A(2, -1) = (0, 0)$, so $\lambda = 0$ is an eigenvalue.

</details>

**Exercise 10.** Give a direct proof (without general induction) that two eigenvectors $v_1, v_2$ corresponding to distinct eigenvalues $\lambda_1 \ne \lambda_2$ are linearly independent.

<details markdown="1">
<summary>Answer</summary>

Suppose $c_1 v_1 + c_2 v_2 = 0$. Multiply by $A$: $c_1 \lambda_1 v_1 + c_2 \lambda_2 v_2 = 0$. Multiply the first equation by $\lambda_2$ and subtract: $c_1(\lambda_1 - \lambda_2)v_1 = 0$. Since $\lambda_1 \ne \lambda_2$ and $v_1 \ne 0$, we get $c_1 = 0$, and then $c_2 v_2 = 0 \implies c_2 = 0$.

</details>

**Exercise 11 (advanced).** On the space $\mathcal{P}_2$ of polynomials of degree $\le 2$, consider the linear operator $T(p)(x) = x p'(x)$. Find all eigenvalues and corresponding eigenpolynomials of $T$.

<details markdown="1">
<summary>Answer</summary>

For $p(x) = a_0 + a_1 x + a_2 x^2$, $T(p)(x) = a_1 x + 2a_2 x^2$. Solving $T(p) = \lambda p$:
- $\lambda = 0$: $a_1 = a_2 = 0$, eigenpolynomials $\operatorname{span}\{1\}$.
- $\lambda = 1$: $a_0 = a_2 = 0$, eigenpolynomials $\operatorname{span}\{x\}$.
- $\lambda = 2$: $a_0 = a_1 = 0$, eigenpolynomials $\operatorname{span}\{x^2\}$.
(There are no other eigenvalues since $\dim \mathcal{P}_2 = 3$.)

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $Av = \lambda v$, $v \ne 0$: $v$ is a direction that is kept, $\lambda$ the stretch factor (possibly negative or $0$).
- $\lambda$ is an eigenvalue $\iff$ $\det(A - \lambda I) = 0$; eigenvectors are the nonzero vectors of $\operatorname{Null}(A - \lambda I)$.
- Triangular matrices: eigenvalues on the diagonal. Projection: $1, 0$; reflection: $1, -1$; rotation: no real eigenvalues.
- Eigenvectors for distinct eigenvalues are linearly independent.
</div>
