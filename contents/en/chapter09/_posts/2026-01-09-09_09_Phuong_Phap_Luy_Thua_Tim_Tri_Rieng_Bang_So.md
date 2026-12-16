---
layout: post
title: "Finding Eigenvalues Numerically: The Power Method"
chapter: '09'
order: 9
lang: en
categories:
- chapter09
lesson_type: optional
excerpt: "Approximate eigenvalues and eigenvectors of large matrices via repeated multiplication: power method, inverse power, shifting, and the Rayleigh quotient."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- explain why solving $\det(A - \lambda I) = 0$ is computationally and numerically impractical for large matrices;
- execute the power method to approximate the dominant eigenvalue and its eigenvector, and state its convergence conditions;
- use the Rayleigh quotient to obtain higher-accuracy eigenvalue estimates from an approximate eigenvector;
- apply the inverse power method and shifted inverse power method to find the smallest-magnitude eigenvalue or the eigenvalue closest to a target shift $\sigma$.

</div>

This lesson is **optional**: later chapters do not rely on it directly, but it bridges theoretical linear algebra and scientific computing on large-scale matrices.

## 1. Opening Problem

In Lesson 09-02, we found eigenvalues of a square matrix $A$ as roots of the characteristic polynomial $\det(A - \lambda I) = 0$, and eigenvectors as vectors in the null space $\operatorname{nul}(A - \lambda I)$. For $2 \times 2$ or $3 \times 3$ matrices this works smoothly; now imagine a $10\,000 \times 10\,000$ matrix $A$ (such as a structural stiffness matrix for a bridge, or a web-link matrix for search ranking). Expanding a degree-$10\,000$ determinant and finding its roots is prohibitively expensive and numerically unstable—tiny rounding errors in polynomial coefficients can drastically shift roots, and row-reducing a nearly singular $A - \lambda I$ breaks down when $\lambda$ is only approximate.

Instead of solving a polynomial, let us try a completely different idea on $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ starting from $\vec{x}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$, computing $\vec{x}_{k+1} = A\vec{x}_k$ repeatedly:

$$
\vec{x}_1 = \begin{bmatrix} 2 \\ 1 \end{bmatrix}, \quad \vec{x}_2 = \begin{bmatrix} 5 \\ 4 \end{bmatrix}, \quad \vec{x}_3 = \begin{bmatrix} 14 \\ 13 \end{bmatrix}, \quad \vec{x}_4 = \begin{bmatrix} 41 \\ 40 \end{bmatrix}.
$$

Look at the ratio of the two entries of $\vec{x}_k$: $\frac{2}{1}, \frac{5}{4}, \frac{14}{13}, \frac{41}{40}$—they rapidly approach $1$, meaning the direction of $\vec{x}_k$ is converging to the eigenvector $\vec{v}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$ for eigenvalue $\lambda_1 = 3$!

**Question:** Why does repeated multiplication $A^k\vec{x}_0$ automatically isolate the eigenvector of the largest-magnitude eigenvalue, and how do we prevent the vectors from overflowing while also finding *all* the other eigenvalues?

## 2. Intuition and Exploration

### Why powers $A^k$ amplify the dominant eigenvalue

Suppose an $n \times n$ matrix $A$ has a basis of eigenvectors $\vec{v}_1, \vec{v}_2, \dots, \vec{v}_n$ corresponding to eigenvalues ordered by absolute value:

$$
\lvert \lambda_1 \rvert > \lvert \lambda_2 \rvert \ge \dots \ge \lvert \lambda_n \rvert.
$$

We call $\lambda_1$ the **dominant eigenvalue**. Expand the initial vector $\vec{x}_0$ in this eigenbasis:

$$
\vec{x}_0 = c_1\vec{v}_1 + c_2\vec{v}_2 + \dots + c_n\vec{v}_n.
$$

Multiplying by $A$ repeatedly $k$ times scales each $\vec{v}_i$ by $\lambda_i^k$:

$$
\vec{x}_k = A^k\vec{x}_0 = c_1\lambda_1^k\vec{v}_1 + c_2\lambda_2^k\vec{v}_2 + \dots + c_n\lambda_n^k\vec{v}_n = \lambda_1^k \left[ c_1\vec{v}_1 + c_2\left(\frac{\lambda_2}{\lambda_1}\right)^k\vec{v}_2 + \dots + c_n\left(\frac{\lambda_n}{\lambda_1}\right)^k\vec{v}_n \right].
$$

