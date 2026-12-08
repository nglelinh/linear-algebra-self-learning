---
layout: post
title: "The determinant of a product and its geometric meaning"
chapter: '04'
order: 5
lang: en
categories:
- chapter04
lesson_type: required
excerpt: "det(AB) = det A · det B, det Aᵀ = det A, and the determinant as the signed volume scaling factor of a linear map."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- use $\det(AB) = \det A \det B$, $\det A^T = \det A$ and $\det A^{-1} = 1/\det A$;
- explain these formulas through volume scaling;
- compute the area of the image of a region under a linear map;
- relate the sign of the determinant to keeping or reversing orientation.

</div>

## A motivating example

Take $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$ and $B = \begin{bmatrix} 1 & 3 \\ 0 & 2 \end{bmatrix}$, with $\det A = 1$, $\det B = 2$. The map $x \mapsto ABx$ applies $B$ first, then $A$. $B$ doubles every area and $A$ keeps areas, so $AB$ must multiply areas by $2 \cdot 1 = 2$. Directly: $AB = \begin{bmatrix} 2 & 8 \\ 1 & 5 \end{bmatrix}$, $\det(AB) = 10 - 8 = 2$. This is no coincidence.

## The determinant of a product

<div class="textbook-lemma" markdown="1">
**Lemma 1.** If $E$ is an elementary matrix (Lesson 3.4), then $\det(EM) = \det E \cdot \det M$ for every $M$ of the same size.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $EM$ is $M$ after one row operation. By Theorem 2 of Lesson 4.2, $\det(EM) = c \det M$ with $c = -1$ (swap), $c$ (scaling a row by $c$) or $1$ (adding a multiple of a row). Taking $M = I$ shows $\det E = c$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** For square matrices $A, B$ of the same size, $\det(AB) = \det A \cdot \det B$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $A$ is not invertible, neither is $AB$ (if $AB$ were invertible, $A \cdot B(AB)^{-1} = I$ would make $A$ invertible by Theorem 3 of Lesson 3.3), so both sides are 0. If $A$ is invertible, it is a product of elementary matrices: Gauss–Jordan gives $F_k \cdots F_1 A = I$ (Lesson 3.3), so $A = F_1^{-1} \cdots F_k^{-1}$, and the inverse of an elementary matrix is elementary (Lesson 3.4). Write $A = E_1 E_2 \cdots E_k$ and apply Lemma 1 repeatedly:

$$
\det(AB) = \det E_1 \det(E_2 \cdots E_k B) = \dots = \det E_1 \cdots \det E_k \det B,
$$

and in the same way $\det A = \det E_1 \cdots \det E_k$.
</div>

<div class="textbook-theorem" markdown="1">
**Corollary 1.** If $A$ is invertible, then $\det(A^{-1}) = 1 / \det A$. For every invertible $P$, $\det(P^{-1} A P) = \det A$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $\det A \det A^{-1} = \det I = 1$. And $\det(P^{-1}AP) = \det P^{-1} \det A \det P = \det A$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2.** $\det A^T = \det A$. Hence every row property of Lesson 4.2 also holds for columns.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $A$ is not invertible, neither is $A^T$, and both sides are 0. If $A = E_1 \cdots E_k$, then $A^T = E_k^T \cdots E_1^T$. For each type of elementary matrix: swap and scaling matrices are symmetric; a row-addition matrix is triangular with ones on the diagonal, and so is its transpose. So $\det E^T = \det E$, and by Theorem 1, $\det A^T = \det A$.
</div>

## Geometric meaning

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Scaling factor).** For every region $R$ in $\mathbb{R}^2$ with an area, the image $A(R) = \{Ax : x \in R\}$ has area $\lvert \det A \rvert \cdot \operatorname{area}(R)$. The same holds for volumes in $\mathbb{R}^3$.
</div>

<div class="textbook-proof" markdown="1">
**Proof (sketch).** A square of side $h$ at a point $p$ goes to the parallelogram spanned by $hAe_1, hAe_2$ (translated by $Ap$), with area $h^2 \lvert \det A \rvert$ by Lesson 4.1. Cover $R$ by a fine grid of squares; the images of the squares cover $A(R)$; let $h \to 0$. A rigorous definition of area belongs to Calculus (multiple integrals).
</div>

Now Theorem 1 has a clear meaning: scaling twice multiplies the factors. The formula for $\det A^{-1}$ says the inverse map must "give back" the area. Signs multiply too: two flips (two reflections) give an orientation-preserving map, just as a rotation is a product of two reflections.

<div class="textbook-example" markdown="1">
**Example 1 (area of an ellipse).** The ellipse $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} \le 1$ is the image of the unit disk under $D = \begin{bmatrix} a & 0 \\ 0 & b \end{bmatrix}$: if $u^2 + v^2 \le 1$ then $(x, y) = (au, bv)$ lies in the ellipse. By Theorem 3, the ellipse has area $ab \cdot \pi$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (orthogonal matrices).** If $Q^T Q = I$, then $\det Q^T \det Q = (\det Q)^2 = 1$, so $\det Q = \pm 1$. Rotations have $\det = 1$; a reflection in a line has $\det = -1$. Both keep area and differ only in orientation.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (powers).** For $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$ above, $\det A^{10} = 1^{10} = 1$ without computing $A^{10}$. This map stretches along one direction and compresses along another but keeps area, so any number of repetitions does too. For $B$, $\det B^{10} = 2^{10} = 1024$.
</div>

## Application: the Jacobian and change of variables

