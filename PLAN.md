# Kế hoạch khoá Đại số tuyến tính

Kho: `nglelinh/linear-algebra-self-learning`. Khoá học song ngữ Việt – Anh cho sinh viên đại học (mức IUH). Tệp này là kế hoạch, chưa có nội dung bài giảng.

## 1. Mục tiêu và đối tượng

**Đối tượng.** Sinh viên năm thứ nhất và thứ hai các ngành công nghệ thông tin, kỹ thuật và khoa học dữ liệu. Giảng viên dùng khoá này song song với môn Đại số tuyến tính đang dạy.

**Sau khoá học, sinh viên có thể:**

- giải và biện luận hệ phương trình tuyến tính bằng khử Gauss, hiểu tập nghiệm qua hạng và các biến tự do;
- tính toán với ma trận, nghịch đảo, định thức và phân rã LU, QR;
- làm việc với không gian vectơ, cơ sở, số chiều và ánh xạ tuyến tính, đổi cơ sở;
- tính hình chiếu vuông góc và giải bài toán bình phương tối thiểu;
- tìm trị riêng, vectơ riêng, chéo hoá ma trận và dùng cho dãy truy hồi, hệ vi phân tuyến tính;
- nắm định lý phổ, dạng toàn phương, ma trận xác định dương, SVD và PCA;
- đọc một bài toán ứng dụng (đồ hoạ, chuỗi Markov, học máy) dưới dạng ma trận và tự kiểm tra kết quả bằng NumPy.

## 2. Kiến thức cần có

- Đại số trung học phổ thông: hệ phương trình bậc nhất hai, ba ẩn; căn thức; lượng giác cơ bản (sin, cos, quay một góc).
- Ký hiệu tập hợp, hàm số (ôn nhanh ở Chương 00).
- Đạo hàm và tích phân cơ bản chỉ cần ở một số bài: 07-01 (ví dụ tích vô hướng trên hàm), 09-07, 10-06, 05-07. Các bài này đánh dấu rõ phần cần giải tích.
- Không yêu cầu biết lập trình. Phần NumPy ở cuối bài tập là tùy chọn.

## 3. Quy ước viết bài (theo các khoá Phương trình vi phân và Tô-pô)

- Tệp bài: `contents/vi/chapterCC/_posts/YYYY-MM-DD-CC_LL_Ten_Bai.md` và bản `en` cùng tên; chương CC hai chữ số, bài LL hai chữ số.
- Front matter: `layout: post`, `title`, `chapter: 'CC'`, `order: N` (thứ tự trong chương, dùng cho điều hướng trước/sau và thanh bên), `owner`, `lang`, `categories: [chapterCC]`, `lesson_type: required|optional`.
- Tiêu đề bài viết dạng `CC-LL Tên bài`. Các mục trong bài đánh số `1.`, `2.`, `3.` (không kèm tiền tố `CC-LL`).
- Định nghĩa, định lý, bổ đề, chứng minh đặt trong `<div class="textbook-definition" markdown="1">`, `textbook-theorem`, `textbook-lemma`, `textbook-proof` (CSS có sẵn trong `public/css/content-boxes.css`). Chứng minh tự thêm ký hiệu ∎ ở cuối khối.
- Công thức: trong khối HTML dùng `$...$` (đã bật trong `_includes/head.html`); trong markdown thường dùng `$$...$$`, cả khi công thức nằm trong dòng. Trong công thức không dùng `|` trần, viết `\lvert`, `\rvert`, `\mid` để kramdown không hiểu nhầm là bảng.
- Công cụ tương tác luôn có nhãn **Minh hoạ** (ví dụ "Minh hoạ: biến đổi lưới bởi ma trận"), nhúng bằng `{% include interactive-frame.html %}`; tệp HTML đặt trong `interactives/chapterCC/`. Chữ trong công cụ bằng tiếng Việt tự nhiên, đúng thuật ngữ.
- Reel Manim dọc 9:16, khoảng 3 phút, nhúng dưới tiêu đề `### Video ngắn: ...`; video đặt trong `public/videos/reels/`, mã nguồn trong `manim/reels/`. Mọi số trong reel tính bằng NumPy và `assert` trong mã cảnh, không gõ tay.
- Số liệu trong ví dụ và đáp số bài tập đều kiểm tra bằng SymPy hoặc NumPy trước khi đăng.

## 4. Tổng quan 15 chương

| Chương | Tên | Số bài | Bài tùy chọn |
|---|---|---|---|
| 00 | Chuẩn bị: ngôn ngữ và công cụ | 3 | 1 |
| 01 | Vectơ | 5 | 0 |
| 02 | Hệ phương trình tuyến tính và khử Gauss | 6 | 1 |
| 03 | Ma trận | 6 | 1 |
| 04 | Định thức | 5 | 0 |
| 05 | Không gian vectơ | 7 | 1 |
| 06 | Ánh xạ tuyến tính | 6 | 0 |
| 07 | Không gian tích vô hướng và trực giao | 7 | 0 |
| 08 | Bình phương tối thiểu | 5 | 1 |
| 09 | Trị riêng và chéo hoá | 8 | 1 |
| 10 | Ma trận đối xứng và dạng toàn phương | 6 | 0 |
| 11 | SVD và PCA | 6 | 1 |
| 12 | Ứng dụng: đồ họa máy tính | 4 | 0 |
| 13 | Ứng dụng: chuỗi Markov và PageRank | 4 | 0 |
| 14 | Ứng dụng: học máy | 5 | 1 |
| | **Tổng** | **83** | **8** |

Nếu dạy trong một học kỳ, có thể dùng Chương 01 đến 09 và các bài chưa đánh dấu tùy chọn của Chương 10; Chương 11 đến 14 là phần mở rộng tự học.

## 5. Kế hoạch từng chương

Quy ước: `CC-LL` là mã bài; bài đánh dấu *(tùy chọn)* có thể bỏ qua khi dạy theo học kỳ.

### Chương 00. Chuẩn bị: ngôn ngữ và công cụ

*Preliminaries: Language and Tools*

Ký hiệu tập hợp, ánh xạ, số phức và công cụ tính toán dùng xuyên suốt khoá học.

**Các bài**

- **00-01 Tập hợp, ánh xạ và quan hệ**. Dùng đúng ký hiệu tập hợp, đơn ánh, toàn ánh, song ánh và quan hệ tương đương trong phần còn lại của khoá.
- **00-02 Số phức và trường số**. Tính toán với số phức ở dạng đại số và dạng lượng giác; biết trường là gì qua các ví dụ $\mathbb{R}$, $\mathbb{C}$, $\mathbb{F}_2$.
- **00-03 Làm việc với ma trận trên máy tính** *(tùy chọn)*. Dùng NumPy và SymPy để kiểm tra kết quả tính tay, phân biệt tính chính xác (phân số) với tính xấp xỉ (số thực dấu phẩy động).

**Reel Manim đề xuất** (dọc 9:16, khoảng 3 phút, hình động là chính, công thức chỉ hiện ngắn)

- `complex-rotation`: **Nhân số phức là quay và co giãn mặt phẳng.** Lưới điểm trên mặt phẳng phức được nhân với $z = re^{i\theta}$: mọi điểm quay góc $\theta$ và co giãn $r$ lần. Cho $z$ chạy trên đường tròn đơn vị rồi trên một đường xoắn ốc. Cuối reel nhắc lại: số phức $a+bi$ tương ứng ma trận quay–co giãn, chuẩn bị cho trị riêng phức ở Chương 09.

**Minh hoạ**

- Dùng lại `complex-analysis/complex_numbers_fundamentals.html` (mặt phẳng Argand, nhân và chia) cho bài 2.
- Xây mới (tùy chọn): ô nhập ma trận NumPy/SymPy chạy bằng Pyodide cho bài 3, nếu bài này được giữ.

**Bài tập**

- Cơ bản: biểu diễn tập nghiệm của một bất phương trình bằng ký hiệu tập hợp; kiểm tra ánh xạ cho trước có đơn ánh/toàn ánh không.
- Vận dụng: viết $(1+i)^{10}$ dạng đại số bằng dạng lượng giác; giải $z^3 = 8i$.
- Lập trình: so sánh `0.1 + 0.2 == 0.3` trong NumPy với `Rational(1,10) + Rational(2,10) == Rational(3,10)` trong SymPy.

**Liên kết sang khoá khác**

- Giải tích: hàm số và ánh xạ ở các bài đầu của `calculus-self-learning`.
- Tối ưu: Chương 00 của khoá Tối ưu ôn lại cùng nội dung tập hợp và ánh xạ (tránh viết lại, chỉ dẫn link).

### Chương 01. Vectơ

*Vectors*

Vectơ trong $\mathbb{R}^n$, tích vô hướng, đường thẳng, mặt phẳng, tổ hợp tuyến tính và độc lập tuyến tính.

**Các bài**

