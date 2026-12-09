"""Reel LA 03-05 (>= 3 min): Chuyển vị, ma trận đối xứng, phản đối xứng & ma trận khối."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import act_banner, step_cards, clear_except

# Verified math block
A = np.array([[1, 4], [2, 3]], dtype=float)
S = 0.5 * (A + A.T)
K = 0.5 * (A - A.T)
assert np.allclose(S, [[1, 3], [3, 3]])
assert np.allclose(K, [[0, 1], [-1, 0]])
assert np.allclose(S + K, A)

A11 = np.array([[1, 2], [3, 4]])
C_blk = np.array([[1, 1], [2, 0]])
assert (A11 + C_blk).tolist() == [[2, 3], [5, 4]]


def make_mat(rows, col=CYAN, cell_w=0.82, cell_h=0.68, font_size=26):
    R, C = len(rows), len(rows[0])
    w = C * cell_w + 0.36
    h = R * cell_h + 0.30
    box = RoundedRectangle(
        width=w, height=h, corner_radius=0.16,
        color=col, fill_color="#0a161f", fill_opacity=0.92, stroke_width=2.2
    )
    g = VGroup(box)
    cells = []
    for r in range(R):
        rc = []
        for c in range(C):
            x = (c - (C - 1) / 2.0) * cell_w
            y = ((R - 1) / 2.0 - r) * cell_h
            t = Text(str(rows[r][c]), font=SANS, font_size=font_size, color=WHITE).move_to([x, y, 0])
            g.add(t)
            rc.append(t)
        cells.append(rc)
    return g, cells


class TransposeSymmetricBlock(Scene):
    def construct(self):
        stars = make_starfield(85, seed=305)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · CẤU TRÚC MA TRẬN", color=GOLD, size=22, y=6.75, w=8.0)
        title = gradient_serif("Chuyển Vị, Đối Xứng\n& Ma Trận Khối", size=46, colors=(CYAN, LAVENDER, PINK), y=5.45)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.5)

        # ACT 1 (~37s)
        act_banner(self, 1, "Ba Cấu Trúc Ma Trận Đặc Biệt", "Lật qua đường chéo chính & chia nhỏ ma trận thành khối", color=GOLD, hold=5.0)
        step_cards(self, "Nhận diện nhanh từ phép chuyển vị Aᵀ", [
            ("1. Ma trận đối xứng: Sᵀ = S", "Đối xứng qua đường chéo chính (sᵢⱼ = sⱼᵢ).\nMọi ma trận AᵀA trong hồi quy & PCA đều LUÔN đối xứng!", CYAN),
            ("2. Ma trận phản đối xứng: Kᵀ = −K", "Đường chéo chính bằng 0, hai bên đối xứng ngược dấu (kᵢⱼ = −kⱼᵢ).\nVới mọi vectơ x: xᵀ K x = 0 (quay vuông góc 90°)!", GOLD),
            ("3. Ma trận khối (Block Matrix)", "Cắt ma trận lớn thành các khối con và nhân y hệt phần tử thường!\nGiúp giảm số phép tính và tối ưu bộ nhớ đệm GPU/CPU.", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        # ACT 2: Motion-first diagonal mirror + split A = S + K (~46s)
        act_banner(self, 2, "Hoạt Ảnh Lật Đường Chéo & Tách A = S + K", "Mọi ma trận vuông đều tách duy nhất thành Đối xứng + Phản đối xứng!", color=CYAN, hold=4.5)

        a_grp, a_cells = make_mat([[1, 4], [2, 3]], col=CYAN, cell_w=0.95, cell_h=0.78, font_size=28)
        a_grp.move_to([-2.1, 1.85, 0])
        a_lbl = Text("A", font=SANS, font_size=24, color=CYAN).next_to(a_grp, UP, buff=0.16)

        at_grp, at_cells = make_mat([[1, 2], [4, 3]], col=PINK, cell_w=0.95, cell_h=0.78, font_size=28)
        at_grp.move_to([2.1, 1.85, 0])
        at_lbl = Text("Aᵀ (lật qua đường chéo)", font=SANS, font_size=22, color=PINK).next_to(at_grp, UP, buff=0.16)

        diag_line = DashedLine(
            a_cells[0][0].get_center() + np.array([-0.45, 0.35, 0]),
            a_cells[1][1].get_center() + np.array([0.45, -0.35, 0]),
            color=GOLD, stroke_width=2.5
        )
        self.play(FadeIn(a_grp), FadeIn(a_lbl), Create(diag_line), run_time=1.2)
        self.wait(1.5)

        arr_flip = CurvedArrow(a_grp.get_right() + RIGHT * 0.1, at_grp.get_left() + LEFT * 0.1, angle=-0.35, color=GOLD)
        self.play(Create(arr_flip), FadeIn(at_grp), FadeIn(at_lbl), run_time=1.3)
        self.play(
            Indicate(a_cells[0][1], color=GOLD, scale_factor=1.35),
            Indicate(a_cells[1][0], color=GOLD, scale_factor=1.35),
            Indicate(at_cells[0][1], color=GOLD, scale_factor=1.35),
            Indicate(at_cells[1][0], color=GOLD, scale_factor=1.35),
            run_time=1.4
        )
        self.wait(3.5)

        s_grp, _ = make_mat([[1, 3], [3, 3]], col=MINT, cell_w=0.88, cell_h=0.72, font_size=26)
        s_grp.move_to([-1.85, -1.05, 0])
        s_lbl = Text("S = ½(A + Aᵀ)", font=SANS, font_size=21, color=MINT).next_to(s_grp, UP, buff=0.15)

        plus_sym = Text("+", font=SANS, font_size=34, color=WHITE).move_to([0.0, -1.05, 0])

        k_grp, _ = make_mat([[0, 1], [-1, 0]], col=CORAL, cell_w=0.88, cell_h=0.72, font_size=26)
        k_grp.move_to([1.85, -1.05, 0])
        k_lbl = Text("K = ½(A − Aᵀ)", font=SANS, font_size=21, color=CORAL).next_to(k_grp, UP, buff=0.15)

        self.play(FadeIn(s_grp), FadeIn(s_lbl), FadeIn(plus_sym), FadeIn(k_grp), FadeIn(k_lbl), run_time=1.3)
        self.wait(5.0)

        cap_split = view_caption("S đối xứng (3 = 3), K phản đối xứng (+1 và −1, chéo = 0)!", color=GOLD, size=23, y=-3.05, w=8.0)
        self.play(FadeIn(cap_split), run_time=0.7)
        self.wait(6.5)
        clear_except(self, keep)

        # ACT 3 (~38s)
        act_banner(self, 3, "Nhân & Nghịch Đảo Theo Khối", "Tiết kiệm hàng chục phép nhân nhờ cấu trúc khối 0 và I!", color=LAVENDER, hold=4.5)
        step_cards(self, "Ví dụ ma trận 4×4 chia thành các khối 2×2", [
            ("Khối đầu vào", "A = [[A₁₁, I], [0, 2I]]  và  B = [[I, 0], [C, I]]\nvới A₁₁ = [[1, 2], [3, 4]],  C = [[1, 1], [2, 0]].", CYAN),
            ("Nhân theo khối: AB = [[A₁₁ + C, I], [2C, 2I]]", "Chỉ cần cộng A₁₁ + C = [[2, 3], [5, 4]] và nhân 2C = [[2, 2], [4, 0]]\nthay vì thực hiện đủ 64 phép nhân số như ma trận thường!", GOLD),
            ("Nghịch đảo khối chéo: diag(A, D)⁻¹ = diag(A⁻¹, D⁻¹)", "Nếu M = [[A, 0], [0, D]] với A, D khả nghịch thì chỉ cần\nnghịch đảo từng khối con độc lập trên đường chéo!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        # ACT 4 (~36s)
        act_banner(self, 4, "Tại Sao Ma Trận Đối Xứng Là Vua Trong ML?", "Trị riêng thực · Vectơ riêng vuông góc · Tính ổn định cao", color=PINK, hold=4.5)
        step_cards(self, "Ba ứng dụng thực tế của chuyển vị và khối", [
            ("1. Ma trận hiệp phương sai & PCA: AᵀA", "Với mọi ma trận dữ liệu A (m×n), ma trận AᵀA luôn vuông n×n\nvà ĐỐI XỨNG: (AᵀA)ᵀ = Aᵀ(Aᵀ)ᵀ = AᵀA!", CYAN),
            ("2. Phần phản đối xứng không góp vào xᵀAx", "Vì xᵀKx = (xᵀKx)ᵀ = −xᵀKx ⇒ xᵀKx = 0!\nDạng toàn phương chỉ phụ thuộc phần đối xứng S.", GOLD),
            ("3. Chia khối (Tiling) trên GPU & Tensor Core", "Nhân ma trận lớn được chia thành các khối nhỏ vừa khít bộ nhớ SRAM\nđể đạt tốc độ tối đa trong huấn luyện AI!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        # ACT 5 (~32s)
        act_banner(self, 5, "Câu Hỏi Tự Kiểm Nhanh", "Kiểm tra kích thước và tính đối xứng của AᵀA", color=MINT, hold=4.0)
        step_cards(self, "Tự kiểm sau bài học", [
            ("Câu hỏi", "Cho ma trận A cỡ 4×7 bất kỳ.\nMa trận tích AᵀA có kích thước bao nhiêu và có luôn đối xứng không?", GOLD),
            ("Đáp án chuẩn xác", "Aᵀ(7×4) · A(4×7) có kích thước 7×7 và LUÔN ĐỐI XỨNG!\n(Tương tự, AAᵀ có kích thước 4×4 và cũng luôn đối xứng!)", MINT),
        ], y_start=1.4, dy=2.65, step_hold=11.0)
        self.wait(5.0)
