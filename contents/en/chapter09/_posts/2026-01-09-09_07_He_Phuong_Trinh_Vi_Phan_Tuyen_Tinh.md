---
layout: post
title: "Linear Systems of Differential Equations x′ = Ax"
chapter: '09'
order: 7
lang: en
categories:
- chapter09
lesson_type: required
excerpt: "Solve x′ = Ax with eigenvectors: x(t) = Σ cᵢ e^{λᵢt} vᵢ; classify equilibria (nodes, saddles, spirals, centers) by eigenvalues."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- solve $x' = Ax$ for diagonalizable $A$ with the formula $x(t) = \sum c_ie^{\lambda_it}v_i$;
- find the coefficients $c_i$ from initial conditions and write $e^{At} = Pe^{Dt}P^{-1}$;
- classify the equilibrium $x = 0$ of a $2 \times 2$ system (node, saddle, spiral, center) and its stability from the eigenvalues.

</div>

## 1. Opening Problem

Two connected rooms have temperatures (relative to outside) $x_1(t)$ and $x_2(t)$. Each room loses heat outside and exchanges heat with the other according to

$$
x_1' = -2x_1 + x_2, \qquad x_2' = x_1 - 2x_2, \qquad\text{i.e.}\qquad x' = Ax,\ A = \begin{bmatrix} -2 & 1 \\ 1 & -2 \end{bmatrix}.
$$

**Question:** Because the two equations are coupled, we cannot solve for $x_1$ and $x_2$ separately right away. How can we decouple them into scalar equations $y' = \lambda y$, whose solution $y(t) = ce^{\lambda t}$ we already know?

In the eigen-coordinates of $A$ (Lesson 09-04), the coupled system splits into two independent scalar equations $y_1' = \lambda_1 y_1$ and $y_2' = \lambda_2 y_2$. Transforming back to the original variables gives the general solution as a linear combination of exponentials $e^{\lambda_i t} v_i$.

## 2. Intuition and Exploration

### Phase portraits of $2 \times 2$ systems

The origin $x = 0$ is always an equilibrium of $x' = Ax$. For a $2 \times 2$ matrix $A$, the geometry of trajectories near $0$ (the phase portrait) is completely governed by the two eigenvalues:

- **Two negative real eigenvalues**: *stable node*. All trajectories enter $0$, eventually tangent to the eigendirection with the smaller $\lvert\lambda\rvert$ (the slower-decaying mode).
- **Two positive real eigenvalues**: *unstable node*; trajectories move away from $0$.
- **Real eigenvalues of opposite signs**: *saddle*. Trajectories enter along the negative eigendirection and exit along the positive one; most solutions go to infinity.
- **Complex pair $a \pm bi$ with $a < 0$**: *stable spiral*; trajectories spiral into $0$ (damped oscillation, Lesson 09-05).
- **Complex pair $a \pm bi$ with $a > 0$**: *unstable spiral*.
- **Purely imaginary pair $\pm bi$**: *center*; trajectories are closed ellipses (undamped oscillation).

### Interactive: Phase portraits of x′ = Ax

{% include interactive-frame.html path="interactives/chapter09/pha.html?preset=saddle&lang=en" title="Interactive: phase portraits of x′ = Ax" description="Pick node, saddle, spiral or center; click the plot to drop an initial point." height="640px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Solutions from eigenvectors).** If $Av = \lambda v$, then $x(t) = e^{\lambda t}v$ solves $x' = Ax$. If $A$ is diagonalizable with eigenpairs $(\lambda_i, v_i)$, every solution has the form

$$
x(t) = c_1e^{\lambda_1t}v_1 + \dots + c_ne^{\lambda_nt}v_n,
$$

with constants $c_i$ determined by $x(0) = c_1v_1 + \dots + c_nv_n$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $\frac{d}{dt}(e^{\lambda t}v) = \lambda e^{\lambda t}v = e^{\lambda t}Av = A(e^{\lambda t}v)$. Linear combinations of solutions are solutions. Conversely, given a solution $x(t)$, let $y = P^{-1}x$; then $y' = P^{-1}APy = Dy$, i.e. $y_i' = \lambda_iy_i$, so $y_i = c_ie^{\lambda_it}$ and $x = Py$ has the stated form.
</div>

<div class="textbook-definition" markdown="1">
**Definition 1 (The matrix exponential).** For a scalar equation the solution is $x(t) = e^{at}x(0)$. For systems $x' = Ax$, define

$$
e^{At} = I + At + \frac{(At)^2}{2!} + \frac{(At)^3}{3!} + \cdots.
$$

This series always converges, and $x(t) = e^{At}x(0)$ is the unique solution of $x' = Ax$ with the given initial condition. If $A = PDP^{-1}$ then $(At)^k = PD^kt^kP^{-1}$, so

$$
e^{At} = Pe^{Dt}P^{-1}, \qquad e^{Dt} = \operatorname{diag}(e^{\lambda_1t}, \dots, e^{\lambda_nt}).
$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Stability).** Every solution of $x' = Ax$ tends to $0$ as $t \to \infty$ if and only if every eigenvalue of $A$ has negative real part ($\operatorname{Re} \lambda_i < 0$).
</div>

