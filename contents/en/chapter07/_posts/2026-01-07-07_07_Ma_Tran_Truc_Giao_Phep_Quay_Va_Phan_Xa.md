---
layout: post
title: "Orthogonal Matrices, Rotations and Reflections"
chapter: '07'
order: 7
lang: en
categories:
- chapter07
lesson_type: required
excerpt: "Orthogonal matrices QᵀQ = I preserve lengths and angles; rotations have determinant 1, Householder reflections determinant −1."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- recognize an orthogonal matrix by $Q^T Q = I$ and use $Q^{-1} = Q^T$;
- prove that orthogonal matrices preserve inner products, lengths, and angles, and have determinant $\pm 1$;
- construct rotation matrices $R_\theta$ in $\mathbb{R}^2$ and Householder reflections $H = I - 2uu^T$.

</div>

## 1. Opening Problem

A camera in a 3D game orbits a character. Every frame, the coordinates of every point are multiplied by a rotation matrix. After thousands of frames the character must keep its exact size and shape: no shrinking, no stretching, no distortion.

**Question:** What algebraic condition guarantees that a square matrix $Q$ produces zero distortion, and how are the two fundamental orthogonal transformations—rotations and reflections—constructed?

## 2. Intuition and Exploration

For a linear transformation $x \mapsto Qx$ to preserve shapes without distortion, it must preserve all lengths ($\lVert Qx \rVert = \lVert x \rVert$) and all angles between vectors. This happens if and only if the columns of $Q$ form an **orthonormal** basis of $\mathbb{R}^n$—that is, $Q^T Q = I$. Remarkably, the inverse of $Q$ is simply its transpose $Q^T$, with no Gaussian elimination required!

Geometrically, the condition $1 = \det(Q^T Q) = (\det Q)^2$ forces $\det Q = \pm 1$, splitting orthogonal matrices into two families:
- $\det Q = +1$ (orientation-preserving): these are **rotations** (about the origin in $\mathbb{R}^2$, or about an axis in $\mathbb{R}^3$).
- $\det Q = -1$ (orientation-reversing): the prototype is a **Householder reflection** $H = I - 2uu^T$, which acts like a mirror across the hyperplane $u^\perp$, keeping the component in the mirror fixed and flipping the sign of the component perpendicular to it.

### Interactive Exploration

{% include interactive-frame.html path="interactives/chapter07/quay_phan_xa.html?lang=en" title="Interactive: rotations and Householder reflections" description="Drag x and u: lengths and dot products are preserved; the Householder button sends x to (‖x‖, 0)." height="640px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Orthogonal matrix).** A square $n \times n$ matrix $Q$ is *orthogonal* if $Q^T Q = I$, i.e. the columns of $Q$ form an orthonormal basis of $\mathbb{R}^n$.
</div>

Note the naming: an *orthogonal* matrix has *orthonormal* columns. Since $Q$ is square, $Q^TQ = I$ implies $Q^{-1} = Q^T$, so also $QQ^T = I$: the *rows* of $Q$ are orthonormal too.

<div class="textbook-theorem" markdown="1">
**Theorem 1.** For a square matrix $Q$ the following are equivalent:

1. $Q$ is orthogonal;
2. $\langle Qx, Qy \rangle = \langle x, y \rangle$ for all $x, y$ (inner products preserved);
3. $\lVert Qx \rVert = \lVert x \rVert$ for all $x$ (lengths preserved).

Then $Q$ also preserves angles and distances, and $\det Q = \pm 1$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1)⇒(2): $(Qx)^T(Qy) = x^T Q^T Q y = x^T y$. (2)⇒(3): take $y = x$. (3)⇒(1): by Lesson 07-01 the inner product is recovered from the norm via the polarization identity $\langle u, v \rangle = \tfrac14(\lVert u + v \rVert^2 - \lVert u - v \rVert^2)$, so preserving norms implies preserving inner products; applying this to $x = e_i$, $y = e_j$ gives $q_i^T q_j = \delta_{ij}$, i.e. $Q^TQ = I$. Angles and distances are defined through inner products and norms, so they are preserved. Finally $1 = \det(Q^TQ) = (\det Q)^2$, so $\det Q = \pm 1$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2.** The product of two orthogonal matrices is orthogonal; the inverse of an orthogonal matrix is orthogonal.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $(Q_1Q_2)^T(Q_1Q_2) = Q_2^T Q_1^T Q_1 Q_2 = Q_2^T Q_2 = I$, and $(Q^{-1})^T Q^{-1} = (Q^T)^T Q^T = QQ^T = I$.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Householder reflection).** Let $u \in \mathbb{R}^n$ be a unit vector ($\lVert u \rVert = 1$). The matrix

