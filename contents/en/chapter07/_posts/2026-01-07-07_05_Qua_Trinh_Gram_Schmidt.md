---
layout: post
title: "The Gram–Schmidt Process"
chapter: '07'
order: 5
lang: en
categories:
- chapter07
lesson_type: required
excerpt: "Turn any basis into an orthonormal basis by subtracting projections one at a time; the modified version is more stable on a computer."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- apply the Gram–Schmidt process to orthonormalize a basis of $\mathbb{R}^n$ or of a function space;
- explain why the resulting vectors span the same subspaces $\operatorname{span}\{a_1, \dots, a_j\}$;
- distinguish classical from modified Gram–Schmidt and know about loss of orthogonality on a computer.

</div>

## A motivating example

Lessons 07-03 and 07-04 showed that orthonormal bases make everything simple: coordinates are inner products, and projections are sums of projections onto each vector. But subspaces usually come with a basis that is *not* orthogonal, such as the plane spanned by $(1, 1, 0)$ and $(1, 0, 1)$. How do we "straighten" a basis into an orthonormal one spanning the same space? The idea: keep the first vector, then strip from each next vector the part lying along the directions already built.

## The algorithm

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Gram–Schmidt).** Let $a_1, \dots, a_k$ be linearly independent in an inner product space $V$. Set

$$
v_1 = a_1, \qquad v_j = a_j - \sum_{i=1}^{j-1} \frac{\langle a_j, v_i \rangle}{\langle v_i, v_i \rangle}\, v_i \quad (j = 2, \dots, k),
$$

and $q_j = v_j / \lVert v_j \rVert$. Then $q_1, \dots, q_k$ is orthonormal, and for every $j$,

$$
\operatorname{span}\{q_1, \dots, q_j\} = \operatorname{span}\{a_1, \dots, a_j\}.
$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Induction on $j$. Suppose $v_1, \dots, v_{j-1}$ are orthogonal, nonzero, and span $W_{j-1} = \operatorname{span}\{a_1, \dots, a_{j-1}\}$. By Lesson 07-04 the sum in the formula is $\operatorname{proj}_{W_{j-1}} a_j$, so $v_j = a_j - \operatorname{proj}_{W_{j-1}} a_j \in W_{j-1}^\perp$: $v_j$ is orthogonal to every $v_i$, $i < j$. If $v_j = 0$ then $a_j \in W_{j-1}$, contradicting independence. Finally $v_j$ is $a_j$ plus a vector of $W_{j-1}$, so $\operatorname{span}\{v_1, \dots, v_j\} = \operatorname{span}\{a_1, \dots, a_j\}$. Dividing by norms does not change spans.
</div>

Consequence: every finite-dimensional inner product space has an orthonormal basis (apply Gram–Schmidt to any basis).

<div class="textbook-example" markdown="1">
**Example 1.** Orthonormalize $a_1 = (1, 1, 0)$, $a_2 = (1, 0, 1)$, $a_3 = (0, 1, 1)$.

*Step 1.* $v_1 = (1, 1, 0)$, $q_1 = \tfrac{1}{\sqrt{2}}(1, 1, 0)$.

*Step 2.* $\langle a_2, q_1 \rangle = \tfrac{1}{\sqrt{2}}$, so $v_2 = (1, 0, 1) - \tfrac{1}{2}(1, 1, 0) = \left(\tfrac{1}{2}, -\tfrac{1}{2}, 1\right)$. Its norm is $\lVert v_2 \rVert = \sqrt{3/2}$, so $q_2 = \tfrac{1}{\sqrt{6}}(1, -1, 2)$.

*Step 3.* $\langle a_3, q_1 \rangle = \tfrac{1}{\sqrt{2}}$ and $\langle a_3, q_2 \rangle = \tfrac{1}{\sqrt{6}}$, so

$$
v_3 = (0, 1, 1) - \tfrac{1}{2}(1, 1, 0) - \tfrac{1}{6}(1, -1, 2) = \left(-\tfrac{2}{3}, \tfrac{2}{3}, \tfrac{2}{3}\right), \qquad q_3 = \tfrac{1}{\sqrt{3}}(-1, 1, 1).
$$

Check: $q_1 \cdot q_2 = \tfrac{1}{\sqrt{12}}(1 - 1 + 0) = 0$, $q_1 \cdot q_3 = \tfrac{1}{\sqrt{6}}(-1 + 1) = 0$, $q_2 \cdot q_3 = \tfrac{1}{\sqrt{18}}(-1 - 1 + 2) = 0$.
</div>

Hand-computation tip: you may rescale $v_j$ by a nonzero number before continuing (e.g. replace $v_2$ by $(1, -1, 2)$) to avoid fractions; orthogonality is unaffected.