Because $\lvert \lambda_1 \rvert > \lvert \lambda_i \rvert$ for all $i \ge 2$, we have $\lvert \lambda_i / \lambda_1 \rvert < 1$, so $(\lambda_i / \lambda_1)^k \to 0$ as $k \to \infty$. Provided $c_1 \neq 0$, every component along $\vec{v}_2, \dots, \vec{v}_n$ decays exponentially, leaving only the direction of $\vec{v}_1$.

### Scaling to avoid overflow and extracting the eigenvalue

In floating-point arithmetic, $\lambda_1^k$ quickly overflows (if $\lvert \lambda_1 \rvert > 1$) or underflows to $0$ (if $\lvert \lambda_1 \rvert < 1$). So at each step we rescale. A convenient choice for hand calculation ($\ell_\infty$-scaling) is to let $m_k$ be the **entry of $\vec{y}_k = A\overline{\vec{x}}_{k-1}$ with largest absolute value**, and set:

$$
\overline{\vec{x}}_k = \frac{1}{m_k}\vec{y}_k.
$$

Once $\overline{\vec{x}}_{k-1}$ is close to the scaled eigenvector $\overline{\vec{v}}_1$ (whose largest-magnitude entry is $1$), we have $A\overline{\vec{x}}_{k-1} \approx \lambda_1\overline{\vec{v}}_1$, so the multiplier $m_k$ approaches $\lambda_1$!

To get an even sharper eigenvalue estimate from an approximate eigenvector $\vec{x}_k$, we use the **Rayleigh quotient**:

$$
R(\vec{x}) = \frac{\vec{x}^T A\vec{x}}{\vec{x}^T \vec{x}}.
$$

If $\vec{x}$ is an exact eigenvector ($A\vec{x} = \lambda\vec{x}$), then $R(\vec{x}) = \frac{\lambda\vec{x}^T\vec{x}}{\vec{x}^T\vec{x}} = \lambda$. Better yet, for symmetric matrices, an eigenvector error of size $\varepsilon$ yields a Rayleigh quotient error of size $\varepsilon^2$—quadratically more accurate than $m_k$.

### From the dominant eigenvalue to all other eigenvalues

How do we find the remaining eigenvalues without a characteristic polynomial? Two elementary matrix facts (Lesson 09-01) do the trick:

1. **Inversion ($A^{-1}$):** If $A$ is invertible and $A\vec{v} = \lambda\vec{v}$ ($\lambda \neq 0$), then $A^{-1}\vec{v} = \frac{1}{\lambda}\vec{v}$. The eigenvalue of $A$ with *smallest* $\lvert \lambda \rvert$ (closest to $0$) corresponds to the *largest* $\lvert 1/\lambda \rvert$ (the dominant eigenvalue) of $A^{-1}$!
2. **Shifting ($A - \sigma I$):** For any shift $\sigma \in \mathbb{R}$, $A\vec{v} = \lambda\vec{v}$ implies $(A - \sigma I)\vec{v} = (\lambda - \sigma)\vec{v}$, so $(A - \sigma I)^{-1}\vec{v} = \frac{1}{\lambda - \sigma}\vec{v}$. The eigenvalue $\lambda$ of $A$ *closest to $\sigma$* gives the dominant eigenvalue $\frac{1}{\lambda - \sigma}$ of $(A - \sigma I)^{-1}$!

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">

**Definition 1 (The Power Method).** Let $A \in \mathbb{R}^{n \times n}$ and choose an initial vector $\overline{\vec{x}}_0 \neq \vec{0}$. For $k = 1, 2, \dots$:

1. Compute $\vec{y}_k = A\overline{\vec{x}}_{k-1}$.
2. Let $m_k$ be the entry of $\vec{y}_k$ with largest absolute value (alternatively, normalize by $\lVert \vec{y}_k \rVert_2$).
3. Normalize $\overline{\vec{x}}_k = \dfrac{1}{m_k}\vec{y}_k$.

When the method converges, $\overline{\vec{x}}_k \to \overline{\vec{v}}_1$ (a dominant eigenvector) and $m_k \to \lambda_1$ (or $R(\overline{\vec{x}}_k) \to \lambda_1$).

</div>

<div class="textbook-theorem" markdown="1">