- **01-01 Vectơ trong $\mathbb{R}^n$ và các phép toán**. Cộng vectơ và nhân vectơ với một số; hiểu vectơ vừa là mũi tên vừa là bộ số.
- **01-02 Tích vô hướng, độ dài và góc**. Tính độ dài, góc giữa hai vectơ và kiểm tra vuông góc bằng tích vô hướng.
- **01-03 Đường thẳng và mặt phẳng**. Viết phương trình tham số và phương trình tổng quát của đường thẳng, mặt phẳng; chuyển qua lại giữa hai dạng.
- **01-04 Tổ hợp tuyến tính và không gian sinh**. Quyết định một vectơ có nằm trong span của một họ vectơ cho trước hay không.
- **01-05 Độc lập tuyến tính**. Kiểm tra một họ vectơ độc lập hay phụ thuộc tuyến tính và giải thích bằng hình học.

**Reel Manim đề xuất** (dọc 9:16, khoảng 3 phút, hình động là chính, công thức chỉ hiện ngắn)

- `linear-combination-span`: **Tổ hợp tuyến tính phủ kín mặt phẳng.** Hai vectơ $a, b$ trên lưới. Điểm $c_1 a + c_2 b$ chạy theo $c_1, c_2$ thay đổi và để lại vệt sáng; vệt lấp dần thành cả mặt phẳng. Sau đó kéo $b$ về phía $a$: lưới dẹt dần thành một đường thẳng khi $b \parallel a$, và một số điểm đích không còn tới được. Kết bằng định nghĩa span và độc lập tuyến tính, hiện công thức chỉ vài giây.
- `dot-product-shadow`: **Tích vô hướng là cái bóng.** Vectơ $b$ quay quanh gốc, vectơ $a$ cố định. Bóng của $b$ lên đường thẳng chứa $a$ hiện ra, độ dài bóng có dấu chạy qua 0 khi $b \perp a$. Đồ thị $a \cdot b$ theo góc vẽ đồng bộ và là đường cosin. Kết: $a \cdot b = \lvert a \rvert \lvert b \rvert \cos\theta$.

**Minh hoạ**

- Dùng lại `linear-algebra/vector_illustration.html` (cộng, trừ, nhân số, tích vô hướng, cosin; phần "Linear Independence and Basis") cho bài 1, 2, 4.
- Xây mới: kéo hai hệ số $c_1, c_2$ để thấy điểm $c_1 a + c_2 b$ và vùng có thể tới (bài 4, 5).
- Xây mới: đường thẳng và mặt phẳng trong $\mathbb{R}^3$ (kéo tham số, xoay camera) cho bài 3.

**Bài tập**

- Cơ bản: tính góc giữa hai vectơ; viết phương trình mặt phẳng qua ba điểm.
- Vận dụng: tìm $t$ để ba vectơ phụ thuộc tuyến tính; chứng minh bất đẳng thức tam giác từ Cauchy–Schwarz.
- Lập trình: tính độ tương tự cosin giữa các cột của một ma trận dữ liệu nhỏ.

**Liên kết sang khoá khác**

- Giải tích: vectơ gradient và đạo hàm theo hướng là tích vô hướng $\nabla f \cdot u$.
- Học sâu: Chương 00 mục Vectơ và Không gian vectơ; tích vô hướng là lõi của attention (Chương 07).

### Chương 02. Hệ phương trình tuyến tính và khử Gauss

*Linear Systems and Gaussian Elimination*

Biểu diễn hệ dưới dạng $Ax = b$, khử Gauss, hạng, biến tự do và cấu trúc của tập nghiệm.

**Các bài**

- **02-01 Hệ phương trình tuyến tính: cách nhìn theo hàng và theo cột**. Viết hệ dưới dạng $Ax = b$ và giải thích nghiệm bằng hình học theo hai cách: giao của các đường/mặt phẳng và tổ hợp tuyến tính của các cột.
- **02-02 Phép biến đổi sơ cấp trên hàng**. Dùng ba phép biến đổi sơ cấp mà không làm đổi tập nghiệm, và giải thích vì sao.
- **02-03 Khử Gauss và Gauss–Jordan**. Đưa ma trận về dạng bậc thang và bậc thang rút gọn; giải hệ bằng thế ngược.
- **02-04 Số nghiệm, biến tự do và hạng**. Từ dạng bậc thang, kết luận hệ vô nghiệm, có nghiệm duy nhất hay vô số nghiệm.
- **02-05 Hệ thuần nhất và nghiệm tổng quát**. Viết nghiệm tổng quát của $Ax = b$ là nghiệm riêng cộng nghiệm của hệ thuần nhất $Ax = 0$.
- **02-06 Sai số làm tròn và chọn phần tử chốt** *(tùy chọn)*. Thấy vì sao khử Gauss trên máy cần chọn phần tử chốt có trị tuyệt đối lớn nhất.

**Reel Manim đề xuất** (dọc 9:16, khoảng 3 phút, hình động là chính, công thức chỉ hiện ngắn)

- `row-column-picture`: **Một hệ phương trình, hai cách nhìn.** Hệ $2 \times 2$ hiện song song: bên trái là hai đường thẳng cắt nhau tại nghiệm (cách nhìn theo hàng), bên phải là hai vectơ cột được co giãn rồi cộng để tới vectơ $b$ (cách nhìn theo cột). Phép khử Gauss làm hai đường thẳng quay dần về dạng ngang/dọc mà giao điểm đứng yên. Hai trường hợp hỏng: hai đường song song (vô nghiệm; $b$ ngoài đường thẳng sinh bởi các cột) và trùng nhau (vô số nghiệm).
- `pivot-rounding`: **Phần tử chốt nhỏ làm mất độ chính xác.** Hệ $2 \times 2$ với phần tử chốt $10^{-k}$. Khử không đổi chỗ cho hệ số nhân rất lớn, nghiệm tính được lệch xa nghiệm thật; khi đổi hàng trước, hai đường thẳng giao nhau tại điểm đúng. Mô phỏng bằng số thực dấu phẩy động 16 chữ số, đối chiếu với phân số chính xác.

**Minh hoạ**

- Xây mới: khử Gauss từng bước trên ma trận mở rộng có ô cố định, hiện phép biến đổi đang áp dụng, giữ phân số chính xác; có các bộ mẫu cho vô nghiệm, duy nhất, vô số nghiệm (bài 2, 3, 4).
- Xây mới: cách nhìn theo hàng và theo cột đồng bộ (bài 1).
- Chưa có trang tương ứng trong `interactive_math/linear-algebra`.

**Bài tập**

- Cơ bản: giải hệ $3 \times 3$ bằng Gauss–Jordan; xác định hạng của một ma trận $4 \times 5$.
- Vận dụng: biện luận số nghiệm theo tham số $m$; tìm điều kiện để hệ có nghiệm.
- Lập trình: cài đặt khử Gauss có chọn phần tử chốt trong 20 dòng NumPy và so sánh với `numpy.linalg.solve`.

**Liên kết sang khoá khác**

- Tối ưu: thuật toán đơn hình ở mục Quy hoạch tuyến tính (Chương 05) thực chất là chuỗi phép biến đổi sơ cấp trên hàng.
- Phương trình vi phân: nghiệm tổng quát của phương trình tuyến tính có cùng cấu trúc nghiệm riêng + nghiệm thuần nhất.

### Chương 03. Ma trận

*Matrices*

Phép toán ma trận, bốn cách nhìn phép nhân, nghịch đảo, phân rã LU và ma trận khối.

**Các bài**

- **03-01 Các phép toán trên ma trận**. Cộng, nhân với số, nhân ma trận và chuyển vị; biết khi nào các phép toán xác định.
- **03-02 Nhân ma trận: bốn cách nhìn**. Tính $AB$ theo phần tử, theo cột, theo hàng và theo tổng các tích cột–hàng, và biết khi nào dùng cách nào.
- **03-03 Ma trận nghịch đảo**. Quyết định ma trận có khả nghịch hay không và tính nghịch đảo bằng Gauss–Jordan.
- **03-04 Ma trận sơ cấp và phân rã LU**. Viết khử Gauss dưới dạng tích ma trận, giải hệ bằng $LU$, thêm hoán vị để được $PA = LU$.
- **03-05 Chuyển vị, ma trận đối xứng và ma trận khối**. Dùng các tính chất của chuyển vị và phép nhân ma trận khối để rút gọn tính toán.
- **03-06 Nhân ma trận nhanh: thuật toán Strassen** *(tùy chọn)*. Hiểu vì sao nhân hai ma trận $n \times n$ làm được với ít hơn $n^3$ phép nhân.

**Reel Manim đề xuất** (dọc 9:16, khoảng 3 phút, hình động là chính, công thức chỉ hiện ngắn)