$$
H = I - 2uu^T
$$

is the *Householder reflection* across the hyperplane $u^\perp$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3.** $H = I - 2uu^T$ is symmetric and orthogonal, $H^2 = I$, $Hu = -u$, $Hx = x$ for every $x \perp u$, and $\det H = -1$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $H^T = I - 2(uu^T)^T = H$. $H^2 = I - 4uu^T + 4u(u^Tu)u^T = I$ since $u^Tu = 1$; symmetry and $H^2 = I$ give $H^TH = I$. $Hu = u - 2u(u^Tu) = -u$, and if $u^Tx = 0$ then $Hx = x$. In a basis consisting of $u$ and $n - 1$ vectors of $u^\perp$, $H$ is diagonal with entries $-1, 1, \dots, 1$, so $\det H = -1$.
</div>

Geometric meaning: $x = (x - \operatorname{proj}_u x) + \operatorname{proj}_u x$, and $H$ keeps the first part and flips the sign of the second. It is a mirror across the hyperplane perpendicular to $u$.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (rotations of $\mathbb{R}^2$).** The rotation by angle $\theta$ is

$$
R_\theta = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}.
$$

Its columns have length $1$ and are perpendicular, so $R_\theta$ is orthogonal, $\det R_\theta = \cos^2\theta + \sin^2\theta = 1$, and $R_\theta^{-1} = R_\theta^T = R_{-\theta}$: rotate back by $\theta$. Also $R_\alpha R_\beta = R_{\alpha + \beta}$, matching multiplication of complex numbers (Lesson 00-02). Every $2 \times 2$ orthogonal matrix with determinant $1$ is a rotation $R_\theta$; in $\mathbb{R}^3$, every orthogonal matrix with determinant $1$ is a rotation about an axis (Euler's theorem, proved in Chapter 09).
</div>

<div class="textbook-example" markdown="1">
**Example 2 (sending a vector to an axis via Householder).** Find the reflection that sends $x = (3, 4)$ to $(5, 0)$ (same length $5$). A reflection sends $x$ to $y$ when $u$ points along $w = x - y = (-2, 4)$. With $w^Tw = 20$:

$$
H = I - \frac{2ww^T}{w^Tw} = I - \frac{1}{10}\begin{bmatrix} 4 & -8 \\ -8 & 16 \end{bmatrix} = \begin{bmatrix} 3/5 & 4/5 \\ 4/5 & -3/5 \end{bmatrix}.
$$

Check: $Hx = (\tfrac{9 + 16}{5}, \tfrac{12 - 12}{5}) = (5, 0)$, and $\det H = -\tfrac{9}{25} - \tfrac{16}{25} = -1$. This is the core idea behind *Householder QR*: one reflection sends the first column of $A$ to $(r_{11}, 0, \dots, 0)$, then repeat on the submatrix.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (permutation matrices).** A permutation matrix $P$ (exactly one $1$ in each row and column) is orthogonal: its columns are the vectors $e_i$ in a different order. For example $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ is the reflection across the line $y = x$, with determinant $-1$.
</div>

## 5. Applications

If $x$ carries an error $\delta x$, then $Q(x + \delta x) = Qx + Q\,\delta x$ and $\lVert Q\,\delta x \rVert = \lVert \delta x \rVert$: multiplying by an orthogonal matrix never amplifies errors. A general matrix, by contrast, can amplify errors by its condition number (Chapter 11). So modern numerical algorithms (Householder QR in `numpy.linalg.qr`, the QR eigenvalue algorithm, the SVD) are built from rotations and reflections. In computer graphics and robotics (Chapter 12), rotation matrices are periodically re-orthonormalized to prevent rounding errors from piling up over thousands of frames, just like the camera in the opening problem.

## 6. Exercises and Extensions

**Tier 1 (Concept Check).** Let $Q = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$. Check whether $Q$ is orthogonal, find $Q^{-1}$ and $\det Q$, and state whether $Q$ is a rotation or a reflection.

<details markdown="1">
<summary>Answer</summary>

$Q^T Q = \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} = I_2$, so $Q$ is orthogonal and $Q^{-1} = Q^T = Q$. Also $\det Q = -\frac{1}{2} - \frac{1}{2} = -1$, so $Q$ is a reflection (across the line at angle $22.5^\circ$ to the $x$-axis).

</details>