**Theorem 1 (Convergence and rate).** Suppose $A \in \mathbb{R}^{n \times n}$ is diagonalizable with eigenvalues satisfying $\lvert \lambda_1 \rvert > \lvert \lambda_2 \rvert \ge \dots \ge \lvert \lambda_n \rvert$. If the initial vector $\vec{x}_0 = \sum_{i=1}^n c_i\vec{v}_i$ has $c_1 \neq 0$, then $\overline{\vec{x}}_k$ converges to the direction of $\vec{v}_1$ geometrically at rate $\left\lvert \dfrac{\lambda_2}{\lambda_1} \right\rvert^k$.

</div>

<div class="textbook-definition" markdown="1">

**Definition 2 (Rayleigh quotient).** For any nonzero vector $\vec{x} \in \mathbb{R}^n$, the *Rayleigh quotient* of $A$ at $\vec{x}$ is

$$
R(\vec{x}) = \frac{\vec{x}^T A\vec{x}}{\vec{x}^T \vec{x}}.
$$

</div>

<div class="textbook-definition" markdown="1">

**Definition 3 (Inverse and Shifted Inverse Power Methods).**
- **Inverse Power Method:** Apply the power method to $A^{-1}$ by solving the linear system $A\vec{y}_k = \overline{\vec{x}}_{k-1}$ at each step and normalizing $\overline{\vec{x}}_k = \dfrac{1}{m_k}\vec{y}_k$. Upon convergence, $\dfrac{1}{m_k} \to \lambda_n$ (the eigenvalue closest to $0$) and $\overline{\vec{x}}_k \to \overline{\vec{v}}_n$.
- **Shifted Inverse Power Method:** Given a shift $\sigma$ that is not an eigenvalue of $A$, solve $(A - \sigma I)\vec{y}_k = \overline{\vec{x}}_{k-1}$ at each step and normalize. Then $\sigma + \dfrac{1}{m_k} \to \lambda_j$ (the eigenvalue closest to $\sigma$), or use $R(\overline{\vec{x}}_k) \to \lambda_j$.

</div>

<div class="content-box insight-box textbook-block" markdown="1">

**Practical tip: never invert $A$ or $A - \sigma I$ explicitly!** Across iterations $k = 1, 2, \dots, N$, the coefficient matrix $A$ (or $A - \sigma I$) stays fixed. Compute its $LU$ factorization once ($PA = LU$); then each iteration solves $A\vec{y}_k = \overline{\vec{x}}_{k-1}$ via forward and backward substitution in $O(n^2)$ operations instead of $O(n^3)$.

</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1 (Power Method for the dominant eigenvalue).** Apply the power method to $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ with $\overline{\vec{x}}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ for $3$ iterations.

- **Step 1:** $\vec{y}_1 = A\overline{\vec{x}}_0 = \begin{bmatrix} 2 \\ 1 \end{bmatrix}$. Largest-magnitude entry $m_1 = 2$, so $\overline{\vec{x}}_1 = \dfrac{1}{2}\begin{bmatrix} 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 0.5 \end{bmatrix}$. Rayleigh quotient:
  $$R(\overline{\vec{x}}_1) = \frac{[1 \ \ 0.5]\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}\begin{bmatrix} 1 \\ 0.5 \end{bmatrix}}{1^2 + 0.5^2} = \frac{3.5}{1.25} = 2.8.$$
- **Step 2:** $\vec{y}_2 = A\overline{\vec{x}}_1 = \begin{bmatrix} 2.5 \\ 2 \end{bmatrix}$, $m_2 = 2.5$, $\overline{\vec{x}}_2 = \begin{bmatrix} 1 \\ 0.8 \end{bmatrix}$, $R(\overline{\vec{x}}_2) = \dfrac{4.88}{1.64} \approx 2.9756$.
- **Step 3:** $\vec{y}_3 = A\overline{\vec{x}}_2 = \begin{bmatrix} 2.8 \\ 2.6 \end{bmatrix}$, $m_3 = 2.8$, $\overline{\vec{x}}_3 = \begin{bmatrix} 1 \\ 13/14 \end{bmatrix} \approx \begin{bmatrix} 1 \\ 0.9286 \end{bmatrix}$, $R(\overline{\vec{x}}_3) \approx 2.9973$.

After just $3$ steps, $R(\overline{\vec{x}}_3) \approx 2.9973$ is within $0.1\%$ of the exact dominant eigenvalue $\lambda_1 = 3$, and $\overline{\vec{x}}_3$ is approaching $\begin{bmatrix} 1 \\ 1 \end{bmatrix}$.