<div class="textbook-example" markdown="1">
**Example 2 (Legendre polynomials).** In the space of polynomials with $\langle p, q \rangle = \int_{-1}^1 p(x) q(x)\, dx$, apply Gram–Schmidt to $1, x, x^2$:

- $v_1 = 1$;
- $v_2 = x - \frac{\langle x, 1 \rangle}{\langle 1, 1 \rangle} \cdot 1 = x$, since $\int_{-1}^1 x\, dx = 0$;
- $v_3 = x^2 - \frac{\langle x^2, 1 \rangle}{\langle 1, 1 \rangle} - \frac{\langle x^2, x \rangle}{\langle x, x \rangle} x = x^2 - \frac{2/3}{2} - 0 = x^2 - \tfrac{1}{3}$.

The polynomials $1$, $x$, $x^2 - \tfrac{1}{3}$ are (up to scaling) the first three Legendre polynomials, used in Gaussian quadrature and physics.
</div>

## Gram–Schmidt on a computer

The formula of Theorem 1 (*classical* Gram–Schmidt) computes every coefficient $\langle a_j, q_i \rangle$ from the original vector $a_j$. In floating point, when the $a_j$ are nearly dependent, rounding errors make the computed $q_j$ far from orthogonal.

*Modified* Gram–Schmidt gives the same result in exact arithmetic, but subtracts one projection at a time and uses the *updated* vector to compute the next coefficient:

```python
import numpy as np

def mgs(A):
    m, n = A.shape
    Q = np.zeros((m, n))
    for j in range(n):
        v = A[:, j].astype(float)
        for i in range(j):
            v -= (Q[:, i] @ v) * Q[:, i]   # classical uses A[:, j] instead of v
        Q[:, j] = v / np.linalg.norm(v)
    return Q
```

On the $10 \times 10$ Hilbert matrix, the deviation $\max \lvert Q^TQ - I \rvert$ is about $1$ for classical Gram–Schmidt (orthogonality completely lost), about $10^{-5}$ for the modified version, and about $10^{-16}$ for `numpy.linalg.qr` (which uses Householder reflections, Lesson 07-07). In practice, use the library; Gram–Schmidt is for understanding and for hand computation.

## Application: Fourier series

In $C[-\pi, \pi]$, the functions $1, \cos x, \sin x, \cos 2x, \sin 2x, \dots$ are already orthogonal (Exercise 4, Lesson 07-03), so no Gram–Schmidt is needed. The projection of $f$ onto the span of the first $N$ of them is the partial Fourier sum, with coefficients $\langle f, \cos kx \rangle / \langle \cos kx, \cos kx \rangle$. When a family of basis functions is *not* orthogonal (for example $1, x, x^2, \dots$), Gram–Schmidt produces an orthogonal family such as the Legendre polynomials of Example 2.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter07/gram_schmidt.html?lang=en" title="Interactive: Gram–Schmidt step by step" description="Press ▶ to subtract projections and normalize one vector at a time; the eᵢ·eⱼ table checks orthonormality." height="760px" %}

### Short video: Gram–Schmidt step by step

{% include reel.html src="gram-schmidt-steps.mp4" caption="a₁ = (1; 1; 0), a₂ = (1; 0; 1), a₃ = (0; 1; 1). Scale a₁ to get q₁; remove from a₂ its shadow on q₁ and scale, giving q₂; remove from a₃ its shadows on q₁ and q₂ and scale, giving q₃. The subtracted coefficients and the residual lengths fill the upper-triangular R: A = QR. Silent version; on-screen text in Vietnamese." %}

## Exercises

**Exercise 1.** Orthonormalize $(1, 1, 1)$, $(0, 1, 1)$, $(0, 0, 1)$.

<details>
<summary>Answer</summary>

$q_1 = \tfrac{1}{\sqrt{3}}(1, 1, 1)$. $v_2 = (0,1,1) - \tfrac{2}{3}(1,1,1) = \left(-\tfrac{2}{3}, \tfrac{1}{3}, \tfrac{1}{3}\right)$, $q_2 = \tfrac{1}{\sqrt{6}}(-2, 1, 1)$. $v_3 = (0,0,1) - \tfrac{1}{3}(1,1,1) - \tfrac{1}{6}(-2,1,1) = \left(0, -\tfrac{1}{2}, \tfrac{1}{2}\right)$, $q_3 = \tfrac{1}{\sqrt{2}}(0, -1, 1)$.

</details>

**Exercise 2.** Find an orthonormal basis of the plane $x_1 + x_2 + x_3 = 0$ in $\mathbb{R}^3$.

<details>
<summary>Answer</summary>

