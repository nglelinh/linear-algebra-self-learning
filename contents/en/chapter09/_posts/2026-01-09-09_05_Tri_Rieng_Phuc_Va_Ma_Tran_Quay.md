---
layout: post
title: "Complex Eigenvalues and Rotations"
chapter: '09'
order: 5
lang: en
categories:
- chapter09
lesson_type: required
excerpt: "A real matrix can have a conjugate pair of complex eigenvalues a ± bi; each pair corresponds to a rotation with scaling in a plane."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- find complex eigenvalues and eigenvectors of a real $2 \times 2$ matrix;
- explain why complex eigenvalues of real matrices come in conjugate pairs;
- write $A = PCP^{-1}$ with $C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$ a rotation–scaling matrix, and read off the angle and scale factor.

</div>

## 1. Opening Problem

The real matrix $A = \begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}$ sends $e_1$ to $(1, 1)$ and $e_2$ to $(-1, 1)$: every vector turns by $45^\circ$ and grows by a factor of $\sqrt{2}$. Because every real direction rotates, no real direction is kept fixed, and indeed $p_A(\lambda) = \lambda^2 - 2\lambda + 2$ has discriminant $4 - 8 < 0$.

**Question:** When the characteristic polynomial has no real roots, does a matrix lose its eigenvalues altogether, or do the complex roots $\lambda = 1 \pm i$ encode concrete geometric information?

In $\mathbb{C}$, $\lambda = 1 \pm i = \sqrt{2}\, e^{\pm i\pi/4}$: the modulus $\sqrt{2}$ is exactly the scale factor, and the argument $\pi/4$ is exactly the $45^\circ$ rotation angle. Complex eigenvalues are not "meaningless roots"—they are how linear algebra encodes rotation combined with scaling.

## 2. Intuition and Exploration

### From rotation to conjugate pairs and spiral behavior

The link to Lesson 00-02 is direct: the matrix $C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$ is multiplication by the complex number $a + bi$ in the plane. For any real $2 \times 2$ matrix with complex eigenvalues $a \pm bi$, changing to the coordinates of $\operatorname{Re} v$ and $\operatorname{Im} v$ turns the action of $A$ into a pure rotation combined with scaling by $r = \lvert\lambda\rvert = \sqrt{a^2 + b^2}$.

This immediately tells us the long-term behavior of $x_{k+1} = Ax_k$:

- $r < 1$: points spiral inward into the origin;
- $r = 1$: points move around an ellipse (pure rotation in the $P$ coordinates);
- $r > 1$: points spiral outward away from the origin.

Complex eigenvalues mean the system *oscillates*; their modulus tells whether the oscillation decays or grows.

### Interactive: A rotation has no real eigen-direction

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=eig&preset=rot&lang=en" title="Interactive: a rotation has no real eigen-direction" description="Spin x around: Ax never lines up with x; the eigenvalues are complex." height="660px" %}

## 3. Formal Definitions and Main Results

All definitions and theorems of Lessons 09-01 to 09-04 carry over when complex numbers and vectors are allowed: $\lambda \in \mathbb{C}$ is an eigenvalue if $Av = \lambda v$ for some $v \in \mathbb{C}^n$, $v \ne 0$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Conjugate pairs).** If $A$ is real and $Av = \lambda v$ with $\lambda \in \mathbb{C}$, $v \in \mathbb{C}^n$, then $A\bar{v} = \bar{\lambda}\bar{v}$. So non-real eigenvalues of a real matrix come in conjugate pairs $\lambda$, $\bar\lambda$, with conjugate eigenvectors.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Take complex conjugates entrywise in $Av = \lambda v$. Since $A$ is real, $\bar{A} = A$, so $A\bar{v} = \bar{\lambda}\bar{v}$.
</div>

For a real $2 \times 2$ matrix, $p_A(\lambda) = \lambda^2 - (\operatorname{tr} A)\lambda + \det A$ has complex roots exactly when $(\operatorname{tr} A)^2 < 4\det A$.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Real form: rotation and scaling).** Let $A$ be a real $2 \times 2$ matrix with eigenvalue $\lambda = a - bi$, $b \ne 0$, and eigenvector $v \in \mathbb{C}^2$. Let $P = \begin{bmatrix} \operatorname{Re} v & \operatorname{Im} v \end{bmatrix}$ (a real matrix). Then $P$ is invertible and