- `composition-grid`: **Nhân ma trận là hợp các phép biến đổi.** Lưới đơn vị chịu phép quay $R$ rồi phép trượt $S$, sau đó đổi thứ tự. Hai kết quả khác nhau, nên $RS \neq SR$. Cột của $AB$ hiện ra là ảnh của $e_1, e_2$ qua hai bước. Kết: tích ma trận khớp với hợp ánh xạ.
- `inverse-rewind`: **Nghịch đảo là chạy phim ngược.** Lưới biến dạng bởi $A$, rồi chạy ngược bằng $A^{-1}$ về lưới ban đầu. Với ma trận suy biến, lưới bị ép thành một đường thẳng, nhiều điểm chồng lên nhau và không có cách chạy ngược. Đồng thời hiện định thức tiến về 0.

**Minh hoạ**

- Dùng lại `linear-algebra/matrix_illustration.html` (phép toán, chuyển vị, định thức $2\times 2$) cho bài 1 và 5; `matrix_transformations.html` cho bài 2 (hợp phép biến đổi).
- Dùng lại `strassen_algorithm_illustration.html` và `cannon_algorithm_illustration.html` (đã có tiếng Việt) cho bài 6.
- Xây mới: bốn cách nhìn của $AB$ (tô màu phần tử, cột, hàng, tích ngoài) cho bài 2; phân rã LU từng bước cho bài 4.

**Bài tập**

- Cơ bản: tính $AB$ và $BA$; tìm $A^{-1}$ của ma trận $3 \times 3$.
- Vận dụng: chứng minh $(AB)^{-1} = B^{-1}A^{-1}$; tìm tất cả ma trận giao hoán với một ma trận cho trước.
- Lập trình: giải $Ax = b$ cho nhiều vế phải bằng một lần phân rã LU (`scipy.linalg.lu_factor`) và đo thời gian.

**Liên kết sang khoá khác**

- Giải tích: ma trận Jacobi là ma trận của xấp xỉ tuyến tính, nhân Jacobi dùng đúng quy tắc hợp (quy tắc dây chuyền).
- Học sâu: Chương 02, một lớp kết nối đầy đủ là nhân ma trận.

### Chương 04. Định thức

*Determinants*

Định thức qua diện tích và thể tích có dấu, tính chất, khai triển Laplace và quy tắc Cramer.

**Các bài**

- **04-01 Định thức cấp 2 và cấp 3 qua diện tích và thể tích**. Hiểu $\det A$ là hệ số co giãn diện tích (thể tích) có dấu của ánh xạ $x \mapsto Ax$.
- **04-02 Tính chất của định thức**. Dùng tính chất theo hàng để tính định thức bằng khử Gauss.
- **04-03 Khai triển Laplace và ma trận phụ hợp**. Tính định thức bằng khai triển theo hàng hoặc cột và dùng $A^{-1} = \operatorname{adj}(A) / \det A$ cho ma trận nhỏ.
- **04-04 Quy tắc Cramer**. Giải hệ vuông bằng định thức, và biết khi nào không nên dùng.
- **04-05 Định thức của tích và ý nghĩa hình học**. Dùng $\det(AB) = \det A \det B$ và $\det A^T = \det A$; liên hệ dấu của định thức với định hướng.

**Reel Manim đề xuất** (dọc 9:16, khoảng 3 phút, hình động là chính, công thức chỉ hiện ngắn)

- `determinant-area`: **Định thức là hệ số co giãn diện tích.** Hình vuông đơn vị bị biến thành hình bình hành bởi các cột của $A$. Diện tích có dấu hiện ra ngay trên hình; khi hai cột thẳng hàng diện tích bằng 0, khi đổi thứ tự cột dấu đảo và hình bình hành lật. Hai phép biến đổi liên tiếp: diện tích nhân nhau, minh hoạ $\det(AB) = \det A \det B$.

**Minh hoạ**

- Dùng lại `linear-algebra/matrix_transformations.html` (hình dạng và lưới trước/sau phép biến đổi; có hiện định thức) cho bài 1 và 5.
- Xây mới: kéo hai cột của $2 \times 2$ và đọc diện tích có dấu; khối hộp song song cho $3 \times 3$ (bài 1).
- Xây mới: khai triển Laplace từng bước (tô hàng/cột, dấu cờ vua) cho bài 3.

**Bài tập**

- Cơ bản: tính định thức $4 \times 4$ bằng khử Gauss; giải hệ $3 \times 3$ bằng Cramer.
- Vận dụng: tính định thức Vandermonde; chứng minh ma trận có hai hàng bằng nhau thì định thức bằng 0.
- Lập trình: so thời gian tính định thức bằng khai triển Laplace với `numpy.linalg.det` khi $n$ tăng.

**Liên kết sang khoá khác**

- Giải tích: định thức Jacobi trong đổi biến tích phân bội (đã gặp ở khoá Giải tích).
- Xác suất: định thức ma trận hiệp phương sai và mật độ chuẩn nhiều chiều (nhắc lại ở Chương 10).

### Chương 05. Không gian vectơ

*Vector Spaces*

Không gian vectơ trừu tượng, không gian con, cơ sở, số chiều, bốn không gian con cơ bản và đổi cơ sở.

**Các bài**

- **05-01 Định nghĩa và ví dụ**. Kiểm tra tám tiên đề trên các ví dụ $\mathbb{R}^n$, ma trận, đa thức, hàm số.
- **05-02 Không gian con**. Kiểm tra một tập con có là không gian con bằng ba điều kiện (chứa 0, đóng với cộng và nhân số).
- **05-03 Cơ sở và số chiều**. Tìm một cơ sở và số chiều của một không gian con cho bởi hệ sinh hoặc hệ phương trình.
- **05-04 Bốn không gian con cơ bản**. Xác định không gian cột, không gian hàng, hạt nhân và hạt nhân của ma trận chuyển vị, cùng số chiều của chúng.
- **05-05 Hạng và định lý hạng – số khuyết**. Dùng $\operatorname{rank} A + \dim \ker A = n$ để suy ra số chiều không gian nghiệm.
- **05-06 Toạ độ và đổi cơ sở**. Tính toạ độ của một vectơ trong cơ sở mới và ma trận chuyển cơ sở.
- **05-07 Không gian đa thức và không gian hàm** *(tùy chọn)*. Xem đa thức và hàm số như vectơ; viết ma trận của phép đạo hàm trên đa thức bậc không quá $n$.

**Reel Manim đề xuất** (dọc 9:16, khoảng 3 phút, hình động là chính, công thức chỉ hiện ngắn)

- `change-of-basis`: **Một điểm, hai bộ toạ độ.** Một điểm cố định trên mặt phẳng với hai lưới: lưới chuẩn và lưới theo cơ sở $B$. Điểm không di chuyển, chỉ có toạ độ đổi. Kéo vectơ cơ sở và toạ độ cập nhật theo; ma trận chuyển cơ sở hiện ở góc, nhân vào toạ độ cho kết quả khớp.
- `column-space-3d`: **Không gian cột của ma trận $3 \times 3$ hạng 2.** Cảnh 3D theo phong cách hộp góc: ba cột của $A$ nằm trên một mặt phẳng. Điểm $Ax$ chạy khi $x$ quét khối cầu, luôn nằm trên mặt phẳng đó. Hiện $b$ nằm trong, $b'$ nằm ngoài mặt phẳng nên hệ $Ax = b'$ vô nghiệm. Đây là lời giải thích hình học cho định lý hạng.

**Minh hoạ**

- Xây mới: không gian cột và hạt nhân của ma trận $3\times 3$ có xoay camera (bài 4, 5).
- Xây mới: đổi cơ sở trong $\mathbb{R}^2$ (bài 6).
- Dùng lại phần "Vector Space Axioms" và "Linear Independence and Basis" của `linear-algebra/vector_illustration.html` làm tham khảo cho bài 1 và 3.

**Bài tập**

- Cơ bản: tìm cơ sở của không gian nghiệm $Ax = 0$; kiểm tra tập các ma trận đối xứng là không gian con.
- Vận dụng: chứng minh $\dim(U + W) = \dim U + \dim W - \dim(U \cap W)$; tính ma trận chuyển cơ sở.
- Lập trình: dùng `sympy.Matrix.nullspace()`, `columnspace()` để kiểm tra đáp số tính tay.

**Liên kết sang khoá khác**

- Tô-pô và Hình học vi phân: không gian vectơ là ví dụ nền cho không gian tiếp xúc.
- Học sâu: Chương 12 (autoencoder) học một không gian con ẩn của dữ liệu.

### Chương 06. Ánh xạ tuyến tính

*Linear Maps*

Ánh xạ tuyến tính, ma trận của ánh xạ, hạt nhân và ảnh, đẳng cấu, đồng dạng và các phép biến đổi hình học.

**Các bài**

