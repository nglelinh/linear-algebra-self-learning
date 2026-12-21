---
layout: post
title: "Đề thi kết thúc học phần Phương pháp số trong Đại số tuyến tính (MTH10439) — HK1 2025–2026 — Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM"
chapter: "16"
order: 4
lang: vi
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

<p class="exam-note"><small>Ngôn ngữ: <strong>Tiếng Việt</strong> · <a href="{{ '/contents/en/chapter16/04_HCMUS_MTH10439_Numerical_Linear_Algebra_HK1_2025_2026/' | relative_url }}">English</a></small></p>

Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM · Phương pháp số trong Đại số tuyến tính (MTH10439) · Đề thi kết thúc học phần, học kỳ 1, năm học 2025–2026 · ngày thi 28/01/2026 · 120 phút · không được dùng tài liệu · 8 câu tự luận (10 điểm).

## 1. Đề thi gốc

<div class="exam-gallery exam-gallery-single">
<figure><a href="{{ site.baseurl }}/img/chapter16/hcmus-mth10439-phuong-phap-so-dstt-hk1-2025-2026.jpg" target="_blank" rel="noopener"><img src="{{ site.baseurl }}/img/chapter16/hcmus-mth10439-phuong-phap-so-dstt-hk1-2025-2026.jpg" alt="Đề thi Phương pháp số trong Đại số tuyến tính MTH10439, ĐHKHTN ĐHQG-HCM, HK1 2025–2026" loading="lazy" width="472" height="592"></a><figcaption>MTH10439 · HK1 2025–2026</figcaption></figure>
</div>

<p class="exam-note"><small>Bấm vào ảnh để xem kích thước đầy đủ.</small></p>

**Tóm tắt đề bài.**

1. (2 điểm) $$A\in\mathbb{C}^{m\times m}$$ thoả $$A^{*}=-A$$. Chứng minh: (a) $$I-A$$ khả nghịch; (b) $$Q=(I-A)^{-1}(I+A)$$ là ma trận unita.
2. (1,5 điểm) $$A=\begin{pmatrix}2&0\\ 2&6\end{pmatrix}$$. Tính (a) $$\lVert A\rVert_1$$, (b) $$\lVert A\rVert_2$$, (c) $$\lVert A\rVert_\infty$$.
3. (1,5 điểm) $$B\in\mathbb{C}^{2026\times 2026}$$; với mỗi $$i\in\{1,2,\dots,2026\}$$, mọi phần tử trên dòng $$i$$ bằng $$i\times 2026$$. Tính $$\lVert B\rVert_\infty$$.
4. (1 điểm) $$A$$ Hermit ($$A^{*}=A$$). Chứng minh các giá trị suy biến của $$A$$ bằng trị tuyệt đối các trị riêng của $$A$$.
5. (1 điểm) Chứng minh một toán tử chiếu là toán tử chiếu trực giao khi và chỉ khi nó là ma trận Hermit.
6. (1 điểm) Trình bày thuật toán trực giao hoá Gram–Schmidt và độ phức tạp.
7. (1 điểm) Trình bày thuật toán giải bài toán bình phương tối thiểu bằng phân rã SVD và độ phức tạp.
8. (1 điểm) Trình bày phương pháp khử Gauss không chọn phần tử trụ và độ phức tạp.

## 2. Bảng đáp án và bài học tham chiếu

