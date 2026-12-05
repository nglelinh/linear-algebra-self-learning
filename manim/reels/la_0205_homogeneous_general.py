"""Reel LA 02-05 (>= 3 phút): Hệ thuần nhất Ax = 0 & Cấu trúc nghiệm tổng quát x = x_p + x_h."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import act_banner, step_cards, clear_except

class HomogeneousGeneralSolution(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1205)
        self.add(stars)
        badge = view_caption("CHƯƠNG 2 · BÀI 05 · HỆ THUẦN NHẤT & NGHIỆM TỔNG QUÁT", color=GOLD, size=21, y=6.75)
        title = gradient_serif("Cấu Trúc Nghiệm:\nx = xₚ + xₕ (Dịch Chuyển)", size=45, colors=(CYAN, LAVENDER, PINK), y=5.45)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.5)

        act_banner(self, 1, "Hệ Thuần Nhất Ax = 0 Đặc Biệt Ở Đâu?", "Luôn có ít nhất nghiệm tầm thường x = 0 — tập nghiệm là Không gian con!", color=GOLD, hold=5.0)
        step_cards(self, "Ba tính chất vàng của hệ thuần nhất Ax = 0", [
            ("1. Không bao giờ vô nghiệm!", "Thay x = 0 luôn cho A·0 = 0 (nghiệm tầm thường).\nCâu hỏi thực sự là: có nghiệm KHÁC 0 (không tầm thường) hay không?", CYAN),
            ("2. Tập nghiệm là Không gian hạch Null(A)", "Nếu u, v đều là nghiệm của Ax = 0 thì c₁u + c₂v CŨNG là nghiệm!\nVì A(c₁u + c₂v) = c₁(Au) + c₂(Av) = 0 + 0 = 0.", GOLD),
            ("3. Định lý Cấu trúc Nghiệm Tổng Quát", "Mọi nghiệm của Ax = b đều có dạng:  x = xₚ + xₕ!\nTrong đó xₚ là 1 nghiệm riêng của Ax = b, còn xₕ ∈ Null(A)!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        act_banner(self, 2, "Hình Học: Tập Nghiệm Ax = b Là Phép Tịnh Tiến Null(A)!", "Dịch song song đường thẳng Ax = 0 đi qua gốc O theo vectơ nghiệm riêng xₚ!", color=CYAN, hold=4.5)
        stage = make_projection_stage(size=5.4, center_y=0.45, grid_n=6, active_edges=("bottom", "left"))
        O = np.array([-0.6, -0.35, 0.0])
        sc = 0.78
        def pt(x, y): return O + np.array([x * sc, y * sc, 0.0])

        # Null(A): x - 2y = 0 -> direction (2, 1) through origin
        v_h = np.array([2.0, 1.0])
        xp = np.array([0.0, 2.0])  # shifts x - 2y = 0 to x - 2y = -4!
        null_line = Line(pt(*(-1.3*v_h)), pt(*(1.6*v_h)), color=CYAN, stroke_width=4.0)
        null_lbl = Text("Null(A): Ax = 0 (qua gốc O)", font=SANS, font_size=20, color=CYAN).move_to(pt(1.2, -0.3))
        o_dot = Dot(pt(0, 0), radius=0.085, color=WHITE)
        self.play(FadeIn(stage), Create(null_line), FadeIn(null_lbl), FadeIn(o_dot), run_time=1.2)

        # Animate shifting a parallel copy of Null(A) by t * xp!
        t_trk = ValueTracker(0.0)
        def get_shift():
            t = t_trk.get_value()
            sh = t * xp
            p_line = Line(pt(*(-1.3*v_h + sh)), pt(*(1.6*v_h + sh)), color=PINK, stroke_width=4.5)
            arr = Arrow(pt(0, 0), pt(*sh), buff=0, color=GOLD, stroke_width=4.5) if t > 0.06 else VGroup()
            lbl_s = Text("Đang tịnh tiến theo xₚ..." if t < 0.95 else "Ax = b: x = xₚ + Null(A) (SONG SONG!)", font=SANS, font_size=24, color=PINK if t > 0.95 else GOLD)
            if lbl_s.width > 7.9: lbl_s.scale_to_fit_width(7.9)
            lbl_s.move_to([0, -3.25, 0])
            return VGroup(p_line, arr, lbl_s)

        sh_v = always_redraw(get_shift)
        self.add(sh_v)
        self.wait(3.5)
        self.play(t_trk.animate.set_value(1.0), run_time=6.0, rate_func=smooth)

        # Show sample point x = xp + 0.8*v_h
        ex_pt = xp + 0.8 * v_h
        arr_xh = Arrow(pt(*xp), pt(*ex_pt), buff=0, color=MINT, stroke_width=4.2)
        ex_dot = Dot(pt(*ex_pt), radius=0.095, color=WHITE)
        ex_lbl = Text("x = xₚ + xₕ", font=SANS, font_size=21, color=MINT).next_to(ex_dot, UP, buff=0.14)
        self.play(GrowArrow(arr_xh), FadeIn(ex_dot), FadeIn(ex_lbl), run_time=1.2)
        m_ok = view_caption("Mọi nghiệm của Ax = b nằm trên đường thẳng SONG SONG với Null(A)!", color=MINT, size=23, y=-4.35)
        self.play(FadeIn(m_ok), run_time=0.6)
        self.wait(6.5)
        clear_except(self, keep)

        act_banner(self, 3, "Tự Tay Tách x = xₚ + xₕ", "Hệ 1 phương trình 3 ẩn: x₁ − 2x₂ + 3x₃ = 6", color=LAVENDER, hold=4.5)
        step_cards(self, "Tách gọn thành 1 nghiệm riêng + tổ hợp 2 vectơ nền", [
            ("Bước 1 · Đặt 2 biến tự do x₂ = s, x₃ = t", "Rút biến trụ x₁ = 6 + 2s − 3t.", CYAN),
            ("Bước 2 · Tách phần hằng số (xₚ) và phần tham số (xₕ)", "x = (6, 0, 0)  +  s·(2, 1, 0)  +  t·(−3, 0, 1)!\n• Nghiệm riêng xₚ = (6, 0, 0) thỏa 6 − 0 + 0 = 6.", GOLD),
            ("Bước 3 · Kiểm tra xₕ ∈ Null(A)", "• Với v₁ = (2, 1, 0): 2 − 2(1) + 0 = 0 ✓\n• Với v₂ = (−3, 0, 1): −3 − 0 + 3(1) = 0 ✓!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        act_banner(self, 4, "Tại Sao Cấu Trúc x = xₚ + xₕ Xuất Hiện Khắp Toán Học?", "Không chỉ trong Đại số tuyến tính — mà cả Phương trình Vi phân (ODE)!", color=PINK, hold=4.5)
        step_cards(self, "Một nguyên lý chung cho mọi toán tử tuyến tính L", [
            ("1. Hệ đại số tuyến tính: Ax = b", "Nghiệm tổng quát = 1 nghiệm riêng xₚ + Không gian nghiệm thuần nhất Ax = 0!", CYAN),
            ("2. Phương trình vi phân tuyến tính: y'' + p y' + q y = g(t)", "Nghiệm tổng quát y(t) = yₚ(t) + yₕ(t) — Y HỆT về cấu trúc đại số!\nVì phép lấy đạo hàm cũng là một toán tử tuyến tính!", GOLD),
            ("3. Điều kiện nghiệm duy nhất cực gọn", "Ax = b có nghiệm duy nhất  ⇔  Null(A) = {0} (chỉ có nghiệm tầm thường)!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        act_banner(self, 5, "Câu Hỏi Tự Kiểm Nhanh", "Phát hiện lỗi sai về không gian con", color=MINT, hold=4.0)
        step_cards(self, "Tự kiểm sau bài học", [
            ("Câu hỏi", "Nếu b ≠ 0, tập nghiệm của hệ KHÔNG thuần nhất Ax = b\ncó phải là một không gian con (subspace) của ℝⁿ không?", GOLD),
            ("Đáp án chuẩn xác", "KHÔNG! Vì nó KHÔNG chứa vectơ không 0 (A·0 = 0 ≠ b)!\nNó là một KHÔNG GIAN AFFINE (không gian con Null(A) bị tịnh tiến khỏi gốc O)!", CORAL),
        ], y_start=1.4, dy=2.65, step_hold=11.0)
        self.wait(5.0)
