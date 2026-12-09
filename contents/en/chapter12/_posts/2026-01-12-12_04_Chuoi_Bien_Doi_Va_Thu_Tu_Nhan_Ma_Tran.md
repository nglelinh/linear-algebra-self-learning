---
layout: post
title: "Transformation Chains and the Order of Matrix Products"
chapter: '12'
order: 4
lang: en
categories:
- chapter12
lesson_type: required
excerpt: "Chain model, view and projection matrices as P·V·M in the right order; the view matrix is the inverse of the camera pose; column versus row vector conventions; transforming normals."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- order the model matrix as $M = TRS$ and the chain $PVM$ from object coordinates to the screen;
- build the view matrix $V$ as the inverse of the camera pose, using $(AB)^{-1} = B^{-1}A^{-1}$;
- switch between the column-vector and row-vector conventions, and transform normals with $(M^{-1})^T$.

</div>

## 1. Opening Problem

A programmer wants to scale a chair by $2$, rotate it $90^\circ$ about the vertical axis, and place it at $(3, 0, 0)$ in a room. Writing `M = S * R * T` makes the chair float in a strange place, twice as far away as intended. The bug is not in any single matrix but in the **order of multiplication** — the most common bug in graphics programming.

**Question:** In what order must we multiply model, view, and projection matrices from an object to the screen, and why do surface normals transform differently from points?

## 2. Intuition and Exploration

Under the **column-vector** convention ($p' = Mp$), the vector sits on the far right, so the matrix closest to it acts first. To place an object in the world, you always **scale** ($S$) around its own origin first, then **rotate** ($R$) it in place, and finally **translate** ($T$) it to its target spot in the room: $M = T R S$. If you translate first and scale second, the offset from the origin gets doubled too!

Similarly, when a camera is placed at pose $C = T(c)R_c$, instead of moving the camera, we pull the entire world so the camera sits at the origin looking down its canonical axis — which is the **inverse** transformation $V = C^{-1}$. For surface normals (used in lighting), if an object is stretched along one axis, normals cannot stretch with tangents; they must transform oppositely to remain perpendicular.

{% include interactive-frame.html path="interactives/chapter12/dong_nhat_2d.html?mode=order&lang=en" title="Interactive: T·R differs from R·T" description="The same rotation and translation in two orders give two different results." height="640px" %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Model matrix and the $PVM$ chain).** With the **column-vector** convention ($p' = Mp$), the standard model matrix is

$$
M = T\,R\,S,
$$

and the path of a vertex from object space to the screen is

$$
p_{\text{screen}} \sim P\,V\,M\,p_{\text{object}},
$$

where:
- $M$ (model): object coordinates $\to$ world coordinates;
- $V$ (view): world coordinates $\to$ camera coordinates;
- $P$ (projection): camera coordinates $\to$ image coordinates, followed by the perspective divide (Lesson 12-03).
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (View matrix $V$).** If the camera pose in the world is $C = T(c)R_c$ (rotated by $R_c$ and translated to $c$), the view matrix is the inverse of the camera pose:

$$
V = C^{-1} = (T(c)R_c)^{-1} = R_c^{-1}T(c)^{-1} = R_c^T\,T(-c).
$$
</div>

The order reverses by $(AB)^{-1} = B^{-1}A^{-1}$ (Lesson 03-04): first translate the world so the camera sits at the origin, then rotate back.

**Column vectors vs. row vectors.** Some libraries write points as **row vectors** multiplied on the right: $p'^T = p^TM^T$. Transposing both sides of $p' = TRSp$ gives

$$
p'^T = p^T\,S^T\,R^T\,T^T.
$$

The reading order becomes left to right in order of execution, and every matrix is transposed. Both conventions produce the exact same geometry; bugs happen only when they are mixed.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Transforming normals).** If tangent vectors transform by $A$ (the invertible $3 \times 3$ block of $M$), then normal vectors must transform by $(A^{-1})^T$ to stay perpendicular.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $n^Tt = 0$ for every tangent $t$, then with $n' = (A^{-1})^Tn$ and $t' = At$, we have

$$
n'^Tt' = \big((A^{-1})^Tn\big)^T (At) = n^T A^{-1} A t = n^Tt = 0.
$$
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 ($TRS$ vs. $SRT$).** Let $S = $ scaling by $2$, $R = R_z(90^\circ)$, $T = $ translation by $(3, 0, 0)$, applied to the object point $p = (1, 0, 0)$.

- Correct, $TRSp$: $S$ gives $(2, 0, 0)$, $R$ gives $(0, 2, 0)$, $T$ gives $(3, 2, 0)$.
- Wrong, $SRTp$: $T$ gives $(4, 0, 0)$, $R$ gives $(0, 4, 0)$, $S$ gives $(0, 8, 0)$: the position itself gets scaled and rotated.

The $4 \times 4$ matrix of $TRS$ is

$$
M = \begin{bmatrix} 0 & -2 & 0 & 3 \\ 2 & 0 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix},
$$

