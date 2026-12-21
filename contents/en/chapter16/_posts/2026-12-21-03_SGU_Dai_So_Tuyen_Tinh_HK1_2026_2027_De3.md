---
layout: post
title: "Linear Algebra Final Exam (864007) — Exam 3, Semester 1, 2026–2027 — Saigon University"
chapter: "16"
order: 3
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

<p class="exam-note"><small>Language: <a href="{{ '/contents/vi/chapter16/03_SGU_Dai_So_Tuyen_Tinh_HK1_2026_2027_De3/' | relative_url }}">Tiếng Việt</a> · <strong>English</strong></small></p>

Saigon University · Linear Algebra (864007) · Final exam no. 3 (reconstructed), semester 1, academic year 2026–2027 · 90 minutes · 5 written problems (10 points). The problems are shown in the original image below.

## 1. Original exam

<div class="exam-gallery exam-gallery-single">
<figure><a href="{{ site.baseurl }}/img/chapter16/sgu-864007-dai-so-tuyen-tinh-hk1-2026-2027-de3.jpg" target="_blank" rel="noopener"><img src="{{ site.baseurl }}/img/chapter16/sgu-864007-dai-so-tuyen-tinh-hk1-2026-2027-de3.jpg" alt="SGU Linear Algebra exam 3, semester 1, 2026–2027" loading="lazy" width="493" height="617"></a><figcaption>Exam 3 · Semester 1, 2026–2027</figcaption></figure>
</div>

<p class="exam-note"><small>Click the image to view it at full size.</small></p>

## 2. Answer table and lesson references