- **06-01 Định nghĩa và ví dụ**. Kiểm tra một ánh xạ có tuyến tính không và cho ví dụ ánh xạ tuyến tính, phi tuyến.
- **06-02 Ma trận của ánh xạ tuyến tính**. Viết ma trận của một ánh xạ tuyến tính từ ảnh của các vectơ cơ sở.
- **06-03 Hạt nhân và ảnh**. Tìm hạt nhân và ảnh của một ánh xạ tuyến tính và suy ra đơn ánh, toàn ánh.
- **06-04 Hợp, nghịch đảo và đẳng cấu**. Hiểu ánh xạ khả nghịch tương ứng ma trận khả nghịch và không gian đẳng cấu có cùng số chiều.
- **06-05 Ma trận trong các cơ sở khác nhau và ma trận đồng dạng**. Tính ma trận của cùng một ánh xạ trong cơ sở mới: $B = P^{-1}AP$.
- **06-06 Các phép biến đổi hình học trong $\mathbb{R}^2$ và $\mathbb{R}^3$**. Viết ma trận của phép quay, phản xạ, co giãn, trượt và phép chiếu.

**Reel Manim đề xuất** (dọc 9:16, khoảng 3 phút, hình động là chính, công thức chỉ hiện ngắn)

- `basis-images-columns`: **Ảnh của cơ sở cho ta các cột.** Lưới biến dạng khi ta kéo hai điểm $e_1', e_2'$ (ảnh của $e_1, e_2$); các cột của ma trận chính là hai vectơ này. Lần lượt chạy các ánh xạ: quay, phản xạ, trượt, chiếu lên trục. Với ánh xạ chiếu, hiện hạt nhân là đường thẳng bị ép về gốc và ảnh là đường thẳng còn lại.
- `rank-nullity-3d`: **Ép khối xuống mặt phẳng: định lý hạng – số khuyết.** Ánh xạ $\mathbb{R}^3 \to \mathbb{R}^2$ biểu diễn bằng cảnh 3D: mỗi điểm của đường thẳng hạt nhân bị ép về cùng một điểm, mỗi đường thẳng song song với hạt nhân bị ép thành một điểm của ảnh. Hiện đếm $\dim\ker + \dim\operatorname{im} = 3$.

**Minh hoạ**

- Dùng lại `linear-algebra/matrix_transformations.html` (các nút Identity, Scale, Rotation, Shear, Reflection, Custom) làm Minh hoạ chính cho bài 2, 5, 6.
- Dùng lại `linear-algebra/nonlinear_transformations.html` (hiện cả phép phi tuyến và ma trận Jacobi cục bộ) cho bài 1, làm ví dụ đối chiếu tuyến tính với phi tuyến.
- Xây mới: ánh xạ $\mathbb{R}^3 \to \mathbb{R}^2$ có hạt nhân và ảnh, xoay camera (bài 3).

**Bài tập**

- Cơ bản: viết ma trận phép quay $60^\circ$ rồi phản xạ qua đường $y = x$; tìm hạt nhân và ảnh.
- Vận dụng: tìm ma trận của phép chiếu lên mặt phẳng $x + y + z = 0$; chứng minh ma trận đồng dạng có cùng định thức và vết.
- Lập trình: vẽ ảnh của hình vuông đơn vị qua 5 ma trận bằng Matplotlib.

**Liên kết sang khoá khác**

- Giải tích: Jacobi là ánh xạ tuyến tính xấp xỉ hàm khả vi tại một điểm.
- Học sâu: Chương 04 (CNN), tích chập cũng là ánh xạ tuyến tính với ma trận Toeplitz.

### Chương 07. Không gian tích vô hướng và trực giao

*Inner Product Spaces and Orthogonality*

Tích vô hướng tổng quát, chuẩn, trực giao, hình chiếu vuông góc, Gram–Schmidt, QR và ma trận trực giao.

**Các bài**

- **07-01 Tích vô hướng tổng quát và chuẩn**. Kiểm tra một dạng song tuyến tính có là tích vô hướng và tính chuẩn, khoảng cách theo nó.
- **07-02 Bất đẳng thức Cauchy–Schwarz và góc**. Chứng minh và dùng $\lvert \langle u, v \rangle \rvert \le \lVert u \rVert \lVert v \rVert$ để định nghĩa góc.
- **07-03 Họ trực giao và phần bù trực giao**. Chứng minh họ trực giao độc lập tuyến tính và tìm phần bù trực giao của một không gian con.
- **07-04 Hình chiếu vuông góc**. Tính hình chiếu của một vectơ lên không gian con và phân rã $x = \hat{x} + (x - \hat{x})$.
- **07-05 Quá trình Gram–Schmidt**. Biến một cơ sở thành cơ sở trực chuẩn và biết nó ổn định hay không trên máy.
- **07-06 Phân rã QR**. Viết $A = QR$ từ Gram–Schmidt và biết ý nghĩa của hai thừa số.
- **07-07 Ma trận trực giao, phép quay và phép phản xạ**. Nhận ra ma trận trực giao qua $Q^T Q = I$ và biết nó bảo toàn độ dài và góc.

**Reel Manim đề xuất** (dọc 9:16, khoảng 3 phút, hình động là chính, công thức chỉ hiện ngắn)

- `projection-3d`: **Hình chiếu là điểm gần nhất.** Cảnh 3D hộp góc: mặt phẳng là không gian cột, vectơ $b$ nằm ngoài. Điểm $p$ chạy trên mặt phẳng, đoạn $b - p$ co giãn, ngắn nhất khi vuông góc với mặt phẳng. Camera xoay sang góc nhìn dọc mặt phẳng để thấy góc vuông.
- `gram-schmidt-steps`: **Gram–Schmidt từng bước.** Ba vectơ $a_1, a_2, a_3$ lần lượt được trừ đi hình chiếu lên các vectơ trực chuẩn đã dựng, cho $q_1, q_2, q_3$. Mỗi bước hiện đoạn bị trừ như tia sáng. Cuối cùng $A = QR$ hiện ra: các phần tử của $R$ là các hệ số chiếu $q_i \cdot a_j$ và độ dài phần dư.

**Minh hoạ**

- Xây mới: hình chiếu lên đường thẳng, mặt phẳng trong $\mathbb{R}^3$ có kéo vectơ (bài 3, 4).
- Xây mới: Gram–Schmidt từng bước, kiểm tra tích vô hướng sau mỗi bước (bài 5, 6).
- Dùng lại phần tích vô hướng của `linear-algebra/vector_illustration.html` cho bài 1, 2.

**Bài tập**

- Cơ bản: tính hình chiếu của $(1,2,3)$ lên mặt phẳng $x + y + z = 0$; trực chuẩn hoá một cơ sở của $\mathbb{R}^3$.
- Vận dụng: chứng minh bất đẳng thức Cauchy–Schwarz cho tích vô hướng $\int_0^1 f g$; chứng minh $P^2 = P$, $P^T = P$ cho ma trận chiếu.
- Lập trình: so sánh Gram–Schmidt cổ điển với `numpy.linalg.qr` trên ma trận Hilbert để thấy mất trực giao.

**Liên kết sang khoá khác**

- Giải tích: chuỗi Fourier là khai triển theo cơ sở trực chuẩn trong không gian hàm.
- Xác suất: kỳ vọng có điều kiện là hình chiếu trực giao trong $L^2$.
- Tối ưu: bài toán hình chiếu lên tập lồi (Chương 02, 09) là mở rộng của hình chiếu lên không gian con.

### Chương 08. Bình phương tối thiểu

*Least Squares*

Xấp xỉ nghiệm của hệ vô nghiệm, phương trình chuẩn, hồi quy tuyến tính, QR và ridge.

**Các bài**

- **08-01 Bài toán xấp xỉ khi hệ vô nghiệm**. Phát biểu bài toán $\min_x \lVert Ax - b \rVert$ và giải thích bằng hình học.
- **08-02 Phương trình chuẩn**. Suy ra $A^T A x = A^T b$ và biết khi nào nghiệm duy nhất.
- **08-03 Hồi quy tuyến tính và khớp đa thức**. Dựng ma trận thiết kế cho khớp đường thẳng và đa thức, đọc phần dư.
- **08-04 Bình phương tối thiểu bằng QR**. Giải bài toán qua $Rx = Q^T b$ và so sánh ổn định số với phương trình chuẩn.
- **08-05 Điều kiện số và hồi quy ridge** *(tùy chọn)*. Hiểu vì sao $A^T A$ gần suy biến làm nghiệm nhạy với nhiễu và ridge khắc phục thế nào.

**Reel Manim đề xuất** (dọc 9:16, khoảng 3 phút, hình động là chính, công thức chỉ hiện ngắn)

- `least-squares-two-views`: **Bình phương tối thiểu: đường thẳng và hình chiếu.** Hai khung đồng bộ. Trái: các điểm dữ liệu và một đường thẳng trượt dần, các hình vuông phần dư co nhỏ về mức tối thiểu. Phải: vectơ $b \in \mathbb{R}^n$ chiếu xuống không gian cột; vectơ phần dư dần vuông góc. Thêm một điểm ngoại lai để thấy đường thẳng bị kéo; kết bằng phương trình chuẩn $A^T A x = A^T b$.

**Minh hoạ**