where the upper-left $3 \times 3$ block is $RS$ and the last column is the object's position.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (View matrix and normals).**
- **View matrix:** A camera at $c = (0, 0, -5)$ with no rotation ($R_c = I$), looking along the positive $z$ axis, gives $V = T(0, 0, 5)$. The world point $(3, 2, 0)$ from Example 1 has camera coordinates $(3, 2, 5)$ and, with $f = 1$, projects to $(0.6, 0.4)$ on the screen.
- **Normals:** With $A = \operatorname{diag}(2, 1, 1)$, the plane $x + y = 0$ has normal $n = (1, 1, 0)^T$ and tangent $t = (1, -1, 0)^T$. After transformation, $t' = (2, -1, 0)^T$. Transforming the normal "like a point" gives $An = (2, 1, 0)^T$ and $(2, 1, 0) \cdot (2, -1, 0) = 3 \neq 0$ (wrong). Using $(A^{-1})^Tn = (\tfrac12, 1, 0)^T$ gives $1 - 1 = 0$ (correct). For a pure rotation, $(R^{-1})^T = R$, so there is no difference.
</div>

## 5. Applications

**The vertex shader on a GPU.** In every 3D engine (Unity, Unreal, three.js), the program running on the GPU for each vertex (the vertex shader) is essentially two core lines:

- `gl_Position = P * V * M * vec4(pos, 1.0);`
- `normal = normalMatrix * n;`, where `normalMatrix` is $((VM)_{3 \times 3}^{-1})^T$.

All of Chapter 12 — homogeneous coordinates, 3D rotations, perspective projection, and matrix product order — lives in those two lines.

## 6. Exercises and Extensions

### Tier 1: Computational
**Problem 1.1.** For the object point $p = (2, 0, 1)^T$, scaling $S = \operatorname{diag}(2, 2, 2, 1)$, and translation $T(1, -3, 0)$, compute $TSp$ and $STp$.

<details markdown="1">
<summary>Answer</summary>

- $TSp$: $Sp = (4, 0, 2)^T \xrightarrow{T} (5, -3, 2)^T$.
- $STp$: $Tp = (3, -3, 1)^T \xrightarrow{S} (6, -6, 2)^T$.

</details>

### Tier 2: Conceptual
**Problem 2.1.** Why does the normal transformation usually use only the upper-left $3 \times 3$ block $((VM)_{3 \times 3}^{-1})^T$ applied to a direction vector $n$ ($w = 0$)?

<details markdown="1">
<summary>Answer</summary>

A normal is a direction vector ($w = 0$), encoding orientation perpendicular to a surface rather than position. The upper-left $3 \times 3$ block captures all rotation and scaling, which is all that is needed for $(A^{-1})^T n$.

</details>

### Tier 3: Analytical & Proofs
**Problem 3.1.** Prove that if $M = RS$ with $R \in SO(3)$ and $S = \operatorname{diag}(s_x, s_y, s_z)$ ($s_x, s_y, s_z > 0$), then the normal matrix satisfies $(M^{-1})^T = R S^{-1}$.

<details markdown="1">
<summary>Answer</summary>

Since $M = RS$, we have $M^{-1} = S^{-1} R^{-1} = S^{-1} R^T$. Taking the transpose:
$$(M^{-1})^T = (S^{-1} R^T)^T = (R^T)^T (S^{-1})^T = R S^{-1},$$
since $S^{-1}$ is diagonal and therefore symmetric. Thus the normal is scaled inversely by $S^{-1}$ and then rotated by the same $R$.

</details>

### Tier 4: Comparative & Critical Thinking
**Problem 4.1.** Compare two scalings: (a) uniform scaling $S = cI_3$ ($c > 0$) and (b) non-uniform scaling $S = \operatorname{diag}(1, 2, 1)$. In which case can you safely multiply normals directly by $M_{3\times 3}$ (followed by normalization) without getting the wrong direction?

<details markdown="1">
<summary>Answer</summary>

For uniform scaling $A = cR$, $(A^{-1})^T = \frac{1}{c}R = \frac{1}{c^2}A$, which differs only by a positive scalar, so normalizing restores the **exact same direction**. For non-uniform scaling, $An$ and $(A^{-1})^T n$ point in different directions, so $(A^{-1})^T$ is mandatory.

