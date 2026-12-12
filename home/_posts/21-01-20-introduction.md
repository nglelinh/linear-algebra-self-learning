---
layout: post
title: introduction
order: 1
chapter: home
---

# Đại số Tuyến tính: Hình học của Không gian Nhiều chiều và Cấu trúc Dữ liệu

Nhiều người lần đầu gặp Đại số tuyến tính thường bị ngợp trước những bảng số vuông vức với hàng loạt quy tắc nhân dòng – nhân cột hay biến đổi sơ cấp tưởng như thuần túy cơ học. Nhưng nếu Giải tích là ngôn ngữ của sự biến thiên liên tục, thì **Đại số tuyến tính** chính là bộ khung hình học của mọi không gian nhiều chiều — từ đồ họa 3D, xử lý tín hiệu, cơ học lượng tử, thuật toán xếp hạng trang web cho tới các mô hình ngôn ngữ lớn hàng trăm tỷ tham số.

Chìa khóa để thấy môn học này sáng rõ nằm ở một bước chuyển góc nhìn: **một ma trận $A$ không phải là một bảng số tĩnh, mà là một phép biến đổi hình học sống động**. Khi tác động lên không gian $\mathbb{R}^n$, ma trận $A$ xoay hệ trục, kéo giãn theo hướng này, nén phẳng theo hướng khác hoặc chiếu vuông góc toàn bộ dữ liệu xuống một không gian con ít chiều hơn. Giải hệ phương trình $Ax = b$, tìm trị riêng $Ax = \lambda x$ hay huấn luyện một tầng mạng nơ-ron thực chất đều là giải mã cấu trúc ẩn của phép biến hình đó.

<div class="content-box insight-box textbook-block" markdown="1">

**Tư tưởng hạt nhân xuyên suốt khóa học.** Toàn bộ hành trình từ phép khử Gauss, bốn không gian con cơ bản của Gilbert Strang, phép chiếu trực giao cho đến lý thuyết phổ đều hội tụ trọn vẹn ở một định lý duy nhất — **Phân rã Giá trị Kỳ dị (Singular Value Decomposition — SVD)** ([Bài 11_01]({{ site.baseurl }}/contents/vi/chapter11/11_01_Phan_Ra_Gia_Tri_Ky_Di_Goc_Nhin_Hinh_Hoc/)):

$$A = U \Sigma V^T$$

*Hiểu trực quan:* Bất kỳ ma trận $A$ kích thước $m \times n$ nào — dù không vuông, thiếu hạng hay suy biến — cũng chỉ thực hiện đúng **ba động tác hình học sơ cấp liên tiếp**: **(1) Xoay** (hoặc phản xạ) không gian đầu vào về hệ trục trực giao chuẩn ($V^T$) $\rightarrow$ **(2) Kéo giãn độc lập** dọc theo từng trục với hệ số $\sigma_1 \ge \sigma_2 \ge \dots \ge 0$ ($\Sigma$) $\rightarrow$ **(3) Xoay** sang hệ trục trực giao của không gian đích ($U$).

</div>

<figure class="textbook-figure" style="margin: 1.6rem 0; text-align: center;">
  <img src="{{ site.baseurl }}/img/home/intro_concept.svg" alt="Hình học ba bước của Phân rã Giá trị Kỳ dị SVD biến đường tròn đơn vị thành elip" style="max-width: 100%; height: auto; display: block; margin: 0 auto;">
  <figcaption style="margin-top: 0.6rem; font-size: 0.92rem; color: #475569; font-style: italic;">
    Bản chất hình học của $A = U\Sigma V^T$: hình cầu đơn vị trong không gian nguồn cùng cặp trục trực giao $\lbrace v_1, v_2\rbrace $ được xoay về trục tọa độ chuẩn ($V^T$), kéo giãn thành hình elip với các bán trục chính $\sigma_1, \sigma_2$ ($\Sigma$), rồi đặt vào không gian cột $\operatorname{Col}(A)$ theo cặp trục trực giao $\lbrace u_1, u_2\rbrace $ ($U$).
  </figcaption>
</figure>

## Bốn giai đoạn nhận thức của khóa học

Khóa học gồm **15 chương nội dung (83 bài giảng song ngữ Việt – Anh** từ Chương 00 đến Chương 14, kèm thư mục tài liệu tham khảo tại Chương 26), được thiết kế theo bốn chặng phát triển từ tính toán cụ thể đến cấu trúc trừu tượng và ứng dụng hiện đại:

