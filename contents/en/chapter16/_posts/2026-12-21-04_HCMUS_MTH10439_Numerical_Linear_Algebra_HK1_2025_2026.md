---
layout: post
title: "Final Exam — Numerical Linear Algebra (MTH10439), Semester 1, 2025–2026 — University of Science, VNU-HCM"
chapter: "16"
order: 4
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

<p class="exam-note"><small>Language: <a href="{{ '/contents/vi/chapter16/04_HCMUS_MTH10439_Phuong_Phap_So_DSTT_HK1_2025_2026/' | relative_url }}">Tiếng Việt</a> · <strong>English</strong></small></p>

University of Science, VNU-HCM · Numerical Linear Algebra (MTH10439) · Final exam, semester 1, academic year 2025–2026 · exam date 28/01/2026 · 120 minutes · closed book · 8 written problems (10 points).

## 1. Original exam

<div class="exam-gallery exam-gallery-single">
<figure><a href="{{ site.baseurl }}/img/chapter16/hcmus-mth10439-phuong-phap-so-dstt-hk1-2025-2026.jpg" target="_blank" rel="noopener"><img src="{{ site.baseurl }}/img/chapter16/hcmus-mth10439-phuong-phap-so-dstt-hk1-2025-2026.jpg" alt="Numerical Linear Algebra MTH10439 exam, University of Science VNU-HCM, semester 1, 2025–2026" loading="lazy" width="472" height="592"></a><figcaption>MTH10439 · Semester 1, 2025–2026</figcaption></figure>
</div>

<p class="exam-note"><small>Click the image to view it at full size.</small></p>

**Problem summary** (translated from the Vietnamese original).

1. (2 points) $$A\in\mathbb{C}^{m\times m}$$ with $$A^{*}=-A$$. Prove: (a) $$I-A$$ is invertible; (b) $$Q=(I-A)^{-1}(I+A)$$ is unitary.
2. (1.5 points) $$A=\begin{pmatrix}2&0\\ 2&6\end{pmatrix}$$. Compute (a) $$\lVert A\rVert_1$$, (b) $$\lVert A\rVert_2$$, (c) $$\lVert A\rVert_\infty$$.
3. (1.5 points) $$B\in\mathbb{C}^{2026\times 2026}$$; for each $$i\in\{1,2,\dots,2026\}$$, every entry of row $$i$$ equals $$i\times 2026$$. Compute $$\lVert B\rVert_\infty$$.
4. (1 point) $$A$$ is Hermitian ($$A^{*}=A$$). Prove that the singular values of $$A$$ equal the absolute values of the eigenvalues of $$A$$.
5. (1 point) Prove that a projector is an orthogonal projector if and only if it is Hermitian.
6. (1 point) Present the Gram–Schmidt orthogonalization algorithm and its complexity.
7. (1 point) Present an algorithm solving the least squares problem via the SVD and its complexity.
8. (1 point) Present Gaussian elimination without pivoting and its complexity.

## 2. Answer table and lesson references