| Câu | Điểm | Nội dung / Đáp số | Bài học tham chiếu |
|---:|---:|---|---|
| [Câu 1](#g1) | 2 | $$I-A$$ khả nghịch; $$Q=(I-A)^{-1}(I+A)$$ unita (biến đổi Cayley) | [03-03]({{ '/contents/vi/chapter03/03_03_Ma_Tran_Nghich_Dao/' | relative_url }}), [07-07]({{ '/contents/vi/chapter07/07_07_Ma_Tran_Truc_Giao_Phep_Quay_Va_Phan_Xa/' | relative_url }}), [00-02]({{ '/contents/vi/chapter00/00_02_So_Phuc_Va_Truong_So/' | relative_url }}) |
| [Câu 2](#g2) | 1,5 | $$\lVert A\rVert_1=6$$; $$\lVert A\rVert_2=\sqrt{22+2\sqrt{85}}\approx 6{,}3592$$; $$\lVert A\rVert_\infty=8$$ | [07-01]({{ '/contents/vi/chapter07/07_01_Tich_Vo_Huong_Tong_Quat_Va_Chuan/' | relative_url }}), [11-01]({{ '/contents/vi/chapter11/11_01_Phan_Ra_Gia_Tri_Ky_Di_Goc_Nhin_Hinh_Hoc/' | relative_url }}) |
| [Câu 3](#g2) | 1,5 | $$\lVert B\rVert_\infty=2026^{3}=8\,316\,073\,576$$ | [07-01]({{ '/contents/vi/chapter07/07_01_Tich_Vo_Huong_Tong_Quat_Va_Chuan/' | relative_url }}) |
| [Câu 4](#g3) | 1 | $$\sigma_i(A)=\lvert\lambda_i(A)\rvert$$ | [10-01]({{ '/contents/vi/chapter10/10_01_Dinh_Ly_Pho_Cho_Ma_Tran_Doi_Xung_Thuc/' | relative_url }}), [11-01]({{ '/contents/vi/chapter11/11_01_Phan_Ra_Gia_Tri_Ky_Di_Goc_Nhin_Hinh_Hoc/' | relative_url }}), [11-02]({{ '/contents/vi/chapter11/11_02_Tinh_SVD/' | relative_url }}) |
| [Câu 5](#g3) | 1 | $$P^{2}=P$$ là phép chiếu trực giao $$\iff P^{*}=P$$ | [07-04]({{ '/contents/vi/chapter07/07_04_Hinh_Chieu_Vuong_Goc/' | relative_url }}), [07-03]({{ '/contents/vi/chapter07/07_03_Ho_Truc_Giao_Va_Phan_Bu_Truc_Giao/' | relative_url }}) |
| [Câu 6](#g4) | 1 | Gram–Schmidt cổ điển / cải tiến; $$\approx 2mn^{2}$$ flop | [07-05]({{ '/contents/vi/chapter07/07_05_Qua_Trinh_Gram_Schmidt/' | relative_url }}), [07-06]({{ '/contents/vi/chapter07/07_06_Phan_Ra_QR/' | relative_url }}) |
| [Câu 7](#g4) | 1 | $$x=V\Sigma^{+}U^{*}b$$; $$O(mn^{2})$$, khoảng $$2mn^{2}+11n^{3}$$ flop ($$m\ge n$$) | [11-04]({{ '/contents/vi/chapter11/11_04_Gia_Nghich_Dao/' | relative_url }}), [11-02]({{ '/contents/vi/chapter11/11_02_Tinh_SVD/' | relative_url }}), [08-04]({{ '/contents/vi/chapter08/08_04_Binh_Phuong_Toi_Thieu_Bang_QR/' | relative_url }}) |
| [Câu 8](#g4) | 1 | Khử Gauss không chọn trụ; $$\approx \tfrac{2}{3}n^{3}$$ flop | [02-03]({{ '/contents/vi/chapter02/02_03_Khu_Gauss_Va_Gauss_Jordan/' | relative_url }}), [03-04]({{ '/contents/vi/chapter03/03_04_Ma_Tran_So_Cap_Va_Phan_Ra_LU/' | relative_url }}), [02-06]({{ '/contents/vi/chapter02/02_06_Sai_So_Lam_Tron_Va_Chon_Phan_Tu_Chot/' | relative_url }}) |

## 3. Lời giải ngắn gọn theo từng nhóm câu

Bấm vào tiêu đề nhóm để mở lời giải.

<details markdown="1" id="g1">
<summary>Câu 1: Ma trận phản Hermit, biến đổi Cayley và ma trận unita <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter03/03_03_Ma_Tran_Nghich_Dao/' | relative_url }}">03-03</a>, <a href="{{ '/contents/vi/chapter07/07_07_Ma_Tran_Truc_Giao_Phep_Quay_Va_Phan_Xa/' | relative_url }}">07-07</a>, <a href="{{ '/contents/vi/chapter00/00_02_So_Phuc_Va_Truong_So/' | relative_url }}">00-02</a></span></summary>

- **(a)** Giả sử $$(I-A)x=\mathbf{0}$$, tức $$Ax=x$$. Với mọi $$x$$, số $$x^{*}Ax$$ thoả $$\overline{x^{*}Ax}=x^{*}A^{*}x=-x^{*}Ax$$, nên $$x^{*}Ax$$ thuần ảo ([00-02]({{ '/contents/vi/chapter00/00_02_So_Phuc_Va_Truong_So/' | relative_url }})). Mặt khác $$x^{*}Ax=x^{*}x=\lVert x\rVert_2^{2}$$ là số thực, do đó $$\lVert x\rVert_2^{2}=0$$ và $$x=\mathbf{0}$$. Vậy $$I-A$$ khả nghịch ([03-03]({{ '/contents/vi/chapter03/03_03_Ma_Tran_Nghich_Dao/' | relative_url }})).
- **(b)** Vì $$A^{*}=-A$$ nên $$(I+A)^{*}=I-A$$ và $$(I-A)^{*}=I+A$$. Do $$I-A$$ và $$I+A$$ là hai đa thức của cùng ma trận $$A$$, chúng giao hoán, kéo theo $$(I-A)^{-1}$$ giao hoán với $$I+A$$. Khi đó
  $$Q^{*}=(I+A)^{*}\big((I-A)^{-1}\big)^{*}=(I-A)(I+A)^{-1},$$
  $$Q^{*}Q=(I-A)(I+A)^{-1}(I-A)^{-1}(I+A)=(I-A)(I-A)^{-1}(I+A)^{-1}(I+A)=I.$$
  Vậy $$Q^{*}Q=I$$: $$Q$$ là ma trận unita ([07-07]({{ '/contents/vi/chapter07/07_07_Ma_Tran_Truc_Giao_Phep_Quay_Va_Phan_Xa/' | relative_url }}), bản phức của ma trận trực giao).

</details>

<details markdown="1" id="g2">
<summary>Câu 2–3: Chuẩn ma trận cảm sinh $$\lVert\,\cdot\,\rVert_1$$, $$\lVert\,\cdot\,\rVert_2$$, $$\lVert\,\cdot\,\rVert_\infty$$ <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter07/07_01_Tich_Vo_Huong_Tong_Quat_Va_Chuan/' | relative_url }}">07-01</a>, <a href="{{ '/contents/vi/chapter11/11_01_Phan_Ra_Gia_Tri_Ky_Di_Goc_Nhin_Hinh_Hoc/' | relative_url }}">11-01</a></span></summary>

Dùng các công thức chuẩn cảm sinh: $$\lVert M\rVert_1=\max_j\sum_i\lvert m_{ij}\rvert$$ (tổng cột lớn nhất), $$\lVert M\rVert_\infty=\max_i\sum_j\lvert m_{ij}\rvert$$ (tổng dòng lớn nhất), $$\lVert M\rVert_2=\sigma_{\max}(M)=\sqrt{\lambda_{\max}(M^{*}M)}$$ ([07-01]({{ '/contents/vi/chapter07/07_01_Tich_Vo_Huong_Tong_Quat_Va_Chuan/' | relative_url }}), [11-01]({{ '/contents/vi/chapter11/11_01_Phan_Ra_Gia_Tri_Ky_Di_Goc_Nhin_Hinh_Hoc/' | relative_url }})).

- **Câu 2a)** Tổng các cột của $$A$$: $$2+2=4$$ và $$0+6=6$$, nên $$\lVert A\rVert_1=6$$.
- **Câu 2b)** $$A^{T}A=\begin{pmatrix}8&12\\ 12&36\end{pmatrix}$$, đa thức đặc trưng $$\lambda^{2}-44\lambda+144$$, trị riêng $$22\pm 2\sqrt{85}$$. Do đó $$\lVert A\rVert_2=\sqrt{22+2\sqrt{85}}\approx 6{,}3592$$.
- **Câu 2c)** Tổng các dòng của $$A$$: $$2+0=2$$ và $$2+6=8$$, nên $$\lVert A\rVert_\infty=8$$.
- **Câu 3)** Dòng $$i$$ của $$B$$ có $$2026$$ phần tử, mỗi phần tử bằng $$2026\,i$$, nên tổng trị tuyệt đối của dòng $$i$$ là $$2026\cdot 2026\,i=2026^{2}\,i$$. Giá trị lớn nhất đạt tại $$i=2026$$:
  $$\lVert B\rVert_\infty=2026^{2}\cdot 2026=2026^{3}=8\,316\,073\,576.$$

</details>

<details markdown="1" id="g3">
<summary>Câu 4–5: Ma trận Hermit, giá trị suy biến và toán tử chiếu <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter10/10_01_Dinh_Ly_Pho_Cho_Ma_Tran_Doi_Xung_Thuc/' | relative_url }}">10-01</a>, <a href="{{ '/contents/vi/chapter11/11_01_Phan_Ra_Gia_Tri_Ky_Di_Goc_Nhin_Hinh_Hoc/' | relative_url }}">11-01</a>, <a href="{{ '/contents/vi/chapter11/11_02_Tinh_SVD/' | relative_url }}">11-02</a>, <a href="{{ '/contents/vi/chapter07/07_04_Hinh_Chieu_Vuong_Goc/' | relative_url }}">07-04</a></span></summary>

- **Câu 4)** Vì $$A^{*}=A$$, định lý phổ cho ma trận Hermit cho $$A=U\Lambda U^{*}$$ với $$U$$ unita và $$\Lambda=\operatorname{diag}(\lambda_1,\dots,\lambda_m)$$, $$\lambda_j\in\mathbb{R}$$ ([10-01]({{ '/contents/vi/chapter10/10_01_Dinh_Ly_Pho_Cho_Ma_Tran_Doi_Xung_Thuc/' | relative_url }})). Khi đó
  $$A^{*}A=U\Lambda U^{*}U\Lambda U^{*}=U\Lambda^{2}U^{*},$$
  nên trị riêng của $$A^{*}A$$ là $$\lambda_j^{2}$$. Giá trị suy biến của $$A$$ là $$\sigma_j=\sqrt{\lambda_j(A^{*}A)}=\lvert\lambda_j\rvert$$ ([11-01]({{ '/contents/vi/chapter11/11_01_Phan_Ra_Gia_Tri_Ky_Di_Goc_Nhin_Hinh_Hoc/' | relative_url }}), [11-02]({{ '/contents/vi/chapter11/11_02_Tinh_SVD/' | relative_url }})).
- **Câu 5)** Toán tử chiếu là ma trận $$P$$ thoả $$P^{2}=P$$; nó là phép chiếu trực giao khi $$\operatorname{Ker}P=(\operatorname{Im}P)^{\perp}$$.
  - ($$\Rightarrow$$) Nếu $$P$$ là phép chiếu trực giao thì với mọi $$x,y$$: $$Px\in\operatorname{Im}P$$ và $$y-Py\in\operatorname{Ker}P$$, nên $$\langle Px,\,y-Py\rangle=0$$, tức $$\langle Px,y\rangle=\langle Px,Py\rangle$$. Tương tự $$\langle x,Py\rangle=\langle Px,Py\rangle$$. Vậy $$\langle Px,y\rangle=\langle x,Py\rangle$$, suy ra $$P^{*}=P$$ ([07-04]({{ '/contents/vi/chapter07/07_04_Hinh_Chieu_Vuong_Goc/' | relative_url }})).
  - ($$\Leftarrow$$) Nếu $$P^{2}=P$$ và $$P^{*}=P$$, lấy $$u=Px\in\operatorname{Im}P$$ và $$v\in\operatorname{Ker}P$$. Khi đó
    $$\langle u,v\rangle=\langle Px,v\rangle=\langle x,P^{*}v\rangle=\langle x,Pv\rangle=0.$$
    Do đó $$\operatorname{Ker}P\perp\operatorname{Im}P$$: $$P$$ là phép chiếu trực giao ([07-03]({{ '/contents/vi/chapter07/07_03_Ho_Truc_Giao_Va_Phan_Bu_Truc_Giao/' | relative_url }})).

</details>

<details markdown="1" id="g4">
<summary>Câu 6–8: Gram–Schmidt, bình phương tối thiểu bằng SVD, khử Gauss và độ phức tạp <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter07/07_05_Qua_Trinh_Gram_Schmidt/' | relative_url }}">07-05</a>, <a href="{{ '/contents/vi/chapter07/07_06_Phan_Ra_QR/' | relative_url }}">07-06</a>, <a href="{{ '/contents/vi/chapter11/11_04_Gia_Nghich_Dao/' | relative_url }}">11-04</a>, <a href="{{ '/contents/vi/chapter11/11_02_Tinh_SVD/' | relative_url }}">11-02</a>, <a href="{{ '/contents/vi/chapter08/08_04_Binh_Phuong_Toi_Thieu_Bang_QR/' | relative_url }}">08-04</a>, <a href="{{ '/contents/vi/chapter02/02_03_Khu_Gauss_Va_Gauss_Jordan/' | relative_url }}">02-03</a>, <a href="{{ '/contents/vi/chapter03/03_04_Ma_Tran_So_Cap_Va_Phan_Ra_LU/' | relative_url }}">03-04</a></span></summary>

- **Câu 6) Gram–Schmidt.** Cho $$A=[\,a_1\mid\dots\mid a_n\,]\in\mathbb{C}^{m\times n}$$ có các cột độc lập tuyến tính ([07-05]({{ '/contents/vi/chapter07/07_05_Qua_Trinh_Gram_Schmidt/' | relative_url }})). Với $$j=1,\dots,n$$:
  1. $$v_j=a_j-\sum_{i=1}^{j-1}r_{ij}q_i$$, với $$r_{ij}=q_i^{*}a_j$$ (bản cổ điển) hoặc $$r_{ij}=q_i^{*}v$$ trên vectơ $$v$$ đang được cập nhật (bản cải tiến);
  2. $$r_{jj}=\lVert v_j\rVert_2$$, $$q_j=v_j/r_{jj}$$.

  Kết quả là $$A=QR$$ với $$Q$$ có các cột trực chuẩn và $$R=(r_{ij})$$ tam giác trên ([07-06]({{ '/contents/vi/chapter07/07_06_Phan_Ra_QR/' | relative_url }})). Mỗi cặp $$(i,j)$$ tốn khoảng $$4m$$ flop (tích vô hướng $$2m$$, nhân vô hướng $$m$$, trừ $$m$$); tổng theo $$j>i$$ cho độ phức tạp $$\approx 2mn^{2}$$ flop cho cả hai bản.
- **Câu 7) Bình phương tối thiểu bằng SVD.** Với $$A\in\mathbb{C}^{m\times n}$$, $$m\ge n$$ ([11-04]({{ '/contents/vi/chapter11/11_04_Gia_Nghich_Dao/' | relative_url }}), [11-02]({{ '/contents/vi/chapter11/11_02_Tinh_SVD/' | relative_url }})):
  1. Tính SVD $$A=U\Sigma V^{*}$$, $$\operatorname{rank}A=r$$.
  2. Tính $$c=U^{*}b$$.
  3. Đặt $$y_i=c_i/\sigma_i$$ với $$i\le r$$ và $$y_i=0$$ với $$i>r$$ (khi hạng không đầy đủ, đây là nghiệm có chuẩn nhỏ nhất).
  4. Tính $$x=Vy$$.

  Khi $$A$$ có hạng cột đầy đủ, nghiệm trùng với nghiệm của phương trình chuẩn và của QR ([08-04]({{ '/contents/vi/chapter08/08_04_Binh_Phuong_Toi_Thieu_Bang_QR/' | relative_url }})). Chi phí chủ yếu nằm ở bước SVD: $$O(mn^{2})$$, khoảng $$2mn^{2}+11n^{3}$$ flop ($$m\ge n$$); các bước còn lại tốn $$O(mn)$$.