1. **Giai đoạn I · Chương 00–04 — Phép khử Gauss, Ma trận và Thể tích (25 bài):** Từ tổ hợp tuyến tính của các cột vector đến cấu trúc nghiệm của $Ax = b$, phân rã $A = LU$, phép nhân ma trận theo khối và bản chất hình học của **định thức $\det(A)$ như thể tích có dấu** của hình hộp sau biến đổi.
2. **Giai đoạn II · Chương 05–06 — Không gian Vector và Ánh xạ Tuyến tính (13 bài):** Cơ sở, số chiều, phép đổi hệ tọa độ, định lý hạng – số chiều (*Rank–Nullity*) và bức tranh **bốn không gian con cơ bản** tiết lộ trọn vẹn miền nguồn và miền đích của mọi ma trận.
3. **Giai đoạn III · Chương 07–11 — Tính Trực giao, Phổ Trị riêng và SVD (32 bài):** Tích vô hướng, trực chuẩn hóa Gram–Schmidt, phân rã $QR$, phép chiếu vuông góc cho **bài toán bình phương tối thiểu** khi hệ vô nghiệm, trị riêng – vector riêng, định lý phổ cho ma trận đối xứng, dạng toàn phương xác định dương và đỉnh cao **SVD / PCA**.
4. **Giai đoạn IV · Chương 12–14 — Mô hình Toán học Thực chiến (13 bài):** Phép quay và chiếu phối cảnh camera bằng tọa độ thuần nhất trong đồ họa 3D, chuỗi Markov và thuật toán xếp hạng PageRank, nén dữ liệu chiều cao và biểu diễn tầng mạng nơ-ron trong học máy.

## Phương pháp học tập và hệ sinh thái tương tác

Khóa học kết hợp chặt chẽ phong cách trực giác không gian cột của *Gilbert Strang* với cấu trúc chứng minh sáng sủa của *Sheldon Axler*:

- **36 Minh hoạ tương tác trên trình duyệt:** Cho phép kéo thả trực tiếp các vector cơ sở để xem lưới tọa độ biến dạng, quan sát định thức đảo dấu khi lật không gian, chiếu vuông góc đường hồi quy hay xoay trục thành phần chính PCA.
- **Hệ thống video ngắn Manim & Kiểm chứng số liệu Python:** Mỗi bài giảng đi từ động lực hình học, định nghĩa – định lý đóng khung kèm chứng minh đầy đủ, tới ví dụ tính tay đã được kiểm tra chính xác bằng SymPy/NumPy và bài tập phân bậc có lời giải ẩn mở.

## Điều kiện đầu vào và lộ trình học cá nhân hóa

**Kiến thức cần biết trước:** Chỉ yêu cầu đại số và hình học tọa độ trung học phổ thông (tập hợp, ánh xạ và số phức cơ bản được ôn tập gọn tại [Chương 00]({{ site.baseurl }}/contents/vi/chapter00/)). Bạn có thể học khóa này ngay từ năm nhất đại học, trước hoặc song song với Giải tích.

| Đối tượng người học | Lộ trình đề xuất | Trọng tâm cốt lõi cần nắm vững |
|---|---|---|
| **Sinh viên Kỹ thuật, CNTT & Toán ứng dụng** | Học tuần tự **Chương 00 $\rightarrow$ Chương 11**, chọn đọc thêm Chương 12–14 | Khử Gauss, không gian con, cơ sở, trực giao, [Phương trình chuẩn]({{ site.baseurl }}/contents/vi/chapter08/08_02_Phuong_Trinh_Chuan/), chéo hóa, Định lý phổ và SVD |
| **Người làm AI, Khoa học Dữ liệu & Học máy** | Chương 01–03 $\rightarrow$ Chương 05, 07–08 $\rightarrow$ Chương 10–11 $\rightarrow$ Chương 13–14 | Hồi quy bằng phân rã $QR$, ma trận xác định dương, [Định lý Eckart–Young & SVD]({{ site.baseurl }}/contents/vi/chapter11/11_03_Xap_Xi_Hang_Thap_Va_Dinh_Ly_Eckart_Young/), PCA, Markov/PageRank và [Hệ gợi ý ma trận]({{ site.baseurl }}/contents/vi/chapter14/14_04_He_Goi_Y_Bang_Phan_Ra_Ma_Tran/) |
| **Người học Đồ họa 3D, Robot & Giải tích nhiều biến** | Chương 01, 03–04, 06 $\rightarrow$ Chương 09–10 $\rightarrow$ Chương 12 | Đổi cơ sở, phép quay trực giao, dạng toàn phương, [Tọa độ thuần nhất]({{ site.baseurl }}/contents/vi/chapter12/12_01_Toa_Do_Thuan_Nhat_Va_Phep_Tinh_Tien/) và [Chiếu phối cảnh Camera]({{ site.baseurl }}/contents/vi/chapter12/12_03_Phep_Chieu_Phoi_Canh_Va_Camera/) |

## Vị trí trên Bản đồ Toán học và Kết nối Liên ngành

