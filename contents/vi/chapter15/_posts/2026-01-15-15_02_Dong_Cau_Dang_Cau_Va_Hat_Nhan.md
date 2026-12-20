---
layout: post
title: "Đồng cấu, đẳng cấu và hạt nhân"
chapter: '15'
order: 2
lang: vi
categories:
- chapter15
lesson_type: optional
excerpt: "Ánh xạ bảo toàn cấu trúc nhóm, song song trực tiếp với ánh xạ tuyến tính: hạt nhân, ảnh, đẳng cấu và ví dụ kinh điển det: GL_n(ℝ) → ℝˣ."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- kiểm tra một ánh xạ giữa hai nhóm có phải là **đồng cấu** (homomorphism) hoặc **đẳng cấu** (isomorphism) không;
- tính **hạt nhân** $\ker \varphi$ và **ảnh** $\operatorname{im} \varphi$, chứng minh chúng là các nhóm con;
- nhận ra sự song song giữa đồng cấu nhóm với ánh xạ tuyến tính trong Chương 6;
- dùng tính chất $\det(AB) = \det(A)\det(B)$ và phép quay $SO(2) \cong S^1$ như các ví dụ mẫu mực.

</div>

## 1. Bài toán mở đầu

Ở Bài 15.1, ta thấy nhóm các phép tịnh tiến trên trục số nguyên $T = \{ T_k : k \in \mathbb{Z} \}$ dưới phép hợp thành hành xử y hệt nhóm cộng số nguyên $(\mathbb{Z}, +)$. Tương tự, mọi ma trận quay 2D

$$R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix} \in SO(2)$$

khi nhân với nhau lại chỉ cộng các góc quay: $R(\theta_1)R(\theta_2) = R(\theta_1 + \theta_2)$.

**Câu hỏi:** Khi nào hai nhóm dù khoác lên mình hai bộ ký hiệu khác nhau (ma trận, góc quay, số thực, phép dời hình) vẫn có cùng một **cấu trúc đại số**?

## 2. Trực giác và Khám phá

Trong Đại số tuyến tính, một **ánh xạ tuyến tính** $T: V \to W$ bảo toàn phép cộng và nhân vô hướng: $T(u + v) = T(u) + T(v)$. Sang Lý thuyết nhóm, ta chỉ còn một phép toán nên điều kiện bảo toàn cấu trúc còn gọn hơn: $\varphi(ab) = \varphi(a)\varphi(b)$.

Ý tưởng không đổi:

- Nếu hai nhóm có một đồng cấu **song ánh** (đẳng cấu), chúng là hai "bản sao" của cùng một cấu trúc.
- Nếu đồng cấu **không** đơn ánh, phần bị "nén" về phần tử đơn vị chính là **hạt nhân** $\ker \varphi$ — hoàn toàn tương tự $\ker T$ (không gian nghiệm của $Tx = 0$).

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đồng cấu và đẳng cấu).** Cho hai nhóm $(G, \cdot)$ và $(H, \ast)$. Ánh xạ $\varphi : G \to H$ là một **đồng cấu nhóm** nếu

$$\varphi(a \cdot b) = \varphi(a) \ast \varphi(b) \qquad \forall a, b \in G.$$

Nếu $\varphi$ là song ánh, ta gọi $\varphi$ là **đẳng cấu** và viết $G \cong H$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Hạt nhân và ảnh).** Với đồng cấu $\varphi : G \to H$:

$$\ker \varphi = \{ g \in G : \varphi(g) = e_H \}, \qquad \operatorname{im} \varphi = \{ \varphi(g) : g \in G \}.$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tính chất cơ bản).** Nếu $\varphi : G \to H$ là đồng cấu nhóm thì:

1. $\varphi(e_G) = e_H$ và $\varphi(g^{-1}) = \varphi(g)^{-1}$ với mọi $g \in G$.
2. $\ker \varphi \le G$ và $\operatorname{im} \varphi \le H$.
3. $\varphi$ đơn ánh khi và chỉ khi $\ker \varphi = \{ e_G \}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) Ta có $\varphi(e_G) = \varphi(e_G e_G) = \varphi(e_G)\varphi(e_G)$; nhân nghịch đảo của $\varphi(e_G)$ được $e_H = \varphi(e_G)$. Tương tự, $\varphi(g)\varphi(g^{-1}) = \varphi(gg^{-1}) = \varphi(e_G) = e_H$, suy ra $\varphi(g^{-1}) = \varphi(g)^{-1}$.

(2) Nếu $a, b \in \ker \varphi$, thì $\varphi(ab^{-1}) = \varphi(a)\varphi(b)^{-1} = e_H e_H^{-1} = e_H$, nên $ab^{-1} \in \ker \varphi$. Chứng minh tương tự cho $\operatorname{im} \varphi$.

