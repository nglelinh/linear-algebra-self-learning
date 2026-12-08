---
layout: post
title: "Làm việc với ma trận trên máy tính"
chapter: '00'
order: 3
lang: vi
categories:
- chapter00
lesson_type: optional
excerpt: "Dùng NumPy và SymPy để kiểm tra kết quả tính tay; phân biệt tính chính xác với tính xấp xỉ."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tạo vectơ, ma trận và thực hiện các phép toán cơ bản bằng NumPy và SymPy;
- dùng SymPy để kiểm tra một kết quả tính tay (khử Gauss, nghịch đảo, định thức) bằng phân số chính xác;
- giải thích vì sao `0.1 + 0.2 == 0.3` trả về `False` và cách so sánh số thực dấu phẩy động cho đúng.

</div>

## Ví dụ mở đầu

Mở Python và gõ:

```python
>>> 0.1 + 0.2 == 0.3
False
>>> 0.1 + 0.2
0.30000000000000004
```

Máy tính không sai: nó lưu số thực ở hệ nhị phân với 53 bit, và $0.1$ không biểu diễn được chính xác trong hệ nhị phân, giống như $1/3$ không viết được chính xác bằng số thập phân hữu hạn. Khi tính với ma trận, các sai số nhỏ này có thể cộng dồn. Bài này giới thiệu hai công cụ: NumPy (tính nhanh, xấp xỉ) và SymPy (tính chậm hơn, chính xác), và khi nào dùng công cụ nào.

## Cài đặt

Cả hai thư viện cài bằng `pip`:

```bash
python3 -m venv la-venv
source la-venv/bin/activate
pip install numpy sympy
```

Có thể dùng Jupyter hoặc Google Colab (đã có sẵn cả hai thư viện) nếu không muốn cài đặt.

## NumPy: tính xấp xỉ, nhanh

```python
import numpy as np

A = np.array([[2, 1], [1, 3]])
b = np.array([3, 5])

A @ b               # tích ma trận với vectơ: array([11, 18])
A.T                 # ma trận chuyển vị
np.linalg.det(A)    # định thức: 5.000000000000001
np.linalg.inv(A)    # nghịch đảo (số thực)
np.linalg.solve(A, b)   # nghiệm của Ax = b: array([0.8, 1.4])
```

Chú ý: phép nhân ma trận là `@`, còn `*` nhân *từng phần tử*. Định thức ra `5.000000000000001` chứ không phải `5`: NumPy tính bằng phân tích LU với số thực dấu phẩy động (Chương 03).

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Số dấu phẩy động).** Một *số dấu phẩy động* độ chính xác kép (kiểu `float64`) có dạng $\pm m \cdot 2^e$ với $m$ có 53 bit nhị phân. Sai số tương đối khi làm tròn một số thực về `float64` không vượt quá $\varepsilon = 2^{-53} \approx 1{,}1 \times 10^{-16}$, gọi là *đơn vị làm tròn*.
</div>

Hệ quả thực hành: **không so sánh hai số thực bằng `==`**. Thay vào đó, kiểm tra hiệu đủ nhỏ:

```python
np.isclose(0.1 + 0.2, 0.3)          # True
np.allclose(A @ np.linalg.inv(A), np.eye(2))   # True
```

## SymPy: tính chính xác, bằng ký hiệu

```python
from sympy import Matrix, Rational, symbols

A = Matrix([[2, 1], [1, 3]])
A.det()         # 5
A.inv()         # Matrix([[3/5, -1/5], [-1/5, 2/5]])
A.rref()        # (Matrix([[1, 0], [0, 1]]), (0, 1))
A.nullspace()   # [] (hạt nhân chỉ có vectơ 0)

Rational(1, 10) + Rational(2, 10) == Rational(3, 10)   # True
```

SymPy lưu số hữu tỉ dưới dạng phân số, nên khử Gauss cho kết quả đúng tuyệt đối. Nó còn tính với biến:

```python
t = symbols('t')
M = Matrix([[1, t], [t, 1]])
M.det()         # 1 - t**2
```

Từ đó ta biết ngay $M$ suy biến đúng khi $t = \pm 1$.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (kiểm tra bài khử Gauss).** Giả sử bằng tay ta đưa ma trận