| Problem | Points | Content / Answer | Lesson reference |
|---:|---:|---|---|
| [Problem 1](#g1) | 2 | $$I-A$$ invertible; $$Q=(I-A)^{-1}(I+A)$$ unitary (Cayley transform) | [03-03]({{ '/contents/en/chapter03/03_03_Ma_Tran_Nghich_Dao/' | relative_url }}), [07-07]({{ '/contents/en/chapter07/07_07_Ma_Tran_Truc_Giao_Phep_Quay_Va_Phan_Xa/' | relative_url }}), [00-02]({{ '/contents/en/chapter00/00_02_So_Phuc_Va_Truong_So/' | relative_url }}) |
| [Problem 2](#g2) | 1.5 | $$\lVert A\rVert_1=6$$; $$\lVert A\rVert_2=\sqrt{22+2\sqrt{85}}\approx 6.3592$$; $$\lVert A\rVert_\infty=8$$ | [07-01]({{ '/contents/en/chapter07/07_01_Tich_Vo_Huong_Tong_Quat_Va_Chuan/' | relative_url }}), [11-01]({{ '/contents/en/chapter11/11_01_Phan_Ra_Gia_Tri_Ky_Di_Goc_Nhin_Hinh_Hoc/' | relative_url }}) |
| [Problem 3](#g2) | 1.5 | $$\lVert B\rVert_\infty=2026^{3}=8{,}316{,}073{,}576$$ | [07-01]({{ '/contents/en/chapter07/07_01_Tich_Vo_Huong_Tong_Quat_Va_Chuan/' | relative_url }}) |
| [Problem 4](#g3) | 1 | $$\sigma_i(A)=\lvert\lambda_i(A)\rvert$$ | [10-01]({{ '/contents/en/chapter10/10_01_Dinh_Ly_Pho_Cho_Ma_Tran_Doi_Xung_Thuc/' | relative_url }}), [11-01]({{ '/contents/en/chapter11/11_01_Phan_Ra_Gia_Tri_Ky_Di_Goc_Nhin_Hinh_Hoc/' | relative_url }}), [11-02]({{ '/contents/en/chapter11/11_02_Tinh_SVD/' | relative_url }}) |
| [Problem 5](#g3) | 1 | A projector $$P^{2}=P$$ is orthogonal $$\iff P^{*}=P$$ | [07-04]({{ '/contents/en/chapter07/07_04_Hinh_Chieu_Vuong_Goc/' | relative_url }}), [07-03]({{ '/contents/en/chapter07/07_03_Ho_Truc_Giao_Va_Phan_Bu_Truc_Giao/' | relative_url }}) |
| [Problem 6](#g4) | 1 | Classical / modified Gram–Schmidt; $$\approx 2mn^{2}$$ flops | [07-05]({{ '/contents/en/chapter07/07_05_Qua_Trinh_Gram_Schmidt/' | relative_url }}), [07-06]({{ '/contents/en/chapter07/07_06_Phan_Ra_QR/' | relative_url }}) |
| [Problem 7](#g4) | 1 | $$x=V\Sigma^{+}U^{*}b$$; $$O(mn^{2})$$, about $$2mn^{2}+11n^{3}$$ flops ($$m\ge n$$) | [11-04]({{ '/contents/en/chapter11/11_04_Gia_Nghich_Dao/' | relative_url }}), [11-02]({{ '/contents/en/chapter11/11_02_Tinh_SVD/' | relative_url }}), [08-04]({{ '/contents/en/chapter08/08_04_Binh_Phuong_Toi_Thieu_Bang_QR/' | relative_url }}) |
| [Problem 8](#g4) | 1 | Gaussian elimination without pivoting; $$\approx \tfrac{2}{3}n^{3}$$ flops | [02-03]({{ '/contents/en/chapter02/02_03_Khu_Gauss_Va_Gauss_Jordan/' | relative_url }}), [03-04]({{ '/contents/en/chapter03/03_04_Ma_Tran_So_Cap_Va_Phan_Ra_LU/' | relative_url }}), [02-06]({{ '/contents/en/chapter02/02_06_Sai_So_Lam_Tron_Va_Chon_Phan_Tu_Chot/' | relative_url }}) |

## 3. Concise solutions by problem group

Click a group heading to open its solution.

<details markdown="1" id="g1">
<summary>Problem 1: Skew-Hermitian matrices, the Cayley transform and unitary matrices <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter03/03_03_Ma_Tran_Nghich_Dao/' | relative_url }}">03-03</a>, <a href="{{ '/contents/en/chapter07/07_07_Ma_Tran_Truc_Giao_Phep_Quay_Va_Phan_Xa/' | relative_url }}">07-07</a>, <a href="{{ '/contents/en/chapter00/00_02_So_Phuc_Va_Truong_So/' | relative_url }}">00-02</a></span></summary>

- **(a)** Suppose $$(I-A)x=\mathbf{0}$$, i.e. $$Ax=x$$. For every $$x$$, $$\overline{x^{*}Ax}=x^{*}A^{*}x=-x^{*}Ax$$, so $$x^{*}Ax$$ is purely imaginary ([00-02]({{ '/contents/en/chapter00/00_02_So_Phuc_Va_Truong_So/' | relative_url }})). But $$x^{*}Ax=x^{*}x=\lVert x\rVert_2^{2}$$ is real, hence $$\lVert x\rVert_2^{2}=0$$ and $$x=\mathbf{0}$$. Thus $$I-A$$ is invertible ([03-03]({{ '/contents/en/chapter03/03_03_Ma_Tran_Nghich_Dao/' | relative_url }})).
- **(b)** Since $$A^{*}=-A$$, $$(I+A)^{*}=I-A$$ and $$(I-A)^{*}=I+A$$. As $$I-A$$ and $$I+A$$ are polynomials in the same matrix $$A$$, they commute, and so does $$(I-A)^{-1}$$ with $$I+A$$. Then
  $$Q^{*}=(I+A)^{*}\big((I-A)^{-1}\big)^{*}=(I-A)(I+A)^{-1},$$
  $$Q^{*}Q=(I-A)(I+A)^{-1}(I-A)^{-1}(I+A)=(I-A)(I-A)^{-1}(I+A)^{-1}(I+A)=I.$$
  Hence $$Q^{*}Q=I$$: $$Q$$ is unitary ([07-07]({{ '/contents/en/chapter07/07_07_Ma_Tran_Truc_Giao_Phep_Quay_Va_Phan_Xa/' | relative_url }}), the complex analogue of an orthogonal matrix).

</details>

<details markdown="1" id="g2">
<summary>Problems 2–3: Induced matrix norms $$\lVert\,\cdot\,\rVert_1$$, $$\lVert\,\cdot\,\rVert_2$$, $$\lVert\,\cdot\,\rVert_\infty$$ <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter07/07_01_Tich_Vo_Huong_Tong_Quat_Va_Chuan/' | relative_url }}">07-01</a>, <a href="{{ '/contents/en/chapter11/11_01_Phan_Ra_Gia_Tri_Ky_Di_Goc_Nhin_Hinh_Hoc/' | relative_url }}">11-01</a></span></summary>

Use the induced-norm formulas: $$\lVert M\rVert_1=\max_j\sum_i\lvert m_{ij}\rvert$$ (maximum absolute column sum), $$\lVert M\rVert_\infty=\max_i\sum_j\lvert m_{ij}\rvert$$ (maximum absolute row sum), $$\lVert M\rVert_2=\sigma_{\max}(M)=\sqrt{\lambda_{\max}(M^{*}M)}$$ ([07-01]({{ '/contents/en/chapter07/07_01_Tich_Vo_Huong_Tong_Quat_Va_Chuan/' | relative_url }}), [11-01]({{ '/contents/en/chapter11/11_01_Phan_Ra_Gia_Tri_Ky_Di_Goc_Nhin_Hinh_Hoc/' | relative_url }})).

- **Problem 2a)** Column sums of $$A$$: $$2+2=4$$ and $$0+6=6$$, so $$\lVert A\rVert_1=6$$.
- **Problem 2b)** $$A^{T}A=\begin{pmatrix}8&12\\ 12&36\end{pmatrix}$$ has characteristic polynomial $$\lambda^{2}-44\lambda+144$$ and eigenvalues $$22\pm 2\sqrt{85}$$. Hence $$\lVert A\rVert_2=\sqrt{22+2\sqrt{85}}\approx 6.3592$$.
- **Problem 2c)** Row sums of $$A$$: $$2+0=2$$ and $$2+6=8$$, so $$\lVert A\rVert_\infty=8$$.
- **Problem 3)** Row $$i$$ of $$B$$ has $$2026$$ entries, each equal to $$2026\,i$$, so its absolute row sum is $$2026\cdot 2026\,i=2026^{2}\,i$$. The maximum is attained at $$i=2026$$:
  $$\lVert B\rVert_\infty=2026^{2}\cdot 2026=2026^{3}=8{,}316{,}073{,}576.$$

</details>

<details markdown="1" id="g3">
<summary>Problems 4–5: Hermitian matrices, singular values and projectors <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter10/10_01_Dinh_Ly_Pho_Cho_Ma_Tran_Doi_Xung_Thuc/' | relative_url }}">10-01</a>, <a href="{{ '/contents/en/chapter11/11_01_Phan_Ra_Gia_Tri_Ky_Di_Goc_Nhin_Hinh_Hoc/' | relative_url }}">11-01</a>, <a href="{{ '/contents/en/chapter11/11_02_Tinh_SVD/' | relative_url }}">11-02</a>, <a href="{{ '/contents/en/chapter07/07_04_Hinh_Chieu_Vuong_Goc/' | relative_url }}">07-04</a></span></summary>

- **Problem 4)** Since $$A^{*}=A$$, the spectral theorem for Hermitian matrices gives $$A=U\Lambda U^{*}$$ with $$U$$ unitary and $$\Lambda=\operatorname{diag}(\lambda_1,\dots,\lambda_m)$$, $$\lambda_j\in\mathbb{R}$$ ([10-01]({{ '/contents/en/chapter10/10_01_Dinh_Ly_Pho_Cho_Ma_Tran_Doi_Xung_Thuc/' | relative_url }})). Then
  $$A^{*}A=U\Lambda U^{*}U\Lambda U^{*}=U\Lambda^{2}U^{*},$$
  so the eigenvalues of $$A^{*}A$$ are $$\lambda_j^{2}$$. The singular values of $$A$$ are $$\sigma_j=\sqrt{\lambda_j(A^{*}A)}=\lvert\lambda_j\rvert$$ ([11-01]({{ '/contents/en/chapter11/11_01_Phan_Ra_Gia_Tri_Ky_Di_Goc_Nhin_Hinh_Hoc/' | relative_url }}), [11-02]({{ '/contents/en/chapter11/11_02_Tinh_SVD/' | relative_url }})).
- **Problem 5)** A projector is a matrix $$P$$ with $$P^{2}=P$$; it is an orthogonal projector when $$\operatorname{Ker}P=(\operatorname{Im}P)^{\perp}$$.
  - ($$\Rightarrow$$) If $$P$$ is an orthogonal projector, then for all $$x,y$$: $$Px\in\operatorname{Im}P$$ and $$y-Py\in\operatorname{Ker}P$$, so $$\langle Px,\,y-Py\rangle=0$$, i.e. $$\langle Px,y\rangle=\langle Px,Py\rangle$$. Similarly $$\langle x,Py\rangle=\langle Px,Py\rangle$$. Thus $$\langle Px,y\rangle=\langle x,Py\rangle$$, which gives $$P^{*}=P$$ ([07-04]({{ '/contents/en/chapter07/07_04_Hinh_Chieu_Vuong_Goc/' | relative_url }})).
  - ($$\Leftarrow$$) If $$P^{2}=P$$ and $$P^{*}=P$$, take $$u=Px\in\operatorname{Im}P$$ and $$v\in\operatorname{Ker}P$$. Then
    $$\langle u,v\rangle=\langle Px,v\rangle=\langle x,P^{*}v\rangle=\langle x,Pv\rangle=0.$$
    Hence $$\operatorname{Ker}P\perp\operatorname{Im}P$$: $$P$$ is an orthogonal projector ([07-03]({{ '/contents/en/chapter07/07_03_Ho_Truc_Giao_Va_Phan_Bu_Truc_Giao/' | relative_url }})).

</details>

<details markdown="1" id="g4">
<summary>Problems 6–8: Gram–Schmidt, least squares via the SVD, Gaussian elimination and complexity <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter07/07_05_Qua_Trinh_Gram_Schmidt/' | relative_url }}">07-05</a>, <a href="{{ '/contents/en/chapter07/07_06_Phan_Ra_QR/' | relative_url }}">07-06</a>, <a href="{{ '/contents/en/chapter11/11_04_Gia_Nghich_Dao/' | relative_url }}">11-04</a>, <a href="{{ '/contents/en/chapter11/11_02_Tinh_SVD/' | relative_url }}">11-02</a>, <a href="{{ '/contents/en/chapter08/08_04_Binh_Phuong_Toi_Thieu_Bang_QR/' | relative_url }}">08-04</a>, <a href="{{ '/contents/en/chapter02/02_03_Khu_Gauss_Va_Gauss_Jordan/' | relative_url }}">02-03</a>, <a href="{{ '/contents/en/chapter03/03_04_Ma_Tran_So_Cap_Va_Phan_Ra_LU/' | relative_url }}">03-04</a></span></summary>

- **Problem 6) Gram–Schmidt.** Let $$A=[\,a_1\mid\dots\mid a_n\,]\in\mathbb{C}^{m\times n}$$ have linearly independent columns ([07-05]({{ '/contents/en/chapter07/07_05_Qua_Trinh_Gram_Schmidt/' | relative_url }})). For $$j=1,\dots,n$$:
  1. $$v_j=a_j-\sum_{i=1}^{j-1}r_{ij}q_i$$, where $$r_{ij}=q_i^{*}a_j$$ (classical version) or $$r_{ij}=q_i^{*}v$$ using the vector $$v$$ being updated (modified version);
  2. $$r_{jj}=\lVert v_j\rVert_2$$, $$q_j=v_j/r_{jj}$$.

  The result is $$A=QR$$ with orthonormal columns of $$Q$$ and upper triangular $$R=(r_{ij})$$ ([07-06]({{ '/contents/en/chapter07/07_06_Phan_Ra_QR/' | relative_url }})). Each pair $$(i,j)$$ costs about $$4m$$ flops (inner product $$2m$$, scaling $$m$$, subtraction $$m$$); summing over $$j>i$$ gives $$\approx 2mn^{2}$$ flops for both versions.
- **Problem 7) Least squares via the SVD.** For $$A\in\mathbb{C}^{m\times n}$$, $$m\ge n$$ ([11-04]({{ '/contents/en/chapter11/11_04_Gia_Nghich_Dao/' | relative_url }}), [11-02]({{ '/contents/en/chapter11/11_02_Tinh_SVD/' | relative_url }})):
  1. Compute the SVD $$A=U\Sigma V^{*}$$, $$\operatorname{rank}A=r$$.
  2. Compute $$c=U^{*}b$$.
  3. Set $$y_i=c_i/\sigma_i$$ for $$i\le r$$ and $$y_i=0$$ for $$i>r$$ (for rank-deficient $$A$$ this is the minimum-norm solution).
  4. Compute $$x=Vy$$.

  If $$A$$ has full column rank, the solution agrees with the normal equations and with QR ([08-04]({{ '/contents/en/chapter08/08_04_Binh_Phuong_Toi_Thieu_Bang_QR/' | relative_url }})). The SVD step dominates: $$O(mn^{2})$$, about $$2mn^{2}+11n^{3}$$ flops ($$m\ge n$$); the remaining steps cost $$O(mn)$$.
