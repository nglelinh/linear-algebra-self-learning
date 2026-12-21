---
layout: post
title: "Đề minh họa kiểm tra định kì — Đại số (MI1141, ĐHBK Hà Nội)"
chapter: "16"
order: 1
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

Đại học Bách khoa Hà Nội, Viện Toán ứng dụng và Tin học · **Đề minh họa kiểm tra định kì, học phần Đại số (MI1141)** · mã đề 36799 · 15 câu, 30 phút: câu 1–8 chọn một đáp án, câu 9–12 chọn tất cả đáp án đúng, câu 13–15 điền đáp án. Đề bài nằm trong ảnh gốc bên dưới; phần lời giải chỉ giữ các bước tính. Các phương án không có chữ cái nên được ghi theo nội dung.

## 1. Đề thi gốc (2 trang)

<div class="exam-gallery">
<figure><a href="{{ site.baseurl }}/img/chapter16/mi1141-daiso-p1.jpg" target="_blank" rel="noopener"><img src="{{ site.baseurl }}/img/chapter16/mi1141-daiso-p1.jpg" alt="Đề minh họa kiểm tra định kì Đại số MI1141, trang 1" loading="lazy" width="1240" height="1754"></a><figcaption>Trang 1</figcaption></figure>
<figure><a href="{{ site.baseurl }}/img/chapter16/mi1141-daiso-p2.jpg" target="_blank" rel="noopener"><img src="{{ site.baseurl }}/img/chapter16/mi1141-daiso-p2.jpg" alt="Đề minh họa kiểm tra định kì Đại số MI1141, trang 2" loading="lazy" width="1240" height="1754"></a><figcaption>Trang 2</figcaption></figure>
</div>

<p class="exam-note"><small>Bấm vào ảnh để xem kích thước đầy đủ.</small></p>

## 2. Bảng đáp án và bài học tham chiếu

