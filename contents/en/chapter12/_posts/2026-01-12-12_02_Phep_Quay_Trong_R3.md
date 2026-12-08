---
layout: post
title: "Rotations in R³"
chapter: '12'
order: 2
lang: en
categories:
- chapter12
lesson_type: required
excerpt: "Rotation matrices about the coordinate axes, Rodrigues' formula for an arbitrary axis, and why 3D rotations do not commute."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- write the rotation matrices about the $x$, $y$ and $z$ axes;
- use Rodrigues' formula to write the rotation about an arbitrary axis, and read the axis and angle from a rotation matrix;
- show by example that 3D rotations do not commute.

</div>

## A motivating example

Lay a book face up on a table. Rotate it $90^\circ$ about the axis pointing toward you, then $90^\circ$ about the vertical axis. Take a second book and do the same two steps in the opposite order. The two books end up in different poses. In 2D, all rotations about the origin commute ($R(\alpha)R(\beta) = R(\alpha + \beta)$); in 3D they do not. Matrices explain exactly why.

## Rotations about the coordinate axes

A rotation by $\theta$ about a coordinate axis fixes that axis and rotates the perpendicular plane as in 2D (by the right-hand rule: thumb along the positive axis, fingers show the direction of rotation):

$$
R_x(\theta) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\theta & -\sin\theta \\ 0 & \sin\theta & \cos\theta \end{bmatrix}, \quad R_y(\theta) = \begin{bmatrix} \cos\theta & 0 & \sin\theta \\ 0 & 1 & 0 \\ -\sin\theta & 0 & \cos\theta \end{bmatrix}, \quad R_z(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}.
$$

Note the signs in $R_y$: following the cycle $x \to y \to z \to x$, the plane perpendicular to the $y$ axis is ordered $(z, x)$, so the positive $\sin\theta$ sits in the upper right.

<div class="textbook-definition" markdown="1">
**Definition.** A $3 \times 3$ matrix $R$ is a **rotation matrix** if $R^TR = I$ and $\det R = 1$. The set of rotation matrices is denoted $SO(3)$.
</div>

An orthogonal matrix with $\det = -1$ is a rotation combined with a reflection (Lesson 07-07). A product of rotations is a rotation.

## Non-commutativity

<div class="textbook-example" markdown="1">
**Example 1.** With $A = R_x(90^\circ) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 0 & -1 \\ 0 & 1 & 0 \end{bmatrix}$ and $B = R_z(90^\circ) = \begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}$:

$$
AB = \begin{bmatrix} 0 & -1 & 0 \\ 0 & 0 & -1 \\ 1 & 0 & 0 \end{bmatrix}, \qquad BA = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}.
$$

Look at $e_1$: $ABe_1 = Ae_2 = e_3$, while $BAe_1 = Be_1 = e_2$. Different orders give different results.
</div>

## Rotation about an arbitrary axis: Rodrigues' formula

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Rodrigues).** The rotation by $\theta$ about the axis with unit vector $k = (k_1, k_2, k_3)$ has matrix

$$
R = I + \sin\theta\,K + (1 - \cos\theta)\,K^2, \qquad K = \begin{bmatrix} 0 & -k_3 & k_2 \\ k_3 & 0 & -k_1 \\ -k_2 & k_1 & 0 \end{bmatrix},
$$

where $Kv = k \times v$ (the cross product).
</div>

<div class="textbook-proof" markdown="1">
**Proof sketch.** Split $v = (k \cdot v)k + v_\perp$. The component along the axis stays fixed. In the plane perpendicular to $k$, the perpendicular vectors $v_\perp$ and $k \times v$ have the same length, and the rotation gives $v_\perp \mapsto \cos\theta\,v_\perp + \sin\theta\,(k \times v)$. Since $K^2v = k \times (k \times v) = -v_\perp$, we get $Rv = v + \sin\theta\,Kv + (1 - \cos\theta)K^2v$, which is the formula.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** Rotate by $120^\circ$ about $k = \tfrac{1}{\sqrt3}(1, 1, 1)$. Here $\sin\theta = \tfrac{\sqrt3}{2}$, $1 - \cos\theta = \tfrac32$, and $K^2 = kk^T - I$. Substituting gives

$$
R = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix},
$$

the permutation $e_1 \to e_2 \to e_3 \to e_1$. This is exactly $BA$ from Example 1: the product of two $90^\circ$ rotations about coordinate axes is a $120^\circ$ rotation about the diagonal.
</div>