$$
B = \begin{bmatrix} 1 & 2 & 0 & 1 \\ 2 & 4 & 1 & 3 \\ 3 & 6 & 1 & 4 \end{bmatrix}
$$

về dạng bậc thang rút gọn và được hai cột trụ là cột 1 và cột 3. Kiểm tra bằng SymPy:

```python
B = Matrix([[1, 2, 0, 1], [2, 4, 1, 3], [3, 6, 1, 4]])
R, pivots = B.rref()
# R = Matrix([[1, 2, 0, 1], [0, 0, 1, 1], [0, 0, 0, 0]]), pivots = (0, 2)
```

SymPy đánh số cột từ $0$, nên `(0, 2)` là cột 1 và cột 3. Hạng bằng 2, khớp với tính tay.
</div>

## Khi nào dùng công cụ nào

### Video ngắn: NumPy vs SymPy — Tốc độ, sai số dấu phẩy động & ma trận Hilbert

{% include reel.html src="la-0003-numpy-vs-sympy.mp4" caption="Video dài 3 phút 04 giây: So sánh NumPy và SymPy, quan sát số điều kiện ma trận Hilbert làm mất chữ số chính xác float64, quy tắc dùng solve() thay inv(), tránh lỗi '*' vs '@' và câu hỏi tự kiểm (có nhạc nền nhẹ)." %}

- **SymPy** cho ma trận nhỏ có hệ số nguyên hoặc phân số, khi cần kết quả chính xác: kiểm tra bài tập, tìm cơ sở của hạt nhân, tính định thức có tham số.
- **NumPy** cho ma trận lớn hoặc dữ liệu đo đạc (vốn đã có sai số): bình phương tối thiểu (Chương 08), trị riêng của ma trận lớn (Chương 09), SVD và PCA (Chương 11).

Một hiện tượng cần biết: với số thực dấu phẩy động, "hạng" không còn rõ ràng. Một ma trận về lý thuyết suy biến có thể cho định thức $10^{-17}$ thay vì $0$. Cách xử lý đúng là dùng các giá trị kỳ dị (Chương 11) và một ngưỡng sai số, như `np.linalg.matrix_rank` làm.

## Ứng dụng: kiểm tra bài làm của chính mình

Mỗi bài tập trong khoá đều có thể kiểm tra bằng vài dòng SymPy. Thói quen tốt: giải bằng tay trước, rồi dùng máy để kiểm tra; nếu khác nhau, tìm bước sai thay vì chép kết quả máy. Với NumPy, kiểm tra một nghiệm $x$ của $Ax = b$ bằng cách tính `np.allclose(A @ x, b)`.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter00/may_tinh_ma_tran.html" title="Minh hoạ: chạy NumPy và SymPy ngay trên trình duyệt" description="Sửa và chạy mã Python để so sánh kết quả xấp xỉ của NumPy với kết quả chính xác của SymPy." height="760px" %}

## Bài tập

**Bài tập 1 (lập trình).** So sánh `0.1 + 0.2 == 0.3` trong NumPy (`np.float64(0.1) + np.float64(0.2) == np.float64(0.3)`) với `Rational(1,10) + Rational(2,10) == Rational(3,10)` trong SymPy. Giải thích kết quả.

<details>
<summary>Đáp án</summary>

NumPy cho `False` vì $0.1$, $0.2$, $0.3$ đều bị làm tròn khi lưu ở hệ nhị phân, và tổng sau làm tròn khác $0.3$ sau làm tròn ở bit cuối. SymPy cho `True` vì nó lưu các phân số $1/10$, $2/10$, $3/10$ chính xác.

</details>

**Bài tập 2 (lập trình).** Dùng SymPy tính nghịch đảo của $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ và kiểm tra bằng tay.

<details>
<summary>Đáp án</summary>

`Matrix([[1, 2], [3, 4]]).inv()` cho $\begin{bmatrix} -2 & 1 \\ 3/2 & -1/2 \end{bmatrix}$. Theo công thức $\frac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$ với $ad - bc = -2$, kết quả khớp.

</details>