| Câu | Đáp án | Chủ đề | Bài học tham chiếu |
|---:|:---:|---|---|
| [Câu 1](#g1-4) | $$p\to(p\wedge q)$$ và $$\overline{q}\to\overline{p}$$ | Mệnh đề kéo theo | [00-01]({{ '/contents/vi/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}) |
| [Câu 2](#g1-4) | $$\dfrac{f(x)}{g(x)}=0$$ | Hiệu hai tập hợp | [00-01]({{ '/contents/vi/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}) |
| [Câu 3](#g1-4) | $$3$$ | Nghịch ảnh | [00-01]({{ '/contents/vi/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}) |
| [Câu 4](#g1-4) | $$-2^{15}$$ | Lũy thừa số phức | [00-02]({{ '/contents/vi/chapter00/00_02_So_Phuc_Va_Truong_So/' | relative_url }}) |
| [Câu 5](#g5-8) | $$(AB)^T=A^TB^T$$ | Chuyển vị của tích | [03-05]({{ '/contents/vi/chapter03/03_05_Chuyen_Vi_Doi_Xung_Va_Ma_Tran_Khoi/' | relative_url }}) |
| [Câu 6](#g5-8) | $$12$$ | Đa thức của ma trận | [03-01]({{ '/contents/vi/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/' | relative_url }}), [03-02]({{ '/contents/vi/chapter03/03_02_Nhan_Ma_Tran_Bon_Cach_Nhin/' | relative_url }}) |
| [Câu 7](#g5-8) | $$-2x+7y=4$$ | Định thức cấp 3 | [04-01]({{ '/contents/vi/chapter04/04_01_Dinh_Thuc_Qua_Dien_Tich_Va_The_Tich/' | relative_url }}) |
| [Câu 8](#g5-8) | $$11$$ | Giao các khoảng | [00-01]({{ '/contents/vi/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}) |
| [Câu 9](#g9-12) | $$C\to B$$; $$C\to A$$; $$A\to(B\vee C)$$ | Giá trị chân lý của mệnh đề | [00-01]({{ '/contents/vi/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}) |
| [Câu 10](#g9-12) | $$\lvert S\rvert=2$$; mô đun bằng nhau; tích là số thực | Phương trình trên số phức | [00-02]({{ '/contents/vi/chapter00/00_02_So_Phuc_Va_Truong_So/' | relative_url }}) |
| [Câu 11](#g9-12) | Nghịch ảnh là đường tròn tâm $$(0;0)$$; ảnh là đường tròn bán kính $$2\sqrt2$$; đơn ánh; toàn ánh | Ảnh và nghịch ảnh qua ánh xạ tuyến tính | [00-01]({{ '/contents/vi/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}), [06-04]({{ '/contents/vi/chapter06/06_04_Hop_Nghich_Dao_Va_Dang_Cau/' | relative_url }}) |
| [Câu 12](#g9-12) | $$\det A^k=(\det A)^k$$; $$\det(AB)=\det A\cdot\det B$$; $$\det A^T=\det A$$ | Tính chất định thức | [04-02]({{ '/contents/vi/chapter04/04_02_Tinh_Chat_Cua_Dinh_Thuc/' | relative_url }}), [04-05]({{ '/contents/vi/chapter04/04_05_Dinh_Thuc_Cua_Tich_Va_Y_Nghia_Hinh_Hoc/' | relative_url }}) |
| [Câu 13](#g13-15) | $$-2$$ | Phương trình ma trận, chuyển vị | [03-05]({{ '/contents/vi/chapter03/03_05_Chuyen_Vi_Doi_Xung_Va_Ma_Tran_Khoi/' | relative_url }}), [03-03]({{ '/contents/vi/chapter03/03_03_Ma_Tran_Nghich_Dao/' | relative_url }}) |
| [Câu 14](#g13-15) | đơn ánh | Đơn ánh | [00-01]({{ '/contents/vi/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}) |
| [Câu 15](#g13-15) | $$\dfrac{1}{36}$$ (khi $$X$$ khả nghịch) | Phương trình ma trận, định thức của tích | [03-03]({{ '/contents/vi/chapter03/03_03_Ma_Tran_Nghich_Dao/' | relative_url }}), [04-05]({{ '/contents/vi/chapter04/04_05_Dinh_Thuc_Cua_Tich_Va_Y_Nghia_Hinh_Hoc/' | relative_url }}) |

## 3. Lời giải ngắn gọn theo nhóm câu

Bấm vào tiêu đề nhóm để mở lời giải. Đề bài chi tiết xem ở ảnh gốc phía trên.

<details markdown="1" id="g1-4">
<summary>Câu 1–4: Mệnh đề, tập hợp, ánh xạ và số phức <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}">00-01</a>, <a href="{{ '/contents/vi/chapter00/00_02_So_Phuc_Va_Truong_So/' | relative_url }}">00-02</a></span></summary>

- **Câu 1:** $$p\to q$$ tương đương $$\overline q\to\overline p$$. Ngoài ra $$p\to(p\wedge q)$$ cũng tương đương $$p\to q$$: nếu $$p$$ đúng thì $$p\wedge q$$ đúng khi và chỉ khi $$q$$ đúng; nếu $$p$$ sai thì cả hai cùng đúng. Vậy có hai phương án đúng.
- **Câu 2:** $$x\in A\setminus B$$ khi và chỉ khi $$f(x)=0$$ và $$g(x)\ne 0$$, đúng bằng điều kiện để $$\dfrac{f(x)}{g(x)}=0$$ ([00-01]({{ '/contents/vi/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }})). Các phương trình còn lại có tập nghiệm $$A\cup B$$, $$A\cap B$$ hoặc phụ thuộc dấu của $$g$$.
- **Câu 3:** $$f^{-1}(A)$$ gồm nghiệm của $$x^2-4x=-4$$, tức $$(x-2)^2=0$$ (nghiệm $$x=2$$), và nghiệm của $$x^2-4x=0$$ ($$x=0$$, $$x=4$$). Có 3 phần tử ([00-01]({{ '/contents/vi/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }})).
- **Câu 4:** $$\dfrac{-1+\sqrt3\,i}{1-i}=\dfrac{(-1+\sqrt3\,i)(1+i)}{2}=\dfrac{-1-\sqrt3}{2}+\dfrac{-1+\sqrt3}{2}\,i$$, có mô đun $$\sqrt2$$ và argument $$\dfrac{11\pi}{12}$$. Do đó $$z=(\sqrt2)^{30}\left(\cos\dfrac{55\pi}{2}+i\sin\dfrac{55\pi}{2}\right)=2^{15}(0-i)=-2^{15}i$$, phần ảo $$-2^{15}$$ ([00-02]({{ '/contents/vi/chapter00/00_02_So_Phuc_Va_Truong_So/' | relative_url }})).

</details>

<details markdown="1" id="g5-8">
<summary>Câu 5–8: Ma trận, định thức và khoảng số thực <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter03/03_05_Chuyen_Vi_Doi_Xung_Va_Ma_Tran_Khoi/' | relative_url }}">03-05</a>, <a href="{{ '/contents/vi/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/' | relative_url }}">03-01</a>, <a href="{{ '/contents/vi/chapter03/03_02_Nhan_Ma_Tran_Bon_Cach_Nhin/' | relative_url }}">03-02</a>, <a href="{{ '/contents/vi/chapter04/04_01_Dinh_Thuc_Qua_Dien_Tich_Va_The_Tich/' | relative_url }}">04-01</a>, <a href="{{ '/contents/vi/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}">00-01</a></span></summary>

- **Câu 5:** Quy tắc đúng là $$(AB)^T=B^TA^T$$ ([03-05]({{ '/contents/vi/chapter03/03_05_Chuyen_Vi_Doi_Xung_Va_Ma_Tran_Khoi/' | relative_url }})). Khẳng định có thể sai là $$(AB)^T=A^TB^T$$; ba khẳng định còn lại luôn đúng.
- **Câu 6:** $$A^2=\begin{pmatrix}3&-2&2\\ 3&2&3\\ -1&-1&3\end{pmatrix}$$, nên $$f(A)=A^2-A+2I=\begin{pmatrix}4&-2&0\\ 1&3&4\\ -2&0&5\end{pmatrix}$$. Tổng đường chéo chính $$4+3+5=12$$ ([03-01]({{ '/contents/vi/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/' | relative_url }}), [03-02]({{ '/contents/vi/chapter03/03_02_Nhan_Ma_Tran_Bon_Cach_Nhin/' | relative_url }})).
- **Câu 7:** Khai triển theo hàng một ([04-01]({{ '/contents/vi/chapter04/04_01_Dinh_Thuc_Qua_Dien_Tich_Va_The_Tich/' | relative_url }})): $$\begin{vmatrix}x&1&2\\ y&2&0\\ 1&3&-1\end{vmatrix}=-2x+7y-4=0$$, tức $$-2x+7y=4$$.
- **Câu 8:** Khoảng thứ nhất mở tại $$\dfrac{m}{m-1}$$, nên giao bằng rỗng khi và chỉ khi $$\dfrac{m}{m-1}\le m+3$$. Đưa về cùng mẫu: $$\dfrac{m^2+m-3}{m-1}\ge 0$$, $$m\ne 1$$, nghiệm là $$\dfrac{-1-\sqrt{13}}{2}\le m<1$$ hoặc $$m\ge \dfrac{-1+\sqrt{13}}{2}$$. Các số nguyên $$m<10$$ thỏa mãn: $$-2,-1,0,2,3,\dots,9$$, tổng cộng $$11$$ giá trị.

</details>

<details markdown="1" id="g9-12">
<summary>Câu 9–12: Chọn nhiều đáp án <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}">00-01</a>, <a href="{{ '/contents/vi/chapter00/00_02_So_Phuc_Va_Truong_So/' | relative_url }}">00-02</a>, <a href="{{ '/contents/vi/chapter06/06_04_Hop_Nghich_Dao_Va_Dang_Cau/' | relative_url }}">06-04</a>, <a href="{{ '/contents/vi/chapter04/04_02_Tinh_Chat_Cua_Dinh_Thuc/' | relative_url }}">04-02</a>, <a href="{{ '/contents/vi/chapter04/04_05_Dinh_Thuc_Cua_Tich_Va_Y_Nghia_Hinh_Hoc/' | relative_url }}">04-05</a></span></summary>

- **Câu 9:** $$A$$ sai, $$B$$ đúng nên $$B\to A$$ sai. Mệnh đề $$(B\to A)\leftrightarrow(C\leftrightarrow A)$$ sai khi $$C\leftrightarrow A$$ đúng, tức $$C$$ sai (vì $$A$$ sai). Khi đó $$C\to B$$, $$C\to A$$ và $$A\to(B\vee C)$$ đúng; $$C$$, $$A\vee C$$, $$B\wedge A$$ sai.
- **Câu 10:** Đặt $$z=a+bi$$: $$z\overline z+z-\overline z=a^2+b^2+2bi=1+i$$, nên $$b=\tfrac12$$ và $$a=\pm\tfrac{\sqrt3}{2}$$. Vậy $$S=\left\{\pm\tfrac{\sqrt3}{2}+\tfrac{i}{2}\right\}$$.
  - Đúng: $$\lvert S\rvert=2$$; hai phần tử đều có mô đun $$1$$; tích bằng $$-1$$ là số thực.
  - Sai: $$S\cap\mathbb{R}=\varnothing$$; tổng bằng $$i$$ không thực; không phần tử nào thuần ảo ([00-02]({{ '/contents/vi/chapter00/00_02_So_Phuc_Va_Truong_So/' | relative_url }})).
- **Câu 11:** Ma trận của $$f$$ là $$\begin{pmatrix}1&-1\\ 1&1\end{pmatrix}$$, định thức $$2\ne 0$$, nên $$f$$ song ánh: đơn ánh và toàn ánh ([06-04]({{ '/contents/vi/chapter06/06_04_Hop_Nghich_Dao_Va_Dang_Cau/' | relative_url }})). Vì $$\lVert f(x,y)\rVert^2=2(x^2+y^2)$$:
  - $$f^{-1}(A)$$ là $$x^2+y^2=2$$: đường tròn tâm $$(0;0)$$ bán kính $$\sqrt2$$;
  - $$f(A)$$ là đường tròn tâm $$(0;0)$$ bán kính $$2\sqrt2$$, không phải hình tròn.
- **Câu 12:** Đúng: $$\det A^k=(\det A)^k$$, $$\det(AB)=\det A\cdot\det B$$ ([04-05]({{ '/contents/vi/chapter04/04_05_Dinh_Thuc_Cua_Tich_Va_Y_Nghia_Hinh_Hoc/' | relative_url }})), $$\det A^T=\det A$$ ([04-02]({{ '/contents/vi/chapter04/04_02_Tinh_Chat_Cua_Dinh_Thuc/' | relative_url }})). Sai nói chung: $$\det(kA)=k^n\det A$$, $$\det(-A)=(-1)^n\det A$$, $$\det(A+B)\ne\det A+\det B$$.

</details>

<details markdown="1" id="g13-15">
<summary>Câu 13–15: Điền đáp án <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter03/03_05_Chuyen_Vi_Doi_Xung_Va_Ma_Tran_Khoi/' | relative_url }}">03-05</a>, <a href="{{ '/contents/vi/chapter03/03_03_Ma_Tran_Nghich_Dao/' | relative_url }}">03-03</a>, <a href="{{ '/contents/vi/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}">00-01</a>, <a href="{{ '/contents/vi/chapter04/04_05_Dinh_Thuc_Cua_Tich_Va_Y_Nghia_Hinh_Hoc/' | relative_url }}">04-05</a></span></summary>

- **Câu 13:** $$X=\left(\begin{pmatrix}1&2\\ 3&4\end{pmatrix}^T\right)^{-1}\begin{pmatrix}3&5\\ 2&4\end{pmatrix}=\begin{pmatrix}-3&-4\\ 2&3\end{pmatrix}$$ ([03-03]({{ '/contents/vi/chapter03/03_03_Ma_Tran_Nghich_Dao/' | relative_url }}), [03-05]({{ '/contents/vi/chapter03/03_05_Chuyen_Vi_Doi_Xung_Va_Ma_Tran_Khoi/' | relative_url }})). Tổng các phần tử bằng $$-2$$.
- **Câu 14:** Điều kiện "$$x_1\ne x_2$$ kéo theo $$f(x_1)\ne f(x_2)$$" là định nghĩa đơn ánh ([00-01]({{ '/contents/vi/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }})).
- **Câu 15:** Gọi $$M$$ là tích hai ma trận đầu, $$\det M=-36$$, và $$C$$ là ma trận vế phải, $$\det C=-1$$. Phương trình là $$MX^2=CX$$, tương đương $$(MX-C)X=0$$.
  - Nếu $$X$$ khả nghịch thì $$X=M^{-1}C$$ và $$\det X=\dfrac{\det C}{\det M}=\dfrac{1}{36}$$ ([04-05]({{ '/contents/vi/chapter04/04_05_Dinh_Thuc_Cua_Tich_Va_Y_Nghia_Hinh_Hoc/' | relative_url }})).
  - Phương trình còn có nghiệm suy biến, chẳng hạn $$X=0$$, với $$\det X=0$$: nếu $$v$$ là vector riêng của $$M^{-1}C$$ ứng với trị riêng thực $$\lambda$$ và $$u^Tv=\lambda$$ thì $$X=vu^T$$ là nghiệm.

</details>

</div>