</div>

<div class="textbook-example" markdown="1">

**Example 2 (Inverse Power Method for the smallest eigenvalue).** Let $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$ and $\overline{\vec{x}}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$. Solve $A\vec{y}_k = \overline{\vec{x}}_{k-1}$ at each step (note $A^{-1} = \frac{1}{6}\begin{bmatrix} 2 & -2 \\ -2 & 5 \end{bmatrix}$):

- **Step 1:** Solving $A\vec{y}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ gives $\vec{y}_1 = \begin{bmatrix} 1/3 \\ -1/3 \end{bmatrix}$. Pick $m_1 = \frac{1}{3}$, so $\overline{\vec{x}}_1 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$, $\frac{1}{m_1} = 3$, and $R(\overline{\vec{x}}_1) = 1.5$.
- **Step 2:** Solving $A\vec{y}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$ gives $\vec{y}_2 = \begin{bmatrix} 2/3 \\ -7/6 \end{bmatrix}$. With $m_2 = -\frac{7}{6}$, we get $\overline{\vec{x}}_2 = \begin{bmatrix} -4/7 \\ 1 \end{bmatrix} \approx \begin{bmatrix} -0.5714 \\ 1 \end{bmatrix}$ and $R(\overline{\vec{x}}_2) = \frac{66}{65} \approx 1.0154$.
- **Step 3:** Solving $A\vec{y}_3 = \begin{bmatrix} -4/7 \\ 1 \end{bmatrix}$ gives $\vec{y}_3 = \begin{bmatrix} -11/21 \\ 43/42 \end{bmatrix}$. With $m_3 = \frac{43}{42}$, we get $\frac{1}{m_3} = \frac{42}{43} \approx 0.9767$, $\overline{\vec{x}}_3 = \begin{bmatrix} -22/43 \\ 1 \end{bmatrix} \approx \begin{bmatrix} -0.5116 \\ 1 \end{bmatrix}$, and $R(\overline{\vec{x}}_3) \approx 1.0004$.

The iterates converge rapidly to the smallest eigenvalue $\lambda_2 = 1$ and scaled eigenvector $\begin{bmatrix} -0.5 \\ 1 \end{bmatrix}$.

</div>

<div class="textbook-example" markdown="1">

**Example 3 (Shifted Inverse Power Method).** Consider $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ (exact eigenvalues $5$ and $2$). To find the eigenvalue closest to $\sigma = 1.8$ from $\overline{\vec{x}}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$, form $B = A - 1.8I = \begin{bmatrix} 2.2 & 1 \\ 2 & 1.2 \end{bmatrix}$ ($\det B = 0.64$):

- **Step 1:** Solving $B\vec{y}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ yields $\vec{y}_1 = \begin{bmatrix} 1.875 \\ -3.125 \end{bmatrix}$, $m_1 = -3.125$, $\overline{\vec{x}}_1 = \begin{bmatrix} -0.6 \\ 1 \end{bmatrix}$, $\sigma + \frac{1}{m_1} = 1.48$, $R(\overline{\vec{x}}_1) \approx 1.9412$.
- **Step 2:** Solving $B\vec{y}_2 = \begin{bmatrix} -0.6 \\ 1 \end{bmatrix}$ yields $\vec{y}_2 = \begin{bmatrix} -2.6875 \\ 5.3125 \end{bmatrix}$, $m_2 = 5.3125$, $\overline{\vec{x}}_2 \approx \begin{bmatrix} -0.5059 \\ 1 \end{bmatrix}$, $\sigma + \frac{1}{m_2} \approx 1.9882$, $R(\overline{\vec{x}}_2) \approx 1.9954$.
- **Step 3:** Solving $B\vec{y}_3 = \overline{\vec{x}}_2$ gives $m_3 \approx 5.0184$, $\sigma + \frac{1}{m_3} \approx 1.9993$, $\overline{\vec{x}}_3 \approx \begin{bmatrix} -0.5004 \\ 1 \end{bmatrix}$.

Convergence is blazingly fast because $\left\lvert \frac{2 - 1.8}{5 - 1.8} \right\rvert = \frac{0.2}{3.2} = \frac{1}{16}$: every step shrinks the error by a factor of $16$!

</div>

## 5. Applications