</details>

### Tier 5: Exploratory
**Problem 5.1.** A two-link robot arm has a shoulder rotating by $\theta_1$ followed by an upper arm of length $L_1$, then an elbow rotating by $\theta_2$ followed by a forearm of length $L_2$. Write a product of $3 \times 3$ homogeneous matrices for the position of the robot's hand in the robot's body frame (forward kinematics).

---

**Additional Practice.** The exercises below reinforce the $PVM$ chain, view matrices, row vs. column conventions, and transforming normals.

**Exercise 1.** Write the $3 \times 3$ matrix (2D, homogeneous coordinates) of the chain: scale by $3$, rotate $90^\circ$, move to $(1, 2)$. What is the image of $(1, 1)$?

<details>
<summary>Answer</summary>

$TRS = \begin{bmatrix} 0 & -3 & 1 \\ 3 & 0 & 2 \\ 0 & 0 & 1 \end{bmatrix}$. $(1, 1) \mapsto (-3 + 1, 3 + 2) = (-2, 5)$.

</details>

**Exercise 2.** A camera is placed by $R_c = R_y(180^\circ)$ and then moved to $c = (0, 0, 5)$ (standing at $z = 5$ looking toward the origin). Write $V$ and compute the camera coordinates of the world origin.

<details>
<summary>Answer</summary>

$V = R_c^TT(-c) = R_y(180^\circ)T(0, 0, -5)$ (since $R_y(180^\circ)^T = R_y(180^\circ)$). The origin: $T(0, 0, -5)$ gives $(0, 0, -5)$, then $R_y(180^\circ)$ gives $(0, 0, 5)$: the origin is $5$ units in front of the camera along its viewing axis.

</details>

**Exercise 3.** In the row-vector convention, rewrite $p' = PVMp$.

<details>
<summary>Answer</summary>

$p'^T = p^TM^TV^TP^T$: read left to right in order of execution.

</details>

**Exercise 4.** For $A = \operatorname{diag}(1, 3, 1)$, compute the transformed normal of the plane with normal $n = (0, 1, 1)$, and check it against the tangent $t = (0, 1, -1)$.

<details>
<summary>Answer</summary>

$n' = (A^{-1})^Tn = (0, \tfrac13, 1)$, $t' = At = (0, 3, -1)$, and $n' \cdot t' = 1 - 1 = 0$.

</details>

### Chapter 12 Problem Set (10 Problems)

1. Write the $3\times 3$ 2D homogeneous translation matrix for $(\Delta x, \Delta y) = (4, -3)$.
2. Rotate $(1, 0)$ by $90^\circ$ about the origin, then translate by $(2, 1)$.
3. Reverse the order in Problem 2 and compare results.
4. Express a rotation by $\theta$ about an arbitrary pivot $(c_x, c_y)$ as a product of three $3\times 3$ matrices.
5. Write the $4\times 4$ rotation matrix about the $z$-axis by angle $\theta$.
6. Apply $T(0, 0, -5) R_y(\pi/2)$ to $(1, 0, 0, 1)^T$.
7. Write a $4\times 4$ perspective projection matrix before homogeneous division.
8. Verify $R_z(\alpha) R_z(\beta) = R_z(\alpha + \beta)$.
9. Why do direction vectors use homogeneous coordinate $w = 0$ instead of $w = 1$?
10. Find the inverse of $T(a, b, c)$.

<details markdown="1">
<summary>Answers & Hints (Chapter 12)</summary>

1. $\begin{pmatrix} 1 & 0 & 4 \\ 0 & 1 & -3 \\ 0 & 0 & 1 \end{pmatrix}$.
2. $(2, 2)$.
3. $(-1, 3)$.
4. $T(c_x, c_y) R(\theta) T(-c_x, -c_y)$.
5. Block diagonal with $R_2(\theta)$ and $I_2$.
6. $(0, 0, -6, 1)^T$.
7. Put $1/d$ in the $(4, 3)$ entry so $w = z/d$.
8. Angle addition identities.
9. So translations leave direction vectors unchanged.
10. $T(-a, -b, -c)$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Column vectors: the first transformation goes on the right; the model matrix is $M = TRS$.
- The chain to the screen: $p \sim PVMp_{\text{object}}$.
- The view matrix is $V = (T(c)R_c)^{-1} = R_c^TT(-c)$.
- Row vectors: $p'^T = p^TM^TV^TP^T$, with every matrix transposed.
- Normals transform by $(A^{-1})^T$.
</div>