(3) Nếu $\varphi$ đơn ánh thì $\varphi(g) = e_H = \varphi(e_G)$ kéo theo $g = e_G$. Ngược lại, nếu $\ker \varphi = \{e_G\}$ và $\varphi(a) = \varphi(b)$, thì $\varphi(ab^{-1}) = e_H$, nên $ab^{-1} = e_G$, tức $a = b$.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Định thức là đồng cấu nhóm).** Xét $\det : GL_n(\mathbb{R}) \to (\mathbb{R}^\times, \cdot)$. Vì $\det(AB) = \det(A)\det(B)$, đây là một đồng cấu nhóm toàn ánh. Hạt nhân của nó chính là nhóm tuyến tính đặc biệt:

$$\ker(\det) = \{ A \in GL_n(\mathbb{R}) : \det A = 1 \} = SL_n(\mathbb{R}).$$

Tương tự, thu hẹp về nhóm trực giao $\det : O(n) \to \{+1, -1\}$ có hạt nhân là nhóm quay $SO(n)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Hàm mũ và nhóm vòng tròn).** Ánh xạ $\varphi : (\mathbb{R}, +) \to SO(2)$ cho bởi

$$\varphi(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$$

là một đồng cấu toàn ánh vì $\varphi(\theta_1 + \theta_2) = \varphi(\theta_1)\varphi(\theta_2)$. Hạt nhân là

$$\ker \varphi = \{ 2\pi k : k \in \mathbb{Z} \} = 2\pi\mathbb{Z}.$$
</div>

## 5. Ứng dụng

- **Tách phép quay và phản xạ trong đồ họa 3D:** Đồng cấu $\det : O(3) \to \{+1, -1\}$ kiểm tra tức thì một phép biến đổi trực giao có bảo toàn hướng (bàn tay phải) hay không.
- **Biến đổi Fourier và tín hiệu:** Đồng cấu $t \mapsto e^{i\omega t}$ biến phép dịch thời gian (cộng) thành phép quay pha (nhân), làm nền tảng cho phân tích phổ.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Tìm $\ker \varphi$ và $\operatorname{im} \varphi$ của đồng cấu $\varphi : (\mathbb{Z}, +) \to (\mathbb{Z}/6\mathbb{Z}, +)$, $\varphi(k) = k \bmod 6$.

<details markdown="1">
<summary>Đáp án</summary>

$\ker \varphi = 6\mathbb{Z}$ (mọi bội của $6$) và $\operatorname{im} \varphi = \mathbb{Z}/6\mathbb{Z}$ (toàn ánh).
</details>

### Bậc 2: Hiểu khái niệm

2. Tại sao hàm số $\exp : (\mathbb{R}, +) \to (\mathbb{R}_{>0}, \cdot)$, $x \mapsto e^x$, là một đẳng cấu nhóm?

<details markdown="1">
<summary>Đáp án</summary>

Vì $e^{x+y} = e^x e^y$ (đồng cấu) và $\exp$ có ánh xạ ngược là $\ln : \mathbb{R}_{>0} \to \mathbb{R}$ (song ánh).
</details>

### Bậc 3: Phân tích và Chứng minh

3. Chứng minh rằng mọi đồng cấu $\varphi : G \to H$ thỏa mãn: nếu $\operatorname{im} \varphi$ có phần tử không giao hoán thì $G$ cũng không giao hoán.

<details markdown="1">
<summary>Đáp án</summary>

Phản chứng: giả sử $G$ giao hoán. Với mọi $x = \varphi(a), y = \varphi(b) \in \operatorname{im} \varphi$, ta có $xy = \varphi(a)\varphi(b) = \varphi(ab) = \varphi(ba) = \varphi(b)\varphi(a) = yx$, mâu thuẫn.
</details>

### Bậc 4: So sánh và Tư duy phản biện

4. So sánh điều kiện đơn ánh của đồng cấu nhóm ($\ker \varphi = \{e\}$) với điều kiện đơn ánh của ánh xạ tuyến tính ($\ker T = \{0\}$). Có khác nhau về bản chất không?

<details markdown="1">
<summary>Đáp án</summary>

Không. Mọi không gian vector trước hết là một nhóm cộng giao hoán với phần tử đơn vị là $0$, nên tiêu chuẩn đơn ánh của ánh xạ tuyến tính thực chất là trường hợp riêng của Định lý 1(3).
</details>

### Bậc 5: Khám phá mở rộng

5. Hãy tìm tất cả các đồng cấu từ $(\mathbb{Z}/4\mathbb{Z}, +)$ vào $(\mathbb{Z}/6\mathbb{Z}, +)$. Có bao nhiêu đồng cấu như vậy?

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Đồng cấu nhóm $\varphi(ab) = \varphi(a)\varphi(b)$ bảo toàn cấu trúc phép toán; đẳng cấu ($G \cong H$) là đồng cấu song ánh.
- Hạt nhân $\ker \varphi$ và ảnh $\operatorname{im} \varphi$ luôn là nhóm con; $\varphi$ đơn ánh $\iff \ker \varphi = \{e_G\}$.
- Hai ví dụ cầu nối với Đại số tuyến tính là $\det: GL_n(\mathbb{R}) \to \mathbb{R}^\times$ ($\ker = SL_n$) và $\theta \mapsto R(\theta) \in SO(2)$ ($\ker = 2\pi\mathbb{Z}$).

</div>
