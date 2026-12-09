---
layout: post
title: "Perspective Projection and the Camera"
chapter: '12'
order: 3
lang: en
categories:
- chapter12
lesson_type: required
excerpt: "A pinhole camera maps (x, y, z) to (fx/z, fy/z); write the projection as a 3×4 matrix in homogeneous coordinates, the intrinsic matrix K, and vanishing points of parallel lines."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- set up the pinhole camera model and the projection formula $(x, y, z) \mapsto (fx/z, fy/z)$;
- write perspective projection as a $3 \times 4$ matrix in homogeneous coordinates, with the intrinsic matrix $K$ converting to pixels;
- find the vanishing point of a family of parallel lines, and distinguish perspective from orthographic projection.

</div>

## 1. Opening Problem

Stand between railway tracks and look into the distance: the two parallel rails seem to meet at the horizon, and distant streetlights look much smaller than nearby ones. Both effects come from a single division: the image of a point on the screen scales inversely with $z$, where $z$ is the distance along the viewing direction. Division is not linear, yet homogeneous coordinates (Lesson 12-01) turn the entire projection prior to division into matrix multiplication.

**Question:** How can we represent a camera's perspective projection with a $3 \times 4$ matrix, and why do parallel lines in 3D converge to a single vanishing point in the image?

## 2. Intuition and Exploration

Place the pinhole at the origin, looking along the positive $z$ axis, with the image plane at $z = f$ ($f > 0$). A light ray from $P = (x, y, z)$ through the pinhole to the image plane forms two similar right triangles: one with legs $(x, z)$ and one with legs $(x', f)$. By similar triangles, $x'/f = x/z \implies x' = fx/z$, and similarly $y' = fy/z$.

In homogeneous coordinates, we do not divide by $z$ immediately; instead, we store $z$ in the third entry $W = z$ via a linear $3 \times 4$ matrix, saving the nonlinear "perspective divide" for the very last step. Any family of parallel lines with direction $d$ heads toward the same **point at infinity** $(d_x, d_y, d_z, 0)$ — and the image of that point at infinity is precisely their **vanishing point**!

{% include interactive-frame.html path="interactives/chapter12/khoi_lap_phuong_3d.html?mode=cam&lang=en" title="Interactive: camera and perspective projection" description="Change focal length f and distance d, switch perspective on or off and watch the image." height="660px" %}

### Short video: A pinhole camera looks at a cube

{% include reel.html src="perspective-cube.mp4" caption="Virtual image plane z = f = 2. Box: the front face z = 4 projects to a square of half-side 1/2, the back face z = 6 to half-side 1/3. The four edges joining the two faces meet at the vanishing point (0; 0). Moving the box farther makes its image smaller. Pixel conversion: f = 800, center (640; 360). Silent version; on-screen text in Vietnamese." %}

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 1 (Pinhole camera and projection matrix).** With the camera at the origin looking along the positive $z$ axis and image plane $z = f$ ($f > 0$ is the **focal length**), perspective projection maps $P = (x, y, z)^T$ ($z > 0$) to $(x', y') = (fx/z, fy/z)$. In homogeneous coordinates:

$$
\begin{bmatrix} X \\ Y \\ W \end{bmatrix} = \begin{bmatrix} f & 0 & 0 & 0 \\ 0 & f & 0 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix}\begin{bmatrix} x \\ y \\ z \\ 1 \end{bmatrix} = \begin{bmatrix} fx \\ fy \\ z \end{bmatrix}, \qquad (x', y') = \left(\frac{X}{W}, \frac{Y}{W}\right).
$$
</div>

All the nonlinearity sits in the final "divide by $W$" step (the perspective divide). Everything before it is pure linear algebra.

<div class="textbook-definition" markdown="1">
**Definition 2 (Intrinsic matrix $K$ and full camera matrix).** A digital sensor places its origin at an image corner and measures in pixels. With focal lengths $f_x, f_y$ (pixels) and principal point $(c_x, c_y)$, the **intrinsic matrix** is

$$
K = \begin{bmatrix} f_x & 0 & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}, \qquad \begin{bmatrix} u \\ v \\ 1 \end{bmatrix} \sim K\begin{bmatrix} x \\ y \\ z \end{bmatrix},
$$

