---
layout: post
title: "Orthogonal Projection"
chapter: '07'
order: 4
lang: en
categories:
- chapter07
lesson_type: required
excerpt: "Projection onto a line and onto a subspace, the projection matrix P = A(AᵀA)⁻¹Aᵀ, and the projection as the closest point."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- compute the projection of a vector onto a line and onto a subspace;
- decompose $x = \hat{x} + (x - \hat{x})$ uniquely with $\hat{x} \in W$ and $x - \hat{x} \in W^\perp$;
- build the projection matrix $P = A(A^T A)^{-1} A^T$, verify $P^2 = P$, $P^T = P$, and apply the best approximation theorem.

</div>

## 1. Opening Problem

A drone must reach the point $b = (6, 0, 0)$, but it may only fly in a plane $W$ through the origin spanned by $a_1 = (1, 1, 1)$ and $a_2 = (0, 1, 2)$. Which point of $W$ is closest to the target $b$? Geometric intuition gives an immediate answer: drop a perpendicular from $b$ to the plane $W$.

**Question:** How do we turn the geometric intuition of "dropping a perpendicular" into an algebraic formula for any subspace $W$ (even in function spaces), and why is the foot of the perpendicular always the closest point?

## 2. Intuition and Exploration

When projecting $x$ onto a line $\operatorname{span}\{a\}$, we look for a point $ta$ on the line such that the error vector $x - ta$ is perpendicular to $a$. Setting $\langle x - ta, a \rangle = 0$ pins down a unique value $t = \frac{\langle x, a \rangle}{\langle a, a \rangle}$.

More generally, for any finite-dimensional subspace $W$, we split $x$ into two perpendicular pieces: $\hat{x} \in W$ (the shadow of $x$ on $W$) and the residual $z = x - \hat{x} \in W^\perp$ (perpendicular to every vector in $W$). For any other point $w \in W$, the points $x$, $\hat{x}$, and $w$ form a **right triangle** with the right angle at $\hat{x}$. By Pythagoras' theorem, the hypotenuse $x - w$ is strictly longer than the leg $x - \hat{x}$—so $\hat{x}$ is the unique closest point in $W$ to $x$!

### Interactive Exploration

{% include interactive-frame.html path="interactives/chapter07/hinh_chieu_3d.html?mode=plane&lang=en" title="Interactive: orthogonal projection in ℝ³" description="Drag y: ŷ is the closest point of W to y, and the residual z is perpendicular to W." height="720px" %}

### Short Video: The Projection Is the Closest Point

{% include reel.html src="projection-3d.mp4" caption="The plane C(A) with a₁ = (1; 0; 1), a₂ = (0; 1; 0), and the point b = (0; 1; 2) off it. Let p run over the plane: |b − p| is smallest, √2 ≈ 1.41, at p = (1; 1; 1), exactly where b − p is perpendicular to both columns, so AᵀA x̂ = Aᵀb. Silent version; on-screen text in Vietnamese." %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Projection onto a line).** Let $a \ne 0$. The *projection* of $x$ onto the line $\operatorname{span}\{a\}$ is

$$
\operatorname{proj}_a x = \frac{\langle x, a \rangle}{\langle a, a \rangle}\, a.
$$
</div>

This is the unique vector $ta$ on the line with $x - ta \perp a$. For the standard dot product on $\mathbb{R}^n$, the matrix of the projection onto $\operatorname{span}\{a\}$ is

$$
P = \frac{a a^T}{a^T a},
$$

since $P x = a\, (a^T x) / (a^T a)$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Orthogonal decomposition).** Let $W$ be a finite-dimensional subspace of an inner product space $V$. Every $x \in V$ can be written uniquely as

$$
x = \hat{x} + z, \qquad \hat{x} \in W,\ z \in W^\perp.
$$

If $u_1, \dots, u_k$ is an orthogonal basis of $W$, then

$$
\hat{x} = \operatorname{proj}_W x = \sum_{i=1}^k \frac{\langle x, u_i \rangle}{\langle u_i, u_i \rangle}\, u_i.
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Define $\hat{x}$ by the formula and $z = x - \hat{x}$. For each $j$, since the $u_i$ are orthogonal, $\langle z, u_j \rangle = \langle x, u_j \rangle - \frac{\langle x, u_j \rangle}{\langle u_j, u_j \rangle} \langle u_j, u_j \rangle = 0$, so $z \in W^\perp$. Uniqueness: if $\hat{x} + z = \hat{x}' + z'$, then $\hat{x} - \hat{x}' = z' - z$ lies in $W \cap W^\perp = \{0\}$, forcing $\hat{x} = \hat{x}'$ and $z = z'$.
</div>