$$
A = PCP^{-1}, \qquad C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix} = r\begin{bmatrix} \cos\varphi & -\sin\varphi \\ \sin\varphi & \cos\varphi \end{bmatrix},
$$

where $r = \lvert\lambda\rvert = \sqrt{a^2 + b^2}$ and $\varphi$ is the argument of $a + bi$.
</div>

<div class="textbook-proof" markdown="1">
**Proof (sketch).** Write $v = x + iy$ with $x, y$ real. Separating real and imaginary parts of $A(x + iy) = (a - bi)(x + iy) = (ax + by) + i(-bx + ay)$ gives $Ax = ax + by$ and $Ay = -bx + ay$. This is $AP = PC$ read column by column. If $x$, $y$ were dependent, $v$ would be a complex multiple of a real vector and $\lambda$ would be real; so $P$ is invertible.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Sign convention in Theorem 2.** Choosing $\lambda = a - bi$ (minus sign on the imaginary part) when forming $P = [\operatorname{Re} v\ \operatorname{Im} v]$ puts $C$ in the exact form $\begin{bmatrix} a & -b \\ b & a \end{bmatrix}$, corresponding to rotation by $\varphi = \arg(a + bi)$. Using $\lambda = a + bi$ instead flips the off-diagonal signs to $\begin{bmatrix} a & b \\ -b & a \end{bmatrix}$.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Finding complex eigenvalues and eigenvectors).** Let $A = \begin{bmatrix} 1 & -2 \\ 1 & 3 \end{bmatrix}$: $\operatorname{tr} A = 4$, $\det A = 5$, $p_A(\lambda) = \lambda^2 - 4\lambda + 5$, so $\lambda = 2 \pm i$. For $\lambda = 2 - i$:

$$
A - (2 - i)I = \begin{bmatrix} -1 + i & -2 \\ 1 & 1 + i \end{bmatrix}.
$$

The second row gives $v_1 + (1 + i)v_2 = 0$; taking $v_2 = 1$ gives $v = (-1 - i, 1)$. Check the first row: $(-1 + i)(-1 - i) - 2 = (1 + 1) - 2 = 0$. The eigenvector for $2 + i$ is $\bar{v} = (-1 + i, 1)$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Real rotation–scaling factorization $A = PCP^{-1}$).** Continuing Example 1: $\lambda = 2 - i$ ($a = 2$, $b = 1$), $v = (-1 - i, 1)$, so $\operatorname{Re} v = (-1, 1)$, $\operatorname{Im} v = (-1, 0)$ and

$$
P = \begin{bmatrix} -1 & -1 \\ 1 & 0 \end{bmatrix}, \qquad C = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix} = \sqrt{5}\begin{bmatrix} \cos\varphi & -\sin\varphi \\ \sin\varphi & \cos\varphi \end{bmatrix},\ \varphi = \arctan\tfrac{1}{2} \approx 26.6^\circ.
$$

In the coordinates given by the columns of $P$, $A$ is a rotation by $26.6^\circ$ with scaling by $\sqrt{5}$. In standard coordinates, the points $A^k x$ move along an elliptical spiral away from the origin.
</div>

## 5. Applications

**Predator–prey cycles.** The linearized model of rabbit and fox populations near equilibrium often has a matrix with complex eigenvalues. The two populations then oscillate out of phase: more rabbits means more foxes, more foxes means fewer rabbits. The angle $\varphi$ gives the fraction of a cycle completed each year (a period of about $2\pi/\varphi$ years), and $r$ says whether the oscillation decays to equilibrium or grows. The roughly 10-year cycles of lynx and snowshoe hares in Canada are a famous example.

## 6. Exercises and Extensions

### Tier 1: Computational

1. Find the complex eigenvalues and one eigenvector per eigenvalue for $A = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}$.
2. Let $B = \begin{bmatrix} 3 & -2 \\ 1 & 1 \end{bmatrix}$. Find the real factorization $B = PCP^{-1}$ with $C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$, and read off the scale factor $r$ and rotation angle $\varphi$.

<details markdown="1">
<summary>Answers & Hints (Tier 1)</summary>

