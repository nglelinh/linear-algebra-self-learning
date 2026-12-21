---
layout: post
title: "Đề thi kết thúc học phần Đại số tuyến tính (864007) — Đề số 3, HK1 2026–2027 — Trường Đại học Sài Gòn"
chapter: "16"
order: 3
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

<p class="exam-note"><small>Ngôn ngữ: <strong>Tiếng Việt</strong> · <a href="{{ '/contents/en/chapter16/03_SGU_Dai_So_Tuyen_Tinh_HK1_2026_2027_De3/' | relative_url }}">English</a></small></p>

Trường Đại học Sài Gòn · Đại số tuyến tính (864007) · Đề thi kết thúc học phần số 3 (phục dựng), học kỳ 1, năm học 2026–2027 · 90 phút · 5 câu tự luận (10 điểm). Đề bài nằm trong ảnh gốc bên dưới.

## 1. Đề thi gốc

<div class="exam-gallery exam-gallery-single">
<figure><a href="{{ site.baseurl }}/img/chapter16/sgu-864007-dai-so-tuyen-tinh-hk1-2026-2027-de3.jpg" target="_blank" rel="noopener"><img src="{{ site.baseurl }}/img/chapter16/sgu-864007-dai-so-tuyen-tinh-hk1-2026-2027-de3.jpg" alt="Đề thi Đại số tuyến tính SGU, Đề số 3, HK1 2026–2027" loading="lazy" width="493" height="617"></a><figcaption>Đề số 3 · HK1 2026–2027</figcaption></figure>
</div>

<p class="exam-note"><small>Bấm vào ảnh để xem kích thước đầy đủ.</small></p>

## 2. Bảng đáp án và bài học tham chiếu