**Tier 2 (Core Computation).** Write the rotation matrix $R_{\pi/3}$ in $\mathbb{R}^2$ (counterclockwise by $60^\circ$) and find the image of $x = (2, 0)$. Then write the Householder reflection matrix $H$ across the line $x_2 = 2x_1$ in $\mathbb{R}^2$.

<details markdown="1">
<summary>Answer</summary>

$R_{\pi/3} = \begin{bmatrix} 1/2 & -\sqrt{3}/2 \\ \sqrt{3}/2 & 1/2 \end{bmatrix}$, and $R_{\pi/3}(2, 0)^T = (1, \sqrt{3})^T$.
The line $x_2 = 2x_1$ has normal vector $w = (-2, 1)$ (so the line is the mirror $w^\perp$). With $w^T w = 5$: $H = I - \frac{2}{5}\begin{bmatrix} 4 & -2 \\ -2 & 1 \end{bmatrix} = \frac{1}{5}\begin{bmatrix} -3 & 4 \\ 4 & 3 \end{bmatrix}$.

</details>

**Tier 3 (Application & Synthesis).** Construct a Householder reflection $H = I - 2\frac{ww^T}{w^T w}$ that maps $x = (2, -1, 2)^T$ to $(3, 0, 0)^T$ (same length $3$). Verify that $Hx = (3, 0, 0)^T$.

<details markdown="1">
<summary>Answer</summary>

Choose $w = x - (3, 0, 0)^T = (-1, -1, 2)^T$, which has $w^T w = 1 + 1 + 4 = 6$. Then

$$
H = I - \frac{1}{3}\begin{bmatrix} 1 & 1 & -2 \\ 1 & 1 & -2 \\ -2 & -2 & 4 \end{bmatrix} = \frac{1}{3}\begin{bmatrix} 2 & -1 & 2 \\ -1 & 2 & 2 \\ 2 & 2 & -1 \end{bmatrix}.
$$

Check: $Hx = \frac{1}{3}(4 + 1 + 4,\ -2 - 2 + 4,\ 4 - 2 - 2)^T = (3, 0, 0)^T$.

</details>

**Tier 4 (Proof & Critical Thinking).** Prove that if $Q$ is an orthogonal matrix and $P$ is the orthogonal projection matrix onto a subspace $W \subseteq \mathbb{R}^n$, then $Q P Q^T$ is the orthogonal projection matrix onto the subspace $Q(W) = \{Qw : w \in W\}$.

<details markdown="1">
<summary>Answer</summary>

Let $P' = Q P Q^T$. Then $(P')^T = Q P^T Q^T = Q P Q^T = P'$ (symmetric) and $(P')^2 = Q P Q^T Q P Q^T = Q P^2 Q^T = Q P Q^T = P'$, so $P'$ is an orthogonal projection matrix. For any $x \in \mathbb{R}^n$, $P'x = Q(P(Q^T x)) \in Q(W)$ since $P(Q^T x) \in W$. Conversely, for any $y = Qw \in Q(W)$, $P'y = Q P Q^T Q w = Q P w = Q w = y$. Hence the range of $P'$ is precisely $Q(W)$.

</details>

**Tier 5 (Challenge / Extension).** Let $Q$ be a $3 \times 3$ orthogonal matrix with $\det Q = 1$. Prove that $Q$ must have at least one eigenvalue equal to $1$ (hint: compute $\det(Q - I) = \det(Q - QQ^T) = \det Q \det(I - Q^T) = -\det(Q - I)$). Explain why this implies Euler's rotation theorem: every 3D rotation has a fixed axis of rotation.

**Additional Practice.**

**Exercise 1.** Which of these matrices are orthogonal? $A = \tfrac{1}{3}\begin{bmatrix} 1 & 2 & 2 \\ 2 & 1 & -2 \\ 2 & -2 & 1 \end{bmatrix}$, $B = \begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix}$.

<details>
<summary>Answer</summary>

$A$ is orthogonal: its columns $\tfrac13(1,2,2)$, $\tfrac13(2,1,-2)$, $\tfrac13(2,-2,1)$ are pairwise perpendicular (Exercise 1, Lesson 07-03) and have length $1$. $B$ is not: its columns are perpendicular but have length $\sqrt{2}$; $\tfrac{1}{\sqrt{2}}B$ is the rotation by $-45^\circ$.

</details>

**Exercise 2.** Find the Householder reflection sending $x = (1, 2, 2)$ to $(3, 0, 0)$.

<details>
<summary>Answer</summary>

