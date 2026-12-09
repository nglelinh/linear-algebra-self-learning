"""Reel: Khai triển Laplace và ma trận phụ hợp (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import act_banner, step_cards, clear_except

# Verified math block
A_ex = np.array([[1, 2, 3], [4, 0, 1], [2, 1, 5]], dtype=float)
assert round(np.linalg.det(A_ex)) == -25
assert round(np.linalg.det(A_ex[[0, 2]][:, [1, 2]])) == 7
assert round(np.linalg.det(A_ex[[0, 2]][:, [0, 1]])) == -3
assert -4 * 7 - 1 * (-3) == -25

C_ex = np.array([[2, 1, 0], [1, 3, 1], [0, 1, 2]], dtype=float)
assert round(np.linalg.det(C_ex)) == 8
adj_C = np.array([[5, -2, 1], [-2, 4, -2], [1, -2, 5]], dtype=float)
assert np.allclose(C_ex @ adj_C, 8 * np.eye(3))
assert np.allclose(np.linalg.inv(C_ex), adj_C / 8.0)


def make_grid_matrix(rows, col=CYAN, cell_w=0.84, cell_h=0.72, font_size=26):
    R = len(rows)
    C = len(rows[0])
    w = C * cell_w + 0.40
    h = R * cell_h + 0.34
    box = RoundedRectangle(
        width=w, height=h, corner_radius=0.18,
        color=col, fill_color="#0a161f", fill_opacity=0.92, stroke_width=2.2
    )
    items = VGroup(box)
    cells = []
    for r in range(R):
        row_cells = []
        for c in range(C):
            x = (c - (C - 1) / 2.0) * cell_w
            y = ((R - 1) / 2.0 - r) * cell_h
            t = Text(str(rows[r][c]), font=SANS, font_size=font_size, color=WHITE).move_to([x, y, 0])
            items.add(t)
            row_cells.append(t)
        cells.append(row_cells)
    return items, cells


class LaplaceAdjugate(Scene):
    def construct(self):
        stars = make_starfield(85, seed=403)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · ĐỊNH THỨC & PHỤ HỢP", color=GOLD, size=22, y=6.75, w=8.0)
        title = gradient_serif("Khai Triển Laplace\n& Ma Trận Phụ Hợp", size=46, colors=(CYAN, LAVENDER, PINK), y=5.45)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.5)

        # ACT 1 (~34s)
        act_banner(self, 1, "Bảng Dấu Bàn Cờ & Phần Bù", "Xoá hàng i, cột j và gắn dấu (−1)^(i+j)", color=GOLD, hold=4.8)
        step_cards(self, "Ba mảnh ghép của khai triển Laplace", [
            ("1. Định thức con Mᵢⱼ (Minor)", "Xoá đi hàng i và cột j của ma trận vuông cấp n,\ntính định thức của ma trận con cỡ (n−1)×(n−1) còn lại.", CYAN),
            ("2. Phần bù đại số Cᵢⱼ = (−1)ⁱ⁺ʲ Mᵢⱼ", "Bảng dấu bàn cờ (góc trên trái luôn là +):\n[ +  −  + ]  /  [ −  +  − ]  /  [ +  −  + ]", GOLD),
            ("3. Khai triển theo BẤT KỲ hàng hay cột nào", "det(A) = Σ aᵢⱼ Cᵢⱼ. Mẹo vàng: luôn chọn hàng hoặc cột\ncó nhiều số 0 nhất để cắt bớt phép tính!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.2)
        clear_except(self, keep)

        # ACT 2 (~44s): Live animated Row-2 Laplace expansion
        act_banner(self, 2, "Hoạt Ảnh Khai Triển Hàng 2", "Chọn hàng có số 0 để tính nhanh det(A)", color=CYAN, hold=4.5)

        a_grp, a_cells = make_grid_matrix([[1, 2, 3], [4, 0, 1], [2, 1, 5]], col=CYAN, cell_w=0.92, cell_h=0.78, font_size=28)
        a_grp.move_to([-1.8, 1.5, 0])
        a_lbl = Text("Ma trận A", font=SANS, font_size=23, color=CYAN).next_to(a_grp, UP, buff=0.20)

        sign_grp, sign_cells = make_grid_matrix([["+", "−", "+"], ["−", "+", "−"], ["+", "−", "+"]], col=GOLD, cell_w=0.78, cell_h=0.78, font_size=26)
        sign_grp.move_to([2.0, 1.5, 0])
        sign_lbl = Text("Bảng dấu", font=SANS, font_size=23, color=GOLD).next_to(sign_grp, UP, buff=0.20)

        self.play(FadeIn(a_grp), FadeIn(a_lbl), FadeIn(sign_grp), FadeIn(sign_lbl), run_time=1.2)
        row2_hi = SurroundingRectangle(VGroup(*a_cells[1]), color=GOLD, buff=0.14, corner_radius=0.12)
        row2_s = SurroundingRectangle(VGroup(*sign_cells[1]), color=GOLD, buff=0.14, corner_radius=0.12)
        cap0 = view_caption("Hàng 2 có số 0 và bộ dấu ( − , + , − )", color=GOLD, size=24, y=-0.45, w=8.0)
        self.play(Create(row2_hi), Create(row2_s), FadeIn(cap0), run_time=1.0)
        self.wait(3.8)

        # Step 2a: a_21 = 4, sign -
        c_row = Line(a_cells[1][0].get_left() + LEFT * 0.25, a_cells[1][2].get_right() + RIGHT * 0.25, color=CORAL, stroke_width=4.0, stroke_opacity=0.7)
        c_col1 = Line(a_cells[0][0].get_top() + UP * 0.2, a_cells[2][0].get_bottom() + DOWN * 0.2, color=CORAL, stroke_width=4.0, stroke_opacity=0.7)
        m21_grp, _ = make_grid_matrix([[2, 3], [1, 5]], col=MINT, cell_w=0.78, cell_h=0.68, font_size=25)
        m21_grp.move_to([-2.1, -2.05, 0])
        eq1 = view_caption("−4 · det[[2, 3], [1, 5]] = −4 · (10 − 3) = −28", color=MINT, size=24, y=-3.45, w=8.0)
        self.play(Create(c_row), Create(c_col1), FadeIn(m21_grp), FadeIn(eq1), run_time=1.1)
        self.wait(6.5)

        # Step 2b: a_22 = 0 -> skip!
        zero_hi = SurroundingRectangle(a_cells[1][1], color=MINT, buff=0.15, corner_radius=0.1)
        eq2 = view_caption("Phần tử a₂₂ = 0  ⇒  +0 · M₂₂ = 0 (bỏ qua ngay!)", color=CYAN, size=24, y=-4.30, w=8.0)
        self.play(FadeOut(c_col1), Create(zero_hi), FadeIn(eq2), run_time=1.0)
        self.wait(5.0)

        # Step 2c: a_23 = 1, sign -
        c_col3 = Line(a_cells[0][2].get_top() + UP * 0.2, a_cells[2][2].get_bottom() + DOWN * 0.2, color=CORAL, stroke_width=4.0, stroke_opacity=0.7)
        m23_grp, _ = make_grid_matrix([[1, 2], [2, 1]], col=PINK, cell_w=0.78, cell_h=0.68, font_size=25)
        m23_grp.move_to([2.1, -2.05, 0])
        eq3 = view_caption("−1 · det[[1, 2], [2, 1]] = −1 · (1 − 4) = +3", color=PINK, size=24, y=-5.15, w=8.0)
        self.play(FadeOut(zero_hi), Create(c_col3), FadeIn(m23_grp), FadeIn(eq3), run_time=1.1)
        self.wait(6.5)

        tot = view_caption("Tổng cộng:  det(A) = −28 + 0 + 3 = −25!", color=GOLD, size=28, y=-6.05, w=8.0)
        self.play(FadeIn(tot, shift=UP * 0.12), run_time=0.9)
        self.wait(6.0)
        clear_except(self, keep)

        # ACT 3 (~38s): Adjugate matrix & C^-1 = (1/det C) adj(C)
        act_banner(self, 3, "Ma Trận Phụ Hợp & Nghịch Đảo", "adj(A) = [Cᵢⱼ]ᵀ cho công thức A⁻¹ không cần chia từng bước", color=LAVENDER, hold=4.8)

        c_mat, _ = make_grid_matrix([[2, 1, 0], [1, 3, 1], [0, 1, 2]], col=CYAN, cell_w=0.78, cell_h=0.68, font_size=24)
        c_mat.move_to([-2.15, 1.75, 0])
        c_t = Text("C (det C = 8)", font=SANS, font_size=22, color=CYAN).next_to(c_mat, UP, buff=0.18)

        adj_mat, _ = make_grid_matrix([[5, -2, 1], [-2, 4, -2], [1, -2, 5]], col=PINK, cell_w=0.78, cell_h=0.68, font_size=24)
        adj_mat.move_to([2.15, 1.75, 0])
        adj_t = Text("adj(C) = [Cᵢⱼ]ᵀ", font=SANS, font_size=22, color=PINK).next_to(adj_mat, UP, buff=0.18)

        dot_sym = Text("·", font=SANS, font_size=44, color=GOLD).move_to([0.0, 1.75, 0])
        self.play(FadeIn(c_mat), FadeIn(c_t), FadeIn(dot_sym), FadeIn(adj_mat), FadeIn(adj_t), run_time=1.3)
        self.wait(5.0)

        prod_mat, prod_cells = make_grid_matrix([[8, 0, 0], [0, 8, 0], [0, 0, 8]], col=MINT, cell_w=0.84, cell_h=0.68, font_size=25)
        prod_mat.move_to([0.0, -1.25, 0])
        prod_t = Text("C · adj(C) = (det C) · I = 8 I", font=SANS, font_size=23, color=MINT).next_to(prod_mat, UP, buff=0.20)
        self.play(FadeIn(prod_mat), FadeIn(prod_t), run_time=1.2)
        diag_hi = VGroup(*[SurroundingRectangle(prod_cells[k][k], color=GOLD, buff=0.10, corner_radius=0.08) for k in range(3)])
        note1 = view_caption("Đường chéo: khai triển đúng hàng ⇒ det(C) = 8", color=GOLD, size=23, y=-3.25, w=8.0)
        note2 = view_caption("Ngoài đường chéo: hai hàng trùng nhau ⇒ 0!", color=TEAL, size=23, y=-4.05, w=8.0)
        self.play(Create(diag_hi), FadeIn(note1), FadeIn(note2), run_time=1.2)
        self.wait(8.5)

        inv_box = RoundedRectangle(width=7.8, height=1.25, corner_radius=0.20, color=GOLD, fill_color="#0d1822", fill_opacity=0.95, stroke_width=2.5).move_to([0, -5.35, 0])
        inv_txt = Text("⇒  C⁻¹ = (1 / det C) · adj(C) = (1/8) · adj(C)", font=SANS, font_size=25, color=GOLD).move_to(inv_box.get_center())
        self.play(FadeIn(inv_box), FadeIn(inv_txt), run_time=1.0)
        self.wait(8.5)
        clear_except(self, keep)

        # ACT 4 (~34s): Vandermonde, Hill cipher & O(n!) trap
        act_banner(self, 4, "Vandermonde, Mật Mã & Độ Phức Tạp", "Khi nào dùng Laplace và khi nào nên khử Gauss?", color=PINK, hold=4.5)
        step_cards(self, "Ba ứng dụng và giới hạn thực tế", [
            ("1. Định thức Vandermonde & Parabol duy nhất", "det[[1,a,a²],[1,b,b²],[1,c,c²]] = (b−a)(c−a)(c−b).\nKhác 0 ⇔ a, b, c đôi một khác nhau!", CYAN),
            ("2. Mật mã Hill modulo 26 (không chia phân số)", "adj(K) chỉ dùng cộng và nhân số nguyên.\nChỉ cần det(K) nguyên tố cùng nhau với 26 là giải mã được!", GOLD),
            ("3. Cẩn thận độ phức tạp O(n!) của Laplace", "Cấp 20 tốn ~2,4×10¹⁸ phép tính! Chỉ dùng Laplace khi n ≤ 3,\nma trận thưa nhiều số 0, hoặc chứa tham số chữ.", CORAL),
        ], y_start=2.1, dy=2.25, step_hold=8.0)
        clear_except(self, keep)

        # ACT 5 (~30s): Self-check quiz
        act_banner(self, 5, "Câu Hỏi Tự Kiểm Nhanh", "Kiểm tra nhanh dấu bàn cờ và phép chuyển vị", color=MINT, hold=4.0)
        step_cards(self, "Tự kiểm sau bài học", [
            ("Câu hỏi", "Trong ma trận A cấp 4, phần bù đại số C₂₃ mang dấu + hay −\nso với định thức con M₂₃? Và tại sao adj(A) phải chuyển vị?", GOLD),
            ("Đáp án chuẩn xác", "Dấu (−1)²⁺³ = (−1)⁵ = −1 nên C₂₃ = −M₂₃.\nChuyển vị giúp hàng i của A nhân cột i của adj(A) ra đúng det(A)!", MINT),
        ], y_start=1.4, dy=2.65, step_hold=10.5)
        self.wait(4.5)