1. $p_A(\lambda) = (2 - \lambda)^2 + 1 = 0 \implies \lambda = 2 \pm i$. For $\lambda = 2 + i$: $(A - (2+i)I)v = \begin{bmatrix} -i & -1 \\ 1 & -i \end{bmatrix} v = 0$, giving $v = (i, 1)$. For $\lambda = 2 - i$: $\bar{v} = (-i, 1)$.
2. $\operatorname{tr} B = 4$, $\det B = 5$, so $\lambda = 2 \pm i$. Choosing $\lambda = 2 - i$ ($a = 2, b = 1$): $(B - (2 - i)I)v = \begin{bmatrix} 1+i & -2 \\ 1 & -1+i \end{bmatrix}v = 0$, giving $v = (1 - i, 1) = (1, 1) + i(-1, 0)$. Hence $P = \begin{bmatrix} 1 & -1 \\ 1 & 0 \end{bmatrix}$, $C = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}$, $r = \sqrt{5}$, and $\varphi = \arctan(1/2) \approx 26.6^\circ$.

</details>

### Tier 2: Conceptual

3. If a real $2 \times 2$ matrix $A$ has complex eigenvalues $a \pm bi$ ($b \ne 0$), is $A$ diagonalizable over $\mathbb{R}$? What about over $\mathbb{C}$?
4. Explain why for any real $2 \times 2$ matrix with $\det A = 1$ and $\lvert\operatorname{tr} A\rvert < 2$, the iterates $A^k x_0$ always stay on a closed ellipse (neither spiraling into the origin nor escaping to infinity).

<details markdown="1">
<summary>Answers & Hints (Tier 2)</summary>

3. Over $\mathbb{R}$: **no**, because $p_A(\lambda)$ has no real roots. Over $\mathbb{C}$: **yes**, because $A$ has two distinct complex eigenvalues $a + bi \ne a - bi$, yielding two linearly independent eigenvectors in $\mathbb{C}^2$.
4. Since $(\operatorname{tr} A)^2 < 4 = 4\det A$, $A$ has a complex conjugate pair $\lambda, \bar{\lambda}$. Their product is $\lvert\lambda\rvert^2 = \lambda\bar{\lambda} = \det A = 1$, so $r = \lvert\lambda\rvert = 1$. Thus in the $P$-basis $A$ is a pure rotation preserving distance, and in standard coordinates the orbit lies on an ellipse.

</details>

### Tier 3: Analytical & Proofs

5. Let $A$ be a real $2 \times 2$ matrix with eigenvalues $a \pm bi$ ($b \ne 0$). Prove that $A$ is a pure rotation in a suitable basis ($r = 1$) if and only if $\det A = 1$ and $\lvert\operatorname{tr} A\rvert < 2$.
6. Prove that a real $4 \times 4$ matrix can never have exactly *three* real eigenvalues and *one* non-real eigenvalue (counted with multiplicity).

<details markdown="1">
<summary>Answers & Hints (Tier 3)</summary>

5. The condition for non-real conjugate eigenvalues is $(\operatorname{tr} A)^2 - 4\det A < 0$. When that holds, $\lvert\lambda\rvert^2 = \lambda\bar{\lambda} = \det A$. Thus $r = 1 \iff \det A = 1$; substituting into the inequality gives $(\operatorname{tr} A)^2 < 4 \iff \lvert\operatorname{tr} A\rvert < 2$.
6. Because $p_A(\lambda)$ is a degree-$4$ polynomial with real coefficients, non-real roots always occur in conjugate pairs $\lambda, \bar{\lambda}$ with equal algebraic multiplicity. Therefore the number of non-real eigenvalues (counted with multiplicity) is always **even** ($0, 2$, or $4$), never $1$.

</details>

### Tier 4: Comparative & Critical Thinking

7. A student computes the eigenvalues of $A = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ as $\pm i$ and concludes: *"Since $\lambda = \pm i$ are simple roots, $A$ can be written as $A = PDP^{-1}$ with $D = \operatorname{diag}(i, -i)$, so $A$ is real-diagonalizable."* Which part of this statement is right, and which part is wrong?

<details markdown="1">
<summary>Answers & Hints (Tier 4)</summary>

