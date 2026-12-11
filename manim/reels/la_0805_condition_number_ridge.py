"""Reel: Điều kiện số và hồi quy Ridge — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 08_05)
A_s = np.array([[1.0, 1.0], [1.0, 1.001], [1.0, 0.999]])
b_clean = np.array([2.0, 2.001, 1.999])
b_noisy = np.array([2.001, 2.001, 1.998])
x_ols_c = np.linalg.lstsq(A_s, b_clean, rcond=None)[0]
x_ols_n = np.linalg.lstsq(A_s, b_noisy, rcond=None)[0]
assert np.allclose(x_ols_c, [1.0, 1.0])
assert np.allclose(x_ols_n, [0.5, 1.5], atol=1e-2)

lam = 0.01
x_r_c = np.linalg.solve(A_s.T @ A_s + lam * np.eye(2), A_s.T @ b_clean)
x_r_n = np.linalg.solve(A_s.T @ A_s + lam * np.eye(2), A_s.T @ b_noisy)
assert np.allclose(x_r_c, [0.9983, 0.9983], atol=1e-3)
assert np.allclose(x_r_n, [0.9983, 0.9984], atol=1e-3)

# Example 2: A = [[1,1],[1,1]], b = [2,4], lam = 1 -> x_lam = (1.2, 1.2)
A_d = np.array([[1.0, 1.0], [1.0, 1.0]])
b_d = np.array([2.0, 4.0])
x_d = np.linalg.solve(A_d.T @ A_d + np.eye(2), A_d.T @ b_d)
assert np.allclose(x_d, [1.2, 1.2])


def pill(text, color=GOLD, y=-5.15, size=24):
    t = Text(text, font=SANS, font_size=size, color=color)
    if t.width > 7.4:
        t.scale_to_fit_width(7.4)
    bg = RoundedRectangle(
        width=max(t.width + 0.65, 3.6), height=0.88, corner_radius=0.22,
        color=color, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2
    )
    return VGroup(bg, t).move_to([0, y, 0])


def act_chip(scene, label, color=GOLD, hold=1.4):
    p = pill(label, color=color, y=3.75, size=25)
    scene.play(FadeIn(p, shift=DOWN * 0.15), run_time=0.6)
    scene.wait(hold)
    return p


class ConditionNumberRidge(Scene):
    def construct(self):
        stars = make_starfield(85, seed=805)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · HỒI QUY RIDGE", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Hồi Quy Ridge\nỔn Định Hóa Nghiệm", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~38s): Tiny noise 0.001 blows OLS from (1,1) to (0.5, 1.5)!
        # =====================================================================
        act_chip(self, "1 · Nhiễu 0.001 làm nghiệm nhảy vọt 50%!", CORAL, hold=1.4)
        jump_tr = ValueTracker(0.0)
        orig1 = np.array([-2.15, -2.35, 0.0])
        sc1 = 2.4

        def build_jump():
            s = jump_tr.get_value()
            g = VGroup()
            g.add(Arrow(orig1 + LEFT * 0.3, orig1 + RIGHT * 5.0, color=TEAL, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.03))
            g.add(Arrow(orig1 + DOWN * 0.3, orig1 + UP * 4.7, color=TEAL, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.03))
            # Narrow valley line x1 + x2 = 2
            pA = orig1 + sc1 * np.array([0.2, 1.8, 0.0])
            pB = orig1 + sc1 * np.array([1.8, 0.2, 0.0])
            g.add(DashedLine(pA, pB, color=CYAN, stroke_width=2.4, dash_length=0.14))
            # True OLS (1, 1)
            p_true = orig1 + sc1 * np.array([1.0, 1.0, 0.0])
            g.add(Dot(p_true, radius=0.13, color=MINT))
            g.add(Text("b sạch: (1, 1)", font=SANS, font_size=20, color=MINT).move_to(p_true + RIGHT * 1.15 + UP * 0.15))
            # Perturbed OLS moving along valley to (0.5, 1.5)
            x1 = 1.0 - 0.5 * s
            x2 = 1.0 + 0.5 * s
            p_cur = orig1 + sc1 * np.array([x1, x2, 0.0])
            g.add(Arrow(p_true, p_cur, color=CORAL, stroke_width=4.6, buff=0.12)) if s > 0.06 else None
            g.add(Dot(p_cur, radius=0.14, color=CORAL))
            g.add(Text(f"b' nhiễu: ({x1:.2f}, {x2:.2f})", font=SANS, font_size=21, color=CORAL).move_to([0.2, 2.55, 0]))
            return g

        stage1 = always_redraw(build_jump)
        f1 = pill("Cột gần trùng ⇒ κ(A) ≈ 2400 ⇒ Nhiễu bị khuếch đại!", color=CORAL, y=-5.05, size=21)
        self.play(FadeIn(stage1), FadeIn(f1), run_time=1.0)
        self.wait(5.5)
        self.play(jump_tr.animate.set_value(1.0), run_time=9.0, rate_func=smooth)
        self.wait(8.5)
        self.play(jump_tr.animate.set_value(0.0), run_time=5.0, rate_func=smooth)
        self.play(jump_tr.animate.set_value(1.0), run_time=4.5, rate_func=smooth)
        self.wait(2.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~36s): Geometry of L2 Ridge Penalty — Contours meet Circle
        # =====================================================================
        act_chip(self, "2 · Hình học Ridge: Thêm phạt λ‖x‖²", CYAN, hold=1.4)
        lam_tr = ValueTracker(0.0)
        orig2 = np.array([-1.65, -2.15, 0.0])

        def build_ridge_geom():
            s = lam_tr.get_value()  # 0 (OLS) -> 1 (strong ridge)
            g = VGroup()
            g.add(Arrow(orig2 + LEFT * 0.5, orig2 + RIGHT * 5.0, color=TEAL, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.03))
            g.add(Arrow(orig2 + DOWN * 0.5, orig2 + UP * 4.5, color=TEAL, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.03))
            # Elongated error ellipses centered at OLS = (1.6, 2.8)
            ols_c = orig2 + np.array([1.7, 2.6, 0.0])
            for sc_e in [0.45, 0.85, 1.25]:
                el = Ellipse(width=2.6 * sc_e, height=0.65 * sc_e, color=LAVENDER, stroke_width=2.0, stroke_opacity=0.6)
                el.rotate(-PI / 4).move_to(ols_c)
                g.add(el)
            # Ridge solution pulls smoothly along curved path toward origin
            x_cur = (1 - s) * np.array([1.7, 2.6]) + s * np.array([0.85, 0.95])
            p_cur = orig2 + np.array([x_cur[0], x_cur[1], 0.0])
            r_ball = np.linalg.norm(x_cur)
            g.add(Circle(radius=r_ball, color=CYAN, fill_color=CYAN, fill_opacity=0.14, stroke_width=3.2).move_to(orig2))
            g.add(Dot(ols_c, radius=0.11, color=CORAL))
            g.add(Text("x̂ (OLS)", font=SANS, font_size=19, color=CORAL).move_to(ols_c + RIGHT * 0.85))
            g.add(Dot(p_cur, radius=0.14, color=MINT))
            g.add(Text("x_λ", font=SANS, font_size=22, color=MINT).move_to(p_cur + LEFT * 0.55 + DOWN * 0.25))
            return g

        stage2 = always_redraw(build_ridge_geom)
        f2 = pill("min ‖Ax − b‖² + λ‖x‖²  ⇔  (AᵀA + λI)x = Aᵀb", color=CYAN, y=-5.05, size=22)
        self.play(FadeIn(stage2), FadeIn(f2), run_time=1.0)
        self.wait(5.0)
        self.play(lam_tr.animate.set_value(1.0), run_time=10.5, rate_func=smooth)
        self.wait(7.5)
        self.play(lam_tr.animate.set_value(0.35), run_time=5.5, rate_func=smooth)
        self.wait(4.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~38s): Stabilizing the Sensor Example (OLS vs Ridge λ=0.01)
        # =====================================================================
        act_chip(self, "3 · Thử nghiệm với λ = 0.01: Sai số tan biến!", MINT, hold=1.4)
        # Side-by-side comparison bars for x1, x2 under clean b vs noisy b'
        cL = RoundedRectangle(width=3.35, height=4.4, corner_radius=0.22, color=CORAL, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.6).move_to([-1.95, -0.35, 0])
        hL = Text("OLS (λ = 0)", font=SANS, font_size=24, color=CORAL).move_to([-1.95, 1.35, 0])
        tL1 = Text("b sạch:\n(1.00, 1.00)", font=SANS, font_size=21, color=WHITE).move_to([-1.95, 0.25, 0])
        tL2 = Text("b' nhiễu:\n(0.50, 1.50)", font=SANS, font_size=22, color=CORAL).move_to([-1.95, -1.05, 0])
        sL = Text("Lệch 50%! ✗", font=SANS, font_size=22, color=CORAL).move_to([-1.95, -2.05, 0])

        cR = RoundedRectangle(width=3.35, height=4.4, corner_radius=0.22, color=MINT, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.6).move_to([1.95, -0.35, 0])
        hR = Text("Ridge (λ = 0.01)", font=SANS, font_size=24, color=MINT).move_to([1.95, 1.35, 0])
        tR1 = Text("b sạch:\n(0.9983, 0.9983)", font=SANS, font_size=20, color=WHITE).move_to([1.95, 0.25, 0])
        tR2 = Text("b' nhiễu:\n(0.9983, 0.9984)", font=SANS, font_size=20, color=MINT).move_to([1.95, -1.05, 0])
        sR = Text("Trùng khít! ✓", font=SANS, font_size=22, color=MINT).move_to([1.95, -2.05, 0])

        f3 = pill("Thêm 0.01·I khử hoàn toàn độ nhạy với nhiễu!", color=MINT, y=-5.05, size=22)
        self.play(FadeIn(cL), FadeIn(hL), FadeIn(tL1), FadeIn(tL2), FadeIn(sL), FadeIn(f3), run_time=1.4)
        self.wait(8.5)
        self.play(FadeIn(cR, shift=LEFT * 0.2), FadeIn(hR), FadeIn(tR1), FadeIn(tR2), FadeIn(sR), run_time=1.4)
        self.wait(22.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~38s): Bias-Variance & Singular Value Filter σ² / (σ² + λ)
        # =====================================================================
        act_chip(self, "4 · Bộ lọc thông minh: σ² / (σ² + λ)", LAVENDER, hold=1.4)
        l4_tr = ValueTracker(0.05)
        orig4 = np.array([-2.95, -2.35, 0.0])
        sx4, sy4 = 1.95, 3.6

        def build_filter():
            lv = l4_tr.get_value()
            g = VGroup()
            g.add(Arrow(orig4 + LEFT * 0.2, orig4 + RIGHT * 6.3, color=TEAL, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.03))
            g.add(Arrow(orig4 + DOWN * 0.2, orig4 + UP * 4.2, color=TEAL, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.03))
            # Reference y = 1 line
            g.add(DashedLine(orig4 + [0, sy4, 0], orig4 + [6.0, sy4, 0], color=GOLD, stroke_width=1.8, dash_length=0.14))
            sigs = np.linspace(0.0, 3.0, 90)
            pts = [orig4 + np.array([sg * sx4, (sg ** 2 / (sg ** 2 + lv)) * sy4, 0.0]) for sg in sigs]
            g.add(VMobject(color=CYAN, stroke_width=4.8).set_points_as_corners(pts))
            # Highlight small sigma (noise) vs large sigma (signal)
            p_n = orig4 + np.array([0.25 * sx4, (0.25 ** 2 / (0.25 ** 2 + lv)) * sy4, 0.0])
            p_s = orig4 + np.array([2.4 * sx4, (2.4 ** 2 / (2.4 ** 2 + lv)) * sy4, 0.0])
            g.add(Dot(p_n, radius=0.12, color=CORAL))
            g.add(Dot(p_s, radius=0.12, color=MINT))
            g.add(Text("σ nhỏ (nhiễu) → 0", font=SANS, font_size=19, color=CORAL).move_to(p_n + RIGHT * 1.45 + DOWN * 0.25))
            g.add(Text("σ lớn (tín hiệu) ≈ 1", font=SANS, font_size=19, color=MINT).move_to(p_s + LEFT * 1.2 + DOWN * 0.45))
            g.add(Text(f"λ = {lv:.2f}", font=SANS, font_size=26, color=GOLD).move_to([0, 2.55, 0]))
            return g

        stage4 = always_redraw(build_filter)
        f4 = pill("Đánh đổi Bias–Variance: chọn λ qua Cross-Validation", color=LAVENDER, y=-5.05, size=21)
        self.play(FadeIn(stage4), FadeIn(f4), run_time=1.0)
        self.wait(4.5)
        self.play(l4_tr.animate.set_value(2.5), run_time=12.0, rate_func=smooth)
        self.wait(6.5)
        self.play(l4_tr.animate.set_value(0.35), run_time=7.5, rate_func=smooth)
        self.wait(3.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~32s): Quick Self-Check — 3x5 wide matrix: OLS vs Ridge
        # =====================================================================
        act_chip(self, "5 · Tự kiểm: Ma trận rộng 3 × 5", PINK, hold=1.4)
        q5 = pill("A cỡ 3 × 5 (ít phương trình hơn ẩn)", color=GOLD, y=1.85, size=23)
        b_ols = RoundedRectangle(width=6.9, height=1.30, corner_radius=0.20, color=CORAL, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.6).move_to([0, 0.05, 0])
        t_ols = Text("AᵀA (5×5, hạng ≤ 3): Suy biến → Vô số nghiệm", font=SANS, font_size=21, color=CORAL).move_to(b_ols)
        b_rid = RoundedRectangle(width=6.9, height=1.30, corner_radius=0.20, color=MINT, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.6).move_to([0, -1.80, 0])
        t_rid = Text("AᵀA + λI₅ (λ > 0): Khả nghịch → DUY NHẤT ✓", font=SANS, font_size=21, color=MINT).move_to(b_rid)
        f5 = pill("Với mọi λ > 0, nghiệm Ridge luôn tồn tại duy nhất!", color=PINK, y=-5.05, size=22)

        self.play(FadeIn(q5), FadeIn(f5), run_time=1.2)
        self.wait(6.5)
        self.play(FadeIn(b_ols, shift=UP * 0.15), FadeIn(t_ols), run_time=1.2)
        self.wait(6.5)
        self.play(FadeIn(b_rid, shift=UP * 0.15), FadeIn(t_rid), run_time=1.2)
        self.wait(12.0)
        clear_except(self, keep, rt=0.8)
        self.wait(1.0)