<div class="textbook-proof" markdown="1">
**Proof (diagonalizable case).** For $\lambda = a + bi$, $\lvert e^{\lambda t} \rvert = e^{at}$, which tends to $0$ exactly when $a < 0$. If all real parts are negative, every term $c_ie^{\lambda_it}v_i$ tends to $0$. If some eigenvalue has real part $\ge 0$, the solution $e^{\lambda t}v$ (or its real part) does not tend to $0$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Discrete vs. continuous stability.** For the discrete system $x_{k+1} = Ax_k$ (Lesson 09-06), stability requires $\lvert\lambda_i\rvert < 1$ (inside the unit disk); for the continuous system $x' = Ax$, it requires $\operatorname{Re}\lambda_i < 0$ (the open left half-plane). The two match via the exponential map: $\lvert e^{\lambda} \rvert < 1$ if and only if $\operatorname{Re}\lambda < 0$.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Heat exchange between two rooms).** $A = \begin{bmatrix} -2 & 1 \\ 1 & -2 \end{bmatrix}$ has eigenvalue $-1$ with $v_1 = (1, 1)$ and $-3$ with $v_2 = (1, -1)$. With $x(0) = (3, 1)$: $c_1(1,1) + c_2(1,-1) = (3, 1)$ gives $c_1 = 2$, $c_2 = 1$. So

$$
x(t) = 2e^{-t}\begin{bmatrix} 1 \\ 1 \end{bmatrix} + e^{-3t}\begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

The temperature difference $x_1 - x_2 = 2e^{-3t}$ dies quickly; the average $\tfrac12(x_1 + x_2) = 2e^{-t}$ decays more slowly. After a few minutes the rooms reach nearly the same temperature, and then they cool together toward $0$ along $(1, 1)$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Computing $e^{At}$ via diagonalization).** For $A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$, $p_A(\lambda) = \lambda^2 + 3\lambda + 2 = (\lambda + 1)(\lambda + 2)$, giving $\lambda_1 = -1$ ($v_1 = (1, -1)$) and $\lambda_2 = -2$ ($v_2 = (1, -2)$). With $P = \begin{bmatrix} 1 & 1 \\ -1 & -2 \end{bmatrix}$ and $P^{-1} = \begin{bmatrix} 2 & 1 \\ -1 & -1 \end{bmatrix}$,

$$
e^{At} = P\begin{bmatrix} e^{-t} & 0 \\ 0 & e^{-2t} \end{bmatrix}P^{-1} = \begin{bmatrix} 2e^{-t} - e^{-2t} & e^{-t} - e^{-2t} \\ -2e^{-t} + 2e^{-2t} & -e^{-t} + 2e^{-2t} \end{bmatrix}.
$$

Check at $t = 0$: $e^{A\cdot 0} = I$, and since both eigenvalues are negative, the origin is a stable node.
</div>

## 5. Applications

**A damped spring.** A mass on a damped spring satisfies $y'' + 2\zeta y' + y = 0$. Setting $x = (y, y')$ gives $x' = \begin{bmatrix} 0 & 1 \\ -1 & -2\zeta \end{bmatrix}x$, with eigenvalues $-\zeta \pm \sqrt{\zeta^2 - 1}$. For $\zeta = 0$: a center (oscillates forever); $0 < \zeta < 1$: a stable spiral (damped oscillation, like slightly soft car suspension); $\zeta > 1$: a stable node (returns to equilibrium without oscillating, like a door with a pneumatic closer). Suspension engineers choose $\zeta$ near $1$ (critical damping) so the mass returns to rest as fast as possible without bouncing.

## 6. Exercises and Extensions

### Tier 1: Computational