Near a point, a smooth map $F : \mathbb{R}^2 \to \mathbb{R}^2$ looks like the linear map $x \mapsto J x$, where $J$ is the Jacobian matrix (the matrix of partial derivatives). By Theorem 3, a small cell of area $dA$ goes to a cell of area about $\lvert \det J \rvert\, dA$. This is why the factor $\lvert \det J \rvert$ appears in the change-of-variables formula for multiple integrals in the Calculus course.

For polar coordinates $x = r\cos\theta$, $y = r\sin\theta$:

$$
\det J = \begin{vmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{vmatrix} = r,
$$

so $dx\,dy = r\, dr\, d\theta$: a small $dr \times d\theta$ cell far from the origin is larger than one near it, in proportion to $r$.

In probability, the multivariate normal density has a factor $1/\sqrt{\det \Sigma}$, where $\Sigma$ is the covariance matrix: $\sqrt{\det \Sigma}$ measures the "volume" of the data cloud (Chapter 10).

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=compose&lang=en" title="Interactive: the determinant of a product" description="Apply B then A: areas scale by det B, then by det A, so det(AB) = det A · det B." height="640px" %}

### Short video: The determinant is the area scaling factor

{% include reel.html src="determinant-area.mp4" caption="The two-maps part starts at 1:13: B doubles the area, then A multiplies it by 1.5, so det(AB) = det A · det B. Silent version; on-screen text in Vietnamese." %}

## Exercises

**Exercise 1 (basic).** Given $\det A = 3$, $\det B = -2$, both $3 \times 3$. Find $\det(AB)$, $\det(A^T B^2)$, $\det(A^{-1} B)$, $\det(2AB^T)$.

<details>
<summary>Answer</summary>

$-6$; $3 \cdot 4 = 12$; $-2/3$; $8 \cdot 3 \cdot (-2) = -48$.

</details>

**Exercise 2 (basic).** What does $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ do to the unit square? What is the area, and is orientation reversed?

<details>
<summary>Answer</summary>

It becomes the parallelogram spanned by $(1, 3)$ and $(2, 4)$. $\det = -2$: area 2, orientation reversed.

</details>

**Exercise 3 (applied).** Prove: if $A$ has odd size $n$ and $A^T = -A$, then $\det A = 0$.

<details>
<summary>Answer</summary>

$\det A = \det A^T = \det(-A) = (-1)^n \det A = -\det A$.

</details>

**Exercise 4 (applied).** Is there a real $3 \times 3$ matrix $A$ with $A^2 = -I$?

<details>
<summary>Answer</summary>

No: $(\det A)^2 = \det(-I) = -1$ is impossible for real numbers. (For $2 \times 2$ there is one, e.g. the $90^\circ$ rotation.)

</details>

**Exercise 5 (advanced).** Use Theorem 3 to find the volume of the solid ellipsoid $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} + \dfrac{z^2}{c^2} \le 1$.

<details>
<summary>Answer</summary>

It is the image of the unit ball (volume $\tfrac43 \pi$) under $\operatorname{diag}(a, b, c)$: volume $\tfrac43 \pi abc$.

</details>

## Chapter 4 Problem Set (10 Problems)

1. Compute $\det\begin{pmatrix} 2 & 1 & 3 \\ 0 & -1 & 4 \\ 0 & 0 & 5 \end{pmatrix}$.
2. Find the area of the parallelogram spanned by $(2, 1)$ and $(1, 3)$.
3. Factor the Vandermonde determinant $\det\begin{pmatrix} 1 & 1 & 1 \\ a & b & c \\ a^2 & b^2 & c^2 \end{pmatrix}$.
4. Compute $\det\begin{pmatrix} 1 & 2 & 3 & 4 \\ 2 & 3 & 4 & 1 \\ 3 & 4 & 1 & 2 \\ 4 & 1 & 2 & 3 \end{pmatrix}$.
5. Find $m$ such that $\begin{pmatrix} 1 & 2 & 1 \\ 2 & m & 2 \\ 1 & 1 & m \end{pmatrix}$ is singular.
6. Use Cramer's rule to solve $\begin{cases} 3x + 2y = 7 \\ x - 4y = -7 \end{cases}$.
7. If $A$ is $3\times 3$ with $\det(A) = 3$, find $\det(2A)$, $\det(A^T A^{-1})$, and $\det(A^4)$.
8. Prove $\det(A) = 0$ for any odd-sized skew-symmetric matrix.
9. Find the volume of the parallelepiped spanned by $(1, 0, 1)$, $(0, 2, 1)$, $(1, 1, 3)$.
10. Prove $\det(\text{adj}(A)) = (\det A)^{n-1}$ for an invertible $n\times n$ matrix $A$.

<details markdown="1">
<summary>Answers & Hints (Chapter 4)</summary>

1. $-10$.
2. $5$.
3. $(b-a)(c-a)(c-b)$.
4. $160$.
5. $m \in \{1, 4\}$.
6. $(1, 2)$.
7. $24$, $1$, $81$.
8. $\det(A) = \det(-A) = (-1)^n \det(A) = -\det(A)$.
9. $5$.
10. Take $\det$ of $A\,\text{adj}(A) = (\det A)I_n$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\det(AB) = \det A \det B$, $\det A^T = \det A$, $\det A^{-1} = 1/\det A$, $\det(P^{-1}AP) = \det A$.
- $x \mapsto Ax$ multiplies every area (volume) by $\lvert \det A \rvert$; the sign tells whether orientation is reversed.
- Composing maps multiplies the factors. Orthogonal matrices have $\det = \pm 1$.
- The Jacobian determinant is the local scaling factor used in change of variables.
</div>