Caution: the sum formula holds only for an *orthogonal* basis. For a general basis in $\mathbb{R}^m$, use the matrix formula below.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Projection matrix).** Let $A$ be an $m \times k$ matrix with linearly independent columns and $W = \operatorname{Col} A \subseteq \mathbb{R}^m$. Then $A^T A$ is invertible, and

$$
\operatorname{proj}_W b = A \hat{c}, \quad \text{where } A^T A\, \hat{c} = A^T b, \qquad P = A (A^T A)^{-1} A^T.
$$

The matrix $P$ satisfies $P^2 = P$ and $P^T = P$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $A^T A$ is invertible because $\operatorname{Null}(A^T A) = \operatorname{Null} A = \{0\}$ (Exercise 5, Lesson 07-03). The projection has the form $A\hat{c}$, and the remainder $b - A\hat{c}$ is perpendicular to every column of $A$, i.e. $A^T(b - A\hat{c}) = 0$. Solving gives $\hat{c} = (A^T A)^{-1} A^T b$. Finally $P^2 = A (A^TA)^{-1} A^T A (A^TA)^{-1} A^T = P$, and $P^T = P$ because $(A^T A)^{-1}$ is symmetric.
</div>

Also, $I - P$ is the projection matrix onto $W^\perp$.

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Best approximation).** With $W$ and $\hat{x} = \operatorname{proj}_W x$ as in Theorem 1, for every $w \in W$ other than $\hat{x}$:

$$
\lVert x - \hat{x} \rVert < \lVert x - w \rVert.
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Write $x - w = (x - \hat{x}) + (\hat{x} - w)$. The first term lies in $W^\perp$ and the second in $W$, so they are orthogonal. By Pythagoras, $\lVert x - w \rVert^2 = \lVert x - \hat{x} \rVert^2 + \lVert \hat{x} - w \rVert^2 > \lVert x - \hat{x} \rVert^2$ when $w \ne \hat{x}$.
</div>

Theorem 3 is the basis of Chapter 08: when $Ax = b$ has no solution, we replace $b$ by the closest point $\hat{b} \in \operatorname{Col} A$, and the equation $A^T A \hat{c} = A^T b$ of Theorem 2 is the *normal equation*.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (projection onto a line).** Project $x = (1, 2, 3)$ onto $a = (1, 1, 1)$: $\operatorname{proj}_a x = \tfrac{6}{3}(1, 1, 1) = (2, 2, 2)$. The remainder $x - (2, 2, 2) = (-1, 0, 1)$ is perpendicular to $a$. This remainder is the projection of $x$ onto the plane $x_1 + x_2 + x_3 = 0$, the orthogonal complement of the line.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (solving the opening problem).** With $A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix}$ and $b = (6, 0, 0)$:

$$
A^T A = \begin{bmatrix} 3 & 3 \\ 3 & 5 \end{bmatrix}, \qquad A^T b = \begin{bmatrix} 6 \\ 0 \end{bmatrix}.
$$

Solving $3c_1 + 3c_2 = 6$, $3c_1 + 5c_2 = 0$ gives $c_2 = -3$, $c_1 = 5$. The projection is $\hat{b} = 5(1,1,1) - 3(0,1,2) = (5, 2, -1)$, with remainder $b - \hat{b} = (1, -2, 1)$. Check: $(1,-2,1) \cdot (1,1,1) = 0$ and $(1,-2,1) \cdot (0,1,2) = 0$. The projection matrix is

$$
P = \frac{1}{6} \begin{bmatrix} 5 & 2 & -1 \\ 2 & 2 & 2 \\ -1 & 2 & 5 \end{bmatrix}, \qquad I - P = \frac{1}{6}(1,-2,1)(1,-2,1)^T.
$$
</div>

## 5. Applications

