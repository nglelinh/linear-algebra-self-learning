"""Reel: Không gian con (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import act_banner, step_cards, clear_except

# Verified math block
u1 = np.array([1, -1, 0])
v1 = np.array([2, 0, -2])
assert u1.sum() == 0 and v1.sum() == 0 and (u1 + v1).sum() == 0
u2 = np.array([1, 0, 0])
v2 = np.array([0, 1, 0])
assert u2.sum() == 1 and v2.sum() == 1 and (u2 + v2).sum() == 2  # escapes W2
# Union of axes fails
assert (np.array([1, 0]) + np.array([0, 1])).tolist() == [1, 1]


class Subspaces(Scene):
    def construct(self):
        stars = make_starfield(85, seed=502)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · KHÔNG GIAN CON", color=GOLD, size=22, y=6.75, w=8.0)
        title = gradient_serif("Không Gian Con:\nTự Khép Kín Qua Gốc", size=46, colors=(CYAN, LAVENDER, PINK), y=5.45)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.5)

        # ACT 1 (~34s): 3-condition subspace test
        act_banner(self, 1, "Tiêu Chuẩn 3 Điều Kiện", "Không cần kiểm tra lại cả 8 tiên đề — chỉ cần kiểm tra sự khép kín!", color=GOLD, hold=4.5)
        step_cards(self, "Tập con W ⊆ V là không gian con khi và chỉ khi:", [
            ("1. Chứa vector không:  0 ∈ W", "Kiểm tra nhanh nhất! Nếu không đi qua gốc toạ độ\nhay không chứa phần tử 0 ⇒ LOẠI NGAY.", GOLD),
            ("2. Đóng với phép cộng:  u, v ∈ W ⇒ u + v ∈ W", "Cộng hai phần tử trong W không bao giờ bị văng ra ngoài.\nVí dụ x+y+z=0: (1,−1,0) + (2,0,−2) = (3,−1,−2) vẫn = 0!", CYAN),
            ("3. Đóng với nhân vô hướng:  v ∈ W, c ∈ ℝ ⇒ cv ∈ W", "Tự động kéo theo −v = (−1)v ∈ W!\nGộp gọn (2) & (3): đóng với tổ hợp tuyến tính au + bv ∈ W.", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.2)
        clear_except(self, keep)

        # ACT 2 (~46s): Live 2D geometry test (Pass vs Fail vs Union Trap)
        act_banner(self, 2, "Kiểm Chứng Hình Học Trong ℝ²", "So sánh đường qua gốc, đường lệch gốc và hợp hai trục", color=CYAN, hold=4.5)

        orig = np.array([0.0, 0.40, 0.0])
        ax_x = Arrow(orig + LEFT * 3.5, orig + RIGHT * 3.5, color=TEAL, stroke_width=2.0, buff=0, max_tip_length_to_length_ratio=0.04)
        ax_y = Arrow(orig + DOWN * 2.5, orig + UP * 2.8, color=TEAL, stroke_width=2.0, buff=0, max_tip_length_to_length_ratio=0.04)
        self.play(Create(ax_x), Create(ax_y), run_time=0.9)

        # Case A: Line through origin (PASS)
        line_ok = Line(orig + np.array([-3.0, -1.5, 0]), orig + np.array([3.0, 1.5, 0]), color=MINT, stroke_width=3.8)
        d0 = Dot(orig, radius=0.11, color=GOLD)
        vu = Arrow(orig, orig + np.array([1.2, 0.6, 0]), color=CYAN, stroke_width=4.5, buff=0)
        vv = Arrow(orig, orig + np.array([0.8, 0.4, 0]), color=PINK, stroke_width=4.5, buff=0)
        vsum = Arrow(orig, orig + np.array([2.0, 1.0, 0]), color=GOLD, stroke_width=5.0, buff=0)
        cap_a = view_caption("✓ Đường thẳng qua gốc: u + v và c·u luôn nằm TRÊN đường!", color=MINT, size=24, y=-3.25, w=8.0)
        self.play(Create(line_ok), FadeIn(d0), GrowArrow(vu), GrowArrow(vv), FadeIn(cap_a), run_time=1.2)
        self.wait(2.5)
        self.play(GrowArrow(vsum), run_time=0.9)
        self.wait(6.5)
        self.play(FadeOut(line_ok), FadeOut(d0), FadeOut(vu), FadeOut(vv), FadeOut(vsum), FadeOut(cap_a), run_time=0.7)

        # Case B: Shifted line x + y = 1 (FAIL)
        line_no = Line(orig + np.array([-1.3, 2.5, 0]), orig + np.array([2.5, -1.3, 0]), color=GOLD, stroke_width=3.6)
        p_e1 = orig + np.array([1.2, 0.0, 0])
        p_e2 = orig + np.array([0.0, 1.2, 0])
        p_e12 = orig + np.array([1.2, 1.2, 0])
        a1 = Arrow(orig, p_e1, color=CYAN, stroke_width=4.2, buff=0)
        a2 = Arrow(orig, p_e2, color=CYAN, stroke_width=4.2, buff=0)
        a12 = Arrow(orig, p_e12, color=CORAL, stroke_width=5.2, buff=0)
        o_fail = Circle(radius=0.25, color=CORAL, stroke_width=3.0).move_to(orig)
        cap_b = view_caption("✗ Đường lệch gốc x + y = 1: thiếu (0,0), (1,0)+(0,1)=(1,1) bị văng!", color=CORAL, size=23, y=-3.25, w=8.0)
        self.play(Create(line_no), Create(o_fail), GrowArrow(a1), GrowArrow(a2), FadeIn(cap_b), run_time=1.2)
        self.wait(2.5)
        self.play(GrowArrow(a12), run_time=0.9)
        self.wait(6.5)
        self.play(FadeOut(line_no), FadeOut(o_fail), FadeOut(a1), FadeOut(a2), FadeOut(a12), FadeOut(cap_b), run_time=0.7)

        # Case C: Union of x-axis and y-axis (FAIL!)
        ux_line = Line(orig + LEFT * 3.2, orig + RIGHT * 3.2, color=GOLD, stroke_width=4.5)
        uy_line = Line(orig + DOWN * 2.2, orig + UP * 2.4, color=GOLD, stroke_width=4.5)
        u_ax = Arrow(orig, orig + RIGHT * 1.6, color=CYAN, stroke_width=4.8, buff=0)
        v_ay = Arrow(orig, orig + UP * 1.6, color=PINK, stroke_width=4.8, buff=0)
        uv_esc = Arrow(orig, orig + np.array([1.6, 1.6, 0]), color=CORAL, stroke_width=5.5, buff=0)
        dot_esc = Dot(orig + np.array([1.6, 1.6, 0]), radius=0.13, color=CORAL)
        cap_c = view_caption("✗ Bẫy kinh điển: HỢP của trục Ox và Oy KHÔNG là không gian con!", color=CORAL, size=23, y=-3.25, w=8.0)
        cap_c2 = view_caption("(1, 0) + (0, 1) = (1, 1) không nằm trên trục nào cả!", color=GOLD, size=23, y=-4.15, w=8.0)
        self.play(Create(ux_line), Create(uy_line), GrowArrow(u_ax), GrowArrow(v_ay), FadeIn(cap_c), run_time=1.2)
        self.wait(2.5)
        self.play(GrowArrow(uv_esc), FadeIn(dot_esc), FadeIn(cap_c2), run_time=1.1)
        self.wait(8.5)
        clear_except(self, keep)

        # ACT 3 (~34s): 4 shapes in R^3 & 3 Big Sources
        act_banner(self, 3, "Bốn Hình Dạng & Ba Nguồn Chính", "Mọi không gian con quan trọng đều đến từ đâu?", color=LAVENDER, hold=4.5)
        step_cards(self, "Bản đồ không gian con trong đại số tuyến tính", [
            ("Trong ℝ³ chỉ có đúng 4 loại không gian con", "Điểm gốc {0}  ·  Đường thẳng qua gốc\nMặt phẳng qua gốc  ·  Toàn bộ ℝ³.", GOLD),
            ("Nguồn 1 & 2:  Nul(A) và Span{v₁, ..., vₖ}", "Tập nghiệm hệ thuần nhất Ax = 0 luôn là không gian con.\nTập mọi tổ hợp tuyến tính Span luôn tự khép kín!", CYAN),
            ("Nguồn 3:  Giao U ∩ W (nhưng KHÔNG phải hợp!)", "Nếu u, v cùng thuộc cả U lẫn W thì au + bv cũng nằm trong\ncả hai ⇒ giao hai mặt phẳng qua gốc là đường thẳng qua gốc!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.2)
        clear_except(self, keep)

        # ACT 4 (~34s): Matrices, Polynomials & Traffic Flow
        act_banner(self, 4, "Ví Dụ Đa Dạng & Giao Thông", "Không gian con ngoài hình học mũi tên", color=PINK, hold=4.5)
        step_cards(self, "Ba ví dụ thực chiến từ bài học", [
            ("1. Ma trận đối xứng 2×2:  S = {A : Aᵀ = A}", "0ᵀ = 0, (A+B)ᵀ = A+B, (cA)ᵀ = cA ⇒ là không gian con!\nSinh bởi 3 ma trận cơ bản [[1,0],[0,0]], [[0,1],[1,0]], [[0,0],[0,1]].", CYAN),
            ("2. Đa thức triệt tiêu tại 1:  W = {p ∈ P₃ : p(1) = 0}", "0(1)=0 và (ap+bq)(1) = a·0 + b·0 = 0 ⇒ không gian con.\nNếu đổi thành p(1) = 2 thì hỏng ngay vì thiếu đa thức 0!", GOLD),
            ("3. Bảo toàn lưu lượng giao thông (Ax = 0)", "Tại mỗi nút: tổng xe vào = tổng xe ra ⇒ tập phương án\nhợp lệ là Nul(A): chồng hai phương án vẫn cân bằng!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.2)
        clear_except(self, keep)

        # ACT 5 (~28s): Self-check quiz
        act_banner(self, 5, "Câu Hỏi Tự Kiểm Nhanh", "Khi nào tập nghiệm hệ Ax = b là một không gian con?", color=MINT, hold=4.0)
        step_cards(self, "Tự kiểm sau bài học", [
            ("Câu hỏi", "Với ma trận A cỡ m×n và vế phải b ∈ ℝᵐ, tập nghiệm\nS = {x ∈ ℝⁿ : Ax = b} là không gian con khi và chỉ khi nào?", GOLD),
            ("Đáp án chuẩn xác", "Khi và chỉ khi b = 0! Vì muốn S là không gian con thì\n0 ∈ S, thay x = 0 vào Ax = b buộc ta phải có b = A·0 = 0!", MINT),
        ], y_start=1.4, dy=2.65, step_hold=10.5)
        self.wait(4.5)