- Dùng lại `optimization/least_squares_problems.html` và `machine-learning/linear_regression_demo.html` (cả hai đã tiếng Việt) cho bài 2, 3 và 5 (có hồi quy ridge).
- Xây mới: góc nhìn hình chiếu trong không gian cột, đồng bộ với góc nhìn đường thẳng (bài 1).

**Bài tập**

- Cơ bản: khớp $y = a + bx$ cho 5 điểm bằng phương trình chuẩn.
- Vận dụng: chứng minh $A^T A$ khả nghịch khi các cột độc lập tuyến tính; khớp $y = a + b\cos t + c\sin t$.
- Lập trình: so sánh `numpy.linalg.lstsq`, phương trình chuẩn và QR trên ma trận Vandermonde bậc cao.

**Liên kết sang khoá khác**

- Tối ưu: Chương 05 mục Bình phương tối thiểu và Hồi quy tuyến tính (góc nhìn thống kê); Gradient Descent (Chương 06) giải cùng bài toán bằng lặp.
- Xác suất và Thống kê: Chương 07 Hồi quy, nghiệm bình phương tối thiểu trùng ước lượng hợp lý cực đại khi nhiễu Gauss.
- Học sâu: hàm mất mát MSE.

### Chương 09. Trị riêng và chéo hoá

*Eigenvalues and Diagonalization*

Trị riêng, vectơ riêng, đa thức đặc trưng, chéo hoá, trị riêng phức, lũy thừa ma trận và hệ vi phân tuyến tính.

**Các bài**

- **09-01 Trị riêng và vectơ riêng**. Hiểu vectơ riêng là hướng giữ nguyên qua ánh xạ và kiểm tra định nghĩa $Av = \lambda v$.
- **09-02 Đa thức đặc trưng**. Tìm trị riêng từ $\det(A - \lambda I) = 0$ và dùng vết, định thức để kiểm tra.
- **09-03 Không gian riêng và bội của trị riêng**. Phân biệt bội đại số và bội hình học, tìm cơ sở không gian riêng.
- **09-04 Chéo hoá ma trận**. Quyết định ma trận có chéo hoá được không và viết $A = PDP^{-1}$.
- **09-05 Trị riêng phức và ma trận quay**. Hiểu cặp trị riêng phức liên hợp ứng với phép quay kèm co giãn.
- **09-06 Lũy thừa ma trận và dãy truy hồi**. Tính $A^k$ nhờ chéo hoá và tìm công thức tường minh cho dãy Fibonacci.
- **09-07 Hệ phương trình vi phân tuyến tính $x' = Ax$**. Giải $x' = Ax$ bằng chéo hoá và phân loại điểm cân bằng theo trị riêng.
- **09-08 Định lý Cayley–Hamilton và dạng Jordan** *(tùy chọn)*. Biết phát biểu định lý và vì sao có ma trận không chéo hoá được.

**Reel Manim đề xuất** (dọc 9:16, khoảng 3 phút, hình động là chính, công thức chỉ hiện ngắn)

- `eigen-directions`: **Hướng nào không bị xoay?.** Một vòng các vectơ đơn vị có màu theo hướng; áp dụng $A$ lên mọi vectơ cùng lúc, hầu hết đều xoay. Hai hướng giữ nguyên đường thẳng được tô sáng, đó là vectơ riêng, và độ co giãn của chúng là trị riêng. Đổi ma trận qua dãy: đối xứng, trượt (một vectơ riêng), quay (không có hướng nào giữ nguyên, trị riêng phức).
- `fibonacci-power`: **Lũy thừa ma trận và tỷ lệ vàng.** Ma trận Fibonacci $\begin{pmatrix}1&1\\1&0\end{pmatrix}$ được nhân lặp. Vectơ $(F_{k+1}, F_k)$ quay dần về hướng vectơ riêng ứng với $\varphi = (1+\sqrt5)/2$; tỷ số hai thành phần chạy về $\varphi$. Trực quan hoá bằng quỹ đạo điểm trên lưới và biểu đồ tỷ số.

**Minh hoạ**

- Dùng lại `linear-algebra/eigenvalues_eigenvectors.html` (lưới, vòng tròn đơn vị, vectơ riêng, nút hoạt hình, các bộ mẫu) làm Minh hoạ chính cho bài 1, 3, 5.
- Xây mới: lũy thừa ma trận $A^k$ và hội tụ về vectơ riêng trội (bài 6).
- Xây mới: chéo hoá từng bước (nhập $A$, hiện $P, D, P^{-1}$ và kiểm tra tích) cho bài 4.
- Xây mới: bức tranh pha của $x' = Ax$ (nút, yên ngựa, xoáy, tâm) cho bài 7; có thể dùng lại bản trong khoá Phương trình vi phân (chương Hệ phương trình vi phân).

**Bài tập**

- Cơ bản: tìm trị riêng, vectơ riêng của ma trận $3 \times 3$; chéo hoá ma trận $2 \times 2$.
- Vận dụng: chứng minh trị riêng của ma trận tam giác nằm trên đường chéo; tìm $A^{100}$; phân loại điểm cân bằng của $x' = Ax$.
- Lập trình: cài đặt lặp luỹ thừa để tìm trị riêng trội và so với `numpy.linalg.eig`.

**Liên kết sang khoá khác**

- Phương trình vi phân: Chương Hệ Phương Trình Vi Phân dùng trực tiếp bài 7.
- Học sâu: Chương 05 (RNN), gradient biến mất và bùng nổ là lũy thừa $W^k$ có trị riêng nhỏ hơn hay lớn hơn 1.
- Tối ưu: tốc độ hội tụ của Gradient Descent (Chương 06) phụ thuộc trị riêng của Hessian.

### Chương 10. Ma trận đối xứng và dạng toàn phương

*Symmetric Matrices and Quadratic Forms*

Định lý phổ, chéo hoá trực giao, dạng toàn phương, ma trận xác định dương, Sylvester, Cholesky và thương Rayleigh.

**Các bài**

- **10-01 Định lý phổ cho ma trận đối xứng thực**. Phát biểu và dùng định lý: ma trận đối xứng thực có trị riêng thực và các vectơ riêng trực giao.
- **10-02 Chéo hoá trực giao**. Viết $A = Q \Lambda Q^T$ và tính hàm của ma trận (như $A^k$, $\sqrt{A}$).
- **10-03 Dạng toàn phương và đường mức**. Viết dạng toàn phương bằng ma trận đối xứng và đưa về dạng chính tắc để nhận biết elip, hyperbol.
- **10-04 Ma trận xác định dương**. Kiểm tra xác định dương bằng trị riêng và nhận biết xác định dương, nửa xác định, không xác định.
- **10-05 Tiêu chuẩn Sylvester và phân rã Cholesky**. Kiểm tra xác định dương qua các định thức con chính và phân rã $A = LL^T$.
- **10-06 Thương Rayleigh và cực trị có ràng buộc**. Tìm cực đại, cực tiểu của $x^T A x$ trên $\lVert x \rVert = 1$ qua trị riêng lớn nhất, nhỏ nhất.

**Reel Manim đề xuất** (dọc 9:16, khoảng 3 phút, hình động là chính, công thức chỉ hiện ngắn)

- `quadratic-form-ellipse`: **Elip, hyperbol và hướng chính của dạng toàn phương.** Đường mức $x^T A x = 1$ vẽ trên mặt phẳng; trục của elip là vectơ riêng, nửa trục là $1/\sqrt{\lambda_i}$. Xoay hệ trục về trục chính thì dạng toàn phương trở thành tổng bình phương chéo. Đổi dấu một trị riêng: elip biến thành hyperbol. Song song, cảnh 3D mặt $z = x^T A x$ là cái bát hoặc yên ngựa.

**Minh hoạ**

- Xây mới: dạng toàn phương $2 \times 2$ có đường mức, trục chính, nút bật mặt 3D (bài 3, 4).
- Dùng lại `calculus/level_curves.html` (đường mức và cảnh quan hàm mất mát) cho bài 3, 4 như liên hệ với Hessian.
- Chéo hoá trực giao: dùng lại `eigenvalues_eigenvectors.html` với ma trận đối xứng.

**Bài tập**

- Cơ bản: chéo hoá trực giao ma trận $\begin{pmatrix}2&1\\1&2\end{pmatrix}$; xét dấu một dạng toàn phương bằng hai cách.
- Vận dụng: chứng minh $A^T A$ nửa xác định dương; tìm $\max x^T A x$ với $\lVert x \rVert = 1$.
- Lập trình: phân rã Cholesky để sinh mẫu Gauss nhiều chiều với hiệp phương sai cho trước.

**Liên kết sang khoá khác**

- Tối ưu: tập lồi và hàm lồi (Chương 02–03); Hessian xác định dương là điều kiện lồi mạnh; phương pháp Newton.
- Xác suất: ma trận hiệp phương sai là nửa xác định dương; phân phối chuẩn nhiều chiều.
- Giải tích: kiểm tra điểm cực trị bằng Hessian.