1. **Google PageRank and massive Markov chains:** The Google matrix $G$ has dimension in the billions (one row/column per webpage). Forming $\det(G - \lambda I)$ or an $LU$ factorization is impossible, yet $G$ is extremely sparse so matrix-vector products $G\vec{x}$ are cheap. PageRank uses the power method to find the steady-state eigenvector for $\lambda_1 = 1$, with damping factor $\alpha \approx 0.85$ guaranteeing $\lvert \lambda_2 \rvert \le 0.85$ and fast convergence.
2. **Mechanical vibrations and structural simulations:** In finite-element modeling (FEM), engineers find the lowest natural vibration frequencies of bridges or aircraft wings (to prevent resonance) by computing the smallest-magnitude eigenvalues of million-variable stiffness matrices using the **inverse power method** paired with sparse $LU$/Cholesky solvers.
3. **Large-scale data science:** Power iteration powers top-component extraction in Principal Component Analysis (PCA) on massive datasets (multiplying by $X^T X$ implicitly without ever forming the covariance matrix), and underpins modern Krylov subspace methods such as Lanczos and Arnoldi iteration in libraries like SciPy (`scipy.sparse.linalg.eigs`).

## 6. Exercises and Extensions

### Tier 1: Computational

1. Perform $2$ steps of the power method on $A = \begin{bmatrix} 0.5 & 0.2 \\ 0.4 & 0.7 \end{bmatrix}$ starting from $\overline{\vec{x}}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$. Compute $m_1, \overline{\vec{x}}_1, m_2, \overline{\vec{x}}_2$ and the Rayleigh quotient $R(\overline{\vec{x}}_2)$.
2. Suppose a matrix $A$ has eigenvalues $-3, -0.2, 1, 4$. List the eigenvalues of $A^{-1}$ and of $A + 7I$.

<details markdown="1">
<summary>Answers & Hints (Tier 1)</summary>

1. Step 1: $\vec{y}_1 = A\overline{\vec{x}}_0 = \begin{bmatrix} 0.5 \\ 0.4 \end{bmatrix}$, $m_1 = 0.5$, $\overline{\vec{x}}_1 = \begin{bmatrix} 1 \\ 0.8 \end{bmatrix}$.
   Step 2: $\vec{y}_2 = A\overline{\vec{x}}_1 = \begin{bmatrix} 0.66 \\ 0.96 \end{bmatrix}$, $m_2 = 0.96$, $\overline{\vec{x}}_2 = \begin{bmatrix} 0.6875 \\ 1 \end{bmatrix}$.
   Rayleigh quotient: $R(\overline{\vec{x}}_2) = \dfrac{\overline{\vec{x}}_2^T A\overline{\vec{x}}_2}{\overline{\vec{x}}_2^T \overline{\vec{x}}_2} \approx 0.9159$ (the exact dominant eigenvalue is $\lambda_1 = 0.9$).
2. Eigenvalues of $A^{-1}$: $-\frac{1}{3}, -5, 1, \frac{1}{4}$ (reciprocals). Eigenvalues of $A + 7I$: $4, 6.8, 8, 11$ (shifted by $+7$).

</details>

### Tier 2: Conceptual

3. Let $A$ be a $2 \times 2$ matrix with eigenvalues $4$ and $-3$, and let $B$ be a $2 \times 2$ matrix with eigenvalues $4$ and $1$. If we run the power method to find the dominant eigenvalue of each to the same accuracy, which matrix requires more iterations? Explain.
4. Suppose $A$ is invertible (so $0$ is not an eigenvalue). Why does applying the power method to $A^{-1}$ find the smallest-magnitude eigenvalue of $A$, and what is the smallest-magnitude eigenvalue of $A$ if $A$ is *not* invertible?

<details markdown="1">
<summary>Answers & Hints (Tier 2)</summary>

3. Matrix $A$ requires more iterations. Convergence speed depends on $\lvert \lambda_2 / \lambda_1 \rvert$. For $A$ this ratio is $\lvert -3/4 \rvert = 0.75$; for $B$ it is $\lvert 1/4 \rvert = 0.25$. Since $0.75^k$ decays much more slowly than $0.25^k$, $A$ converges more slowly.
4. If $\lambda$ is an eigenvalue of $A$, then $1/\lambda$ is an eigenvalue of $A^{-1}$. Thus the smallest $\lvert \lambda \rvert$ corresponds to the largest $\lvert 1/\lambda \rvert$ (the dominant eigenvalue of $A^{-1}$). If $A$ is not invertible, then $0$ is an eigenvalue of $A$, so the smallest-magnitude eigenvalue is $0$.