**Bài tập 3 (lập trình).** Ma trận Hilbert $H_n$ có phần tử $1/(i + j - 1)$. Với $n = 12$, tính `np.linalg.inv(H) @ H` bằng NumPy và so với ma trận đơn vị. Làm lại bằng SymPy (`sympy.hilbert(12)`). Nhận xét.

<details>
<summary>Đáp án</summary>

Với NumPy, kết quả khác ma trận đơn vị rõ rệt (sai số có thể cỡ $10^{-2}$ trở lên) vì $H_{12}$ có số điều kiện cỡ $10^{16}$ (Chương 11): sai số làm tròn bị khuếch đại khoảng $10^{16}$ lần. SymPy tính bằng phân số và cho đúng ma trận đơn vị.

</details>

**Bài tập 4.** Dùng SymPy tìm các giá trị $t$ để $\begin{bmatrix} 1 & 1 & 1 \\ 1 & t & 1 \\ 1 & 1 & t \end{bmatrix}$ suy biến.

<details>
<summary>Đáp án</summary>

Định thức là $(t - 1)^2$, nên ma trận suy biến đúng khi $t = 1$.

</details>

## Bài tập tổng hợp Chương 0 (10 bài)

1. Cho ánh xạ $f: \mathbb{R} \to \mathbb{R}$, $f(x) = x^3$. Chứng minh $f$ là song ánh và tìm $f^{-1}$.
2. Cho $f(x) = x^2$ trên $\mathbb{R}$. Tìm $f^{-1}([1, 4])$.
3. Viết số phức $z = 1 - i\sqrt{3}$ dưới dạng lượng giác.
4. Tính $(1 + i)^{10}$ bằng công thức De Moivre.
5. Giải phương trình $z^3 = 8$ trên $\mathbb{C}$.
6. Tính tích $(2 + 3i)(4 - i)$ và môđun của nó.
7. Cho ma trận $A$ cỡ $3\times 4$ và $B$ cỡ $4\times 2$. Cỡ của $AB$ là bao nhiêu và cần bao nhiêu phép nhân vô hướng để tính?
8. Trong Python/NumPy, nếu `A` cỡ $(100, 50)$ và `x` cỡ $(50,)`, nêu cỡ của `A @ x` và `x.T @ A.T`.
9. Tại sao cộng hai số thực dấu phẩy động $(10^{16} + 1) - 10^{16}$ trên máy tính cho kết quả $0$?
10. Kiểm tra tính chất phân phối của phép nhân số phức trên $z_1 = 1+i$, $z_2 = 2$, $z_3 = -i$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Chương 0)</summary>

1. Hàm tăng ngặt và liên tục từ $-\infty$ đến $+\infty$; $f^{-1}(y) = \sqrt[3]{y}$.
2. $[-2, -1] \cup [1, 2]$.
3. $2\left(\cos\left(-\tfrac{\pi}{3}\right) + i\sin\left(-\tfrac{\pi}{3}\right)\right)$.
4. $(\sqrt{2})^{10} e^{i 10\pi/4} = 32 i$.
5. $z_k = 2 e^{i 2k\pi/3}$ với $k = 0, 1, 2$ ($2, -1 \pm i\sqrt{3}$).
6. $11 + 10i$; môđun $\sqrt{13}\cdot\sqrt{17} = \sqrt{221}$.
7. Cỡ $3\times 2$; cần $3\cdot 2\cdot 4 = 24$ phép nhân.
8. Cả hai đều có cỡ `(100,)`.
9. Do độ chính xác $53$ bit của chuẩn IEEE-754 ($\approx 16$ chữ số thập phân) làm tròn mất số $1$.
10. $z_1(z_2 + z_3) = (1+i)(2-i) = 3+i = 2(1+i) + (1+i)(-i)$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- NumPy tính nhanh với số thực dấu phẩy động (`float64`, sai số tương đối khoảng $10^{-16}$); dùng `@` để nhân ma trận và `np.isclose`/`np.allclose` để so sánh.
- SymPy tính chính xác với phân số và biến: `Matrix`, `rref`, `inv`, `det`, `nullspace`.
- Giải tay trước, kiểm tra bằng máy sau; ma trận nhỏ dùng SymPy, dữ liệu lớn dùng NumPy.
</div>