- **Câu 8) Khử Gauss không chọn phần tử trụ.** Với $$Ax=b$$, $$A$$ vuông cấp $$n$$ ([02-03]({{ '/contents/vi/chapter02/02_03_Khu_Gauss_Va_Gauss_Jordan/' | relative_url }}), [03-04]({{ '/contents/vi/chapter03/03_04_Ma_Tran_So_Cap_Va_Phan_Ra_LU/' | relative_url }})):
  1. Với $$k=1,\dots,n-1$$: với mỗi $$i=k+1,\dots,n$$, tính $$\ell_{ik}=a_{ik}/a_{kk}$$, rồi $$a_{ij}\leftarrow a_{ij}-\ell_{ik}a_{kj}$$ ($$j=k+1,\dots,n$$) và $$b_i\leftarrow b_i-\ell_{ik}b_k$$. Thuật toán dừng nếu gặp $$a_{kk}=0$$; trong tính toán dấu phẩy động, phần tử trụ nhỏ gây mất ổn định, khi đó cần chọn phần tử trụ ([02-06]({{ '/contents/vi/chapter02/02_06_Sai_So_Lam_Tron_Va_Chon_Phan_Tu_Chot/' | relative_url }})).
  2. Giải $$Ux=b$$ bằng thế ngược: $$x_i=\big(b_i-\sum_{j>i}u_{ij}x_j\big)/u_{ii}$$.

  Số flop của bước khử là $$\sum_{k=1}^{n-1}\big[(n-k)+2(n-k)^{2}\big]=\tfrac{2}{3}n^{3}-\tfrac{1}{2}n^{2}-\tfrac{1}{6}n\approx\tfrac{2}{3}n^{3}$$; cập nhật $$b$$ và thế ngược tốn thêm $$n^{2}$$ flop.

</details>

</div>