In $C[0, 1]$ with the integral inner product, finding the linear function $a + bx$ closest to $f(x) = x^2$ in the mean-square norm is projecting $x^2$ onto $W = \operatorname{span}\{1, x\}$. Requiring the remainder to be orthogonal to $1$ and $x$ yields the normal equations

$$
\begin{bmatrix} \langle 1, 1 \rangle & \langle x, 1 \rangle \\ \langle 1, x \rangle & \langle x, x \rangle \end{bmatrix} \begin{bmatrix} a \\ b \end{bmatrix} = \begin{bmatrix} \langle x^2, 1 \rangle \\ \langle x^2, x \rangle \end{bmatrix}, \quad\text{i.e.}\quad \begin{bmatrix} 1 & 1/2 \\ 1/2 & 1/3 \end{bmatrix} \begin{bmatrix} a \\ b \end{bmatrix} = \begin{bmatrix} 1/3 \\ 1/4 \end{bmatrix}.
$$

The solution is $a = -1/6$, $b = 1$: the line $x - \tfrac{1}{6}$ is the best mean-square approximation of $x^2$ on $[0, 1]$. The same idea of projecting onto orthogonal function spaces underlies Fourier series and digital signal compression (JPEG, MP3).

## 6. Exercises and Extensions

**Tier 1 (Concept Check).** Find the orthogonal projection of $x = (4, -2, 1)$ onto the line $\operatorname{span}\{a\}$ with $a = (1, 1, 1)$, and compute the distance from $x$ to this line.

<details markdown="1">
<summary>Answer</summary>

$\hat{x} = \frac{x \cdot a}{a \cdot a} a = \frac{4 - 2 + 1}{3}(1, 1, 1) = (1, 1, 1)$. The residual is $z = x - \hat{x} = (3, -3, 0)$, so the distance is $\lVert z \rVert = \sqrt{9 + 9 + 0} = 3\sqrt{2}$.

</details>

**Tier 2 (Core Computation).** Find the projection matrix $P$ onto the column space of $A = \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{bmatrix}$, and compute the projection of $b = (3, 0, 0)$ onto $\operatorname{Col} A$.

<details markdown="1">
<summary>Answer</summary>

$A^T A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, so $(A^T A)^{-1} = \frac{1}{3}\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$. Multiplying out gives $P = A(A^T A)^{-1}A^T = \frac{1}{3}\begin{bmatrix} 2 & -1 & 1 \\ -1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$. For $b = (3, 0, 0)$, $\hat{b} = Pb = (2, -1, 1)$.

</details>

**Tier 3 (Application & Synthesis).** In $C[-1, 1]$ with $\langle f, g \rangle = \int_{-1}^1 f(x)g(x)\,dx$, find the orthogonal projection of $f(x) = x^3$ onto the subspace $W = \operatorname{span}\{1, x\}$.

<details markdown="1">
<summary>Answer</summary>

Since $\int_{-1}^1 x\,dx = 0$, $1$ and $x$ are orthogonal on $[-1, 1]$. Thus the projection of $x^3$ is $\hat{f}(x) = \frac{\langle x^3, 1 \rangle}{\langle 1, 1 \rangle} \cdot 1 + \frac{\langle x^3, x \rangle}{\langle x, x \rangle} \cdot x$. We have $\langle x^3, 1 \rangle = \int_{-1}^1 x^3\,dx = 0$, $\langle x^3, x \rangle = \int_{-1}^1 x^4\,dx = \frac{2}{5}$, and $\langle x, x \rangle = \int_{-1}^1 x^2\,dx = \frac{2}{3}$. Hence $\hat{f}(x) = \frac{2/5}{2/3}x = \frac{3}{5}x$.

</details>

**Tier 4 (Proof & Critical Thinking).** Suppose $P$ is the orthogonal projection matrix onto a subspace $W \subseteq \mathbb{R}^n$ (so $P^2 = P$ and $P^T = P$). Prove that $I - P$ is also an orthogonal projection matrix, and that the range of $I - P$ is precisely $W^\perp$.

<details markdown="1">
<summary>Answer</summary>