### Chương 11. SVD và PCA

*SVD and PCA*

Phân rã giá trị kỳ dị, xấp xỉ hạng thấp, giả nghịch đảo và phân tích thành phần chính.

**Các bài**

- **11-01 Phân rã giá trị kỳ dị: góc nhìn hình học**. Hiểu $A = U \Sigma V^T$ là quay, co giãn theo các trục, rồi quay: hình tròn thành elip.
- **11-02 Tính SVD**. Tính SVD của ma trận nhỏ qua trị riêng của $A^T A$ và $A A^T$.
- **11-03 Xấp xỉ hạng thấp và định lý Eckart–Young**. Dùng $k$ giá trị kỳ dị lớn nhất để xấp xỉ tốt nhất bằng ma trận hạng $k$.
- **11-04 Giả nghịch đảo**. Tính $A^+$ qua SVD và dùng nó cho nghiệm bình phương tối thiểu có chuẩn nhỏ nhất.
- **11-05 Phân tích thành phần chính (PCA)**. Tìm các hướng có phương sai lớn nhất của dữ liệu bằng SVD của ma trận đã trừ trung bình.
- **11-06 Nén ảnh và khử nhiễu bằng SVD** *(tùy chọn)*. Nén một ảnh xám bằng $k$ thành phần và đánh giá sai số theo $k$.

**Reel Manim đề xuất** (dọc 9:16, khoảng 3 phút, hình động là chính, công thức chỉ hiện ngắn)

- `svd-three-steps`: **SVD: từ hình tròn đến elip trong ba bước.** Hình tròn đơn vị cùng lưới và hai vectơ $v_1, v_2$ chịu $V^T$ (quay), $\Sigma$ (co giãn theo trục) rồi $U$ (quay). Kết quả là elip có trục $\sigma_1 u_1, \sigma_2 u_2$. Với ma trận hạng 1 elip dẹt thành đoạn thẳng; $\sigma_2 = 0$ hiện ra.
- `pca-rotating-axis`: **PCA: hướng có phương sai lớn nhất.** Đám điểm 2D có tương quan. Một đường thẳng qua tâm quay dần, các điểm được chiếu xuống đường thẳng, thanh biểu diễn phương sai của hình chiếu lên xuống và đạt cực đại đúng ở hướng thành phần chính thứ nhất. Dữ liệu được sinh ngẫu nhiên có hạt giống cố định và được kiểm tra với `numpy.linalg.svd`.

**Minh hoạ**

- Dùng lại `linear-algebra/svd_visualization.html` (vòng tròn đơn vị, vectơ kỳ dị, lưới biến dạng, xấp xỉ hạng thấp, bộ mẫu Singular) làm Minh hoạ chính cho bài 1, 2, 3.
- Xây mới: PCA với đám điểm kéo thả và hướng thành phần chính (bài 5).
- Xây mới (tùy chọn): nén ảnh xám bằng $k$ giá trị kỳ dị với thanh trượt $k$ (bài 6).

**Bài tập**

- Cơ bản: tính SVD của $\begin{pmatrix}3&0\\0&-2\end{pmatrix}$ và ma trận hạng 1 cỡ $2\times 2$.
- Vận dụng: chứng minh $\lVert A \rVert_F^2 = \sum \sigma_i^2$; tìm giả nghịch đảo của ma trận chữ nhật cỡ $3 \times 2$.
- Lập trình: PCA trên bộ dữ liệu Iris và vẽ tỷ lệ phương sai giải thích.

**Liên kết sang khoá khác**

- Học sâu: Chương 12 (Autoencoder) và Chương 13 (VAE): PCA là autoencoder tuyến tính.
- Xác suất và Thống kê: ma trận hiệp phương sai và hồi quy nhiều biến.
- Tối ưu: xấp xỉ hạng thấp là bài toán tối ưu không lồi có nghiệm đóng; chuẩn hạt nhân là nới lỏng lồi (nhắc tới, không đào sâu).

### Chương 12. Ứng dụng: đồ họa máy tính

*Application: Computer Graphics*

Toạ độ thuần nhất, phép quay 3D, phép chiếu phối cảnh và chuỗi phép biến đổi.

**Các bài**

- **12-01 Toạ độ thuần nhất và phép tịnh tiến**. Viết phép tịnh tiến bằng ma trận $3 \times 3$ và hợp nó với quay, co giãn.
- **12-02 Phép quay trong $\mathbb{R}^3$**. Viết ma trận quay quanh trục toạ độ và quanh trục bất kỳ; biết các phép quay không giao hoán.
- **12-03 Phép chiếu phối cảnh và camera**. Dựng ma trận chiếu cho camera lỗ kim và vẽ khối hộp lên màn hình 2D.
- **12-04 Chuỗi biến đổi và thứ tự nhân ma trận**. Sắp đúng thứ tự nhân ma trận mô hình, nhìn và chiếu; so sánh quy ước vectơ cột với vectơ hàng.

**Reel Manim đề xuất** (dọc 9:16, khoảng 3 phút, hình động là chính, công thức chỉ hiện ngắn)

- `homogeneous-lift`: **Tịnh tiến trở thành tuyến tính khi thêm một chiều.** Hình tam giác trên mặt phẳng $z = 1$ trong không gian 3D. Phép tịnh tiến không tuyến tính trong 2D nhưng là phép trượt tuyến tính trong 3D; chiếu về mặt phẳng $z = 1$ lại cho tịnh tiến. Hợp với quay và co giãn trong một ma trận duy nhất.
- `perspective-cube`: **Camera lỗ kim nhìn khối lập phương.** Khối lập phương dây thép quay quanh trục bất kỳ, chiếu phối cảnh lên màn hình với tiêu cự thay đổi. Các cạnh song song hội tụ về điểm tụ. Hiện ma trận mô hình–nhìn–chiếu và thứ tự nhân.

**Minh hoạ**

- Dùng lại `linear-algebra/matrix_transformations.html` cho phần 2D (bài 1).
- Xây mới: khối lập phương 3D xoay bằng ma trận quay, chuyển giữa chiếu trực giao và phối cảnh (bài 2, 3, 4).

**Bài tập**

- Cơ bản: viết ma trận $3\times 3$ quay $90^\circ$ quanh điểm $(2,1)$.
- Vận dụng: chứng minh hai phép quay 3D quanh các trục khác nhau không giao hoán bằng ví dụ số.
- Lập trình: vẽ khối lập phương xoay bằng NumPy và Matplotlib.

**Liên kết sang khoá khác**

- Giải tích: Jacobi của phép đổi toạ độ; phép chiếu là ánh xạ không tuyến tính theo toạ độ gốc.
- Học sâu: Chương 17 (ứng dụng thị giác máy tính), phần hình học camera.

### Chương 13. Ứng dụng: chuỗi Markov và PageRank

*Application: Markov Chains and PageRank*

Ma trận chuyển, phân phối dừng, tốc độ hội tụ và thuật toán PageRank.

**Các bài**

- **13-01 Chuỗi Markov và ma trận chuyển**. Lập ma trận chuyển cho một mô hình đơn giản và tính phân phối sau $k$ bước.
- **13-02 Phân phối dừng và trị riêng 1**. Tìm phân phối dừng là vectơ riêng của trị riêng 1 và biết khi nào nó duy nhất.
- **13-03 Tốc độ hội tụ và trị riêng thứ hai**. Hiểu vì sao trị riêng lớn thứ hai quyết định tốc độ về phân phối dừng.
- **13-04 PageRank**. Dựng ma trận Google, tìm xếp hạng bằng lặp luỹ thừa và giải thích vai trò của hệ số damping.

**Reel Manim đề xuất** (dọc 9:16, khoảng 3 phút, hình động là chính, công thức chỉ hiện ngắn)

- `markov-stationary`: **Chuỗi Markov hội tụ về phân phối dừng.** Một quân cờ nhảy ngẫu nhiên trên đồ thị 3 trạng thái, thống kê tần suất dần ổn định. Cùng lúc, phân phối $\pi_k$ di chuyển trong tam giác xác suất và lao vào điểm cố định, đó là vectơ riêng của $P^T$ với trị riêng 1. Kích thước bước cuối giảm như $\lvert\lambda_2\rvert^k$.
- `pagerank-bubbles`: **PageRank: hạng của trang web.** Đồ thị sáu trang với các mũi tên liên kết; các bong bóng đại diện cho hạng, lớn lên hoặc nhỏ đi qua các bước lặp. Kéo hệ số damping và thấy hạng bớt tập trung vào trang kín.

**Minh hoạ**

- Xây mới: mô phỏng chuỗi Markov và quỹ đạo phân phối trong tam giác xác suất (bài 1, 2, 3).
- Xây mới: PageRank với đồ thị nhập tay và thanh trượt damping (bài 4); có thể tái sử dụng bố cục của `graph-theory/graph_fundamentals.html` làm điểm khởi đầu cho phần vẽ đồ thị.
- Chưa có trang tương ứng trong `interactive_math/linear-algebra`.

