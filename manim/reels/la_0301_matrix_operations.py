"""Reel LA 03-01 (>= 3 min): Các phép toán trên ma trận (cộng, nhân vô hướng, Ax, AB ≠ BA, chuyển vị)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import act_banner, step_cards, clear_except

A_ex = np.array([[1, 2], [3, 4]])
B_ex = np.array([[5, 6], [7, 8]])
assert (A_ex @ B_ex).tolist() == [[19, 22], [43, 50]]
assert (B_ex @ A_ex).tolist() == [[23, 34], [31, 46]]

C_ex = np.array([[1, 0, 2], [-1, 3, 1]])
D_ex = np.array([[3, 1], [2, 1], [1, 0]])
assert (C_ex @ D_ex).tolist() == [[5, 1], [4, 2]]
assert (D_ex @ C_ex).tolist() == [[2, 3, 7], [1, 3, 5], [1, 0, 2]]


def make_grid_matrix(rows, col=CYAN, cell_w=0.82, cell_h=0.68, font_size=26):
    R = len(rows)
    C = len(rows[0])
    w = C * cell_w + 0.36
    h = R * cell_h + 0.30
    box = RoundedRectangle(
        width=w, height=h, corner_radius=0.16,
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


class MatrixOperations(Scene):
    def construct(self):
        stars = make_starfield(85, seed=301)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · PHÉP TOÁN MA TRẬN", color=GOLD, size=22, y=6.75, w=8.0)
        title = gradient_serif("Phép Toán Ma Trận:\nGhép Hàng Với Cột", size=46, colors=(CYAN, LAVENDER, PINK), y=5.45)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.5)

        act_banner(self, 1, "Bốn Phép Toán Cốt Lõi", "Cộng · Nhân vô hướng · Nhân ma trận · Chuyển vị", color=GOLD, hold=5.0)
        step_cards(self, "Quy tắc kích thước quyết định phép tính có hợp lệ không", [
            ("1. Cộng & Nhân vô hướng (Cần CÙNG cỡ m×n)", "Cộng từng ô tương ứng: (A + B)ᵢⱼ = aᵢⱼ + bᵢⱼ.\nNhân với số c: nhân mọi phần tử với c.", CYAN),
            ("2. Nhân ma trận A(m×k) · B(k×n) → (m×n)", "Số cột của A BẮT BUỘC bằng số hàng của B (k = k)!\nMỗi ô (i, j) là tích vô hướng Hàng i của A với Cột j của B.", GOLD),
            ("3. Chuyển vị Aᵀ: lật hàng thành cột", "Ma trận cỡ m×n biến thành cỡ n×m: (Aᵀ)ᵢⱼ = aⱼᵢ.\nLưu ý đảo ngược thứ tự: (AB)ᵀ = Bᵀ Aᵀ!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        act_banner(self, 2, "Hoạt Ảnh Quét Hàng Nhân Cột", "Quan sát tích C(2×3) · D(3×2) ra ma trận 2×2!", color=CYAN, hold=4.5)

        c_grp, c_cells = make_grid_matrix([[1, 0, 2], [-1, 3, 1]], col=CYAN, cell_w=0.72, cell_h=0.64, font_size=24)
        c_grp.move_to([-2.2, 2.0, 0])
        c_lbl = Text("C (2×3)", font=SANS, font_size=22, color=CYAN).next_to(c_grp, UP, buff=0.18)

        d_grp, d_cells = make_grid_matrix([[3, 1], [2, 1], [1, 0]], col=PINK, cell_w=0.72, cell_h=0.64, font_size=24)
        d_grp.move_to([1.6, 2.0, 0])
        d_lbl = Text("D (3×2)", font=SANS, font_size=22, color=PINK).next_to(d_grp, UP, buff=0.18)

        times_sym = Text("×", font=SANS, font_size=34, color=GOLD).move_to([-0.25, 2.0, 0])

        res_grp, res_cells = make_grid_matrix([["?", "?"], ["?", "?"]], col=MINT, cell_w=0.95, cell_h=0.74, font_size=26)
        res_grp.move_to([0.0, -0.55, 0])
        res_lbl = Text("CD (2×2)", font=SANS, font_size=23, color=MINT).next_to(res_grp, UP, buff=0.18)

        self.play(
            FadeIn(c_grp), FadeIn(c_lbl), FadeIn(times_sym),
            FadeIn(d_grp), FadeIn(d_lbl), FadeIn(res_grp), FadeIn(res_lbl),
            run_time=1.3
        )
        self.wait(1.8)

        steps_mul = [
            (0, 0, "1·3 + 0·2 + 2·1 = 5", "5"),
            (0, 1, "1·1 + 0·1 + 2·0 = 1", "1"),
            (1, 0, "(−1)·3 + 3·2 + 1·1 = 4", "4"),
            (1, 1, "(−1)·1 + 3·1 + 1·0 = 2", "2"),
        ]
        prev_hi = None
        prev_eq = None
        for r, c, eq_txt, val in steps_mul:
            row_box = SurroundingRectangle(VGroup(*c_cells[r]), color=GOLD, buff=0.12, corner_radius=0.1)
            col_box = SurroundingRectangle(VGroup(*[d_cells[k][c] for k in range(3)]), color=GOLD, buff=0.12, corner_radius=0.1)
            out_box = SurroundingRectangle(res_cells[r][c], color=MINT, buff=0.15, corner_radius=0.1)
            eq_cap = view_caption(f"Ô ({r+1},{c+1}):  {eq_txt}", color=GOLD, size=25, y=-2.45, w=8.0)
            new_t = Text(val, font=SANS, font_size=28, color=MINT).move_to(res_cells[r][c].get_center())
            anims = [Create(row_box), Create(col_box), Create(out_box), FadeIn(eq_cap), Transform(res_cells[r][c], new_t)]
            if prev_hi is not None:
                anims.extend([FadeOut(prev_hi), FadeOut(prev_eq)])
            self.play(*anims, run_time=1.1)
            self.wait(4.2)
            prev_hi = VGroup(row_box, col_box, out_box)
            prev_eq = eq_cap

        noncomm = view_caption("Đảo thứ tự: DC có cỡ 3×3 ≠ CD (2×2)! Thậm chí AB ≠ BA!", color=CORAL, size=23, y=-3.75, w=8.0)
        self.play(FadeIn(noncomm), run_time=0.8)
        self.wait(6.0)
        clear_except(self, keep)

        act_banner(self, 3, "Hai Góc Nhìn Tích Ax", "Nhân ma trận với vectơ theo CỘT và theo HÀNG", color=LAVENDER, hold=4.5)
        step_cards(self, "A = [[1, 2], [3, 4], [0, −1]]  và  x = (2, −1)", [
            ("Cách 1 · Tổ hợp tuyến tính các CỘT", "Ax = 2·(1, 3, 0) + (−1)·(2, 4, −1)\n= (2 − 2,  6 − 4,  0 + 1) = (0, 2, 1)!", CYAN),
            ("Cách 2 · Tích vô hướng từng HÀNG", "Hàng 1: 1·2 + 2·(−1) = 0  |  Hàng 2: 3·2 + 4·(−1) = 2\nHàng 3: 0·2 + (−1)(−1) = 1  ⇒  cùng kết quả (0, 2, 1)!", GOLD),
            ("Ví dụ không giao hoán (2×2)", "A=[[1,2],[3,4]], B=[[5,6],[7,8]] ⇒ AB=[[19,22],[43,50]]\nnhưng BA = [[23,34],[31,46]] ≠ AB!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        act_banner(self, 4, "Bẫy Kinh Điển & Ứng Dụng", "Tại sao (AB)ᵀ = BᵀAᵀ lại đảo ngược thứ tự?", color=PINK, hold=4.5)
        step_cards(self, "Ba lưu ý quan trọng khi tính tay và lập trình", [
            ("1. Quy tắc 'cởi tất đi giày': (AB)ᵀ = Bᵀ Aᵀ", "Nếu A cỡ 2×3 và B cỡ 3×4 thì AB cỡ 2×4, nên (AB)ᵀ cỡ 4×2.\nChỉ Bᵀ(4×3) · Aᵀ(3×2) mới khớp kích thước 4×2!", CYAN),
            ("2. Tích có thể bằng 0 dù A ≠ 0 và B ≠ 0!", "Ví dụ [[0, 1], [0, 0]] · [[1, 0], [0, 0]] = [[0, 0], [0, 0]]!\nKhông được phép 'rút gọn hai vế' như nhân số thực.", CORAL),
            ("3. Tính kết hợp (AB)C = A(BC) tăng tốc 1000×", "Nhân chuỗi nhiều ma trận: luôn chọn ngoặc để cỡ trung gian nhỏ nhất!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        act_banner(self, 5, "Câu Hỏi Tự Kiểm Nhanh", "Kiểm tra nhanh kích thước tích ma trận", color=MINT, hold=4.0)
        step_cards(self, "Tự kiểm sau bài học", [
            ("Câu hỏi", "Cho P cỡ 3×5, Q cỡ 5×2 và R cỡ 2×3.\nPhép nhân P · Q · R có hợp lệ không, và kết quả có cỡ bao nhiêu?", GOLD),
            ("Đáp án chuẩn xác", "Hợp lệ! P(3×5) · Q(5×2) ra ma trận 3×2,\nrồi nhân tiếp R(2×3) cho ma trận vuông cỡ 3×3!", MINT),
        ], y_start=1.4, dy=2.65, step_hold=11.0)
        self.wait(5.0)