</details>

### Tier 3: Analytical & Proofs

5. Prove that if $\vec{v}$ is an eigenvector of $A$ with eigenvalue $\lambda$ and $\sigma \neq \lambda$, then $\vec{v}$ is an eigenvector of $(A - \sigma I)^{-1}$ with eigenvalue $\dfrac{1}{\lambda - \sigma}$. Use this to explain why the shifted inverse power method converges to the eigenvalue of $A$ closest to $\sigma$.
6. Prove that for any square matrix $A$ and $\vec{x} \neq \vec{0}$, the Rayleigh quotient $R(\vec{x}) = \dfrac{\vec{x}^T A\vec{x}}{\vec{x}^T \vec{x}}$ is scale-invariant ($R(c\vec{x}) = R(\vec{x})$ for all $c \neq 0$), and if $A$ is symmetric with $\vec{x} = \vec{v}_1 + \varepsilon\vec{v}_2$ ($\vec{v}_1 \perp \vec{v}_2$, $\lVert \vec{v}_1 \rVert_2 = \lVert \vec{v}_2 \rVert_2 = 1$), then $\lvert R(\vec{x}) - \lambda_1 \rvert = O(\varepsilon^2)$.

<details markdown="1">
<summary>Answers & Hints (Tier 3)</summary>

5. From $A\vec{v} = \lambda\vec{v}$, subtract $\sigma\vec{v}$ to get $(A - \sigma I)\vec{v} = (\lambda - \sigma)\vec{v}$. Since $\lambda - \sigma \neq 0$, multiplying by $(A - \sigma I)^{-1}$ and dividing by $\lambda - \sigma$ gives $(A - \sigma I)^{-1}\vec{v} = \frac{1}{\lambda - \sigma}\vec{v}$. The dominant eigenvalue of $(A - \sigma I)^{-1}$ maximizes $\left\lvert \frac{1}{\lambda - \sigma} \right\rvert$, which minimizes $\lvert \lambda - \sigma \rvert$—precisely the eigenvalue closest to $\sigma$.
6. For $c \neq 0$: $R(c\vec{x}) = \frac{c^2 \vec{x}^T A\vec{x}}{c^2 \vec{x}^T\vec{x}} = R(\vec{x})$. When $A$ is symmetric, $\vec{v}_1 \perp \vec{v}_2$ and $A\vec{v}_i = \lambda_i\vec{v}_i$, so:
   $$R(\vec{v}_1 + \varepsilon\vec{v}_2) = \frac{\lambda_1 + \varepsilon^2\lambda_2}{1 + \varepsilon^2} = \lambda_1 + \frac{\varepsilon^2(\lambda_2 - \lambda_1)}{1 + \varepsilon^2} = \lambda_1 + O(\varepsilon^2).$$

</details>

### Tier 4: Comparative & Critical Thinking

7. Consider $A = \begin{bmatrix} 0 & -1 \\ -4 & 0 \end{bmatrix}$ with initial vector $\overline{\vec{x}}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$. Compute the first few steps of the power method: what happens, and why does the standard power method fail to converge here? How can a shift break this deadlock?

<details markdown="1">
<summary>Answers & Hints (Tier 4)</summary>

We get $\vec{y}_1 = A\overline{\vec{x}}_0 = \begin{bmatrix} 0 \\ -4 \end{bmatrix} \implies \overline{\vec{x}}_1 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, and then $\vec{y}_2 = A\overline{\vec{x}}_1 = \begin{bmatrix} -1 \\ 0 \end{bmatrix} \implies \overline{\vec{x}}_2 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$—the direction oscillates with period $2$ between $(1, 0)^T$ and $(0, 1)^T$. This happens because $A$ has opposite eigenvalues $\lambda_1 = 2$ and $\lambda_2 = -2$, so $\lvert \lambda_1 \rvert = \lvert \lambda_2 \rvert = 2$ (no strictly dominant eigenvalue!). Applying the power method to a shifted matrix $A + sI$ (e.g., $s = 1$ gives eigenvalues $3$ and $-1$ with $\lvert 3 \rvert > \lvert -1 \rvert$), or using shifted inverse power $(A - \sigma I)^{-1}$ with $\sigma \neq 0$, resolves the tie.