The student is **right** that $A$ is diagonalizable over $\mathbb{C}$ with $D = \operatorname{diag}(i, -i)$. However, the student is **wrong** to call this *real* diagonalization: both $P$ and $D$ must use complex entries, and no real invertible $P$ and real diagonal $D$ satisfy $A = PDP^{-1}$ (since $A$ has no real eigendirections). The closest real equivalent is $A = PCP^{-1}$ with the rotation block $C$.

</details>

### Tier 5: Exploratory

8. Consider the $3 \times 3$ matrix $M = \begin{bmatrix} 0.8 & -0.6 & 0 \\ 0.6 & 0.8 & 0 \\ 0 & 0 & 0.5 \end{bmatrix}$. The top-left $2 \times 2$ block is a rotation in the $(x, y)$-plane, while the $z$-coordinate shrinks by half at each step. Describe geometrically the trajectory of $M^k x_0$ in $\mathbb{R}^3$ as $k \to \infty$, starting from $x_0 = (1, 0, 2)$.

**Additional Practice.**

**Exercise 1.** Find the complex eigenvalues and eigenvectors of $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$.

<details>
<summary>Answer</summary>

$p(\lambda) = \lambda^2 + 1$, $\lambda = \pm i$. For $\lambda = i$: $(A - iI)v = 0$ gives $-iv_1 - v_2 = 0$, so $v = (i, 1)$; for $\lambda = -i$: $v = (-i, 1)$.

</details>

**Exercise 2.** Find the eigenvalues of $A = \begin{bmatrix} 3 & -5 \\ 1 & -1 \end{bmatrix}$, and the corresponding scale factor and rotation angle.

<details>
<summary>Answer</summary>

$\operatorname{tr} A = 2$, $\det A = -3 + 5 = 2$, $\lambda^2 - 2\lambda + 2 = 0$, $\lambda = 1 \pm i$. Scale factor $r = \sqrt{2}$, angle $\varphi = 45^\circ$ (in a suitable $P$ coordinate system).

</details>

**Exercise 3.** Prove that the rotation matrix $R_\theta$ has eigenvalues $e^{\pm i\theta}$.

<details>
<summary>Answer</summary>

$\operatorname{tr} R_\theta = 2\cos\theta$, $\det R_\theta = 1$, so $\lambda^2 - 2\cos\theta\,\lambda + 1 = 0$ gives $\lambda = \cos\theta \pm i\sin\theta = e^{\pm i\theta}$.

</details>

**Exercise 4.** Prove that a real $3 \times 3$ matrix always has at least one real eigenvalue. Apply this to rotations of $\mathbb{R}^3$.

<details>
<summary>Answer</summary>

$p_A$ is a real cubic, which has at least one real root (an odd-degree polynomial changes sign). For a rotation $Q$ of $\mathbb{R}^3$ ($\det Q = 1$), the eigenvalues have modulus $1$; if two of them are a complex pair $e^{\pm i\theta}$, the remaining real eigenvalue is $\det Q / 1 = 1$, and its eigenvector is the rotation axis (Euler's theorem, Lesson 07-07).

</details>

**Exercise 5.** Find the complex eigenvalues and eigenvectors of $A = \begin{bmatrix} 1 & -2 \\ 2 & 1 \end{bmatrix}$, and identify the scaling factor and rotation angle.

<details markdown="1">
<summary>Answer</summary>

$p_A(\lambda) = (1 - \lambda)^2 + 4 = 0 \implies \lambda = 1 \pm 2i$.
- $\lambda = 1 + 2i$: $(A - (1+2i)I)v = 0 \implies -2iv_1 - 2v_2 = 0$, giving $v = (i, 1)$.
- $\lambda = 1 - 2i$: $\bar{v} = (-i, 1)$.
Scaling factor $r = \sqrt{1^2 + 2^2} = \sqrt{5}$, rotation angle $\varphi = \arctan 2 \approx 63.4^\circ$.

</details>

**Exercise 6.** Factor $A = \begin{bmatrix} 1 & -1 \\ 2 & 3 \end{bmatrix}$ into $A = PCP^{-1}$ with $C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$.

<details markdown="1">
<summary>Answer</summary>

$\operatorname{tr} A = 4$, $\det A = 5$, so $\lambda^2 - 4\lambda + 5 = 0 \implies \lambda = 2 \pm i$. For $\lambda = 2 - i$: $(A - (2-i)I)v = \begin{bmatrix} -1+i & -1 \\ 2 & 1+i \end{bmatrix} v = 0$, giving $v = (1, -1+i) = (1, -1) + i(0, 1)$. Setting $P = \begin{bmatrix} 1 & 0 \\ -1 & 1 \end{bmatrix}$ yields $P^{-1}AP = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}$.