1. Solve the initial value problem $x' = \begin{bmatrix} -1 & 0 \\ 2 & -3 \end{bmatrix}x$ with $x(0) = \begin{bmatrix} 2 \\ 5 \end{bmatrix}$, and classify the equilibrium $x = 0$.
2. Classify the equilibrium $x = 0$ of $x' = Ax$ for (a) $A = \begin{bmatrix} -2 & 3 \\ -3 & -2 \end{bmatrix}$; (b) $A = \begin{bmatrix} 1 & 2 \\ 3 & 2 \end{bmatrix}$; (c) $A = \begin{bmatrix} 0 & 2 \\ -2 & 0 \end{bmatrix}$.

<details markdown="1">
<summary>Answers & Hints (Tier 1)</summary>

1. Lower triangular, so $\lambda_1 = -1$ ($v_1 = (1, 1)$) and $\lambda_2 = -3$ ($v_2 = (0, 1)$). Since $x(0) = 2v_1 + 3v_2$,
   $$x(t) = 2e^{-t}\begin{bmatrix} 1 \\ 1 \end{bmatrix} + 3e^{-3t}\begin{bmatrix} 0 \\ 1 \end{bmatrix} = \begin{bmatrix} 2e^{-t} \\ 2e^{-t} + 3e^{-3t} \end{bmatrix}.$$
   Both eigenvalues are real and negative: stable node.
2. (a) $\lambda = -2 \pm 3i$: stable spiral. (b) $\lambda^2 - 3\lambda - 4 = 0 \implies \lambda = 4, -1$: saddle (unstable). (c) $\lambda = \pm 2i$: center.

</details>

### Tier 2: Conceptual

3. In a stable node with two distinct negative eigenvalues (such as $\lambda_1 = -1$ and $\lambda_2 = -3$ in Example 1), why do almost all trajectories approach the origin tangent to the direction of $\lambda_1 = -1$ rather than $\lambda_2 = -3$?
4. If $x' = Ax$ has a *center* at $x = 0$ (purely imaginary eigenvalues $\pm bi$), what happens if a tiny amount of friction is added (shifting the real part from $0$ to $-\varepsilon < 0$)?

<details markdown="1">
<summary>Answers & Hints (Tier 2)</summary>

3. As $t \to +\infty$, the factor $e^{-3t}$ decays much faster than $e^{-t}$ ($e^{-3t}/e^{-t} = e^{-2t} \to 0$). Thus whenever $c_1 \ne 0$, the term $c_1 e^{-t} v_1$ dominates, pulling trajectories tangent to $v_1$ (the eigendirection with smaller $\lvert\lambda\rvert$).
4. Shifting $\operatorname{Re}\lambda$ from $0$ to $-\varepsilon < 0$ immediately turns the closed ellipses into inward-winding spirals: the *center* becomes a *stable spiral*. Physically, a center is fragile (not structurally stable).

</details>

### Tier 3: Analytical & Proofs

5. Prove that for any matrix $A$, $\det(e^{At}) = e^{(\operatorname{tr} A)t}$ (hint: prove it first when $A$ is diagonalizable).
6. Let $A$ be skew-symmetric ($A^T = -A$). Prove that for every solution $x(t)$ of $x' = Ax$, the length $\lVert x(t) \rVert$ is constant in time $t$ (trajectories stay on the sphere $\lVert x(t) \rVert = \lVert x(0) \rVert$).

<details markdown="1">
<summary>Answers & Hints (Tier 3)</summary>

5. When $A = PDP^{-1}$, we have $e^{At} = Pe^{Dt}P^{-1}$, so $\det(e^{At}) = \det(e^{Dt}) = \prod_{i=1}^n e^{\lambda_i t} = e^{(\sum \lambda_i)t} = e^{(\operatorname{tr} A)t}$.
6. Differentiate the squared norm:
   $$\frac{d}{dt}\lVert x(t) \rVert^2 = \frac{d}{dt}(x^T x) = (x')^T x + x^T x' = (Ax)^T x + x^T (Ax) = x^T(A^T + A)x = 0$$
   since $A^T + A = 0$. Hence $\lVert x(t) \rVert^2$ is constant.

</details>

### Tier 4: Comparative & Critical Thinking

7. A student analyzes $x' = Ax$ where $\operatorname{tr} A = -4$ and $\det A = -5$. Without finding the eigenvalues, she claims: *"Since $\operatorname{tr} A < 0$, the equilibrium $x = 0$ must be stable!"* Is she right or wrong? Why?

<details markdown="1">
<summary>Answers & Hints (Tier 4)</summary>

She is **wrong**. A negative sum ($\lambda_1 + \lambda_2 = -4 < 0$) does not guarantee both eigenvalues are negative! Since $\det A = \lambda_1 \lambda_2 = -5 < 0$, the eigenvalues must be real with **opposite signs** (specifically $1$ and $-5$). Because $\lambda_1 = 1 > 0$, the origin is a **saddle point** (unstable). Stability of a $2 \times 2$ system requires both $\operatorname{tr} A < 0$ **and** $\det A > 0$.

</details>

### Tier 5: Exploratory

8. Compare the undamped harmonic oscillator $y'' + \omega^2 y = 0$ with the damped oscillator $y'' + 2\zeta \omega y' + \omega^2 y = 0$. Sketch or trace trajectories $(y(t), y'(t))$ in the phase plane, and investigate why the critical value $\zeta = 1$ (where the two eigenvalues coalesce into a repeated root $-\omega$) marks the exact boundary between oscillatory (spiral) and non-oscillatory (node) motion.