where $\sim$ means equal after dividing by the last coordinate. If the camera has orientation $R$ and translation $t$ such that a world point $P_w$ has camera coordinates $P = RP_w + t$, the full $3 \times 4$ **camera matrix** is $K[R \mid t]$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Vanishing points).** Lines $P + sd$ with a common direction $d$, $d_z \neq 0$, project to lines through one common point, the **vanishing point** $\left(\dfrac{fd_x}{d_z}, \dfrac{fd_y}{d_z}\right)$, independent of $P$. If $d_z = 0$ (lines parallel to the image plane), the images stay parallel.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The image of $P + sd$ is $\left(\dfrac{f(P_x + sd_x)}{P_z + sd_z}, \dfrac{f(P_y + sd_y)}{P_z + sd_z}\right)$. Dividing numerator and denominator by $s$ and letting $s \to \infty$ gives $\left(\dfrac{fd_x}{d_z}, \dfrac{fd_y}{d_z}\right)$. In homogeneous coordinates, the point at infinity in direction $d$ is $(d_x, d_y, d_z, 0)^T$ (a direction vector, $w = 0$), and the projection matrix sends it to $(fd_x, fd_y, d_z)^T$.
</div>

**Orthographic projection.** Dropping the division, $(x, y, z) \mapsto (x, y)$ is **orthographic projection** (the linear matrix $\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}$). Parallel lines stay parallel, and objects do not shrink with distance. Technical drawings and many strategy games use orthographic projection; photographs and human vision are perspective.

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Converting to pixels).** A camera has $f_x = f_y = 800$ pixels and principal point $(640, 360)$ (a $1280 \times 720$ image). The point $P = (0.5, -0.2, 4)$ (meters) gives

$$
u = 800 \cdot \frac{0.5}{4} + 640 = 740, \qquad v = 800 \cdot \frac{-0.2}{4} + 360 = 320.
$$

Move the point twice as far, $P = (0.5, -0.2, 8)$: $(u, v) = (690, 340)$, closer to the image center $(640, 360)$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (A box and vanishing points).** A box has front face the square with corners $(\pm1, \pm1, 4)$ and back face $(\pm1, \pm1, 6)$; the focal length is $f = 2$. The front face projects to the square with corners $(\pm\tfrac12, \pm\tfrac12)$, the back face to the smaller square $(\pm\tfrac13, \pm\tfrac13)$. The four edges joining the faces have direction $d = (0, 0, 1)$, so their extensions meet at the vanishing point $(0, 0)$, matching Theorem 1.
</div>

## 5. Applications

- **Augmented reality (AR).** To place a virtual object on a table in a video, an app estimates $K$ (calibrating the camera once) and $[R \mid t]$ (every frame), then projects the virtual object's vertices with $K[R \mid t]$.
- **Stereo cameras.** Two parallel cameras a baseline $B$ apart see a point at depth $z$; its images are shifted by $d = fB/z$ pixels (the disparity). Measuring $d$ gives $z = fB/d$: this is how dual phone cameras and self-driving cars compute 3D depth maps.

## 6. Exercises and Extensions

### Tier 1: Computational
**Problem 1.1.** Given $f = 3$ and a camera-space point $P = (4, -6, 12)^T$, find its projected coordinates $(x', y')$ using the $3 \times 4$ projection matrix and perspective divide.

<details markdown="1">
<summary>Answer</summary>

$$\begin{bmatrix} 3 & 0 & 0 & 0 \\ 0 & 3 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix}\begin{bmatrix} 4 \\ -6 \\ 12 \\ 1 \end{bmatrix} = \begin{bmatrix} 12 \\ -18 \\ 12 \end{bmatrix} \implies (x', y') = \left(\frac{12}{12}, \frac{-18}{12}\right) = (1, -1.5).$$

</details>

### Tier 2: Conceptual
**Problem 2.1.** On a flat road $y = -1.5$ m, lane markings run parallel to the $z$ axis at horizontal offsets $x = -2, 0, 2$. Why do all three lane lines converge to the exact same point in the image, and what is that vanishing point?

<details markdown="1">
<summary>Answer</summary>

All three lane lines share the same direction vector $d = (0, 0, 1)^T$. By Theorem 1, the vanishing point depends only on $d$ and not on the base point $P$, so all three converge to $(fd_x/d_z, fd_y/d_z) = (0, 0)$ (or the principal point $(c_x, c_y)$ in pixels).

</details>

