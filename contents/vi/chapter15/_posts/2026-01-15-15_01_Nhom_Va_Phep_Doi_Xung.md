---
layout: post
title: "Nhóm và phép đối xứng"
chapter: '15'
order: 1
lang: vi
categories:
- chapter15
lesson_type: optional
excerpt: "Từ các phép tịnh tiến trên trục số và phép quay/phản xạ của hình vuông đến tiên đề nhóm, nhóm con và các nhóm ma trận GL_n, SL_n, O(n), SO(n)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- kiểm tra một tập hợp kèm phép toán hai ngôi có tạo thành **nhóm** hay không thông qua 4 tiên đề;
- phân biệt nhóm giao hoán (abelian) và không giao hoán thông qua ví dụ tịnh tiến trên trục số và đối xứng của đa giác;
- nhận diện và chứng minh các nhóm ma trận quen thuộc ($GL_n(\mathbb{R})$, $SL_n(\mathbb{R})$, $O(n)$, $SO(n)$) là nhóm và nhóm con;
- tính cấp của phần tử và cấp của các nhóm hữu hạn nhỏ như $\mathbb{Z}/n\mathbb{Z}$ và $D_4$.

</div>

## 1. Bài toán mở đầu

Trên trục số nguyên $\mathbb{Z}$, xét các phép dời hình $T_k(x) = x + k$ (tịnh tiến sang phải $k$ đơn vị). Nếu thực hiện $T_1$ (tịnh tiến $+1$) rồi $T_2$ (tịnh tiến $+2$), ta thu được $T_3$ (tịnh tiến $+3$). Ta luôn có phép không làm gì $T_0$ và phép đi ngược lại $T_{-k}$.

Bây giờ, xét các phép đối xứng của một hình vuông (gồm 4 phép quay $0^\circ, 90^\circ, 180^\circ, 270^\circ$ và 4 phép phản xạ). Nếu thực hiện một phép quay $90^\circ$ ($r$) rồi một phép phản xạ qua trục đứng ($s$), kết quả có giống với làm $s$ trước rồi $r$ sau không?

**Câu hỏi:** Hai hệ thống biến đổi rất khác nhau này — tịnh tiến trên trục số và đối xứng của hình vuông — cùng chia sẻ cấu trúc toán học cốt lõi nào?

## 2. Trực giác và Khám phá

Đại số tuyến tính nghiên cứu không gian vector và ma trận; **Lý thuyết nhóm** nghiên cứu **cấu trúc của các phép đối xứng** — cách các biến đổi khả nghịch liên hệ và hợp thành với nhau.

Trên trục số, thứ tự tịnh tiến không quan trọng: $(x + 1) + 2 = (x + 2) + 1$, nên $T_1 \circ T_2 = T_2 \circ T_1$. Ngược lại, trong hình học phẳng hoặc trong nhân ma trận, **thứ tự rất quan trọng**: đối với hình vuông, $r \circ s \ne s \circ r$. Dù vậy, cả hai hệ thống đều có chung bốn tính chất vàng: **đóng**, **kết hợp**, **phần tử đơn vị** và **phần tử nghịch đảo**.

Mọi ma trận khả nghịch $n \times n$ đều là một phép đối xứng tuyến tính của $\mathbb{R}^n$: nó biến không gian thành chính nó mà không làm mất thông tin. Vì thế, nhóm ma trận là cầu nối tự nhiên nhất giữa Đại số tuyến tính và Đại số trừu tượng.

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Nhóm).** Một **nhóm** là cặp $(G, \cdot)$ gồm tập hợp khác rỗng $G$ và phép toán hai ngôi $\cdot : G \times G \to G$ thỏa mãn:

1. **Tính kết hợp:** $(a \cdot b) \cdot c = a \cdot (b \cdot c)$ với mọi $a, b, c \in G$.
2. **Phần tử đơn vị:** tồn tại $e \in G$ sao cho $e \cdot a = a \cdot e = a$ với mọi $a \in G$.
3. **Phần tử nghịch đảo:** với mỗi $a \in G$, tồn tại $a^{-1} \in G$ sao cho $a \cdot a^{-1} = a^{-1} \cdot a = e$.