**Additional Practice.**

**Exercise 1.** Solve $x' = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}x$, $x(0) = (2, 0)$. Classify the equilibrium.

<details>
<summary>Answer</summary>

Eigenvalues $3$ with $(1, 1)$ and $-1$ with $(1, -1)$. $x(0) = (1,1) + (1,-1)$, so $x(t) = e^{3t}(1, 1) + e^{-t}(1, -1)$. Opposite signs: a saddle, unstable.

</details>

**Exercise 2.** Classify the equilibrium of $x' = Ax$ for (a) $A = \begin{bmatrix} 0 & 1 \\ -4 & 0 \end{bmatrix}$; (b) $A = \begin{bmatrix} -1 & -2 \\ 2 & -1 \end{bmatrix}$; (c) $A = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}$.

<details>
<summary>Answer</summary>

(a) $\lambda^2 + 4 = 0$, $\lambda = \pm 2i$: a center. (b) $\lambda = -1 \pm 2i$: a stable spiral. (c) $\lambda = 3, 1$: an unstable node.

</details>

**Exercise 3.** Compute $e^{At}$ for $A = \begin{bmatrix} -2 & 1 \\ 1 & -2 \end{bmatrix}$.

<details>
<summary>Answer</summary>

$P = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, $P^{-1} = \tfrac12 P$, $e^{At} = \tfrac{1}{2}\begin{bmatrix} e^{-t} + e^{-3t} & e^{-t} - e^{-3t} \\ e^{-t} - e^{-3t} & e^{-t} + e^{-3t} \end{bmatrix}$.

</details>

**Exercise 4.** For $2 \times 2$ matrices, prove: $x = 0$ is stable (all solutions tend to $0$) if and only if $\operatorname{tr} A < 0$ and $\det A > 0$.

<details>
<summary>Answer</summary>

With two real eigenvalues: both negative $\iff$ negative sum and positive product. With a complex pair $a \pm bi$: the product $a^2 + b^2 > 0$ always, and the sum $2a < 0 \iff a < 0$. In both cases the condition is $\operatorname{tr} A < 0$, $\det A > 0$.

</details>

**Exercise 5 (advanced).** For $\zeta = 1$ in the Application, the matrix has the double eigenvalue $-1$ and is not diagonalizable. Check that $y(t) = te^{-t}$ solves $y'' + 2y' + y = 0$.

<details>
<summary>Answer</summary>

$y' = (1 - t)e^{-t}$, $y'' = (t - 2)e^{-t}$. Then $y'' + 2y' + y = (t - 2 + 2 - 2t + t)e^{-t} = 0$. The factor $t$ appears because the matrix is not diagonalizable (a Jordan block, Lesson 09-08).

</details>

**Exercise 6.** Solve $x' = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix} x$ with $x(0) = \begin{bmatrix} 3 \\ 0 \end{bmatrix}$, and classify the equilibrium at $x = 0$.

<details markdown="1">
<summary>Answer</summary>

Eigenvalues $\lambda_1 = 5$ with $v_1 = (1, 1)$ and $\lambda_2 = 2$ with $v_2 = (1, -2)$. Since $x(0) = 2v_1 + v_2$,
$$x(t) = 2e^{5t}\begin{bmatrix} 1 \\ 1 \end{bmatrix} + e^{2t}\begin{bmatrix} 1 \\ -2 \end{bmatrix} = \begin{bmatrix} 2e^{5t} + e^{2t} \\ 2e^{5t} - 2e^{2t} \end{bmatrix}.$$
Both eigenvalues are real and positive, so $x = 0$ is an unstable node.

</details>

