---
layout: post
title: "Đề thi kết thúc học phần Hình học giải tích (MATH1405), HK1 2026–2027 — Trường ĐHSP TPHCM"
chapter: "16"
order: 5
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

<p class="exam-note"><small>Ngôn ngữ: <strong>Tiếng Việt</strong> · <a href="{{ '/contents/en/chapter16/05_DHSP_TPHCM_MATH1405_Analytic_Geometry_HK1_2026_2027/' | relative_url }}">English</a></small></p>

Trường Đại học Sư phạm Thành phố Hồ Chí Minh, Khoa Toán – Tin · Hình học giải tích (MATH1405) · Đề thi kết thúc học phần, học kỳ 1, năm học 2026–2027 · 90 phút · không được dùng tài liệu · 4 bài tự luận (10 điểm). Đề bài nằm trong ảnh gốc bên dưới.

## 1. Đề thi gốc

<div class="exam-gallery exam-gallery-single">
<figure><a href="{{ site.baseurl }}/img/chapter16/dhsp-tphcm-math1405-hinh-hoc-giai-tich-hk1-2026-2027.jpg" target="_blank" rel="noopener"><img src="{{ site.baseurl }}/img/chapter16/dhsp-tphcm-math1405-hinh-hoc-giai-tich-hk1-2026-2027.jpg" alt="Đề thi Hình học giải tích MATH1405, Trường ĐHSP TPHCM, HK1 2026–2027" loading="lazy" width="1400" height="1985"></a><figcaption>MATH1405 · HK1 2026–2027</figcaption></figure>
</div>

<p class="exam-note"><small>Bấm vào ảnh để xem kích thước đầy đủ.</small></p>

## 2. Bảng đáp án và bài học tham chiếu