Start from the basis $(1, -1, 0)$, $(1, 0, -1)$. $q_1 = \tfrac{1}{\sqrt{2}}(1, -1, 0)$; $v_2 = (1, 0, -1) - \tfrac{1}{2}(1, -1, 0) = \left(\tfrac{1}{2}, \tfrac{1}{2}, -1\right)$, $q_2 = \tfrac{1}{\sqrt{6}}(1, 1, -2)$.

</details>

**Exercise 3.** What happens if you apply Gram–Schmidt to $(1, 2)$, $(2, 4)$, and why?

<details>
<summary>Answer</summary>

$v_2 = (2, 4) - \tfrac{10}{5}(1, 2) = 0$, so you cannot divide by its norm. The vectors are dependent. In practice, $v_j = 0$ (or tiny) signals that $a_j$ lies in the span of the previous vectors, and $a_j$ is dropped.

</details>

**Exercise 4.** In $C[0, 1]$ with the integral inner product, orthogonalize $1, x$.

<details>
<summary>Answer</summary>

$v_1 = 1$, $v_2 = x - \frac{\langle x, 1 \rangle}{\langle 1, 1 \rangle} = x - \tfrac{1}{2}$. Normalize: $\lVert x - \tfrac{1}{2} \rVert^2 = \int_0^1 (x - \tfrac12)^2 dx = \tfrac{1}{12}$, so $q_2 = \sqrt{12}\,(x - \tfrac{1}{2})$.

</details>

**Exercise 5 (programming).** Compare classical Gram–Schmidt, modified Gram–Schmidt and `numpy.linalg.qr` on the $n \times n$ Hilbert matrix for $n = 6, 8, 10, 12$ using $\max \lvert Q^TQ - I \rvert$.

<details>
<summary>Answer</summary>

The classical deviation grows very fast with $n$ (up to about $1$ at $n = 10$), the modified one grows in proportion to the condition number (about $10^{-5}$ at $n = 10$), and Householder in `numpy.linalg.qr` stays around $10^{-16}$ to $10^{-15}$.

</details>

## Extra Practice: Gram–Schmidt Process (10 Problems)

1. Orthonormalize $\{(3, 4), (1, 0)\}$ in $\mathbb{R}^2$.
2. Orthonormalize $\{(1, 1, 1), (0, 1, 1), (0, 0, 1)\}$ in $\mathbb{R}^3$.
3. Project $(2, 1, 3)$ orthogonally onto $\text{span}\{(1, 1, 0), (1, -1, 0)\}$.
4. Verify $q_1 \cdot q_2 = 0$ and $\lVert q_i\rVert = 1$ in Problem 1.
5. Find an orthonormal basis for the plane $x + y + z = 0$.
6. Express $v$ in an orthonormal basis $\{q_1, q_2, q_3\}$ using dot products.
7. Orthonormalize $\{(1, 0, 1, 0), (1, 1, 0, 0), (0, 1, 1, 0)\}$.
8. Does changing input order change the span at step $k$?
9. Why is Modified Gram–Schmidt (MGS) preferred over Classical GS in floating point?
10. Prove every orthogonal set of nonzero vectors is linearly independent.

<details markdown="1">
<summary>Answers & Hints</summary>

1. $(3/5, 4/5)$, $(4/5, -3/5)$.
2. $\tfrac{1}{\sqrt{3}}(1,1,1)$, $\tfrac{1}{\sqrt{6}}(-2,1,1)$, $\tfrac{1}{\sqrt{2}}(0,-1,1)$.
3. $(2, 1, 0)$.
4. Direct dot-product check.
5. $\tfrac{1}{\sqrt{2}}(1,-1,0)$, $\tfrac{1}{\sqrt{6}}(1,1,-2)$.
6. $\sum (v\cdot q_i)q_i$.
7. $\tfrac{1}{\sqrt{2}}(1,0,1,0)$, $\tfrac{1}{\sqrt{6}}(1,2,-1,0)$, $\tfrac{1}{\sqrt{3}}(-1,1,1,0)$.
8. Step-$k$ span is unchanged only when reordering among the first $k$; full span is always unchanged.
9. MGS preserves orthogonality much better against rounding error.
10. Dot $\sum c_i v_i = 0$ with $v_j$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Gram–Schmidt: $v_j = a_j - \sum_{i<j} \operatorname{proj}_{v_i} a_j$, $q_j = v_j / \lVert v_j \rVert$; each step subtracts the projection onto the space built so far.
- $\operatorname{span}\{q_1, \dots, q_j\} = \operatorname{span}\{a_1, \dots, a_j\}$ for every $j$; every finite-dimensional space has an orthonormal basis.
- Getting $v_j = 0$ means $a_j$ depends on the previous vectors.
- On a computer: classical loses orthogonality, modified is better, Householder is best.
</div>