| Problem | Answer | Topic | Lesson reference |
|---:|:---|---|---|
| [Problem 1a](#g1) | $$A^{2}-2A+3I_{2}=\begin{pmatrix}-13&-3\\ 5&-12\end{pmatrix}$$ | Matrix operations | [03-01]({{ '/contents/en/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/' | relative_url }}) |
| [Problem 1b](#g1) | $$\begin{pmatrix}-3&1&-2\\ -1&0&-1\\ -5&1&-3\end{pmatrix}$$ | Inverse matrix | [03-03]({{ '/contents/en/chapter03/03_03_Ma_Tran_Nghich_Dao/' | relative_url }}), [04-03]({{ '/contents/en/chapter04/04_03_Khai_Trien_Laplace_Va_Ma_Tran_Phu_Hop/' | relative_url }}) |
| [Problem 2a](#g2) | $$x=(-7t,\,12t,\,4t,\,t),\ t\in\mathbb{R}$$ | Homogeneous system | [02-05]({{ '/contents/en/chapter02/02_05_He_Thuan_Nhat_Va_Nghiem_Tong_Quat/' | relative_url }}), [02-03]({{ '/contents/en/chapter02/02_03_Khu_Gauss_Va_Gauss_Jordan/' | relative_url }}) |
| [Problem 2b](#g2) | $$\left\{(-7,12,4,1)\right\}$$ | Fundamental solution set | [02-05]({{ '/contents/en/chapter02/02_05_He_Thuan_Nhat_Va_Nghiem_Tong_Quat/' | relative_url }}) |
| [Problem 3a](#g3) | $$\mathcal{A}$$ is a basis of $$\mathbb{R}^{3}$$ | Basis | [05-03]({{ '/contents/en/chapter05/05_03_Co_So_Va_So_Chieu/' | relative_url }}) |
| [Problem 3b](#g3) | $$[\,\alpha\,]_{\mathcal{A}}=(0,1,2)$$ | Coordinates relative to a basis | [05-06]({{ '/contents/en/chapter05/05_06_Toa_Do_Va_Doi_Co_So/' | relative_url }}) |
| [Problem 4a](#g4) | $$f$$ is linear | Linear maps | [06-01]({{ '/contents/en/chapter06/06_01_Dinh_Nghia_Va_Vi_Du/' | relative_url }}) |
| [Problem 4b](#g4) | $$\operatorname{Ker}f=\{\mathbf{0}\}$$, no basis, $$\dim\operatorname{Ker}f=0$$ | Kernel | [06-03]({{ '/contents/en/chapter06/06_03_Hat_Nhan_Va_Anh/' | relative_url }}), [06-02]({{ '/contents/en/chapter06/06_02_Ma_Tran_Cua_Anh_Xa_Tuyen_Tinh/' | relative_url }}) |
| [Problem 5a](#g5) | $$\lambda_1=1$$, $$\lambda_2=2$$ (multiplicity 2) | Eigenvalues | [09-01]({{ '/contents/en/chapter09/09_01_Tri_Rieng_Va_Vecto_Rieng/' | relative_url }}), [09-02]({{ '/contents/en/chapter09/09_02_Da_Thuc_Dac_Trung/' | relative_url }}) |
| [Problem 5b](#g5) | Diagonalizable, $$P=\begin{pmatrix}-1&-1&1\\ 3&1&0\\ 3&0&2\end{pmatrix}$$, $$D=\operatorname{diag}(1,2,2)$$ | Diagonalization | [09-04]({{ '/contents/en/chapter09/09_04_Cheo_Hoa_Ma_Tran/' | relative_url }}) |

## 3. Concise solutions by group

Click a group heading to open the solutions. The full statements are in the original image above.

<details markdown="1" id="g1">
<summary>Problem 1: Matrix polynomial and inverse matrix <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/' | relative_url }}">03-01</a><a href="{{ '/contents/en/chapter03/03_03_Ma_Tran_Nghich_Dao/' | relative_url }}">03-03</a><a href="{{ '/contents/en/chapter04/04_03_Khai_Trien_Laplace_Va_Ma_Tran_Phu_Hop/' | relative_url }}">04-03</a></span></summary>

- **a)** $$A=\begin{pmatrix}1&3\\ -5&0\end{pmatrix}$$, $$A^{2}=\begin{pmatrix}-14&3\\ -5&-15\end{pmatrix}$$ ([03-01]({{ '/contents/en/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/' | relative_url }})). Hence
  $$A^{2}-2A+3I_{2}=\begin{pmatrix}-14&3\\ -5&-15\end{pmatrix}-\begin{pmatrix}2&6\\ -10&0\end{pmatrix}+\begin{pmatrix}3&0\\ 0&3\end{pmatrix}=\begin{pmatrix}-13&-3\\ 5&-12\end{pmatrix}.$$
- **b)** $$\det B=1\ne 0$$. The adjugate ([04-03]({{ '/contents/en/chapter04/04_03_Khai_Trien_Laplace_Va_Ma_Tran_Phu_Hop/' | relative_url }})) gives $$B^{-1}=\begin{pmatrix}-3&1&-2\\ -1&0&-1\\ -5&1&-3\end{pmatrix}$$; check $$BB^{-1}=I_{3}$$.

</details>

<details markdown="1" id="g2">
<summary>Problem 2: Homogeneous linear system <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter02/02_03_Khu_Gauss_Va_Gauss_Jordan/' | relative_url }}">02-03</a><a href="{{ '/contents/en/chapter02/02_05_He_Thuan_Nhat_Va_Nghiem_Tong_Quat/' | relative_url }}">02-05</a></span></summary>

- **a)** Gaussian elimination ([02-03]({{ '/contents/en/chapter02/02_03_Khu_Gauss_Va_Gauss_Jordan/' | relative_url }})) gives the nonzero rows $$(1,0,0,7)$$, $$(0,1,0,-12)$$, $$(0,0,1,-4)$$. The rank is 3 with one free variable $$x_4=t$$: $$x_1=-7t$$, $$x_2=12t$$, $$x_3=4t$$ ([02-05]({{ '/contents/en/chapter02/02_05_He_Thuan_Nhat_Va_Nghiem_Tong_Quat/' | relative_url }})).
- **b)** The solution space has dimension 1; taking $$t=1$$ gives the fundamental solution set $$\left\{(-7,12,4,1)\right\}$$.

</details>

<details markdown="1" id="g3">
<summary>Problem 3: Basis and coordinates <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter05/05_03_Co_So_Va_So_Chieu/' | relative_url }}">05-03</a><a href="{{ '/contents/en/chapter05/05_06_Toa_Do_Va_Doi_Co_So/' | relative_url }}">05-06</a></span></summary>

- **a)** The matrix with columns $$\alpha_1,\alpha_2,\alpha_3$$ has determinant $$-2\ne 0$$, so the three vectors are linearly independent. In $$\mathbb{R}^{3}$$, three linearly independent vectors form a basis ([05-03]({{ '/contents/en/chapter05/05_03_Co_So_Va_So_Chieu/' | relative_url }})).
- **b)** Solving $$\alpha=c_1\alpha_1+c_2\alpha_2+c_3\alpha_3$$: $$c_1+c_2=1$$, $$c_1+c_3=2$$, $$c_2+c_3=3$$, hence $$c_1=0$$, $$c_2=1$$, $$c_3=2$$ ([05-06]({{ '/contents/en/chapter05/05_06_Toa_Do_Va_Doi_Co_So/' | relative_url }})). Thus $$[\,\alpha\,]_{\mathcal{A}}=(0,1,2)$$.

</details>

<details markdown="1" id="g4">
<summary>Problem 4: Linear map and kernel <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter06/06_01_Dinh_Nghia_Va_Vi_Du/' | relative_url }}">06-01</a><a href="{{ '/contents/en/chapter06/06_02_Ma_Tran_Cua_Anh_Xa_Tuyen_Tinh/' | relative_url }}">06-02</a><a href="{{ '/contents/en/chapter06/06_03_Hat_Nhan_Va_Anh/' | relative_url }}">06-03</a></span></summary>

- **a)** Each component of $$f(x_1,x_2,x_3)=(x_1-2x_2+x_3,\ x_2+x_3,\ x_1+x_2-2x_3)$$ is linear and homogeneous, so $$f(\mathbf{u}+\mathbf{v})=f(\mathbf{u})+f(\mathbf{v})$$ and $$f(c\mathbf{u})=cf(\mathbf{u})$$ ([06-01]({{ '/contents/en/chapter06/06_01_Dinh_Nghia_Va_Vi_Du/' | relative_url }})).
- **b)** The matrix of $$f$$ in the standard basis is $$\begin{pmatrix}1&-2&1\\ 0&1&1\\ 1&1&-2\end{pmatrix}$$, with nonzero determinant and rank 3 ([06-02]({{ '/contents/en/chapter06/06_02_Ma_Tran_Cua_Anh_Xa_Tuyen_Tinh/' | relative_url }})). The system $$f(\mathbf{x})=\mathbf{0}$$ has only the solution $$\mathbf{x}=\mathbf{0}$$, so $$\operatorname{Ker}f=\{\mathbf{0}\}$$: it has no basis (or the empty basis) and $$\dim\operatorname{Ker}f=0$$ ([06-03]({{ '/contents/en/chapter06/06_03_Hat_Nhan_Va_Anh/' | relative_url }})).

</details>

<details markdown="1" id="g5">
<summary>Problem 5: Eigenvalues and diagonalization <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter09/09_01_Tri_Rieng_Va_Vecto_Rieng/' | relative_url }}">09-01</a><a href="{{ '/contents/en/chapter09/09_02_Da_Thuc_Dac_Trung/' | relative_url }}">09-02</a><a href="{{ '/contents/en/chapter09/09_04_Cheo_Hoa_Ma_Tran/' | relative_url }}">09-04</a></span></summary>

- **a)** $$\det(A-\lambda I)=-(\lambda-1)(\lambda-2)^{2}$$ ([09-02]({{ '/contents/en/chapter09/09_02_Da_Thuc_Dac_Trung/' | relative_url }})). Eigenvalues: $$\lambda_1=1$$ (multiplicity 1), $$\lambda_2=2$$ (multiplicity 2).
- **b)** $$E_1=\operatorname{span}\{(-1,3,3)\}$$; $$E_2$$ has basis $$\left\{(-1,1,0),\ (1,0,2)\right\}$$ ([09-01]({{ '/contents/en/chapter09/09_01_Tri_Rieng_Va_Vecto_Rieng/' | relative_url }})). There are 3 linearly independent eigenvectors, so $$A$$ is diagonalizable ([09-04]({{ '/contents/en/chapter09/09_04_Cheo_Hoa_Ma_Tran/' | relative_url }})): with $$P=\begin{pmatrix}-1&-1&1\\ 3&1&0\\ 3&0&2\end{pmatrix}$$, $$P^{-1}AP=\operatorname{diag}(1,2,2)$$.

</details>

</div>