- **Problem 8) Gaussian elimination without pivoting.** For $$Ax=b$$ with square $$A$$ of order $$n$$ ([02-03]({{ '/contents/en/chapter02/02_03_Khu_Gauss_Va_Gauss_Jordan/' | relative_url }}), [03-04]({{ '/contents/en/chapter03/03_04_Ma_Tran_So_Cap_Va_Phan_Ra_LU/' | relative_url }})):
  1. For $$k=1,\dots,n-1$$: for each $$i=k+1,\dots,n$$ compute $$\ell_{ik}=a_{ik}/a_{kk}$$, then $$a_{ij}\leftarrow a_{ij}-\ell_{ik}a_{kj}$$ ($$j=k+1,\dots,n$$) and $$b_i\leftarrow b_i-\ell_{ik}b_k$$. The algorithm stops if $$a_{kk}=0$$; in floating-point arithmetic a small pivot causes instability, which calls for pivoting ([02-06]({{ '/contents/en/chapter02/02_06_Sai_So_Lam_Tron_Va_Chon_Phan_Tu_Chot/' | relative_url }})).
  2. Solve $$Ux=b$$ by back substitution: $$x_i=\big(b_i-\sum_{j>i}u_{ij}x_j\big)/u_{ii}$$.

  The elimination costs $$\sum_{k=1}^{n-1}\big[(n-k)+2(n-k)^{2}\big]=\tfrac{2}{3}n^{3}-\tfrac{1}{2}n^{2}-\tfrac{1}{6}n\approx\tfrac{2}{3}n^{3}$$ flops; updating $$b$$ and back substitution add $$n^{2}$$ flops.

</details>

</div>