### Tier 3: Analytical & Proofs
**Problem 3.1.** Show that the intrinsic matrix $K = \begin{bmatrix} f_x & 0 & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}$ ($f_x, f_y > 0$) is invertible, and find $K^{-1}$ (used to back-project a pixel $(u, v, 1)^T$ into a normalized 3D ray $(x/z, y/z, 1)^T$).

<details markdown="1">
<summary>Answer</summary>

$\det K = f_x f_y \neq 0$, so $K$ is invertible. Solving $u = f_x \tilde{x} + c_x$ and $v = f_y \tilde{y} + c_y$ gives $\tilde{x} = \frac{u - c_x}{f_x}$ and $\tilde{y} = \frac{v - c_y}{f_y}$, so
$$K^{-1} = \begin{bmatrix} 1/f_x & 0 & -c_x/f_x \\ 0 & 1/f_y & -c_y/f_y \\ 0 & 0 & 1 \end{bmatrix}.$$

</details>

### Tier 4: Comparative & Critical Thinking
**Problem 4.1.** Compare **perspective projection** and **orthographic projection** across three criteria: (a) linearity, (b) preservation of parallel lines, and (c) depth perception.

<details markdown="1">
<summary>Answer</summary>

- (a) Orthographic projection is purely linear; perspective projection is linear in homogeneous coordinates only before dividing by $W$, and becomes nonlinear after dividing by $z$.
- (b) Orthographic projection keeps parallel lines parallel; perspective projection sends parallel lines not parallel to the image plane to lines meeting at a vanishing point.
- (c) Orthographic projection keeps object size constant regardless of $z$; perspective projection scales size by $1/z$, giving natural depth cues.

</details>

### Tier 5: Exploratory
**Problem 5.1.** A photograph of a skyscraper taken from street level tilted upward shows the vertical edges of the building converging to a vanishing point high above. Explain this using the direction vector $d$ of vertical edges in the tilted camera's coordinate frame ($R_x(\alpha)$).

---

**Additional Practice.** The exercises below reinforce pixel projection, vanishing points, and camera extrinsic matrices.

**Exercise 1.** With $f = 1$, project the points $(2, 1, 5)$ and $(4, 2, 10)$. What do you notice?

<details>
<summary>Answer</summary>

Both give $(0.4, 0.2)$: the two points lie on the same ray through the pinhole, so they share an image. The homogeneous coordinates $(X, Y, W)$ and $(2X, 2Y, 2W)$ represent the same point.

</details>

**Exercise 2.** Find the vanishing point of lines with direction $d = (1, 1, 2)$ when $f = 2$.

<details>
<summary>Answer</summary>

$\left(\tfrac{2 \cdot 1}{2}, \tfrac{2 \cdot 1}{2}\right) = (1, 1)$.

</details>

**Exercise 3.** Show that perspective projection does not preserve midpoints: take $A = (0, 0, 2)$, $B = (2, 0, 6)$, $f = 1$.

<details>
<summary>Answer</summary>

Images: $A' = (0, 0)$, $B' = (\tfrac13, 0)$, with midpoint $(\tfrac16, 0)$. The midpoint $M = (1, 0, 4)$ has image $(\tfrac14, 0) \neq (\tfrac16, 0)$. Projection maps lines to lines but does not preserve length ratios.

</details>

**Exercise 4.** Two cameras are $B = 0.12$ m apart with $f = 700$ pixels. A point has disparity $d = 21$ pixels. Find its depth.

<details>
<summary>Answer</summary>

$z = fB/d = 700 \cdot 0.12/21 = 4$ m.

</details>

**Exercise 5.** A camera has intrinsic matrix $K = \begin{bmatrix} 500 & 0 & 320 \\ 0 & 500 & 240 \\ 0 & 0 & 1 \end{bmatrix}$ (in pixels). Where does the camera-space point $X_c = (1, -0.4, 5)^T$ project in pixel coordinates $(u, v)$?

<details markdown="1">
<summary>Answer</summary>

Multiplying gives $K X_c = \begin{bmatrix} 500(1) + 320(5) \\ 500(-0.4) + 240(5) \\ 5 \end{bmatrix} = \begin{bmatrix} 2100 \\ 1000 \\ 5 \end{bmatrix}$. Dividing by $W = 5$ yields pixel coordinates $(u, v) = (420, 200)$.

</details>

