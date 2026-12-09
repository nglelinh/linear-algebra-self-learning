"""Reel: Quy tắc Cramer (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import act_banner, step_cards, clear_except

# Verified math block
A2 = np.array([[3, 2], [1, -1]], dtype=float)
b2 = np.array([7, -1], dtype=float)
assert round(np.linalg.det(A2)) == -5
assert np.allclose(np.linalg.solve(A2, b2), [1, 2])

A3 = np.array([[2, 1, 1], [1, -1, 2], [3, 2, -1]], dtype=float)
b3 = np.array([7, 5, 4], dtype=float)
assert round(np.linalg.det(A3)) == 6
for idx, exp_d in enumerate([6, 12, 18]):
    Ai = A3.copy()
    Ai[:, idx] = b3
    assert round(np.linalg.det(Ai)) == exp_d
assert np.allclose(np.linalg.solve(A3, b3), [1, 2, 3])


def make_grid_matrix(rows, col=CYAN, cell_w=0.80, cell_h=0.68, font_size=24):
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


class CramersRule(Scene):
    def construct(self):
        stars = make_starfield(85, seed=404)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · QUY TẮC CRAMER", color=GOLD, size=22, y=6.75, w=8.0)
        title = gradient_serif("Quy Tắc Cramer:\nTỉ Số Diện Tích", size=46, colors=(CYAN, LAVENDER, PINK), y=5.45)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.5)

        # ACT 1 (~44s): Geometric shear intuition in 2D
        act_banner(self, 1, "Trực Giác Diện Tích 2D", "Vì sao nghiệm x₁ đúng bằng tỉ số hai định thức?", color=GOLD, hold=4.5)

        orig = np.array([-2.3, -1.6, 0.0])
        scale = 0.62
        a1 = np.array([2.2, 0.6, 0.0]) * scale
        a2 = np.array([0.8, 2.4, 0.0]) * scale
        x1_val, x2_val = 1.6, 1.1

        # Axes
        ax_x = Arrow(orig + LEFT * 0.6, orig + RIGHT * 5.6, color=TEAL, stroke_width=2.0, buff=0, max_tip_length_to_length_ratio=0.05)
        ax_y = Arrow(orig + DOWN * 0.6, orig + UP * 4.8, color=TEAL, stroke_width=2.0, buff=0, max_tip_length_to_length_ratio=0.05)

        v_a1 = Arrow(orig, orig + a1, color=CYAN, stroke_width=4.0, buff=0, max_tip_length_to_length_ratio=0.14)
        v_a2 = Arrow(orig, orig + a2, color=PINK, stroke_width=4.0, buff=0, max_tip_length_to_length_ratio=0.14)
        l_a1 = Text("a₁", font=SANS, font_size=24, color=CYAN).next_to(orig + a1, DOWN, buff=0.12)
        l_a2 = Text("a₂", font=SANS, font_size=24, color=PINK).next_to(orig + a2, LEFT, buff=0.12)

        p_base = Polygon(orig, orig + a1, orig + a1 + a2, orig + a2, color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=2.2)
        cap_geo1 = view_caption("Hình bình hành (a₁, a₂) có diện tích = |det A|", color=CYAN, size=24, y=3.65, w=8.0)

        self.play(Create(ax_x), Create(ax_y), GrowArrow(v_a1), GrowArrow(v_a2), FadeIn(l_a1), FadeIn(l_a2), FadeIn(p_base), FadeIn(cap_geo1), run_time=1.5)
        self.wait(5.5)

        # Scale a1 -> x1*a1, then shear along a2 to b = x1*a1 + x2*a2
        t_scale = ValueTracker(1.0)
        t_shear = ValueTracker(0.0)

        def make_moving_poly():
            k = t_scale.get_value()
            s = t_shear.get_value()
            u = k * a1 + s * x2_val * a2
            poly = Polygon(orig, orig + u, orig + u + a2, orig + a2, color=GOLD, fill_color=GOLD, fill_opacity=0.26, stroke_width=2.8)
            arr = Arrow(orig, orig + u, color=GOLD, stroke_width=4.5, buff=0, max_tip_length_to_length_ratio=0.11)
            return VGroup(poly, arr)

        moving_grp = always_redraw(make_moving_poly)
        self.add(moving_grp)

        cap_geo2 = view_caption("Bước 1: Kéo dài a₁ thành x₁·a₁ ⇒ diện tích nhân x₁!", color=GOLD, size=24, y=-3.25, w=8.0)
        self.play(FadeIn(cap_geo2), t_scale.animate.set_value(x1_val), run_time=2.5)
        self.wait(5.5)

        cap_geo3 = view_caption("Bước 2: Trượt thêm x₂·a₂ song song a₂ ⇒ diện tích KHÔNG ĐỔI!", color=MINT, size=24, y=-4.15, w=8.0)
        self.play(FadeIn(cap_geo3), t_shear.animate.set_value(1.0), run_time=3.0)
        l_b = Text("b = x₁a₁ + x₂a₂", font=SANS, font_size=23, color=GOLD).next_to(orig + x1_val * a1 + x2_val * a2, RIGHT, buff=0.12)
        self.play(FadeIn(l_b), run_time=0.7)
        self.wait(5.5)

        eq_cram = RoundedRectangle(width=7.8, height=1.25, corner_radius=0.20, color=MINT, fill_color="#0a161f", fill_opacity=0.95, stroke_width=2.5).move_to([0, -5.45, 0])
        eq_txt = Text("det A₁(b) = x₁ · det A   ⇒   x₁ = det A₁(b) / det A", font=SANS, font_size=25, color=MINT).move_to(eq_cram.get_center())
        self.play(FadeIn(eq_cram), FadeIn(eq_txt), run_time=1.0)
        self.wait(7.5)
        clear_except(self, keep)

        # ACT 2 (~44s): Animated 3x3 column replacement
        act_banner(self, 2, "Hoạt Ảnh Thay Cột Hệ 3×3", "Thay từng cột của A bằng vế phải b = (7, 5, 4)", color=CYAN, hold=4.5)

        a_mat, a_cells = make_grid_matrix([[2, 1, 1], [1, -1, 2], [3, 2, -1]], col=CYAN, cell_w=0.82, cell_h=0.72, font_size=26)
        a_mat.move_to([-1.2, 1.55, 0])
        a_lbl = Text("A  (det A = 6 ≠ 0)", font=SANS, font_size=24, color=CYAN).next_to(a_mat, UP, buff=0.20)

        b_mat, _ = make_grid_matrix([[7], [5], [4]], col=GOLD, cell_w=0.82, cell_h=0.72, font_size=26)
        b_mat.move_to([2.35, 1.55, 0])
        b_lbl = Text("Vế phải b", font=SANS, font_size=24, color=GOLD).next_to(b_mat, UP, buff=0.20)

        self.play(FadeIn(a_mat), FadeIn(a_lbl), FadeIn(b_mat), FadeIn(b_lbl), run_time=1.2)
        self.wait(2.5)

        col_steps = [
            (0, [[7, 1, 1], [5, -1, 2], [4, 2, -1]], "Thay cột 1 bằng b:  det A₁(b) = 6  ⇒  x₁ = 6/6 = 1", MINT),
            (1, [[2, 7, 1], [1, 5, 2], [3, 4, -1]], "Thay cột 2 bằng b:  det A₂(b) = 12  ⇒  x₂ = 12/6 = 2", PINK),
            (2, [[2, 1, 7], [1, -1, 5], [3, 2, 4]], "Thay cột 3 bằng b:  det A₃(b) = 18  ⇒  x₃ = 18/6 = 3", LAVENDER),
        ]
        prev_m = None
        prev_c = None
        for idx, mat_data, txt, col_c in col_steps:
            ai_grp, ai_cells = make_grid_matrix(mat_data, col=col_c, cell_w=0.82, cell_h=0.72, font_size=26)
            ai_grp.move_to([0.0, -1.75, 0])
            col_hi = SurroundingRectangle(VGroup(*[ai_cells[r][idx] for r in range(3)]), color=GOLD, buff=0.12, corner_radius=0.1)
            ai_lbl = Text(f"A{idx+1}(b)", font=SANS, font_size=23, color=col_c).next_to(ai_grp, UP, buff=0.16)
            cap = view_caption(txt, color=col_c, size=24, y=-3.75, w=8.0)
            anims = [FadeIn(ai_grp), FadeIn(ai_lbl), Create(col_hi), FadeIn(cap)]
            if prev_m is not None:
                anims.extend([FadeOut(prev_m), FadeOut(prev_c)])
            self.play(*anims, run_time=1.1)
            self.wait(7.5)
            prev_m = VGroup(ai_grp, ai_lbl, col_hi)
            prev_c = cap

        res_box = view_caption("Nghiệm duy nhất:  x = (1, 2, 3)!  Thay lại khớp cả 3 phương trình.", color=GOLD, size=25, y=-5.15, w=8.0)
        self.play(FadeIn(res_box), run_time=0.9)
        self.wait(6.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Parameter discussion
        act_banner(self, 3, "Biện Luận Hệ Có Tham Số", "Xét hệ:  m·x + y = 1   và   x + m·y = 1", color=LAVENDER, hold=4.5)
        step_cards(self, "det A = m² − 1  |  Dₓ = m − 1  |  Dᵧ = m − 1", [
            ("Trường hợp 1:  m ≠ ±1  (det A ≠ 0)", "Có nghiệm duy nhất:  x = y = (m−1)/(m²−1) = 1/(m+1).\nĐọc ngay công thức nghiệm theo tham số m!", MINT),
            ("Trường hợp 2:  m = −1  (det A = 0, Dₓ = −2 ≠ 0)", "Từ x·det A = Dₓ ta được 0 = −2 (vô lý) ⇒ Hệ VÔ NGHIỆM!\nVề hình học: hai đường thẳng −x+y=1 và x−y=1 song song.", CORAL),
            ("Trường hợp 3:  m = 1  (mọi định thức đều = 0)", "Cramer KHÔNG đủ kết luận! Phải quay về khử Gauss:\nhai phương trình trùng nhau ⇒ vô số nghiệm.", GOLD),
        ], y_start=2.1, dy=2.25, step_hold=8.2)
        clear_except(self, keep)

        # ACT 4 (~34s): Economics, Sensitivity & O(n^4) warning
        act_banner(self, 4, "Khi Nào Dùng & Khi Nào Tránh?", "Sức mạnh phân tích lý thuyết vs. chi phí tính số", color=PINK, hold=4.5)
        step_cards(self, "Ba bài học lớn về quy tắc Cramer", [
            ("1. Tĩnh học so sánh trong kinh tế & mạch điện", "Vì xᵢ = det Aᵢ(b)/det A, đạo hàm độ nhạy ∂xᵢ/∂bₖ = Cₖᵢ/det A.\nĐọc trực tiếp tác động khi thay đổi thuế hay điện áp!", CYAN),
            ("2. Độ nhạy cực cao khi det A ≈ 0", "Nếu det A = 0,01, một nhiễu nhỏ 0,01 ở vế phải b\ncó thể làm nghiệm x nhảy vọt thêm tới −1!", GOLD),
            ("3. Tuyệt đối không dùng cho hệ lớn", "Cần tính n+1 định thức ⇒ tốn O(n⁴), quá chậm so với\nkhử Gauss O(⅔ n³) và kém ổn định số hơn nhiều.", CORAL),
        ], y_start=2.1, dy=2.25, step_hold=8.0)
        clear_except(self, keep)

        # ACT 5 (~28s): Self-check quiz
        act_banner(self, 5, "Câu Hỏi Tự Kiểm Nhanh", "Phán đoán nhanh tình trạng nghiệm từ định thức", color=MINT, hold=4.0)
        step_cards(self, "Tự kiểm sau bài học", [
            ("Câu hỏi", "Hệ Ax = b cỡ 3×3 có det A = 0 nhưng det A₁(b) = 5 ≠ 0.\nHệ có nghiệm duy nhất, vô số nghiệm hay vô nghiệm?", GOLD),
            ("Đáp án chuẩn xác", "Hệ VÔ NGHIỆM! Vì mọi nghiệm phải thoả x₁ · det A = det A₁(b),\ntức là 0 = 5 (vô lý)!", MINT),
        ], y_start=1.4, dy=2.65, step_hold=10.5)
        self.wait(4.5)