We have $(I - P)^T = I - P^T = I - P$ and $(I - P)^2 = I - 2P + P^2 = I - 2P + P = I - P$, so $I - P$ is an orthogonal projection matrix. For any $x \in \mathbb{R}^n$ and $w \in W$ (so $Pw = w$), $w^T(I - P)x = (Pw)^T(I - P)x = w^T(P - P^2)x = 0$, hence $(I - P)x \in W^\perp$. Conversely, if $z \in W^\perp$, then $Pz \in W$ and $Pz \perp z - Pz$, giving $\lVert Pz \rVert^2 = \langle Pz, z \rangle = 0$ (since $z \in W^\perp$ and $Pz \in W$), so $Pz = 0$ and $(I - P)z = z$.

</details>

**Tier 5 (Challenge / Extension).** Let $A$ be an $m \times k$ matrix with linearly independent columns and $P = A(A^T A)^{-1} A^T$. Prove that the only possible real eigenvalues of $P$ are $0$ and $1$, and use this to explain why $\operatorname{rank}(P) = \operatorname{tr}(P) = k$. What happens to $P$ if we replace the columns of $A$ with a different basis for the same subspace $\operatorname{Col} A$?

**Additional Practice.**

**Exercise 1.** Compute the projection of $(1, 2, 3)$ onto the plane $x + y + z = 0$.

<details>
<summary>Answer</summary>

The plane is the orthogonal complement of $n = (1, 1, 1)$. Subtract the component along $n$: $(1,2,3) - \tfrac{6}{3}(1,1,1) = (-1, 0, 1)$.

</details>

**Exercise 2.** Find the matrix of projection onto the line through $a = (1, 2)$ in $\mathbb{R}^2$, and project $x = (3, 1)$ onto it.

<details>
<summary>Answer</summary>

$P = \tfrac{1}{5}\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ (matching Lesson 06-05). $Px = \tfrac{1}{5}(5, 10) = (1, 2)$.

</details>

**Exercise 3.** Project $x = (1, 1, 1, 1)$ onto $W = \operatorname{span}\{(1, 1, 0, 0), (0, 0, 1, -1)\}$ in $\mathbb{R}^4$.

<details>
<summary>Answer</summary>

The two vectors are already orthogonal. $\hat{x} = \tfrac{2}{2}(1,1,0,0) + \tfrac{0}{2}(0,0,1,-1) = (1, 1, 0, 0)$. The remainder $(0, 0, 1, 1)$ is perpendicular to both.

</details>

**Exercise 4.** Prove: if $P$ is a symmetric matrix with $P^2 = P$, then $Px \perp x - Px$ for every $x$.

<details>
<summary>Answer</summary>

$(Px)^T (x - Px) = x^T P^T x - x^T P^T P x = x^T P x - x^T P^2 x = x^T P x - x^T P x = 0$.

</details>

**Exercise 5 (advanced).** Let $P$ be the projection matrix onto a subspace $W$ with $\dim W = k$ in $\mathbb{R}^n$. Prove $\operatorname{tr} P = k$.

<details>
<summary>Answer</summary>

Choose an orthonormal basis $u_1, \dots, u_k$ of $W$ and let $Q = [u_1 \cdots u_k]$. Then $Q^T Q = I_k$ and $P = Q(Q^TQ)^{-1}Q^T = QQ^T$. So $\operatorname{tr} P = \operatorname{tr}(QQ^T) = \operatorname{tr}(Q^TQ) = \operatorname{tr} I_k = k$.

</details>

**Exercise 6 (basic).** Find the orthogonal projection of $b = (3, 1, 5)$ onto the line spanned by $a = (1, 2, -2)$, and verify that the residual $b - \hat{b}$ is orthogonal to $a$.

<details markdown="1">
<summary>Answer</summary>

$\hat{b} = \frac{b \cdot a}{a \cdot a} a = \frac{3 + 2 - 10}{1 + 4 + 4}(1, 2, -2) = -\frac{5}{9}(1, 2, -2) = \left(-\frac{5}{9}, -\frac{10}{9}, \frac{10}{9}\right)$. The residual $b - \hat{b} = \left(\frac{32}{9}, \frac{19}{9}, \frac{35}{9}\right)$ has dot product $\frac{32 + 38 - 70}{9} = 0$ with $a$.

</details>

**Exercise 7 (basic).** Project $b = (2, 1, 3, -1)$ onto $W = \operatorname{span}\{(1, 1, 0, 0),\ (0, 0, 1, 1)\}$ and find the distance from $b$ to $W$.