| Câu | Đáp án | Chủ đề | Bài học tham chiếu |
|---:|:---|---|---|
| [Câu 1a](#g1) | $$A^{2}-2A+3I_{2}=\begin{pmatrix}-13&-3\\ 5&-12\end{pmatrix}$$ | Phép toán ma trận | [03-01]({{ '/contents/vi/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/' | relative_url }}) |
| [Câu 1b](#g1) | $$\begin{pmatrix}-3&1&-2\\ -1&0&-1\\ -5&1&-3\end{pmatrix}$$ | Ma trận nghịch đảo | [03-03]({{ '/contents/vi/chapter03/03_03_Ma_Tran_Nghich_Dao/' | relative_url }}), [04-03]({{ '/contents/vi/chapter04/04_03_Khai_Trien_Laplace_Va_Ma_Tran_Phu_Hop/' | relative_url }}) |
| [Câu 2a](#g2) | $$x=(-7t,\,12t,\,4t,\,t),\ t\in\mathbb{R}$$ | Hệ thuần nhất | [02-05]({{ '/contents/vi/chapter02/02_05_He_Thuan_Nhat_Va_Nghiem_Tong_Quat/' | relative_url }}), [02-03]({{ '/contents/vi/chapter02/02_03_Khu_Gauss_Va_Gauss_Jordan/' | relative_url }}) |
| [Câu 2b](#g2) | $$\left\{(-7,12,4,1)\right\}$$ | Nghiệm cơ bản | [02-05]({{ '/contents/vi/chapter02/02_05_He_Thuan_Nhat_Va_Nghiem_Tong_Quat/' | relative_url }}) |
| [Câu 3a](#g3) | $$\mathcal{A}$$ là cơ sở của $$\mathbb{R}^{3}$$ | Cơ sở | [05-03]({{ '/contents/vi/chapter05/05_03_Co_So_Va_So_Chieu/' | relative_url }}) |
| [Câu 3b](#g3) | $$[\,\alpha\,]_{\mathcal{A}}=(0,1,2)$$ | Tọa độ theo cơ sở | [05-06]({{ '/contents/vi/chapter05/05_06_Toa_Do_Va_Doi_Co_So/' | relative_url }}) |
| [Câu 4a](#g4) | $$f$$ tuyến tính | Ánh xạ tuyến tính | [06-01]({{ '/contents/vi/chapter06/06_01_Dinh_Nghia_Va_Vi_Du/' | relative_url }}) |
| [Câu 4b](#g4) | $$\operatorname{Ker}f=\{\mathbf{0}\}$$, không có cơ sở, $$\dim\operatorname{Ker}f=0$$ | Hạt nhân | [06-03]({{ '/contents/vi/chapter06/06_03_Hat_Nhan_Va_Anh/' | relative_url }}), [06-02]({{ '/contents/vi/chapter06/06_02_Ma_Tran_Cua_Anh_Xa_Tuyen_Tinh/' | relative_url }}) |
| [Câu 5a](#g5) | $$\lambda_1=1$$, $$\lambda_2=2$$ (bội 2) | Trị riêng | [09-01]({{ '/contents/vi/chapter09/09_01_Tri_Rieng_Va_Vecto_Rieng/' | relative_url }}), [09-02]({{ '/contents/vi/chapter09/09_02_Da_Thuc_Dac_Trung/' | relative_url }}) |
| [Câu 5b](#g5) | Chéo hóa được, $$P=\begin{pmatrix}-1&-1&1\\ 3&1&0\\ 3&0&2\end{pmatrix}$$, $$D=\operatorname{diag}(1,2,2)$$ | Chéo hóa | [09-04]({{ '/contents/vi/chapter09/09_04_Cheo_Hoa_Ma_Tran/' | relative_url }}) |

## 3. Lời giải ngắn gọn theo từng nhóm câu

Bấm vào tiêu đề nhóm để mở lời giải. Đề bài chi tiết xem ở ảnh gốc phía trên.

<details markdown="1" id="g1">
<summary>Câu 1: Đa thức ma trận và ma trận nghịch đảo <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/' | relative_url }}">03-01</a><a href="{{ '/contents/vi/chapter03/03_03_Ma_Tran_Nghich_Dao/' | relative_url }}">03-03</a><a href="{{ '/contents/vi/chapter04/04_03_Khai_Trien_Laplace_Va_Ma_Tran_Phu_Hop/' | relative_url }}">04-03</a></span></summary>

- **a)** $$A=\begin{pmatrix}1&3\\ -5&0\end{pmatrix}$$, $$A^{2}=\begin{pmatrix}-14&3\\ -5&-15\end{pmatrix}$$ ([03-01]({{ '/contents/vi/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/' | relative_url }})). Do đó
  $$A^{2}-2A+3I_{2}=\begin{pmatrix}-14&3\\ -5&-15\end{pmatrix}-\begin{pmatrix}2&6\\ -10&0\end{pmatrix}+\begin{pmatrix}3&0\\ 0&3\end{pmatrix}=\begin{pmatrix}-13&-3\\ 5&-12\end{pmatrix}.$$
- **b)** $$\det B=1\ne 0$$. Ma trận phụ hợp ([04-03]({{ '/contents/vi/chapter04/04_03_Khai_Trien_Laplace_Va_Ma_Tran_Phu_Hop/' | relative_url }})) cho $$B^{-1}=\begin{pmatrix}-3&1&-2\\ -1&0&-1\\ -5&1&-3\end{pmatrix}$$; kiểm tra $$BB^{-1}=I_{3}$$.

</details>

<details markdown="1" id="g2">
<summary>Câu 2: Hệ phương trình thuần nhất <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter02/02_03_Khu_Gauss_Va_Gauss_Jordan/' | relative_url }}">02-03</a><a href="{{ '/contents/vi/chapter02/02_05_He_Thuan_Nhat_Va_Nghiem_Tong_Quat/' | relative_url }}">02-05</a></span></summary>

- **a)** Khử Gauss ma trận hệ số ([02-03]({{ '/contents/vi/chapter02/02_03_Khu_Gauss_Va_Gauss_Jordan/' | relative_url }})) được dạng bậc thang với các dòng khác không $$(1,0,0,7)$$, $$(0,1,0,-12)$$, $$(0,0,1,-4)$$. Hạng bằng 3, một ẩn tự do $$x_4=t$$: $$x_1=-7t$$, $$x_2=12t$$, $$x_3=4t$$ ([02-05]({{ '/contents/vi/chapter02/02_05_He_Thuan_Nhat_Va_Nghiem_Tong_Quat/' | relative_url }})).
- **b)** Không gian nghiệm có số chiều 1; chọn $$t=1$$ được nghiệm cơ bản $$\left\{(-7,12,4,1)\right\}$$.

</details>

<details markdown="1" id="g3">
<summary>Câu 3: Cơ sở và tọa độ <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter05/05_03_Co_So_Va_So_Chieu/' | relative_url }}">05-03</a><a href="{{ '/contents/vi/chapter05/05_06_Toa_Do_Va_Doi_Co_So/' | relative_url }}">05-06</a></span></summary>

- **a)** Ma trận có các cột là $$\alpha_1,\alpha_2,\alpha_3$$ có định thức $$-2\ne 0$$, nên ba vectơ độc lập tuyến tính. Trong $$\mathbb{R}^{3}$$, ba vectơ độc lập tuyến tính lập thành một cơ sở ([05-03]({{ '/contents/vi/chapter05/05_03_Co_So_Va_So_Chieu/' | relative_url }})).
- **b)** Giải $$\alpha=c_1\alpha_1+c_2\alpha_2+c_3\alpha_3$$: $$c_1+c_2=1$$, $$c_1+c_3=2$$, $$c_2+c_3=3$$, được $$c_1=0$$, $$c_2=1$$, $$c_3=2$$ ([05-06]({{ '/contents/vi/chapter05/05_06_Toa_Do_Va_Doi_Co_So/' | relative_url }})). Vậy $$[\,\alpha\,]_{\mathcal{A}}=(0,1,2)$$.

</details>

<details markdown="1" id="g4">
<summary>Câu 4: Ánh xạ tuyến tính và hạt nhân <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter06/06_01_Dinh_Nghia_Va_Vi_Du/' | relative_url }}">06-01</a><a href="{{ '/contents/vi/chapter06/06_02_Ma_Tran_Cua_Anh_Xa_Tuyen_Tinh/' | relative_url }}">06-02</a><a href="{{ '/contents/vi/chapter06/06_03_Hat_Nhan_Va_Anh/' | relative_url }}">06-03</a></span></summary>

- **a)** Mỗi thành phần của $$f(x_1,x_2,x_3)=(x_1-2x_2+x_3,\ x_2+x_3,\ x_1+x_2-2x_3)$$ là biểu thức tuyến tính thuần nhất, nên $$f(\mathbf{u}+\mathbf{v})=f(\mathbf{u})+f(\mathbf{v})$$ và $$f(c\mathbf{u})=cf(\mathbf{u})$$ ([06-01]({{ '/contents/vi/chapter06/06_01_Dinh_Nghia_Va_Vi_Du/' | relative_url }})).
- **b)** Ma trận của $$f$$ theo cơ sở chính tắc là $$\begin{pmatrix}1&-2&1\\ 0&1&1\\ 1&1&-2\end{pmatrix}$$, có định thức $$\ne 0$$ và hạng 3 ([06-02]({{ '/contents/vi/chapter06/06_02_Ma_Tran_Cua_Anh_Xa_Tuyen_Tinh/' | relative_url }})). Hệ $$f(\mathbf{x})=\mathbf{0}$$ chỉ có nghiệm $$\mathbf{x}=\mathbf{0}$$, nên $$\operatorname{Ker}f=\{\mathbf{0}\}$$: không có cơ sở (hoặc cơ sở rỗng) và $$\dim\operatorname{Ker}f=0$$ ([06-03]({{ '/contents/vi/chapter06/06_03_Hat_Nhan_Va_Anh/' | relative_url }})).

</details>

<details markdown="1" id="g5">
<summary>Câu 5: Trị riêng và chéo hóa <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter09/09_01_Tri_Rieng_Va_Vecto_Rieng/' | relative_url }}">09-01</a><a href="{{ '/contents/vi/chapter09/09_02_Da_Thuc_Dac_Trung/' | relative_url }}">09-02</a><a href="{{ '/contents/vi/chapter09/09_04_Cheo_Hoa_Ma_Tran/' | relative_url }}">09-04</a></span></summary>

- **a)** $$\det(A-\lambda I)=-(\lambda-1)(\lambda-2)^{2}$$ ([09-02]({{ '/contents/vi/chapter09/09_02_Da_Thuc_Dac_Trung/' | relative_url }})). Trị riêng: $$\lambda_1=1$$ (bội 1), $$\lambda_2=2$$ (bội 2).
- **b)** $$E_1=\operatorname{span}\{(-1,3,3)\}$$; $$E_2$$ có cơ sở $$\left\{(-1,1,0),\ (1,0,2)\right\}$$ ([09-01]({{ '/contents/vi/chapter09/09_01_Tri_Rieng_Va_Vecto_Rieng/' | relative_url }})). Có đủ 3 vectơ riêng độc lập tuyến tính nên $$A$$ chéo hóa được ([09-04]({{ '/contents/vi/chapter09/09_04_Cheo_Hoa_Ma_Tran/' | relative_url }})): với $$P=\begin{pmatrix}-1&-1&1\\ 3&1&0\\ 3&0&2\end{pmatrix}$$ thì $$P^{-1}AP=\operatorname{diag}(1,2,2)$$.

</details>

</div>