Nếu thêm $a \cdot b = b \cdot a$ với mọi $a, b \in G$, ta gọi $G$ là **nhóm giao hoán** (hay **nhóm Abel**). Số phần tử $\lvert G \rvert$ được gọi là **cấp** (order) của nhóm $G$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Nhóm con).** Một tập con khác rỗng $H \subseteq G$ được gọi là **nhóm con** của $G$ (ký hiệu $H \le G$) nếu $H$ tự tạo thành một nhóm với phép toán cảm sinh từ $G$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tiêu chuẩn nhóm con).** Tập con khác rỗng $H \subseteq G$ là nhóm con của $G$ khi và chỉ khi với mọi $a, b \in H$, ta có $a \cdot b^{-1} \in H$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $H \le G$ thì $b^{-1} \in H$ nên $a \cdot b^{-1} \in H$ do tính đóng. Ngược lại, giả sử $H \ne \emptyset$ và đóng với $a b^{-1}$. Chọn $x \in H$, ta có $e = x x^{-1} \in H$. Với mọi $b \in H$, ta có $b^{-1} = e b^{-1} \in H$. Cuối cùng, với mọi $a, b \in H$, ta có $b^{-1} \in H$ nên $ab = a(b^{-1})^{-1} \in H$. Tính kết hợp kế thừa trực tiếp từ $G$.
</div>

<div class="textbook-statement" markdown="1">
**Ghi nhớ (Các nhóm ma trận quan trọng).** Với $n \ge 1$:

- **Nhóm tuyến tính tổng quát** $GL_n(\mathbb{R}) = \{ A \in M_n(\mathbb{R}) : \det A \ne 0 \}$ dưới phép nhân ma trận.
- **Nhóm tuyến tính đặc biệt** $SL_n(\mathbb{R}) = \{ A \in GL_n(\mathbb{R}) : \det A = 1 \} \le GL_n(\mathbb{R})$.
- **Nhóm trực giao** $O(n) = \{ Q \in GL_n(\mathbb{R}) : Q^T Q = I_n \} \le GL_n(\mathbb{R})$ (các phép bảo toàn độ dài và góc).
- **Nhóm trực giao đặc biệt** $SO(n) = \{ Q \in O(n) : \det Q = 1 \} \le O(n)$ (các phép quay thuần túy).
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Nhóm tịnh tiến trên trục số).** Tập $T = \{ T_k : k \in \mathbb{Z} \}$ với $T_k(x) = x + k$ dưới phép hợp thành là một nhóm giao hoán vô hạn, vì $T_m \circ T_k = T_{m+k}$, đơn vị là $T_0$, nghịch đảo là $T_{-k}$. Nếu chỉ giữ các phép tịnh tiến chẵn $\{ T_{2k} : k \in \mathbb{Z} \}$, ta thu được một nhóm con thực sự.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Nhóm nhị diện $D_4$ — đối xứng hình vuông).** Đặt $r$ là phép quay ngược chiều kim đồng hồ $90^\circ$ và $s$ là phép phản xạ qua trục đứng. Trong tọa độ, chúng chính là hai ma trận thuộc $O(2)$:

$$R = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \qquad S = \begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}.$$

Kiểm tra bằng nhân ma trận:

$$RS = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix}, \qquad SR = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}.$$

Ta thấy $RS \ne SR$ (nhóm $D_4$ không giao hoán), $R^4 = S^2 = I_2$ và $SR = R^{-1}S = R^3 S$. Nhóm có $\lvert D_4 \rvert = 8$ phần tử: $\{ I, R, R^2, R^3, S, RS, R^2S, R^3S \}$.
</div>

## 5. Ứng dụng

- **Đồ họa máy tính và Robotics:** Tập hợp các phép quay 3D tạo thành nhóm $SO(3)$, đảm bảo mọi phép hợp quay đều là một phép quay có nghịch đảo rõ ràng.
- **Vật lý và Tinh thể học:** Các phép đối xứng giữ nguyên mạng tinh thể tạo thành nhóm điểm (con của $O(3)$), quyết định tính chất quang học và điện học của vật liệu.
- **Mật mã học:** Nhóm nhân $(\mathbb{Z}/p\mathbb{Z})^\times$ và nhóm điểm trên đường cong elliptic là nền tảng của RSA và ECC.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Trong nhóm nhị diện $D_4$ (Ví dụ 2), hãy tính $(RS)^2$ và kiểm tra xem $RS$ là phép quay hay phép phản xạ.

