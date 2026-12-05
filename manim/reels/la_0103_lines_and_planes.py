"""Reel LA 01-03 (>= 3 phút): Đường thẳng (tham số) & Mặt phẳng (vector pháp tuyến)."""
import math
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import act_banner, step_cards, clear_except

# Verify distance from Q=(3, 5, 2) to plane 2x - y + 2z = 5 -> |6 - 5 + 4 - 5|/3 = 0 (on plane);
# Q=(4, 2, 5): |8 - 2 + 10 - 5| / sqrt(4+1+4) = 11 / 3 = 3.667
dist_check = abs(2*4 - 2 + 2*5 - 5) / math.sqrt(4 + 1 + 4)
assert abs(dist_check - 11.0/3.0) < 1e-6

class LinesAndPlanes(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1103)
        self.add(stars)
        badge = view_caption("CHƯƠNG 1 · BÀI 03 · ĐƯỜNG THẲNG & MẶT PHẲNG", color=GOLD, size=22, y=6.75)
        title = gradient_serif("Đường Thẳng Tham Số\n& Mặt Phẳng Pháp Tuyến", size=46, colors=(CYAN, LAVENDER, PINK), y=5.45)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.5)

        # ACT 1: Two Ways to Describe Flat Objects in R^n (~36s)
        act_banner(self, 1, "Hai Ngôn Ngữ Mô Tả Vật Thể Phẳng", "Cách 1: Kể tên mọi điểm sinh ra nó (Tham số) · Cách 2: Đặt ràng buộc vuông góc (Pháp tuyến)!", color=GOLD, hold=5.0)
        step_cards(self, "Đường thẳng, Mặt phẳng & Siêu phẳng trong ℝⁿ", [
            ("1. Đường thẳng dạng tham số: x(t) = p₀ + t·v", "Bắt đầu tại điểm p₀ rồi đi theo hướng v với 'thời gian' t ∈ ℝ.\nChỉ cần 1 tham số t → vật thể 1 chiều (dù nằm trong ℝ³, ℝ¹⁰ hay ℝ¹⁰⁰!).", CYAN),
            ("2. Mặt phẳng dạng pháp tuyến: n · (x − p₀) = 0", "Tập mọi điểm x sao cho vectơ (x − p₀) VUÔNG GÓC với pháp tuyến n!\nKhai triển thành: n₁x₁ + n₂x₂ + n₃x₃ = d (chính là 1 phương trình tuyến tính!).", PINK),
            ("3. Siêu phẳng trong Học máy (SVM / Logistic)", "Trong ℝⁿ, 1 phương trình w · x + b = 0 cắt đôi toàn bộ không gian!\nVector trọng số w chính là PHÁP TUYẾN vuông góc với ranh giới quyết định!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        # ACT 2: Live Parametric Line Tracing + Normal Vector Orthogonality (~48s)
        act_banner(self, 2, "Trực Quan Hóa x(t) = p₀ + t·v & Pháp Tuyến n", "Xem điểm x(t) trượt theo thời gian t và kiểm tra góc vuông với n!", color=CYAN, hold=4.5)
        stage = make_projection_stage(size=5.4, center_y=0.45, grid_n=6, active_edges=("bottom", "left"))
        O = np.array([-0.4, -0.35, 0.0])
        sc = 0.85
        def pt(x, y): return O + np.array([x * sc, y * sc, 0.0])

        p0 = np.array([0.0, 1.0])
        v_dir = np.array([1.2, 0.6])
        n_dir = np.array([-0.6, 1.2])  # strictly perpendicular to v_dir (dot = 0!)
        assert abs(np.dot(v_dir, n_dir)) < 1e-9

        full_line = Line(pt(*(p0 - 2.2*v_dir)), pt(*(p0 + 2.2*v_dir)), color=TEAL, stroke_width=2.6, stroke_opacity=0.65)
        p0_dot = Dot(pt(*p0), radius=0.09, color=GOLD)
        p0_lbl = Text("p₀", font=SANS, font_size=21, color=GOLD).next_to(p0_dot, DOWN, buff=0.12)
        n_arr = Arrow(pt(*p0), pt(*(p0 + 1.1*n_dir)), buff=0, color=PINK, stroke_width=4.8)
        n_lbl = Text("n (pháp tuyến)", font=SANS, font_size=20, color=PINK).next_to(pt(*(p0 + 1.1*n_dir)), UP, buff=0.1)
        self.play(FadeIn(stage), Create(full_line), FadeIn(p0_dot), FadeIn(p0_lbl), GrowArrow(n_arr), FadeIn(n_lbl), run_time=1.3)

        t_trk = ValueTracker(-1.6)
        def get_tracer():
            tv = t_trk.get_value()
            cur = p0 + tv * v_dir
            dp = float(np.dot(n_dir, cur - p0))
            g = VGroup(
                Arrow(pt(*p0), pt(*cur), buff=0, color=CYAN, stroke_width=4.5) if abs(tv) > 0.08 else VGroup(),
                Dot(pt(*cur), radius=0.15, color=MINT).set_opacity(0.35),
                Dot(pt(*cur), radius=0.085, color=WHITE),
                Text(f"t = {tv:+.2f}   |   x(t) = p₀ + ({tv:+.2f})·v", font=SANS, font_size=25, color=CYAN).move_to([0, -3.15, 0]),
                Text(f"Tích vô hướng n · (x(t) − p₀) = {dp:.2f}  (LUÔN = 0!)", font=SANS, font_size=24, color=MINT).move_to([0, -3.85, 0]),
            )
            return g

        tr = always_redraw(get_tracer)
        self.add(tr)
        self.play(t_trk.animate.set_value(0.0), run_time=4.5, rate_func=linear)
        self.wait(3.5)
        self.play(t_trk.animate.set_value(1.8), run_time=5.5, rate_func=smooth)
        m_ok = view_caption("Mọi điểm trên đường/mặt phẳng đều vuông góc hoàn toàn với pháp tuyến n!", color=GOLD, size=23, y=-4.85)
        self.play(FadeIn(m_ok), run_time=0.6)
        self.wait(6.5)
        clear_except(self, keep)

        # ACT 3: Worked Hand Calculation (Point-to-Plane Distance in R^3) (~38s)
        act_banner(self, 3, "Tự Tay Tính Khoảng Cách Từ Điểm Đến Mặt Phẳng", "Khoảng cách từ Q = (4, 2, 5) đến mặt phẳng 2x − y + 2z = 5", color=LAVENDER, hold=4.5)
        step_cards(self, "Công thức hình chiếu lên phương pháp tuyến n", [
            ("Bước 1 · Đọc vector pháp tuyến n và độ dài ‖n‖", "Từ phương trình 2x − y + 2z − 5 = 0 ⇒ n = (2, −1, 2).\nĐộ dài ‖n‖ = √(2² + (−1)² + 2²) = √9 = 3!", CYAN),
            ("Bước 2 · Thay tọa độ Q = (4, 2, 5) vào vế trái", "|2(4) − 1(2) + 2(5) − 5| = |8 − 2 + 10 − 5| = |11| = 11.", GOLD),
            ("Bước 3 · Chia cho ‖n‖ để ra khoảng cách vuông góc", "d(Q, P) = |n · Q − d| / ‖n‖ = 11 / 3 ≈ 3.67!\nChính là độ dài hình chiếu của (Q − p₀) lên vector đơn vị n / ‖n‖!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        # ACT 4: Intersection of Two Planes = A Line (Bridge to Systems Ax = b!) (~36s)
        act_banner(self, 4, "Cầu Nối Sang Hệ Phương Trình Tuyến Tính", "Mỗi phương trình là 1 mặt phẳng — nghiệm của hệ chính là phần GIAO nhau!", color=PINK, hold=4.5)
        step_cards(self, "Hình học của hệ phương trình trong ℝ³", [
            ("1 phương trình (a₁x + a₂y + a₃z = b)", "Định nghĩa 1 mặt phẳng (2 chiều tự do trong ℝ³).", CYAN),
            ("2 phương trình (2 mặt phẳng không song song)", "Giao tuyến là 1 ĐƯỜNG THẲNG (1 biến tự do t)!\nVector chỉ phương của giao tuyến chính là tích có hướng n₁ × n₂!", GOLD),
            ("3 phương trình (3 mặt phẳng tổng quát)", "Cắt nhau tại ĐÚNG 1 ĐIỂM duy nhất (nghiệm duy nhất của Ax = b)!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        # ACT 5: Quick Self-Check Quiz (~32s)
        act_banner(self, 5, "Câu Hỏi Tự Kiểm Nhanh", "Kiểm tra nhanh 2 mặt phẳng vuông góc", color=MINT, hold=4.0)
        step_cards(self, "Tự kiểm sau bài học", [
            ("Câu hỏi", "Hai mặt phẳng P₁: x + 2y − z = 4 và P₂: 2x − y + 0·z = 7\ncó VUÔNG GÓC với nhau không? Làm sao kiểm tra trong 3 giây?", GOLD),
            ("Đáp án chuẩn xác", "Lấy tích vô hướng 2 pháp tuyến: n₁ · n₂ = (1)(2) + (2)(−1) + (−1)(0) = 0!\nVì n₁ ⊥ n₂ nên hai mặt phẳng VUÔNG GÓC với nhau hoàn toàn!", MINT),
        ], y_start=1.4, dy=2.65, step_hold=11.0)
        self.wait(5.0)
