---
layout: post
title: "Analytic Geometry Final Exam (MATH1405), Semester 1, 2026–2027 — Ho Chi Minh City University of Education"
chapter: "16"
order: 5
lang: en
categories:
- chapter16
---

<style>
.exam-compact { font-size: 0.97em; }
.exam-compact h2 { margin: 1.1em 0 0.4em; font-size: 1.25em; }
.exam-compact p, .exam-compact ul { margin: 0.3em 0; }
.exam-gallery { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; margin: 6px 0; }
.exam-gallery figure { margin: 0; text-align: center; }
.exam-gallery img { width: 100%; height: auto; border: 1px solid #d0d7de; border-radius: 4px; display: block; }
.exam-gallery figcaption { font-size: 0.85em; color: #57606a; margin-top: 2px; }
.exam-gallery-single { grid-template-columns: minmax(0, 560px); }
.exam-compact table { font-size: 0.92em; margin: 6px 0; }
.exam-compact th, .exam-compact td { padding: 2px 8px; }
.exam-compact details { border: 1px solid #d0d7de; border-radius: 6px; padding: 4px 10px; margin: 6px 0; }
.exam-compact details[open] { background: #fafbfc; }
.exam-compact summary { cursor: pointer; font-weight: 600; padding: 2px 0; }
.exam-compact summary .exam-refs { font-weight: 400; font-size: 0.9em; color: #57606a; }
.exam-compact details > ul { padding-left: 1.2em; }
.exam-compact details li { margin: 0.35em 0; }
.exam-compact details li > ul { margin: 0.1em 0; }
@media (max-width: 560px) { .exam-gallery { grid-template-columns: 1fr; } }
</style>

<div class="exam-compact" markdown="1">

<p class="exam-note"><small>Language: <a href="{{ '/contents/vi/chapter16/05_DHSP_TPHCM_MATH1405_Hinh_Hoc_Giai_Tich_HK1_2026_2027/' | relative_url }}">Tiếng Việt</a> · <strong>English</strong></small></p>

Ho Chi Minh City University of Education, Faculty of Mathematics and Informatics · Analytic Geometry (MATH1405) · Final exam, semester 1, academic year 2026–2027 · 90 minutes · closed book · 4 written problems (10 points). The problems, in Vietnamese, are shown in the original image below.

## 1. Original exam

<div class="exam-gallery exam-gallery-single">
<figure><a href="{{ site.baseurl }}/img/chapter16/dhsp-tphcm-math1405-hinh-hoc-giai-tich-hk1-2026-2027.jpg" target="_blank" rel="noopener"><img src="{{ site.baseurl }}/img/chapter16/dhsp-tphcm-math1405-hinh-hoc-giai-tich-hk1-2026-2027.jpg" alt="Analytic Geometry exam MATH1405, Ho Chi Minh City University of Education, semester 1, 2026–2027" loading="lazy" width="1400" height="1985"></a><figcaption>MATH1405 · Semester 1, 2026–2027</figcaption></figure>
</div>

<p class="exam-note"><small>Click the image to view it at full size.</small></p>

**Summary of the problems.**

1. (2 points) Given $$\vec u\wedge(\vec v\wedge\vec w)=(\vec u\cdot\vec w)\vec v-(\vec u\cdot\vec v)\vec w$$: (a) without coordinates, prove that $$[\vec u,\vec v,\vec w]^{2}$$ equals the Gram determinant of $$\vec u,\vec v,\vec w$$; (b) prove the Cayley–Menger formula for the volume $$V$$ of a tetrahedron $$ABCD$$.
2. (3 points) In an affine frame $$(Oxy)$$, $$(C): 2x^{2}+2xy+y^{2}-10x-6y+12=0$$. (a) For $$M$$ moving on $$x=4$$, show that two distinct tangents $$MP$$, $$MQ$$ to $$(C)$$ pass through $$M$$. (b) Show that $$PQ$$ passes through a fixed point $$I$$ and find $$I$$. (c) Reduce the equation by an affine change of frame and name $$(C)$$.
3. (3 points) In an orthonormal frame $$(Oxyz)$$, $$(S): 4x^{2}+4y^{2}+2z^{2}-2xy+2xz+2yz-2x-12y-2z+8=0$$. (a) Find the centre of symmetry $$I$$. (b) Find all planes through $$I$$ that cut $$(S)$$ in a circle of radius 1. (c) Reduce the equation by rotation and translation and name $$(S)$$.
4. (2 points) In an affine frame $$(Oxyz)$$, $$(S): 2x^{2}+y^{2}-7z^{2}+4xy+4xz-2yz-6x-2y+4z+7=0$$. (a) Write the diametral plane of $$(S)$$ conjugate to the direction $$(1,0,0)$$. (b) Show that all diametral planes of $$(S)$$ contain a fixed direction, and find it.

## 2. Answers and reference lessons

| Problem | Answer | Topic | Reference lesson |
|---:|:---|---|---|
| [1a](#g1) | $$\lvert\vec u,\vec v,\vec w\rvert^{2}=\det G(\vec u,\vec v,\vec w)$$, where $$G$$ is the Gram matrix of the three vectors | Scalar triple product, Gram determinant | [04-01]({{ '/contents/en/chapter04/04_01_Dinh_Thuc_Qua_Dien_Tich_Va_The_Tich/' | relative_url }}), [04-05]({{ '/contents/en/chapter04/04_05_Dinh_Thuc_Cua_Tich_Va_Y_Nghia_Hinh_Hoc/' | relative_url }}) |
| [1b](#g1) | The Cayley–Menger formula holds; the Cayley–Menger determinant equals $$8\det G$$ | Volume of a tetrahedron | [04-01]({{ '/contents/en/chapter04/04_01_Dinh_Thuc_Qua_Dien_Tich_Va_The_Tich/' | relative_url }}), [04-02]({{ '/contents/en/chapter04/04_02_Tinh_Chat_Cua_Dinh_Thuc/' | relative_url }}) |
| [2a](#g2) | The polar of $$M(4,t)$$ always meets $$(C)$$ at two distinct points | Tangents, polar of a conic | [10-03]({{ '/contents/en/chapter10/10_03_Dang_Toan_Phuong_Va_Duong_Muc/' | relative_url }}), [01-03]({{ '/contents/en/chapter01/01_03_Duong_Thang_Va_Mat_Phang/' | relative_url }}) |
| [2b](#g2) | $$I\left(\dfrac{5}{2},\dfrac{1}{2}\right)$$, the pole of the line $$x=4$$ | Pole and polar | [10-03]({{ '/contents/en/chapter10/10_03_Dang_Toan_Phuong_Va_Duong_Muc/' | relative_url }}), [03-01]({{ '/contents/en/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/' | relative_url }}) |
| [2c](#g2) | $$X'^{2}+Y'^{2}=1$$ with $$X'=x-2$$, $$Y'=x+y-3$$: ellipse | Reduction of a conic | [10-03]({{ '/contents/en/chapter10/10_03_Dang_Toan_Phuong_Va_Duong_Muc/' | relative_url }}), [05-06]({{ '/contents/en/chapter05/05_06_Toa_Do_Va_Doi_Co_So/' | relative_url }}) |
| [3a](#g3) | $$I(1,2,-1)$$ | Centre of a quadric | [02-03]({{ '/contents/en/chapter02/02_03_Khu_Gauss_Va_Gauss_Jordan/' | relative_url }}), [10-03]({{ '/contents/en/chapter10/10_03_Dang_Toan_Phuong_Va_Duong_Muc/' | relative_url }}) |
| [3b](#g3) | Two planes, $$x-z=2$$ and $$y-z=3$$ | Circular sections, eigenvalues | [10-02]({{ '/contents/en/chapter10/10_02_Cheo_Hoa_Truc_Giao/' | relative_url }}), [01-03]({{ '/contents/en/chapter01/01_03_Duong_Thang_Va_Mat_Phang/' | relative_url }}) |
| [3c](#g3) | $$\dfrac{X^{2}}{4}+Y^{2}+\dfrac{5Z^{2}}{4}=1$$: ellipsoid | Canonical form of a quadric | [10-02]({{ '/contents/en/chapter10/10_02_Cheo_Hoa_Truc_Giao/' | relative_url }}), [10-03]({{ '/contents/en/chapter10/10_03_Dang_Toan_Phuong_Va_Duong_Muc/' | relative_url }}) |
| [4a](#g4) | $$2x+2y+2z-3=0$$ | Conjugate diametral plane | [10-03]({{ '/contents/en/chapter10/10_03_Dang_Toan_Phuong_Va_Duong_Muc/' | relative_url }}), [01-03]({{ '/contents/en/chapter01/01_03_Duong_Thang_Va_Mat_Phang/' | relative_url }}) |
| [4b](#g4) | Direction $$(2,-3,1)$$, spanning the kernel of the matrix of the quadratic part | Diametral planes, kernel | [06-03]({{ '/contents/en/chapter06/06_03_Hat_Nhan_Va_Anh/' | relative_url }}), [02-05]({{ '/contents/en/chapter02/02_05_He_Thuan_Nhat_Va_Nghiem_Tong_Quat/' | relative_url }}) |

## 3. Concise solutions by problem

Click a heading to open the solution.

<details markdown="1" id="g1">
<summary>Problem 1: Scalar triple product, Gram determinant and the Cayley–Menger formula <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter04/04_01_Dinh_Thuc_Qua_Dien_Tich_Va_The_Tich/' | relative_url }}">04-01</a>, <a href="{{ '/contents/en/chapter04/04_02_Tinh_Chat_Cua_Dinh_Thuc/' | relative_url }}">04-02</a>, <a href="{{ '/contents/en/chapter04/04_05_Dinh_Thuc_Cua_Tich_Va_Y_Nghia_Hinh_Hoc/' | relative_url }}">04-05</a>, <a href="{{ '/contents/en/chapter01/01_03_Duong_Thang_Va_Mat_Phang/' | relative_url }}">01-03</a></span></summary>

- **a)** Write $$\vec n=\vec v\wedge\vec w$$, let $$G$$ be the Gram matrix and $$\Delta=[\vec u,\vec v,\vec w]=\vec u\cdot\vec n$$ ([04-01]({{ '/contents/en/chapter04/04_01_Dinh_Thuc_Qua_Dien_Tich_Va_The_Tich/' | relative_url }})).
  - The given identity yields $$\vec w\wedge\vec n=(\vec w\cdot\vec w)\vec v-(\vec w\cdot\vec v)\vec w$$. Since $$(\vec v\wedge\vec w)\cdot\vec n=\vec v\cdot(\vec w\wedge\vec n)$$, one gets $$\lvert\vec n\rvert^{2}=(\vec v\cdot\vec v)(\vec w\cdot\vec w)-(\vec v\cdot\vec w)^{2}$$.
  - Expanding the determinant along the first row,
    $$\det G=(\vec u\cdot\vec u)\lvert\vec n\rvert^{2}-(\vec u\cdot\vec v)^{2}(\vec w\cdot\vec w)+2(\vec u\cdot\vec v)(\vec u\cdot\vec w)(\vec v\cdot\vec w)-(\vec u\cdot\vec w)^{2}(\vec v\cdot\vec v).$$
  - The given identity also yields $$\vec u\wedge\vec n=(\vec u\cdot\vec w)\vec v-(\vec u\cdot\vec v)\vec w$$, so $$\lvert\vec u\wedge\vec n\rvert^{2}=(\vec u\cdot\vec w)^{2}(\vec v\cdot\vec v)-2(\vec u\cdot\vec v)(\vec u\cdot\vec w)(\vec v\cdot\vec w)+(\vec u\cdot\vec v)^{2}(\vec w\cdot\vec w)$$.
  - Lagrange's identity applied to $$\vec u$$ and $$\vec n$$ gives $$\lvert\vec u\wedge\vec n\rvert^{2}=(\vec u\cdot\vec u)\lvert\vec n\rvert^{2}-\Delta^{2}$$. Comparing the two expressions yields $$\Delta^{2}=\det G$$.
- **b)** Take $$A$$ as origin and set $$\vec u=\overrightarrow{AB}$$, $$\vec v=\overrightarrow{AC}$$, $$\vec w=\overrightarrow{AD}$$. Then $$V=\tfrac16\lvert\Delta\rvert$$, so $$V^{2}=\tfrac1{36}\det G$$ by part (a) ([04-01]({{ '/contents/en/chapter04/04_01_Dinh_Thuc_Qua_Dien_Tich_Va_The_Tich/' | relative_url }})).
  - In the Cayley–Menger determinant, $$BC^{2}=\lvert\vec u\rvert^{2}+\lvert\vec v\rvert^{2}-2\vec u\cdot\vec v$$, and similarly for $$BD^{2}$$, $$CD^{2}$$.
  - Swap rows 1 and 2 (sign change), subtract row 1 from rows 3, 4, 5 and column 1 from columns 3, 4, 5. Expanding along column 1 leaves the $$4\times 4$$ determinant
    $$\begin{vmatrix} 1 & 1 & 1 & 1 \\ \lvert\vec u\rvert^{2} & -\lvert\vec u\rvert^{2} & \lvert\vec u\rvert^{2}-2\vec u\cdot\vec v & \lvert\vec u\rvert^{2}-2\vec u\cdot\vec w \\ \lvert\vec v\rvert^{2} & \lvert\vec v\rvert^{2}-2\vec u\cdot\vec v & -\lvert\vec v\rvert^{2} & \lvert\vec v\rvert^{2}-2\vec v\cdot\vec w \\ \lvert\vec w\rvert^{2} & \lvert\vec w\rvert^{2}-2\vec u\cdot\vec w & \lvert\vec w\rvert^{2}-2\vec v\cdot\vec w & -\lvert\vec w\rvert^{2} \end{vmatrix}.$$
  - Subtract column 1 from the other three columns, then subtract $$\lvert\vec u\rvert^{2}$$, $$\lvert\vec v\rvert^{2}$$, $$\lvert\vec w\rvert^{2}$$ times row 1 from rows 2, 3, 4. The $$4\times 4$$ determinant equals $$\det(-2G)=-8\det G$$ ([04-02]({{ '/contents/en/chapter04/04_02_Tinh_Chat_Cua_Dinh_Thuc/' | relative_url }})).
  - Because of the row swap, the Cayley–Menger determinant equals $$8\det G=288V^{2}$$.

</details>

<details markdown="1" id="g2">
<summary>Problem 2: Tangents, pole–polar and affine reduction of a conic <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter10/10_03_Dang_Toan_Phuong_Va_Duong_Muc/' | relative_url }}">10-03</a>, <a href="{{ '/contents/en/chapter05/05_06_Toa_Do_Va_Doi_Co_So/' | relative_url }}">05-06</a>, <a href="{{ '/contents/en/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/' | relative_url }}">03-01</a>, <a href="{{ '/contents/en/chapter01/01_03_Duong_Thang_Va_Mat_Phang/' | relative_url }}">01-03</a></span></summary>

Write $$(C)$$ as $$\mathbf{X}^{T}Q\mathbf{X}=0$$ with $$\mathbf{X}=(x,y,1)^{T}$$ and
$$Q=\begin{pmatrix}2&1&-5\\ 1&1&-3\\ -5&-3&12\end{pmatrix},\qquad \det Q=-1.$$
The quadratic part $$2x^{2}+2xy+y^{2}=x^{2}+(x+y)^{2}$$ is positive definite, the centre of $$(C)$$ is $$(2,1)$$ and the value there is $$-1$$, so $$(C)$$ is an ellipse ([10-03]({{ '/contents/en/chapter10/10_03_Dang_Toan_Phuong_Va_Duong_Muc/' | relative_url }})).

- **a)** The polar of $$M(4,t)$$ is $$\mathbf{X}^{T}Q\,(4,t,1)^{T}=0$$, that is
  $$(t+3)x+(t+1)y-3t-8=0.$$
  - If $$t\ne -1$$, substituting $$y$$ from the polar into $$(C)$$ gives a quadratic equation in $$x$$ with discriminant $$4(t^{2}+2t+4)/(t+1)^{2}>0$$.
  - If $$t=-1$$, the polar is $$x=\tfrac52$$, which meets $$(C)$$ at $$y=\tfrac{1\pm\sqrt3}{2}$$.
  - Hence the polar always meets $$(C)$$ at two distinct points $$P$$, $$Q$$. The tangent to $$(C)$$ at a point $$T\in(C)$$ is the polar of $$T$$, and it passes through $$M$$ if and only if $$T$$ lies on the polar of $$M$$. Thus $$MP$$ and $$MQ$$ are two distinct tangents.
- **b)** Substituting $$I\left(\tfrac52,\tfrac12\right)$$ into the polar gives $$(t+3)\tfrac52+(t+1)\tfrac12-3t-8=0$$ for every $$t$$, so $$PQ$$ always passes through $$I$$. The point $$I$$ is the pole of the line $$x=4$$, since $$Q\left(\tfrac52,\tfrac12,1\right)^{T}$$ is proportional to $$(1,0,-4)^{T}$$ ([03-01]({{ '/contents/en/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/' | relative_url }})).
- **c)** Set $$X=x-2$$, $$Y=y-1$$ (translation of the origin to the centre). The equation becomes $$2X^{2}+2XY+Y^{2}=1$$, or $$X^{2}+(X+Y)^{2}=1$$. The affine change of frame $$X'=X=x-2$$, $$Y'=X+Y=x+y-3$$ gives $$X'^{2}+Y'^{2}=1$$ ([05-06]({{ '/contents/en/chapter05/05_06_Toa_Do_Va_Doi_Co_So/' | relative_url }})). Hence $$(C)$$ is an ellipse.

</details>

<details markdown="1" id="g3">
<summary>Problem 3: Centre, circular sections and reduction of a quadric <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter10/10_02_Cheo_Hoa_Truc_Giao/' | relative_url }}">10-02</a>, <a href="{{ '/contents/en/chapter10/10_03_Dang_Toan_Phuong_Va_Duong_Muc/' | relative_url }}">10-03</a>, <a href="{{ '/contents/en/chapter09/09_01_Tri_Rieng_Va_Vecto_Rieng/' | relative_url }}">09-01</a>, <a href="{{ '/contents/en/chapter02/02_03_Khu_Gauss_Va_Gauss_Jordan/' | relative_url }}">02-03</a>, <a href="{{ '/contents/en/chapter01/01_03_Duong_Thang_Va_Mat_Phang/' | relative_url }}">01-03</a></span></summary>

Write $$(S)$$ as $$\mathbf{x}^{T}A\mathbf{x}+2\mathbf{b}^{T}\mathbf{x}+8=0$$ with
$$A=\begin{pmatrix}4&-1&1\\ -1&4&1\\ 1&1&2\end{pmatrix},\qquad \mathbf{b}=\begin{pmatrix}-1\\ -6\\ -1\end{pmatrix}.$$

- **a)** The centre solves $$A\mathbf{x}+\mathbf{b}=\mathbf{0}$$: $$4x-y+z=1$$, $$-x+4y+z=6$$, $$x+y+2z=1$$. Gaussian elimination gives $$I(1,2,-1)$$ ([02-03]({{ '/contents/en/chapter02/02_03_Khu_Gauss_Va_Gauss_Jordan/' | relative_url }})).
- **c)** $$\det(A-\lambda I)=-(\lambda-1)(\lambda-4)(\lambda-5)$$. Unit eigenvectors for $$\lambda=1,4,5$$ are $$\tfrac{(-1,-1,2)}{\sqrt6}$$, $$\tfrac{(1,1,1)}{\sqrt3}$$, $$\tfrac{(-1,1,0)}{\sqrt2}$$; they form a positively oriented orthonormal basis ([10-02]({{ '/contents/en/chapter10/10_02_Cheo_Hoa_Truc_Giao/' | relative_url }}), [09-01]({{ '/contents/en/chapter09/09_01_Tri_Rieng_Va_Vecto_Rieng/' | relative_url }})). The left-hand side equals $$-4$$ at $$I$$. Translating the origin to $$I$$ and rotating the axes to this basis turns the equation into $$\xi^{2}+4\eta^{2}+5\zeta^{2}=4$$, that is
  $$\frac{\xi^{2}}{4}+\eta^{2}+\frac{\zeta^{2}}{4/5}=1.$$
  Hence $$(S)$$ is an ellipsoid with squared semi-axes $$4$$, $$1$$, $$\tfrac45$$.
- **b)** In the principal frame, let $$(\alpha,\beta,\gamma)$$ be a normal vector of a plane through the centre. The section is a circle if and only if the quadratic form restricted to the plane has two equal eigenvalues; these eigenvalues are the roots of $$\dfrac{\alpha^{2}}{1-\mu}+\dfrac{\beta^{2}}{4-\mu}+\dfrac{\gamma^{2}}{5-\mu}=0$$. The discriminant of this quadratic equation equals $$(\alpha^{2}+4\beta^{2}-3\gamma^{2})^{2}+48\beta^{2}\gamma^{2}$$, which vanishes if and only if $$\beta=0$$ and $$\alpha^{2}=3\gamma^{2}$$. Then $$\mu=4$$ is a double root, so the radius of the section is $$\sqrt{4/4}=1$$.
  - $$\beta=0$$, $$\alpha=\sqrt3\,\gamma$$: normal vector $$(1,0,-1)$$, plane $$x-z=2$$.
  - $$\beta=0$$, $$\alpha=-\sqrt3\,\gamma$$: normal vector $$(0,1,-1)$$, plane $$y-z=3$$.
  - Check: in orthonormal coordinates of each plane, the intersection has equation $$a^{2}+b^{2}=1$$.

</details>

<details markdown="1" id="g4">
<summary>Problem 4: Conjugate diametral planes of a quadric <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter10/10_03_Dang_Toan_Phuong_Va_Duong_Muc/' | relative_url }}">10-03</a>, <a href="{{ '/contents/en/chapter06/06_03_Hat_Nhan_Va_Anh/' | relative_url }}">06-03</a>, <a href="{{ '/contents/en/chapter02/02_05_He_Thuan_Nhat_Va_Nghiem_Tong_Quat/' | relative_url }}">02-05</a></span></summary>

Write $$(S)$$ as $$\mathbf{x}^{T}A\mathbf{x}+2\mathbf{b}^{T}\mathbf{x}+7=0$$ with
$$A=\begin{pmatrix}2&2&2\\ 2&1&-1\\ 2&-1&-7\end{pmatrix},\qquad \mathbf{b}=\begin{pmatrix}-3\\ -1\\ 2\end{pmatrix}.$$
The diametral plane conjugate to a direction $$\mathbf{u}$$ is the locus of midpoints of chords parallel to $$\mathbf{u}$$; its equation is $$\mathbf{u}^{T}(A\mathbf{x}+\mathbf{b})=0$$.

- **a)** For $$\mathbf{u}=(1,0,0)$$, the midpoint $$(x_0,y_0,z_0)$$ of a chord $$(x_0\pm s,\,y_0,\,z_0)$$ satisfies $$2x_0+2y_0+2z_0-3=0$$. The diametral plane is $$2x+2y+2z-3=0$$.
- **b)** $$\det A=0$$ and $$\operatorname{rank}A=2$$; the system $$A\mathbf{d}=\mathbf{0}$$ has solution $$\mathbf{d}=(2,-3,1)$$ ([02-05]({{ '/contents/en/chapter02/02_05_He_Thuan_Nhat_Va_Nghiem_Tong_Quat/' | relative_url }}), [06-03]({{ '/contents/en/chapter06/06_03_Hat_Nhan_Va_Anh/' | relative_url }})).
  - The diametral plane conjugate to $$\mathbf{u}$$ has normal vector $$A\mathbf{u}$$. Since $$(A\mathbf{u})\cdot\mathbf{d}=\mathbf{u}\cdot(A\mathbf{d})=0$$, the direction $$\mathbf{d}$$ is parallel to every diametral plane.
  - If $$\mathbf{u}$$ is not parallel to $$\mathbf{d}$$, then $$A\mathbf{u}\ne\mathbf{0}$$, so the diametral plane exists and contains the direction $$\mathbf{d}$$. If $$\mathbf{u}=\mathbf{d}$$, the equation reduces to $$\mathbf{d}\cdot\mathbf{b}=-1\ne 0$$, and there is no conjugate diametral plane.
  - Hence every diametral plane of $$(S)$$ contains the direction $$(2,-3,1)$$.

</details>

</div>