**Bài tập**

- Cơ bản: tìm phân phối dừng của chuỗi hai trạng thái; tính $P^{10}$ bằng chéo hoá.
- Vận dụng: chứng minh tổng mỗi cột (hoặc hàng) của ma trận chuyển bằng 1 suy ra có trị riêng 1; xét chuỗi không có phân phối dừng duy nhất.
- Lập trình: PageRank cho đồ thị 10 đỉnh bằng lặp luỹ thừa và so với `networkx.pagerank`.

**Liên kết sang khoá khác**

- Xác suất và Thống kê: Chương 03 Xác suất (xác suất có điều kiện, công thức xác suất toàn phần).
- Học sâu: Chương 22 (GNN), ma trận kề chuẩn hoá có cấu trúc giống ma trận chuyển.

### Chương 14. Ứng dụng: học máy

*Application: Machine Learning*

Ma trận dữ liệu, độ tương tự cosin, hồi quy dạng ma trận, lớp mạng nơ-ron, phân rã ma trận cho hệ gợi ý và tensor.

**Các bài**

- **14-01 Vectơ đặc trưng, ma trận dữ liệu và độ tương tự cosin**. Biểu diễn dữ liệu bằng ma trận $n \times d$ và tính độ tương tự giữa các mẫu bằng cosin.
- **14-02 Hồi quy tuyến tính dưới dạng ma trận**. Viết mô hình, hàm mất mát và nghiệm của hồi quy tuyến tính bằng ngôn ngữ ma trận.
- **14-03 Một lớp mạng nơ-ron là phép biến đổi tuyến tính**. Hiểu $y = \sigma(Wx + b)$ là ánh xạ tuyến tính, tịnh tiến rồi uốn cong từng phần tử.
- **14-04 Hệ gợi ý bằng phân rã ma trận**. Xấp xỉ ma trận đánh giá thưa bằng tích hai ma trận hạng thấp.
- **14-05 Tensor và hình dạng dữ liệu** *(tùy chọn)*. Đọc hình dạng của tensor trong NumPy/PyTorch và hiểu tích tensor qua ký hiệu Einstein ở mức nhập môn.

**Reel Manim đề xuất** (dọc 9:16, khoảng 3 phút, hình động là chính, công thức chỉ hiện ngắn)

- `cosine-embedding`: **Độ tương tự cosin giữa các vectơ biểu diễn.** Các điểm 2D (dữ liệu đồ chơi do chúng tôi tự đặt, ghi rõ trên hình) với góc giữa vectơ biểu diễn của chúng. Quét một vectơ truy vấn quanh gốc, các điểm gần nhất theo cosin sáng lên, khác với gần nhất theo khoảng cách Euclid khi độ dài thay đổi.
- `layer-warps-grid`: **Một lớp mạng nơ-ron uốn lưới như thế nào.** Lưới điểm hai lớp (hai màu) không tách bằng đường thẳng. Lớp $W x + b$ xoay và trượt lưới, rồi ReLU gập các điểm có thành phần âm lên trục. Sau một hoặc hai lớp hai màu tách được bằng đường thẳng. Ma trận $W$ được chọn bằng tay cho khớp, không huấn luyện.

**Minh hoạ**

- Dùng lại `machine-learning/linear_regression_demo.html` (đã tiếng Việt) cho bài 2.
- Dùng lại `machine-learning/neural_network_illustration.html` (đã tiếng Việt) cho bài 3.
- Dùng lại `linear-algebra/tensors_comprehensive.html` (đã tiếng Việt) cho bài 5.
- Xây mới: độ tương tự cosin và hệ gợi ý với ma trận đánh giá nhỏ (bài 1, 4).

**Bài tập**

- Cơ bản: tính ma trận Gram $X X^T$ và độ tương tự cosin của 4 mẫu; viết một lớp $W x + b$ với số liệu cho trước.
- Vận dụng: chứng minh hợp hai lớp tuyến tính (không có hàm kích hoạt) vẫn là một lớp tuyến tính; phân rã hạng 2 của ma trận đánh giá $4 \times 4$.
- Lập trình: hệ gợi ý bằng `numpy.linalg.svd` trên một tập đánh giá nhỏ, tách tập huấn luyện/kiểm tra.

**Liên kết sang khoá khác**

- Học sâu: Chương 02 Cơ sở mạng neuron, Chương 03 Huấn luyện; Chương 07 Attention dùng tích vô hướng.
- Tối ưu: Chương 06 Gradient Descent và Chương 05 Bình phương tối thiểu.
- Xác suất và Thống kê: Chương 07 Hồi quy.
- Giải tích: đạo hàm của hàm nhiều biến, gradient của hàm mất mát.

## 6. Trang `interactive_math` có thể dùng lại làm Minh hoạ

Nguồn: `~/teaching/interactive_math/` (kho `nglelinh/interactive_math`). Các trang là HTML độc lập, có hai thẻ "Theory" và "Interactive".

| Trang | Nội dung tương tác | Dùng cho | Ngôn ngữ |
|---|---|---|---|
| `linear-algebra/vector_illustration.html` | Cộng, trừ, nhân số, tích vô hướng, cosin trong mặt phẳng; có phần lý thuyết về tiên đề, cơ sở | 01-01, 01-02, 01-04, 05-01 | Anh |
| `linear-algebra/matrix_illustration.html` | Nhập ma trận, cộng, nhân, chuyển vị, định thức $2\times2$, nghịch đảo | 03-01, 03-03, 03-05 | Anh |
| `linear-algebra/matrix_transformations.html` | Lưới và hình dạng qua ma trận: đồng nhất, co giãn, quay, trượt, phản xạ, tuỳ ý; hiện định thức | 03-02, 04-01, 04-05, 06-02, 06-05, 06-06, 12-01 | Anh |
| `linear-algebra/nonlinear_transformations.html` | Biến đổi phi tuyến và nút "Show Jacobian" | 06-01 (đối chiếu tuyến tính và phi tuyến) | Anh |
| `linear-algebra/eigenvalues_eigenvectors.html` | Lưới, vòng tròn đơn vị, vectơ riêng, hoạt hình, bộ mẫu (có trị riêng phức) | 09-01, 09-03, 09-05, 10-02 | Anh |
| `linear-algebra/svd_visualization.html` | Vòng tròn thành elip, vectơ kỳ dị, lưới biến dạng, xấp xỉ hạng thấp | 11-01, 11-02, 11-03 | Anh |
| `linear-algebra/strassen_algorithm_illustration.html` | Thuật toán Strassen từng bước, cây đệ quy, so sánh hiệu năng | 03-06 | Việt |
| `linear-algebra/cannon_algorithm_illustration.html` | Thuật toán Cannon cho nhân ma trận song song | 03-06 | Việt |
| `linear-algebra/tensors_comprehensive.html` | Tensor, ký hiệu Einstein, ví dụ học sâu | 14-05 | Việt |
| `optimization/least_squares_problems.html` | Bình phương tối thiểu | 08-02, 08-03 | Việt |
| `machine-learning/linear_regression_demo.html` | Hồi quy tuyến tính, đường thẳng khớp nhất, ridge | 08-03, 08-05, 14-02 | Việt |
| `machine-learning/neural_network_illustration.html` | Mạng nơ-ron | 14-03 | Việt |
| `complex-analysis/complex_numbers_fundamentals.html` | Mặt phẳng phức | 00-02 | cần kiểm tra |
| `calculus/level_curves.html` | Đường mức và cảnh quan hàm mất mát | 10-03, 10-04 | Việt |

**Chưa có trang nào** cho: khử Gauss từng bước, tổ hợp tuyến tính và span, không gian cột/hạt nhân, hình chiếu và Gram–Schmidt, dạng toàn phương, PCA, luỹ thừa ma trận, Markov và PageRank, toạ độ thuần nhất. Những Minh hoạ này xây mới theo skill `course-explainer` (Svelte 5 + D3).

**Việc cần làm trước khi nhúng các trang có sẵn**

- Sao chép tệp vào `interactives/chapterCC/` rồi nhúng bằng `interactive-frame.html`. Tệp gốc nạp `../js/site-nav-data.js` và `../js/site-nav.js` của kho `interactive_math`; bỏ hai dòng này trong bản sao.
- `eigenvalues_eigenvectors.html`, `matrix_illustration.html`, `svd_visualization.html` còn nạp `polyfill.io`. Tên miền này đã bị lợi dụng để chèn mã độc từ năm 2024, nên bỏ dòng này (MathJax 3 không cần). Tất cả các trang còn nạp MathJax từ CDN jsDelivr.
- Sáu trang trong `linear-algebra/` chủ yếu bằng tiếng Anh. Cần Việt hoá nhãn nút, tiêu đề và đổi nhãn hiển thị thành "Minh hoạ: ..." (tên tệp có thể giữ nguyên).
- Mở thẳng thẻ "Interactive" khi nhúng, vì phần lý thuyết bằng tiếng Anh trùng với bài giảng.
- Chạy thử từng trang trong khung nhúng ở bề rộng khoảng 390 px và 1280 px, và đối chiếu kết quả với NumPy (nhất là trị riêng phức và SVD của ma trận suy biến).