</details>

### Tier 5: Exploratory

8. What happens if we apply the power method to a $2 \times 2$ matrix with only complex eigenvalues (such as a rotation matrix $R(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$ with $\theta = \pi/3$), or to a non-diagonalizable Jordan block $J = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$? Test a few iterations by hand and explain the geometric behavior.

**Additional Practice.**

| Matrix $A$ | Initial $\overline{\vec{x}}_0$ | Task |
| :--- | :--- | :--- |
| $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$ | $\begin{bmatrix} 1 \\ 0 \end{bmatrix}$ | Run $3$ steps of the power method; what happens if you run the inverse power method from the same $\overline{\vec{x}}_0$? |
| $\begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix}$ | $\begin{bmatrix} 1 \\ 1 \end{bmatrix}$ | Run $2$ steps of the shifted inverse power method with $\sigma = 2.1$ |

<details markdown="1">
<summary>Answer</summary>

1. For $A = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$ ($\lambda_1 = 3, \lambda_2 = -1$):
   - Power method: $\overline{\vec{x}}_1 = \begin{bmatrix} 0.5 \\ 1 \end{bmatrix}$ ($m_1 = 2$), $\overline{\vec{x}}_2 = \begin{bmatrix} 1 \\ 0.8 \end{bmatrix}$ ($m_2 = 2.5$), $\overline{\vec{x}}_3 = \begin{bmatrix} 13/14 \\ 1 \end{bmatrix}$ ($m_3 = 2.8$), converging to $\lambda_1 = 3$, $\vec{v}_1 = (1, 1)^T$.
   - Inverse power method from $\overline{\vec{x}}_0 = (1, 0)^T$: $\overline{\vec{x}}_1 = (-0.5, 1)^T$, $\overline{\vec{x}}_2 = (1, -0.8)^T$, $\overline{\vec{x}}_3 = (-13/14, 1)^T$, with $R(\overline{\vec{x}}_3) = -\frac{335}{337} \approx -0.9941$, converging to $\lambda_2 = -1$, $\vec{v}_2 = (-1, 1)^T$.
2. For $A = \begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix}$, $\sigma = 2.1$: $B = A - 2.1I = \begin{bmatrix} 0.9 & 1 \\ 0 & -0.1 \end{bmatrix}$.
   - Step 1: $\vec{y}_1 = B^{-1}\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 110/9 \\ -10 \end{bmatrix}$, $m_1 = \frac{110}{9}$, $\overline{\vec{x}}_1 = \begin{bmatrix} 1 \\ -9/11 \end{bmatrix} \approx \begin{bmatrix} 1 \\ -0.8182 \end{bmatrix}$, $R(\overline{\vec{x}}_1) \approx 2.1089$.
   - Step 2: $\vec{y}_2 = B^{-1}\overline{\vec{x}}_1 \approx \begin{bmatrix} -7.9798 \\ 8.1818 \end{bmatrix}$, $m_2 = \frac{90}{11} \approx 8.1818$, $\overline{\vec{x}}_2 \approx \begin{bmatrix} -0.9753 \\ 1 \end{bmatrix}$, $R(\overline{\vec{x}}_2) \approx 1.9877$, converging to $\lambda_2 = 2$, $\vec{v}_2 = (-1, 1)^T$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **Power Method:** Iterating $\vec{y}_k = A\overline{\vec{x}}_{k-1}$, $\overline{\vec{x}}_k = \vec{y}_k / m_k$ converges to the dominant eigenvector $\vec{v}_1$ and $m_k \to \lambda_1$ whenever $\lvert \lambda_1 \rvert > \lvert \lambda_2 \rvert$ and $c_1 \neq 0$, at rate $O(\lvert \lambda_2 / \lambda_1 \rvert^k)$.
- **Rayleigh Quotient:** $R(\vec{x}) = \dfrac{\vec{x}^T A\vec{x}}{\vec{x}^T \vec{x}}$ provides a sharper eigenvalue estimate (achieving $O(\varepsilon^2)$ accuracy for symmetric matrices).
- **Inverse & Shifted Inverse Power:** Solving $(A - \sigma I)\vec{y}_k = \overline{\vec{x}}_{k-1}$ (via $LU$ factorization) finds the eigenvalue closest to $\sigma$; setting $\sigma = 0$ finds the smallest-magnitude eigenvalue.

</div>