<details markdown="1">
<summary>Answer</summary>

The two basis vectors are already orthogonal. $\hat{b} = \frac{3}{2}(1, 1, 0, 0) + \frac{2}{2}(0, 0, 1, 1) = \left(\frac{3}{2}, \frac{3}{2}, 1, 1\right)$. The residual is $b - \hat{b} = \left(\frac{1}{2}, -\frac{1}{2}, 2, -2\right)$, so $d(b, W) = \lVert b - \hat{b} \rVert = \sqrt{\frac{1}{4} + \frac{1}{4} + 4 + 4} = \sqrt{\frac{17}{2}}$.

</details>

**Exercise 8 (applied).** Let $W = \operatorname{Col} A$ where $A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 0 & 1 \end{bmatrix}$. Compute the projection matrix $P = A(A^T A)^{-1} A^T$ onto $W$ and project $b = (3, 0, 3)$.

<details markdown="1">
<summary>Answer</summary>

$A^T A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ and $(A^T A)^{-1} = \frac{1}{3}\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$, giving $P = \frac{1}{3}\begin{bmatrix} 2 & 1 & -1 \\ 1 & 2 & 1 \\ -1 & 1 & 2 \end{bmatrix}$. Then $\hat{b} = Pb = (1, 2, 1)$.

</details>

**Exercise 9 (applied).** In $C[-1, 1]$ with $\langle f, g \rangle = \int_{-1}^{1} f(x)g(x)\,dx$, find the best linear approximation $a + bx$ (closest in the integral norm) to $f(x) = x^2$.

<details markdown="1">
<summary>Answer</summary>

Since $\int_{-1}^1 x\,dx = 0$, $1$ and $x$ are orthogonal on $[-1, 1]$. Projecting $x^2$ onto $\operatorname{span}\{1, x\}$ gives $a = \frac{\int_{-1}^1 x^2\,dx}{\int_{-1}^1 1\,dx} = \frac{2/3}{2} = \frac{1}{3}$ and $b = \frac{\int_{-1}^1 x^3\,dx}{\int_{-1}^1 x^2\,dx} = 0$, so the best linear approximation is $p(x) = \frac{1}{3}$.

</details>

**Exercise 10 (applied).** Let $u \in \mathbb{R}^n$ be a unit vector ($\lVert u \rVert = 1$) and set $P = u u^T$. Verify that $P^2 = P$ and $P^T = P$, and describe the geometric action of $I - P$.

<details markdown="1">
<summary>Answer</summary>

$P^2 = u(u^T u)u^T = u(1)u^T = P$ and $P^T = (u^T)^T u^T = u u^T = P$. For any $x$, $Px$ is the projection of $x$ onto the line through $u$, so $(I - P)x = x - Px$ is the component of $x$ perpendicular to $u$ (the projection onto $u^\perp$).

</details>

**Exercise 11 (advanced).** Prove the best approximation theorem: if $\hat{x} = \operatorname{proj}_W(x)$, then $\lVert x - \hat{x} \rVert < \lVert x - w \rVert$ for every $w \in W$ with $w \ne \hat{x}$.

<details markdown="1">
<summary>Answer</summary>

Write $x - w = (x - \hat{x}) + (\hat{x} - w)$. Since $x - \hat{x} \in W^\perp$ and $\hat{x} - w \in W$, these two terms are orthogonal. By Pythagoras, $\lVert x - w \rVert^2 = \lVert x - \hat{x} \rVert^2 + \lVert \hat{x} - w \rVert^2 > \lVert x - \hat{x} \rVert^2$ whenever $w \ne \hat{x}$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Projection onto a line: $\operatorname{proj}_a x = \dfrac{\langle x, a \rangle}{\langle a, a \rangle} a$, with matrix $aa^T / a^Ta$.
- Every $x$ decomposes uniquely as $x = \hat{x} + z$ with $\hat{x} \in W$, $z \in W^\perp$; in an orthogonal basis, $\hat{x}$ is the sum of the projections onto each vector.
- Onto $\operatorname{Col} A$: solve $A^T A \hat{c} = A^T b$; $P = A(A^TA)^{-1}A^T$, $P^2 = P = P^T$.
- $\hat{x}$ is the point of $W$ closest to $x$ (best approximation theorem).
</div>