**Reading the axis and angle from a matrix.** Every $R \in SO(3)$ is a rotation about some axis (Euler's theorem): the axis is the eigenvector for eigenvalue $1$, and the angle satisfies $\operatorname{tr} R = 1 + 2\cos\theta$. For $R$ in Example 2: $\operatorname{tr} R = 0$, so $\cos\theta = -\tfrac12$, $\theta = 120^\circ$. The other eigenvalues are $e^{\pm i\theta}$ (Lesson 09-05).

## Application: Euler angles, gimbal lock and quaternions

Aircraft and cameras often describe orientation with three **yaw–pitch–roll** angles: $R = R_z(\psi)R_y(\vartheta)R_x(\varphi)$. This is intuitive but has a singularity: at $\vartheta = 90^\circ$, the other two rotation axes coincide and one degree of freedom is lost (**gimbal lock**, a situation Apollo astronauts had to actively avoid). That is why graphics engines and control systems store and interpolate rotations as unit **quaternions** $q = (\cos\tfrac\theta2, \sin\tfrac\theta2\,k)$, converting to the Rodrigues matrix when points must be multiplied.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter12/khoi_lap_phuong_3d.html?mode=rot&lang=en" title="Interactive: rotating a cube in R³" description="Drag α, β, γ, see the rotation matrix R and compare two multiplication orders." height="660px" %}

## Exercises

**Exercise 1.** Check that $R_y(\theta)$ is a rotation matrix ($R^TR = I$, $\det R = 1$) and compute $R_y(90^\circ)e_3$.

<details>
<summary>Answer</summary>

The columns are orthonormal and $\det = \cos^2\theta + \sin^2\theta = 1$. $R_y(90^\circ)e_3 = $ column 3 $= (1, 0, 0) = e_1$: rotating about $y$ takes $z$ to $x$, matching the cycle $z \to x$.

</details>

**Exercise 2.** Show by a numerical example that $R_x(90^\circ)R_y(90^\circ) \neq R_y(90^\circ)R_x(90^\circ)$.

<details>
<summary>Answer</summary>

Take $e_3$: $R_y(90^\circ)e_3 = e_1$ and $R_x(90^\circ)e_1 = e_1$, so $R_xR_ye_3 = e_1$. But $R_x(90^\circ)e_3 = -e_2$ and $R_y(90^\circ)(-e_2) = -e_2$, so $R_yR_xe_3 = -e_2 \neq e_1$.

</details>

**Exercise 3.** Find the axis and angle of the rotation $R = \begin{bmatrix} 0 & -1 & 0 \\ 0 & 0 & -1 \\ 1 & 0 & 0 \end{bmatrix}$ ($AB$ from Example 1).

<details>
<summary>Answer</summary>

$\operatorname{tr} R = 0$, so $\theta = 120^\circ$. Solving $Rv = v$: $-v_2 = v_1$, $-v_3 = v_2$, $v_1 = v_3$, giving $v = (1, -1, 1)$. The axis is $\tfrac{1}{\sqrt3}(1, -1, 1)$.

</details>

**Exercise 4 (programming).** Draw the cube $[-1, 1]^3$ (12 edges) with NumPy and Matplotlib, rotate it by $R_z(30^\circ)R_x(20^\circ)$ and project it orthographically onto the $xy$ plane.

<details>
<summary>Answer</summary>

Build the $8 \times 3$ array of vertices $(\pm1, \pm1, \pm1)$; an edge joins two vertices differing in exactly one coordinate. Compute `P = V @ R.T` (each row is a vertex, so multiply by $R^T$ on the right) and draw `plt.plot` on the first two columns for each pair of vertices.

</details>

## Extra Practice: 3D Rotations (10 Problems)

1. Rotate $(0, 1, 0)^T$ by $90^\circ$ around the $x$-axis.
2. Rotate $(1, 0, 0)^T$ by $90^\circ$ around the $y$-axis.
3. Show $R_x(\pi/2) R_y(\pi/2) \ne R_y(\pi/2) R_x(\pi/2)$ on $(1, 0, 0)^T$.
4. Explain why every proper rotation in $SO(3)$ satisfies $\det(R) = +1$.
5. Relate $\text{tr}(R)$ to the rotation angle $\theta$ for $R \in SO(3)$.
6. Find the rotation angle of $R = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}$.
7. Find the rotation axis of $R$ in Problem 6.
8. Prove Euler's rotation theorem: every $R \in SO(3)$ has eigenvalue $\lambda = 1$.
9. Verify Rodrigues' formula around $u = (0, 0, 1)^T$ gives $R_z(\theta)$.
10. What causes gimbal lock in Euler angles?

<details markdown="1">
<summary>Answers & Hints</summary>

1. $(0, 0, 1)^T$.
2. $(0, 0, -1)^T$.
3. Outputs $(0, 1, 0)^T$ vs. $(0, 0, -1)^T$.
4. Continuous path from $I$ in $O(3)$.
5. $\text{tr}(R) = 1 + 2\cos\theta$.
6. $120^\circ$.
7. $\tfrac{1}{\sqrt{3}}(1, 1, 1)^T$.
8. Odd degree + conjugate pair product $1$ leaves real eigenvalue $+1$.
9. $I + \sin\theta [u]_\times + (1-\cos\theta)[u]_\times^2$ reduces to $R_z(\theta)$.
10. At $\pm 90^\circ$ pitch, two rotation axes align and lose a degree of freedom.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $R_x$, $R_y$, $R_z$ fix one axis and rotate the perpendicular plane; mind the signs in $R_y$.
- Rotation matrices: $R^TR = I$, $\det R = 1$; products of rotations are rotations.
- Rodrigues: $R = I + \sin\theta\,K + (1 - \cos\theta)K^2$; the axis is the eigenvector for $1$, and $\operatorname{tr} R = 1 + 2\cos\theta$.
- 3D rotations do not commute; Euler angles suffer gimbal lock, so practice uses quaternions.
</div>