<details markdown="1">
<summary>Đáp án</summary>

$$RS = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix} \implies (RS)^2 = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} = I_2.$$

Ngoài ra $\det(RS) = -1$, nên $RS$ là phép phản xạ (qua đường chéo $y = -x$).
</details>

2. Tìm phần tử nghịch đảo của $3$ trong nhóm cộng $(\mathbb{Z}/7\mathbb{Z}, +)$ và trong nhóm nhân $((\mathbb{Z}/7\mathbb{Z})^\times, \cdot)$.

<details markdown="1">
<summary>Đáp án</summary>

Trong $(\mathbb{Z}/7\mathbb{Z}, +)$: nghịch đảo của $3$ là $4$ vì $3 + 4 \equiv 0 \pmod 7$.
Trong $((\mathbb{Z}/7\mathbb{Z})^\times, \cdot)$: nghịch đảo của $3$ là $5$ vì $3 \cdot 5 = 15 \equiv 1 \pmod 7$.
</details>

### Bậc 2: Hiểu khái niệm

3. Tập $M_n(\mathbb{R})$ dưới phép **nhân** ma trận có phải là nhóm không? Tại sao?

<details markdown="1">
<summary>Đáp án</summary>

Không. Dù có tính kết hợp và phần tử đơn vị $I_n$, mọi ma trận suy biến ($\det A = 0$) đều không có nghịch đảo. Ta phải loại chúng ra để được nhóm $GL_n(\mathbb{R})$.
</details>

### Bậc 3: Phân tích và Chứng minh

4. Chứng minh rằng $SL_n(\mathbb{R})$ là nhóm con của $GL_n(\mathbb{R})$ bằng Định lý 1.

<details markdown="1">
<summary>Đáp án</summary>

$SL_n(\mathbb{R})$ khác rỗng vì $I_n \in SL_n(\mathbb{R})$ ($\det I_n = 1$). Với $A, B \in SL_n(\mathbb{R})$, ta có:

$$\det(AB^{-1}) = \det(A) \cdot (\det B)^{-1} = 1 \cdot 1^{-1} = 1,$$

nên $AB^{-1} \in SL_n(\mathbb{R})$. Theo Định lý 1, $SL_n(\mathbb{R}) \le GL_n(\mathbb{R})$.
</details>

### Bậc 4: So sánh và Tư duy phản biện

5. Phép phản xạ $S \in O(2)$ tạo ra nhóm con $\{I_2, S\}$. Tập các phép phản xạ trong $D_4$ (gồm $\{S, RS, R^2S, R^3S\}$) có tạo thành nhóm con không?

<details markdown="1">
<summary>Đáp án</summary>

Không. Tập này không chứa phần tử đơn vị $I_2$, và tích của hai phép phản xạ là một phép quay (ví dụ $S(RS) = R^3$), không còn là phép phản xạ nữa.
</details>

### Bậc 5: Khám phá mở rộng

6. Hãy mô tả nhóm đối xứng của một tam giác đều ($D_3$) và một hình lập phương. Nhóm quay của hình lập phương có bao nhiêu phần tử? Có thể biểu diễn chúng bằng các ma trận hoán vị có dấu trong $SO(3)$ không?

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Một **nhóm** $(G, \cdot)$ có 3 tiên đề (đóng sẵn trong phép toán): kết hợp, đơn vị $e$ và nghịch đảo $a^{-1}$.
- Phép tịnh tiến $T_k(x) = x + k$ trên $\mathbb{Z}$ tạo thành nhóm giao hoán; nhóm đối xứng hình vuông $D_4$ có 8 phần tử và không giao hoán.
- Trong Đại số tuyến tính, $SO(n) \le O(n) \le GL_n(\mathbb{R})$ và $SL_n(\mathbb{R}) \le GL_n(\mathbb{R})$ là các nhóm ma trận then chốt.

</div>