## 7. Danh sách reel (26 reel)

Làm theo quy trình của các khoá khác: phát hành bản im lặng trước, lời dẫn tiếng Việt và mốc thời gian lưu trong `vo_scripts_<tên>.py`, thu giọng sau. Phong cách bút phát sáng (`fx_glow.py`: chấm sáng, vệt sao chổi, chớp đồng bộ) trên nền tối; cảnh 3D (không gian cột, hình chiếu, hạt nhân, khối lập phương) dùng kiểu hộp góc với bóng chiếu trực giao và camera quay như khoá Tô-pô (`fx3d.py`). Chỉ render trên máy Mac của giảng viên.

| Mã reel | Chương | Nội dung |
|---|---|---|
| `complex-rotation` | 00 | Nhân số phức là quay và co giãn mặt phẳng |
| `linear-combination-span` | 01 | Tổ hợp tuyến tính phủ kín mặt phẳng |
| `dot-product-shadow` | 01 | Tích vô hướng là cái bóng |
| `row-column-picture` | 02 | Một hệ phương trình, hai cách nhìn |
| `pivot-rounding` | 02 | Phần tử chốt nhỏ làm mất độ chính xác |
| `composition-grid` | 03 | Nhân ma trận là hợp các phép biến đổi |
| `inverse-rewind` | 03 | Nghịch đảo là chạy phim ngược |
| `determinant-area` | 04 | Định thức là hệ số co giãn diện tích |
| `change-of-basis` | 05 | Một điểm, hai bộ toạ độ |
| `column-space-3d` | 05 | Không gian cột của ma trận $3 \times 3$ hạng 2 |
| `basis-images-columns` | 06 | Ảnh của cơ sở cho ta các cột |
| `rank-nullity-3d` | 06 | Ép khối xuống mặt phẳng: định lý hạng – số khuyết |
| `projection-3d` | 07 | Hình chiếu là điểm gần nhất |
| `gram-schmidt-steps` | 07 | Gram–Schmidt từng bước |
| `least-squares-two-views` | 08 | Bình phương tối thiểu: đường thẳng và hình chiếu |
| `eigen-directions` | 09 | Hướng nào không bị xoay? |
| `fibonacci-power` | 09 | Lũy thừa ma trận và tỷ lệ vàng |
| `quadratic-form-ellipse` | 10 | Elip, hyperbol và hướng chính của dạng toàn phương |
| `svd-three-steps` | 11 | SVD: từ hình tròn đến elip trong ba bước |
| `pca-rotating-axis` | 11 | PCA: hướng có phương sai lớn nhất |
| `homogeneous-lift` | 12 | Tịnh tiến trở thành tuyến tính khi thêm một chiều |
| `perspective-cube` | 12 | Camera lỗ kim nhìn khối lập phương |
| `markov-stationary` | 13 | Chuỗi Markov hội tụ về phân phối dừng |
| `pagerank-bubbles` | 13 | PageRank: hạng của trang web |
| `cosine-embedding` | 14 | Độ tương tự cosin giữa các vectơ biểu diễn |
| `layer-warps-grid` | 14 | Một lớp mạng nơ-ron uốn lưới như thế nào |

## 8. Liên kết sang các khoá khác của giảng viên

| Khoá | Chỗ liên quan trong Đại số tuyến tính | Gợi ý liên kết |
|---|---|---|
| Tối ưu (`Optimization`, baseurl `/optimization-for-data-science-iuh-2025`) | Chương 07–08 (hình chiếu, bình phương tối thiểu), Chương 10 (xác định dương, Rayleigh), Chương 09 (tốc độ hội tụ Gradient Descent) | Chương 00 (ôn đại số tuyến tính), Chương 02–03 (tập lồi, hàm lồi), Chương 05 (Bình phương tối thiểu, Quy hoạch tuyến tính), Chương 06 (Gradient Descent) |
| Học sâu (`deep-learning-self-learning`) | Chương 03, 09, 11, 14 | Chương 00 (toán cơ bản), 02 (cơ sở mạng nơ-ron), 03, 05, 07, 12, 13, 17, 22 |
| Xác suất và Thống kê (`probability-and-statistics-self-learning`) | Chương 08, 10, 11, 13 | Chương 03 (Xác suất), 04 (Phân phối), 07 (Hồi quy) |
| Giải tích (`calculus-self-learning`, kế hoạch đang được dựng riêng) | Chương 01, 03, 04, 06, 10, 12 | Gradient, Jacobi, Hessian, Taylor nhiều biến, đổi biến tích phân bội; chốt mã bài sau khi kế hoạch Giải tích xong |
| Phương trình vi phân (`differential-equation-self-learning`) | Chương 02, 09 (bài 7) | Chương Hệ phương trình vi phân |

Các số chương ở cột cuối lấy theo tên chương hiện có, chưa mở từng bài. Khi viết bài tương ứng cần mở bài đích, kiểm tra nội dung rồi mới dẫn link (đường dẫn dạng `{{ site.baseurl }}/...` chỉ dùng cho cùng kho; sang kho khác dùng URL đầy đủ).

## 9. Thứ tự xây dựng đề xuất

Mỗi bài đi theo một vòng: (1) bài tiếng Việt, (2) Minh hoạ, (3) bài tập có đáp số đã kiểm chứng, (4) bản tiếng Anh, (5) reel im lặng, (6) lời dẫn sau.

- **Đợt 0 (xong).** Khung Jekyll song ngữ, cấu hình, trang chương, quy ước, thư mục `manim/reels` với `fx_glow.py`.
- **Đợt 1. Chương 01, 02, 03** (vectơ, hệ phương trình, ma trận). Nhúng ngay các Minh hoạ có sẵn (vector_illustration, matrix_illustration, matrix_transformations) và xây hai Minh hoạ mới: tổ hợp tuyến tính, khử Gauss từng bước. Reel: `linear-combination-span`, `row-column-picture`, `composition-grid`, `inverse-rewind`.
- **Đợt 2. Chương 04, 05, 06** (định thức, không gian vectơ, ánh xạ tuyến tính). Reel: `determinant-area`, `change-of-basis`, `basis-images-columns`, `column-space-3d`, `rank-nullity-3d`. Cảnh 3D cần `fx3d.py` từ khoá Tô-pô.
- **Đợt 3. Chương 07, 08** (trực giao, bình phương tối thiểu). Reel: `projection-3d`, `gram-schmidt-steps`, `least-squares-two-views`. Dùng lại hai Minh hoạ tiếng Việt sẵn có cho Chương 08.
- **Đợt 4. Chương 09, 10** (trị riêng, ma trận đối xứng). Reel: `eigen-directions`, `fibonacci-power`, `quadratic-form-ellipse`. Dùng lại `eigenvalues_eigenvectors.html` sau khi Việt hoá.
- **Đợt 5. Chương 11, 14** (SVD, PCA, học máy). Reel: `svd-three-steps`, `pca-rotating-axis`, `cosine-embedding`, `layer-warps-grid`.
- **Đợt 6. Chương 12, 13, 00** và các bài tùy chọn. Reel: `homogeneous-lift`, `perspective-cube`, `markov-stationary`, `pagerank-bubbles`, `complex-rotation`; reel còn lại (`pivot-rounding`, ...) làm khi có thời gian.
- Trong mỗi đợt, đẩy từng chương lên ngay khi xong (không gom). Reel đẩy ngay sau khi xem lại khung hình; lời dẫn làm theo lịch riêng của quy trình lồng tiếng.

## 10. Câu hỏi cần giảng viên xác nhận

- Thứ tự các chương có khớp với đề cương môn Đại số tuyến tính đang dạy tại IUH không (ví dụ ma trận và định thức trước hay sau hệ phương trình)?
- Có giữ Chương 00 (ôn tập, công cụ) và các bài tùy chọn (8 bài) không, hay cắt bớt để khoá gọn hơn?
- Phần Minh hoạ xây mới dùng bộ Svelte 5 + D3 của khoá Toán rời rạc (`explainers/`) hay viết HTML đơn như các trang `interactive_math`?
- Liên kết sang khoá Giải tích: đợi kế hoạch của `calculus-self-learning` rồi chốt mã bài.

## 11. Tài liệu tham khảo

- Gilbert Strang, *Introduction to Linear Algebra*, 5th ed.
- David C. Lay et al., *Linear Algebra and Its Applications*.
- Sheldon Axler, *Linear Algebra Done Right*.
- Stephen Boyd, Lieven Vandenberghe, *Introduction to Applied Linear Algebra*.
- Lloyd N. Trefethen, David Bau III, *Numerical Linear Algebra*.
- Grant Sanderson (3Blue1Brown), *Essence of linear algebra*.