| Câu | Đáp án | Chủ đề | Bài học tham chiếu |
|---:|:---|---|---|
| [Bài 1a](#g1) | $$\lvert\vec u,\vec v,\vec w\rvert^{2}=\det G(\vec u,\vec v,\vec w)$$, với $$G$$ là ma trận Gram của ba vectơ | Tích hỗn tạp, định thức Gram | [04-01]({{ '/contents/vi/chapter04/04_01_Dinh_Thuc_Qua_Dien_Tich_Va_The_Tich/' | relative_url }}), [04-05]({{ '/contents/vi/chapter04/04_05_Dinh_Thuc_Cua_Tich_Va_Y_Nghia_Hinh_Hoc/' | relative_url }}) |
| [Bài 1b](#g1) | Công thức Cayley–Menger đúng; định thức Cayley–Menger bằng $$8\det G$$ | Thể tích tứ diện | [04-01]({{ '/contents/vi/chapter04/04_01_Dinh_Thuc_Qua_Dien_Tich_Va_The_Tich/' | relative_url }}), [04-02]({{ '/contents/vi/chapter04/04_02_Tinh_Chat_Cua_Dinh_Thuc/' | relative_url }}) |
| [Bài 2a](#g2) | Đường đối cực của $$M(4,t)$$ luôn cắt $$(C)$$ tại hai điểm phân biệt | Tiếp tuyến, đối cực của đường bậc hai | [10-03]({{ '/contents/vi/chapter10/10_03_Dang_Toan_Phuong_Va_Duong_Muc/' | relative_url }}), [01-03]({{ '/contents/vi/chapter01/01_03_Duong_Thang_Va_Mat_Phang/' | relative_url }}) |
| [Bài 2b](#g2) | $$I\left(\dfrac{5}{2},\dfrac{1}{2}\right)$$, là cực của đường thẳng $$x=4$$ | Cực và đối cực | [10-03]({{ '/contents/vi/chapter10/10_03_Dang_Toan_Phuong_Va_Duong_Muc/' | relative_url }}), [03-01]({{ '/contents/vi/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/' | relative_url }}) |
| [Bài 2c](#g2) | $$X'^{2}+Y'^{2}=1$$ với $$X'=x-2$$, $$Y'=x+y-3$$: elip | Thu gọn đường bậc hai | [10-03]({{ '/contents/vi/chapter10/10_03_Dang_Toan_Phuong_Va_Duong_Muc/' | relative_url }}), [05-06]({{ '/contents/vi/chapter05/05_06_Toa_Do_Va_Doi_Co_So/' | relative_url }}) |
| [Bài 3a](#g3) | $$I(1,2,-1)$$ | Tâm mặt bậc hai | [02-03]({{ '/contents/vi/chapter02/02_03_Khu_Gauss_Va_Gauss_Jordan/' | relative_url }}), [10-03]({{ '/contents/vi/chapter10/10_03_Dang_Toan_Phuong_Va_Duong_Muc/' | relative_url }}) |
| [Bài 3b](#g3) | Hai mặt phẳng $$x-z=2$$ và $$y-z=3$$ | Thiết diện tròn, trị riêng | [10-02]({{ '/contents/vi/chapter10/10_02_Cheo_Hoa_Truc_Giao/' | relative_url }}), [01-03]({{ '/contents/vi/chapter01/01_03_Duong_Thang_Va_Mat_Phang/' | relative_url }}) |
| [Bài 3c](#g3) | $$\dfrac{X^{2}}{4}+Y^{2}+\dfrac{5Z^{2}}{4}=1$$: ellipsoid | Dạng chính tắc mặt bậc hai | [10-02]({{ '/contents/vi/chapter10/10_02_Cheo_Hoa_Truc_Giao/' | relative_url }}), [10-03]({{ '/contents/vi/chapter10/10_03_Dang_Toan_Phuong_Va_Duong_Muc/' | relative_url }}) |
| [Bài 4a](#g4) | $$2x+2y+2z-3=0$$ | Mặt kính liên hợp | [10-03]({{ '/contents/vi/chapter10/10_03_Dang_Toan_Phuong_Va_Duong_Muc/' | relative_url }}), [01-03]({{ '/contents/vi/chapter01/01_03_Duong_Thang_Va_Mat_Phang/' | relative_url }}) |
| [Bài 4b](#g4) | Phương $$(2,-3,1)$$, sinh bởi hạt nhân của ma trận dạng toàn phương | Mặt kính, hạt nhân | [06-03]({{ '/contents/vi/chapter06/06_03_Hat_Nhan_Va_Anh/' | relative_url }}), [02-05]({{ '/contents/vi/chapter02/02_05_He_Thuan_Nhat_Va_Nghiem_Tong_Quat/' | relative_url }}) |

## 3. Lời giải ngắn gọn theo từng nhóm câu

Bấm vào tiêu đề nhóm để mở lời giải. Đề bài chi tiết xem ở ảnh gốc phía trên.

<details markdown="1" id="g1">
<summary>Bài 1: Tích hỗn tạp, định thức Gram và công thức Cayley–Menger <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter04/04_01_Dinh_Thuc_Qua_Dien_Tich_Va_The_Tich/' | relative_url }}">04-01</a>, <a href="{{ '/contents/vi/chapter04/04_02_Tinh_Chat_Cua_Dinh_Thuc/' | relative_url }}">04-02</a>, <a href="{{ '/contents/vi/chapter04/04_05_Dinh_Thuc_Cua_Tich_Va_Y_Nghia_Hinh_Hoc/' | relative_url }}">04-05</a>, <a href="{{ '/contents/vi/chapter01/01_03_Duong_Thang_Va_Mat_Phang/' | relative_url }}">01-03</a></span></summary>

- **a)** Ký hiệu $$\vec n=\vec v\wedge\vec w$$, $$G$$ là ma trận Gram và $$\Delta=[\vec u,\vec v,\vec w]=\vec u\cdot\vec n$$ ([04-01]({{ '/contents/vi/chapter04/04_01_Dinh_Thuc_Qua_Dien_Tich_Va_The_Tich/' | relative_url }})).
  - Từ hệ thức đã cho, $$\vec w\wedge\vec n=(\vec w\cdot\vec w)\vec v-(\vec w\cdot\vec v)\vec w$$. Vì $$(\vec v\wedge\vec w)\cdot\vec n=\vec v\cdot(\vec w\wedge\vec n)$$ nên $$\lvert\vec n\rvert^{2}=(\vec v\cdot\vec v)(\vec w\cdot\vec w)-(\vec v\cdot\vec w)^{2}$$.
  - Khai triển định thức theo hàng đầu:
    $$\det G=(\vec u\cdot\vec u)\lvert\vec n\rvert^{2}-(\vec u\cdot\vec v)^{2}(\vec w\cdot\vec w)+2(\vec u\cdot\vec v)(\vec u\cdot\vec w)(\vec v\cdot\vec w)-(\vec u\cdot\vec w)^{2}(\vec v\cdot\vec v).$$
  - Mặt khác, hệ thức đã cho cho $$\vec u\wedge\vec n=(\vec u\cdot\vec w)\vec v-(\vec u\cdot\vec v)\vec w$$, nên $$\lvert\vec u\wedge\vec n\rvert^{2}=(\vec u\cdot\vec w)^{2}(\vec v\cdot\vec v)-2(\vec u\cdot\vec v)(\vec u\cdot\vec w)(\vec v\cdot\vec w)+(\vec u\cdot\vec v)^{2}(\vec w\cdot\vec w)$$.
  - Áp dụng đẳng thức Lagrange ở trên cho $$\vec u$$ và $$\vec n$$: $$\lvert\vec u\wedge\vec n\rvert^{2}=(\vec u\cdot\vec u)\lvert\vec n\rvert^{2}-\Delta^{2}$$. So sánh hai biểu thức được $$\Delta^{2}=\det G$$.
- **b)** Đặt $$A$$ làm gốc, $$\vec u=\overrightarrow{AB}$$, $$\vec v=\overrightarrow{AC}$$, $$\vec w=\overrightarrow{AD}$$. Khi đó $$V=\tfrac16\lvert\Delta\rvert$$, nên $$V^{2}=\tfrac1{36}\det G$$ theo câu a) ([04-01]({{ '/contents/vi/chapter04/04_01_Dinh_Thuc_Qua_Dien_Tich_Va_The_Tich/' | relative_url }})).
  - Trong định thức Cayley–Menger, $$BC^{2}=\lvert\vec u\rvert^{2}+\lvert\vec v\rvert^{2}-2\vec u\cdot\vec v$$, tương tự cho $$BD^{2}$$, $$CD^{2}$$.
  - Đổi chỗ hàng 1 và hàng 2 (đổi dấu), trừ hàng 1 cho các hàng 3, 4, 5 rồi trừ cột 1 cho các cột 3, 4, 5. Khai triển theo cột 1 còn định thức cấp 4
    $$\begin{vmatrix} 1 & 1 & 1 & 1 \\ \lvert\vec u\rvert^{2} & -\lvert\vec u\rvert^{2} & \lvert\vec u\rvert^{2}-2\vec u\cdot\vec v & \lvert\vec u\rvert^{2}-2\vec u\cdot\vec w \\ \lvert\vec v\rvert^{2} & \lvert\vec v\rvert^{2}-2\vec u\cdot\vec v & -\lvert\vec v\rvert^{2} & \lvert\vec v\rvert^{2}-2\vec v\cdot\vec w \\ \lvert\vec w\rvert^{2} & \lvert\vec w\rvert^{2}-2\vec u\cdot\vec w & \lvert\vec w\rvert^{2}-2\vec v\cdot\vec w & -\lvert\vec w\rvert^{2} \end{vmatrix}.$$
  - Trừ cột 1 cho ba cột còn lại, rồi trừ $$\lvert\vec u\rvert^{2}$$, $$\lvert\vec v\rvert^{2}$$, $$\lvert\vec w\rvert^{2}$$ lần hàng 1 cho các hàng 2, 3, 4. Định thức cấp 4 bằng $$\det(-2G)=-8\det G$$ ([04-02]({{ '/contents/vi/chapter04/04_02_Tinh_Chat_Cua_Dinh_Thuc/' | relative_url }})).
  - Do đổi chỗ hai hàng, định thức Cayley–Menger bằng $$8\det G=288V^{2}$$.

</details>

<details markdown="1" id="g2">
<summary>Bài 2: Tiếp tuyến, cực – đối cực và thu gọn afin đường bậc hai <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter10/10_03_Dang_Toan_Phuong_Va_Duong_Muc/' | relative_url }}">10-03</a>, <a href="{{ '/contents/vi/chapter05/05_06_Toa_Do_Va_Doi_Co_So/' | relative_url }}">05-06</a>, <a href="{{ '/contents/vi/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/' | relative_url }}">03-01</a>, <a href="{{ '/contents/vi/chapter01/01_03_Duong_Thang_Va_Mat_Phang/' | relative_url }}">01-03</a></span></summary>

Viết $$(C)$$ dưới dạng $$\mathbf{X}^{T}Q\mathbf{X}=0$$ với $$\mathbf{X}=(x,y,1)^{T}$$ và
$$Q=\begin{pmatrix}2&1&-5\\ 1&1&-3\\ -5&-3&12\end{pmatrix},\qquad \det Q=-1.$$
Phần bậc hai $$2x^{2}+2xy+y^{2}=x^{2}+(x+y)^{2}$$ xác định dương, tâm của $$(C)$$ là $$(2,1)$$ và giá trị tại tâm bằng $$-1$$, nên $$(C)$$ là một elip ([10-03]({{ '/contents/vi/chapter10/10_03_Dang_Toan_Phuong_Va_Duong_Muc/' | relative_url }})).

- **a)** Đường đối cực của $$M(4,t)$$ là $$\mathbf{X}^{T}Q\,(4,t,1)^{T}=0$$, tức
  $$(t+3)x+(t+1)y-3t-8=0.$$
  - Nếu $$t\ne -1$$, thế $$y$$ từ đường đối cực vào $$(C)$$ được phương trình bậc hai theo $$x$$ có biệt thức $$4(t^{2}+2t+4)/(t+1)^{2}>0$$.
  - Nếu $$t=-1$$, đường đối cực là $$x=\tfrac52$$, cắt $$(C)$$ tại $$y=\tfrac{1\pm\sqrt3}{2}$$.
  - Vậy đường đối cực luôn cắt $$(C)$$ tại hai điểm phân biệt $$P$$, $$Q$$. Tiếp tuyến của $$(C)$$ tại một điểm $$T\in(C)$$ là đường đối cực của $$T$$; nó đi qua $$M$$ khi và chỉ khi $$T$$ nằm trên đường đối cực của $$M$$. Do đó $$MP$$, $$MQ$$ là hai tiếp tuyến phân biệt.
- **b)** Thay $$I\left(\tfrac52,\tfrac12\right)$$ vào đường đối cực: $$(t+3)\tfrac52+(t+1)\tfrac12-3t-8=0$$ với mọi $$t$$, nên $$PQ$$ luôn đi qua $$I$$. Điểm $$I$$ là cực của đường thẳng $$x=4$$, vì $$Q\left(\tfrac52,\tfrac12,1\right)^{T}$$ tỉ lệ với $$(1,0,-4)^{T}$$ ([03-01]({{ '/contents/vi/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/' | relative_url }})).
- **c)** Đặt $$X=x-2$$, $$Y=y-1$$ (tịnh tiến gốc về tâm), phương trình thành $$2X^{2}+2XY+Y^{2}=1$$, hay $$X^{2}+(X+Y)^{2}=1$$. Phép đổi mục tiêu afin $$X'=X=x-2$$, $$Y'=X+Y=x+y-3$$ đưa về $$X'^{2}+Y'^{2}=1$$ ([05-06]({{ '/contents/vi/chapter05/05_06_Toa_Do_Va_Doi_Co_So/' | relative_url }})). Vậy $$(C)$$ là một elip.

</details>

<details markdown="1" id="g3">
<summary>Bài 3: Tâm, thiết diện tròn và thu gọn mặt bậc hai <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter10/10_02_Cheo_Hoa_Truc_Giao/' | relative_url }}">10-02</a>, <a href="{{ '/contents/vi/chapter10/10_03_Dang_Toan_Phuong_Va_Duong_Muc/' | relative_url }}">10-03</a>, <a href="{{ '/contents/vi/chapter09/09_01_Tri_Rieng_Va_Vecto_Rieng/' | relative_url }}">09-01</a>, <a href="{{ '/contents/vi/chapter02/02_03_Khu_Gauss_Va_Gauss_Jordan/' | relative_url }}">02-03</a>, <a href="{{ '/contents/vi/chapter01/01_03_Duong_Thang_Va_Mat_Phang/' | relative_url }}">01-03</a></span></summary>

Viết $$(S)$$: $$\mathbf{x}^{T}A\mathbf{x}+2\mathbf{b}^{T}\mathbf{x}+8=0$$ với
$$A=\begin{pmatrix}4&-1&1\\ -1&4&1\\ 1&1&2\end{pmatrix},\qquad \mathbf{b}=\begin{pmatrix}-1\\ -6\\ -1\end{pmatrix}.$$

- **a)** Tâm là nghiệm của $$A\mathbf{x}+\mathbf{b}=\mathbf{0}$$: $$4x-y+z=1$$, $$-x+4y+z=6$$, $$x+y+2z=1$$. Khử Gauss được $$I(1,2,-1)$$ ([02-03]({{ '/contents/vi/chapter02/02_03_Khu_Gauss_Va_Gauss_Jordan/' | relative_url }})).
- **c)** $$\det(A-\lambda I)=-(\lambda-1)(\lambda-4)(\lambda-5)$$. Các vectơ riêng đơn vị ứng với $$\lambda=1,4,5$$ lần lượt là $$\tfrac{(-1,-1,2)}{\sqrt6}$$, $$\tfrac{(1,1,1)}{\sqrt3}$$, $$\tfrac{(-1,1,0)}{\sqrt2}$$; chúng lập thành cơ sở trực chuẩn định hướng thuận ([10-02]({{ '/contents/vi/chapter10/10_02_Cheo_Hoa_Truc_Giao/' | relative_url }}), [09-01]({{ '/contents/vi/chapter09/09_01_Tri_Rieng_Va_Vecto_Rieng/' | relative_url }})). Giá trị của vế trái tại $$I$$ bằng $$-4$$. Tịnh tiến gốc về $$I$$ rồi quay trục theo cơ sở trên, phương trình thành $$\xi^{2}+4\eta^{2}+5\zeta^{2}=4$$, tức
  $$\frac{\xi^{2}}{4}+\eta^{2}+\frac{\zeta^{2}}{4/5}=1.$$
  Vậy $$(S)$$ là một ellipsoid với các bình phương nửa trục $$4$$, $$1$$, $$\tfrac45$$.
- **b)** Trong hệ trục chính, gọi $$(\alpha,\beta,\gamma)$$ là pháp vectơ của mặt phẳng qua tâm. Thiết diện là đường tròn khi và chỉ khi dạng toàn phương hạn chế lên mặt phẳng có hai trị riêng bằng nhau; hai trị riêng này là nghiệm của $$\dfrac{\alpha^{2}}{1-\mu}+\dfrac{\beta^{2}}{4-\mu}+\dfrac{\gamma^{2}}{5-\mu}=0$$. Biệt thức của phương trình bậc hai này bằng $$(\alpha^{2}+4\beta^{2}-3\gamma^{2})^{2}+48\beta^{2}\gamma^{2}$$, triệt tiêu khi và chỉ khi $$\beta=0$$ và $$\alpha^{2}=3\gamma^{2}$$. Khi đó $$\mu=4$$ là nghiệm kép, nên bán kính thiết diện bằng $$\sqrt{4/4}=1$$.
  - $$\beta=0$$, $$\alpha=\sqrt3\,\gamma$$: pháp vectơ $$(1,0,-1)$$, mặt phẳng $$x-z=2$$.
  - $$\beta=0$$, $$\alpha=-\sqrt3\,\gamma$$: pháp vectơ $$(0,1,-1)$$, mặt phẳng $$y-z=3$$.
  - Kiểm tra: trong hệ tọa độ trực chuẩn của mỗi mặt phẳng, giao tuyến có phương trình $$a^{2}+b^{2}=1$$.

</details>

<details markdown="1" id="g4">
<summary>Bài 4: Mặt kính liên hợp của mặt bậc hai <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter10/10_03_Dang_Toan_Phuong_Va_Duong_Muc/' | relative_url }}">10-03</a>, <a href="{{ '/contents/vi/chapter06/06_03_Hat_Nhan_Va_Anh/' | relative_url }}">06-03</a>, <a href="{{ '/contents/vi/chapter02/02_05_He_Thuan_Nhat_Va_Nghiem_Tong_Quat/' | relative_url }}">02-05</a></span></summary>

Viết $$(S)$$: $$\mathbf{x}^{T}A\mathbf{x}+2\mathbf{b}^{T}\mathbf{x}+7=0$$ với
$$A=\begin{pmatrix}2&2&2\\ 2&1&-1\\ 2&-1&-7\end{pmatrix},\qquad \mathbf{b}=\begin{pmatrix}-3\\ -1\\ 2\end{pmatrix}.$$
Mặt kính liên hợp với phương $$\mathbf{u}$$ là quỹ tích trung điểm các dây cung song song với $$\mathbf{u}$$; nó có phương trình $$\mathbf{u}^{T}(A\mathbf{x}+\mathbf{b})=0$$.

- **a)** Với $$\mathbf{u}=(1,0,0)$$: trung điểm $$(x_0,y_0,z_0)$$ của dây $$(x_0\pm s,\,y_0,\,z_0)$$ thỏa $$2x_0+2y_0+2z_0-3=0$$. Vậy mặt kính là $$2x+2y+2z-3=0$$.
- **b)** $$\det A=0$$ và $$\operatorname{rank}A=2$$; hệ $$A\mathbf{d}=\mathbf{0}$$ có nghiệm $$\mathbf{d}=(2,-3,1)$$ ([02-05]({{ '/contents/vi/chapter02/02_05_He_Thuan_Nhat_Va_Nghiem_Tong_Quat/' | relative_url }}), [06-03]({{ '/contents/vi/chapter06/06_03_Hat_Nhan_Va_Anh/' | relative_url }})).
  - Mặt kính liên hợp với $$\mathbf{u}$$ có pháp vectơ $$A\mathbf{u}$$. Vì $$(A\mathbf{u})\cdot\mathbf{d}=\mathbf{u}\cdot(A\mathbf{d})=0$$, phương $$\mathbf{d}$$ song song với mọi mặt kính.
  - Với $$\mathbf{u}$$ không cùng phương $$\mathbf{d}$$ thì $$A\mathbf{u}\ne\mathbf{0}$$, mặt kính tồn tại và chứa phương $$\mathbf{d}$$. Với $$\mathbf{u}=\mathbf{d}$$, phương trình trở thành $$\mathbf{d}\cdot\mathbf{b}=-1\ne 0$$, không có mặt kính liên hợp.
  - Vậy mọi mặt kính của $$(S)$$ chứa phương $$(2,-3,1)$$.

</details>

</div>