$w = x - (3,0,0) = (-2, 2, 2)$, $w^Tw = 12$, $H = I - \tfrac{1}{6}ww^T = \tfrac{1}{3}\begin{bmatrix} 1 & 2 & 2 \\ 2 & 1 & -2 \\ 2 & -2 & 1 \end{bmatrix}$. Check: $Hx = \tfrac13(1 + 4 + 4,\ 2 + 2 - 4,\ 2 - 4 + 2) = (3, 0, 0)$.

</details>

**Exercise 3.** Prove: if $\lambda$ is a real eigenvalue of an orthogonal matrix $Q$, then $\lambda = \pm 1$.

<details>
<summary>Answer</summary>

If $Qx = \lambda x$ with $x \ne 0$, then $\lVert x \rVert = \lVert Qx \rVert = \lvert \lambda \rvert \lVert x \rVert$, so $\lvert \lambda \rvert = 1$.

</details>

**Exercise 4.** Prove that the product of two reflections of $\mathbb{R}^2$ is a rotation.

<details>
<summary>Answer</summary>

The product of orthogonal matrices is orthogonal (Theorem 2), with determinant $(-1)(-1) = 1$. A $2 \times 2$ orthogonal matrix with determinant $1$ is a rotation. (Geometrically: reflecting across two lines at angle $\alpha$ is a rotation by $2\alpha$.)

</details>

**Exercise 5 (advanced).** Prove that every $2 \times 2$ orthogonal matrix is either $R_\theta$ or $\begin{bmatrix} \cos\theta & \sin\theta \\ \sin\theta & -\cos\theta \end{bmatrix}$.

<details>
<summary>Answer</summary>

The first column is a unit vector, so it is $(\cos\theta, \sin\theta)$. The second column is a unit vector perpendicular to it, so it is $(-\sin\theta, \cos\theta)$ or $(\sin\theta, -\cos\theta)$. The first case is $R_\theta$ (determinant $1$); the second is the reflection across the line at angle $\theta/2$ (determinant $-1$).

</details>

### Chapter 7 Problem Set (10 Problems)

1. Verify Cauchy–Schwarz for $u = (1, 2, -2)$ and $v = (3, 0, 4)$.
2. Project $b = (3, 4)$ orthogonally onto $\operatorname{span}\{(1, 2)\}$.
3. Find $W^\perp$ for $W = \operatorname{span}\{(1, 1, 1)\}$ in $\mathbb{R}^3$.
4. Apply Gram–Schmidt to $\{(1, 1, 0), (1, 0, 1)\}$.
5. Find the $QR$ factorization of $A = \begin{pmatrix} 3 & 1 \\ 4 & 2 \end{pmatrix}$.
6. Show $Q = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$ is orthogonal and find $Q^{-1}$.
7. Prove every orthogonal matrix preserves norms: $\lVert Qx\rVert = \lVert x\rVert$.
8. Find the Householder reflection matrix across $x + y = 0$ in $\mathbb{R}^2$.
9. Orthonormalize $\{1, x\}$ under $\langle f, g\rangle = \int_0^1 f(x)g(x)\,dx$.
10. Prove $\det(Q) = \pm 1$ for any orthogonal matrix $Q$.

<details markdown="1">
<summary>Answers & Hints (Chapter 7)</summary>

1. $5 \le 3\cdot 5 = 15$.
2. $(11/5, 22/5)$.
3. $x + y + z = 0$.
4. $q_1 = \tfrac{1}{\sqrt{2}}(1,1,0)$, $q_2 = \tfrac{1}{\sqrt{6}}(1,-1,2)$.
5. $Q = \begin{pmatrix} 3/5 & -4/5 \\ 4/5 & 3/5 \end{pmatrix}$, $R = \begin{pmatrix} 5 & 11/5 \\ 0 & 2/5 \end{pmatrix}$.
6. $Q^{-1} = Q^T$.
7. $\lVert Qx\rVert^2 = x^T Q^T Q x = \lVert x\rVert^2$.
8. $\begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix}$.
9. $\{1, \sqrt{12}(x - 1/2)\}$.
10. $(\det Q)^2 = \det(Q^T Q) = 1$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $Q$ is orthogonal when $Q^TQ = I$ (orthonormal columns); then $Q^{-1} = Q^T$ and the rows are orthonormal too.
- Orthogonal matrices preserve inner products, lengths and angles; $\det Q = \pm 1$; products and inverses of orthogonal matrices are orthogonal.
- Rotations $R_\theta$ have determinant $1$; Householder reflections $H = I - 2uu^T$ are symmetric, satisfy $H^2 = I$, and have determinant $-1$.
- Householder reflections send a vector to a coordinate axis and underlie stable QR.
</div>