<figure class="textbook-figure" style="margin: 1.6rem 0; text-align: center;">
  <img src="{{ site.baseurl }}/img/home/intro_math_map.svg" alt="Bản đồ nhận thức Đại số tuyến tính và giao lộ sang các ngành toán học khác" style="max-width: 100%; height: auto; display: block; margin: 0 auto;">
  <figcaption style="margin-top: 0.6rem; font-size: 0.92rem; color: #475569; font-style: italic;">
    Đại số tuyến tính cung cấp ngôn ngữ cấu trúc cho hầu hết các nhánh Toán cao cấp hiện đại — từ Giải tích hàm vô hạn chiều, Đại số trừu tượng đến Tối ưu hóa, Phương trình vi phân và Thống kê.
  </figcaption>
</figure>

### Mở rộng sang các ngành Toán học hiện đại
- **Đại số trừu tượng và Lý thuyết mô-đun (*Abstract Algebra & Module Theory*):** Khi thay trường số vô hướng $\mathbb{R}, \mathbb{C}$ bằng một vành giao hoán tổng quát (như vành số nguyên $\mathbb{Z}$ hay vành đa thức $F[\lambda]$), không gian vector mở rộng thành *mô-đun* — từ đó lý giải trọn vẹn cấu trúc dạng chuẩn Jordan ở Chương 09 và phân loại nhóm Abel hữu hạn sinh.
- **Lý thuyết biểu diễn nhóm (*Representation Theory & Lie Algebras*):** Biến các nhóm đối xứng trừu tượng trong đại số, hình học và vật lý lượng tử thành các nhóm ma trận khả nghịch tác động tuyến tính lên không gian vector.
- **Giải tích hàm và Lý thuyết phổ (*Functional Analysis & Spectral Theory*):** Đưa khái niệm tích vô hướng, trực chuẩn hóa, toán tử đối xứng và định lý phổ từ $\mathbb{R}^n$ lên không gian Hilbert vô hạn chiều — nơi chuỗi Fourier chính là phép chiếu trực giao lên cơ sở sóng điều hòa và hàm sóng lượng tử là vector riêng của toán tử năng lượng.
- **Đại số đa tuyến tính và Hình học đại số (*Multilinear Algebra & Algebraic Geometry*):** Mở rộng từ vector và ma trận lên *tích tensor* cùng *đại số ngoài* $\Lambda^k(V)$ (nền tảng của dạng vi phân trên đa tạp), đồng thời mở rộng hệ phương trình bậc nhất $Ax = b$ sang tập nghiệm hình học của hệ phương trình đa thức nhiều biến.
- **Lý thuyết đồ thị phổ (*Spectral Graph Theory*):** Đọc trực tiếp tính liên thông, nút thắt cổ chai và cấu trúc cộng đồng của mạng rời rạc thông qua trị riêng của ma trận kề và ma trận Laplacian.

### Liên thông trực tiếp trong hệ sinh thái khóa học
- **[Giải tích 1 và 2](https://nglelinh.github.io/calculus-self-learning/):** Mọi phép tính vi phân nhiều biến thực chất là "tuyến tính hóa cục bộ" qua ma trận Jacobi, phân loại điểm yên ngựa/cực trị qua trị riêng của ma trận đối xứng Hessian, và đổi biến tích phân bội qua định thức $\lvert\det J\rvert$.
- **[Phương trình vi phân](https://nglelinh.github.io/differential-equation-self-learning/):** Giải hệ phương trình vi phân tuyến tính $\mathbf{x}\' = A\mathbf{x}$ bằng chéo hóa, hàm mũ ma trận $e^{At}$ và phân tích độ ổn định điểm cân bằng theo phần thực của trị riêng.
- **[Tối ưu hóa trong Khoa học Dữ liệu](https://nglelinh.github.io/optimization-for-data-science-self-learning/):** Xây dựng trực tiếp trên hình học không gian con, ma trận nửa xác định dương $\mathbb{S}_+^n$ (quy hoạch bán xác định SDP), số điều kiện $\kappa(A)$ quyết định tốc độ hội tụ của Gradient Descent và giải hệ KKT.
- **[Hình học vi phân](https://nglelinh.github.io/differential-geometry-self-learning/), [Xác suất & Thống kê](https://nglelinh.github.io/probability-and-statistics-self-learning/) & [Toán rời rạc](https://nglelinh.github.io/discrete-mathematics-self-learning/):** Dùng không gian đối ngẫu (covector), dạng cơ bản bậc hai, nhóm quay $SO(3)$, ma trận hiệp phương sai và phép chiếu trực giao trong mô hình hồi quy tuyến tính.

---

*English Overview: **Linear Algebra Self-Learning** is a complete bilingual course of **83 lessons across Chapters 00–14** in both Vietnamese and English, supported by **36 interactive visualizers** and **Manim animations**. Combining geometric intuition with rigorous proofs, it leads learners from Gaussian elimination, determinants as signed volume, and Strang's four fundamental subspaces to orthogonality, least squares, the Spectral Theorem, SVD ($A = U\Sigma V^T$), 3D graphics, Markov chains, and machine learning. Switch languages seamlessly on any lesson, starting at [Chapter 00 (EN)]({{ site.baseurl }}/contents/en/chapter00/).*