**Exercise 6.** With $f = 1$, find the vanishing point of parallel lines with direction $d = (3, -2, 6)$, and check that $p(t) = (3t, -2t, 6t + 1)$ approaches this point as $t \to \infty$.

<details markdown="1">
<summary>Answer</summary>

The vanishing point is $(f d_x / d_z,\, f d_y / d_z) = (3/6,\, -2/6) = (0.5,\, -1/3)$. The projection of $p(t)$ is
$$\left(\frac{3t}{6t + 1},\, \frac{-2t}{6t + 1}\right) \xrightarrow{t \to \infty} \left(\frac{1}{2},\, -\frac{1}{3}\right).$$

</details>

**Exercise 7.** Prove that two $3$D points $P_1 = (X_1, Y_1, Z_1)$ and $P_2 = (X_2, Y_2, Z_2)$ with $Z_1, Z_2 > 0$ project to the same point on the image plane $z = f$ if and only if they lie on the same ray from the origin $(0, 0, 0)$.

<details markdown="1">
<summary>Answer</summary>

They have the same image $\iff \frac{f X_1}{Z_1} = \frac{f X_2}{Z_2}$ and $\frac{f Y_1}{Z_1} = \frac{f Y_2}{Z_2}$. Letting $k = Z_2 / Z_1 > 0$, this is equivalent to $X_2 = k X_1$, $Y_2 = k Y_1$, $Z_2 = k Z_1$, i.e., $P_2 = k P_1$ ($k > 0$), meaning both lie on the same ray from the origin.

</details>

**Exercise 8.** A camera has optical center at world coordinates $C = (0, 0, 10)^T$ and rotation $R = R_y(90^\circ) = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}$ (mapping world to camera coordinates via $X_c = R(X_w - C) = R X_w + t$). Compute $t = -RC$ and write the extrinsic matrix $[R \mid t]$.

<details markdown="1">
<summary>Answer</summary>

$t = -RC = -\begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}\begin{bmatrix} 0 \\ 0 \\ 10 \end{bmatrix} = \begin{bmatrix} -10 \\ 0 \\ 0 \end{bmatrix}$. The extrinsic matrix is
$$[R \mid t] = \begin{bmatrix} 0 & 0 & 1 & -10 \\ 0 & 1 & 0 & 0 \\ -1 & 0 & 0 & 0 \end{bmatrix}.$$

</details>

**Exercise 9.** Explain geometrically why perspective projection maps any $3$D straight line (not passing through the camera center) to a $2$D straight line on the image plane.

<details markdown="1">
<summary>Answer</summary>

A $3$D line not passing through the origin (pinhole) together with the origin uniquely spans a plane through the origin in $\mathbb{R}^3$. The intersection of this plane with the image plane $z = f$ is a $2$D line; every projection ray from the origin to a point on the $3$D line lies in this plane, so all projected points lie on that $2$D line.

</details>

**Exercise 10 (advanced).** In stereo vision with baseline $B$, focal length $f$ (pixels), and disparity $d$ (pixels), depth is $z = fB/d$. Differentiate to show $\lvert dz / dd \rvert = z^2/(fB)$, and compute the depth uncertainty $\Delta z$ when $f = 800$ px, $B = 0.1$ m, $z = 10$ m, and disparity error is $\Delta d = 0.5$ px.

<details markdown="1">
<summary>Answer</summary>

Differentiating $z(d) = fB d^{-1}$ gives $\frac{dz}{dd} = -\frac{fB}{d^2} = -\frac{z^2}{fB}$, so $\left\lvert \frac{dz}{dd} \right\rvert = \frac{z^2}{fB}$ (error grows quadratically with distance). Substituting the numbers:
$$\Delta z \approx \frac{z^2}{fB}\Delta d = \frac{10^2}{800 \cdot 0.1} \cdot 0.5 = \frac{100}{80} \cdot 0.5 = 0.625\text{ m}.$$

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Pinhole camera: $(x, y, z) \mapsto (fx/z, fy/z)$; in homogeneous coordinates, a $3 \times 4$ matrix followed by division by $W$.
- The intrinsic matrix $K$ converts to pixels; the full camera matrix is $K[R \mid t]$.
- Parallel lines with direction $d$ converge to the vanishing point $(fd_x/d_z, fd_y/d_z)$, the image of the point at infinity $(d, 0)$.
- Orthographic projection drops the division: it is linear and keeps lines parallel.
</div>