</details>

**Exercise 7.** Let $A = \begin{bmatrix} 0.5 & -0.5 \\ 0.5 & 0.5 \end{bmatrix}$. Find the eigenvalues and describe the long-term trajectory of $x_k = A^k x_0$ as $k \to \infty$ for $x_0 \ne 0$.

<details markdown="1">
<summary>Answer</summary>

$A = \frac{1}{\sqrt{2}} R_{45^\circ}$, with eigenvalues $\lambda = 0.5 \pm 0.5i$, modulus $\lvert\lambda\rvert = \frac{1}{\sqrt{2}} < 1$, and angle $\varphi = 45^\circ$. At each step, $x_k$ rotates $45^\circ$ counterclockwise and shrinks by $1/\sqrt{2}$, spiraling inward to the origin $(0, 0)$.

</details>

**Exercise 8.** Find all real values of $c$ such that $A = \begin{bmatrix} 2 & c \\ 1 & 4 \end{bmatrix}$ has complex (non-real) eigenvalues.

<details markdown="1">
<summary>Answer</summary>

$\operatorname{tr} A = 6$ and $\det A = 8 - c$. For $p_A(\lambda) = \lambda^2 - 6\lambda + (8 - c)$ to have non-real roots, we need $(\operatorname{tr} A)^2 - 4\det A < 0 \iff 36 - 4(8 - c) < 0 \iff 4 + 4c < 0 \iff c < -1$.

</details>

**Exercise 9.** Prove that if $v \in \mathbb{C}^n$ is an eigenvector of a real matrix $A$ with non-real eigenvalue $\lambda = a + bi$ ($b \ne 0$), then $\operatorname{Re} v$ and $\operatorname{Im} v$ are linearly independent in $\mathbb{R}^n$.

<details markdown="1">
<summary>Answer</summary>

Suppose $\operatorname{Re} v$ and $\operatorname{Im} v$ are linearly dependent over $\mathbb{R}$. Then one is a real scalar multiple of the other, so there exists $z \in \mathbb{C} \setminus \{0\}$ such that $w = zv \in \mathbb{R}^n \setminus \{0\}$ (for instance, if $\operatorname{Im} v = t\operatorname{Re} v$, take $z = (1 + it)^{-1}$). Then $Aw = \lambda w$. Since $A$ and $w$ are real, $Aw \in \mathbb{R}^n$, forcing $\lambda w \in \mathbb{R}^n$ and hence $\lambda \in \mathbb{R}$, contradicting $b \ne 0$.

</details>

**Exercise 10 (advanced).** A $3 \times 3$ real matrix $A$ has $\det A = 5$ and one eigenvalue $1 + 2i$. Find the other two eigenvalues and $\operatorname{tr} A$.

<details markdown="1">
<summary>Answer</summary>

Since $A$ is real, the conjugate $1 - 2i$ is also an eigenvalue. Let the third eigenvalue be $\lambda_3 \in \mathbb{R}$. Then $(1 + 2i)(1 - 2i)\lambda_3 = \det A = 5 \implies 5\lambda_3 = 5 \implies \lambda_3 = 1$. Thus the other two eigenvalues are $1 - 2i$ and $1$, and $\operatorname{tr} A = (1 + 2i) + (1 - 2i) + 1 = 3$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Non-real eigenvalues of a real matrix come in conjugate pairs $a \pm bi$, with conjugate eigenvectors.
- A real $2 \times 2$ matrix has complex eigenvalues when $(\operatorname{tr} A)^2 < 4\det A$.
- For $\lambda = a - bi$ with eigenvector $v$: $A = PCP^{-1}$, $P = [\operatorname{Re} v\ \operatorname{Im} v]$, and $C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$ rotates by $\arg(a + bi)$ and scales by $\lvert\lambda\rvert$.
- $\lvert\lambda\rvert < 1$, $= 1$, $> 1$: spiral in, circle around, spiral out.
</div>