**Exercise 7.** Classify the equilibrium at the origin for $x' = Ax$:
(a) $A = \begin{bmatrix} -3 & 1 \\ 0 & -2 \end{bmatrix}$; (b) $A = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}$; (c) $A = \begin{bmatrix} 1 & 4 \\ 2 & -1 \end{bmatrix}$.

<details markdown="1">
<summary>Answer</summary>

(a) $\lambda = -3, -2$ (real, both negative): stable node.
(b) $\lambda = 2 \pm i$ (complex, positive real part): unstable spiral.
(c) $\lambda = \pm 3$ (real, opposite signs): saddle point (unstable).

</details>

**Exercise 8.** Compute $e^{At}$ for $A = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ and directly verify that $\frac{d}{dt}(e^{At}) = A e^{At}$.

<details markdown="1">
<summary>Answer</summary>

Since $A^2 = -I$, $A^3 = -A$, $A^4 = I$, the Taylor series of $e^{At}$ groups into $\cos t$ and $\sin t$:
$$e^{At} = I\cos t + A\sin t = \begin{bmatrix} \cos t & -\sin t \\ \sin t & \cos t \end{bmatrix}.$$
Differentiating: $\frac{d}{dt}(e^{At}) = \begin{bmatrix} -\sin t & -\cos t \\ \cos t & -\sin t \end{bmatrix} = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}\begin{bmatrix} \cos t & -\sin t \\ \sin t & \cos t \end{bmatrix} = A e^{At}$.

</details>

**Exercise 9.** Rewrite the second-order ODE $y'' - 5y' + 6y = 0$ as a first-order system $x' = Ax$ with $x = (y, y')^T$, and solve it using eigenvalues and eigenvectors.

<details markdown="1">
<summary>Answer</summary>

$x' = \begin{bmatrix} 0 & 1 \\ -6 & 5 \end{bmatrix}x$. Characteristic polynomial $\lambda^2 - 5\lambda + 6 = (\lambda - 2)(\lambda - 3)$ gives $\lambda_1 = 2$ with $v_1 = (1, 2)$ and $\lambda_2 = 3$ with $v_2 = (1, 3)$. The general solution is $x(t) = c_1 e^{2t}(1, 2) + c_2 e^{3t}(1, 3)$, so $y(t) = c_1 e^{2t} + c_2 e^{3t}$.

</details>

**Exercise 10.** Find all real values of $k$ for which the origin of $x' = \begin{bmatrix} -2 & k \\ 1 & -3 \end{bmatrix}x$ is asymptotically stable (all solutions approach $0$ as $t \to \infty$).

<details markdown="1">
<summary>Answer</summary>

For a $2 \times 2$ system, asymptotic stability holds if and only if $\operatorname{tr} A < 0$ and $\det A > 0$. Here $\operatorname{tr} A = -5 < 0$ always holds, while $\det A = 6 - k > 0 \iff k < 6$. Thus $k < 6$.

</details>

**Exercise 11 (advanced).** For a diagonalizable matrix $A$, prove that $e^{A(t+s)} = e^{At}e^{As}$ for all $t, s \in \mathbb{R}$, and deduce that $e^{At}$ is always invertible with inverse $e^{-At}$.

<details markdown="1">
<summary>Answer</summary>

Write $A = PDP^{-1}$ with $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Then $e^{At} = Pe^{Dt}P^{-1}$ and
$$e^{At}e^{As} = Pe^{Dt}P^{-1}Pe^{Ds}P^{-1} = Pe^{Dt}e^{Ds}P^{-1} = Pe^{D(t+s)}P^{-1} = e^{A(t+s)}$$
since $e^{\lambda_i t}e^{\lambda_i s} = e^{\lambda_i(t+s)}$. Setting $s = -t$ gives $e^{At}e^{-At} = e^{A \cdot 0} = I$, so $(e^{At})^{-1} = e^{-At}$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $Av = \lambda v$ gives the solution $e^{\lambda t}v$ of $x' = Ax$; for diagonalizable $A$, $x(t) = \sum c_ie^{\lambda_it}v_i$, where the $c_i$ are the coordinates of $x(0)$ in the eigenvector basis.
- $x(t) = e^{At}x(0)$ with $e^{At} = Pe^{Dt}P^{-1}$.
- $2 \times 2$ systems: nodes (real, same sign), saddles (real, opposite signs), spirals (complex), centers (purely imaginary).
- Stable $\iff$ every $\operatorname{Re}\lambda_i < 0$; for $2 \times 2$: $\operatorname{tr} A < 0$ and $\det A > 0$.
</div>
