"""Reel: Hồi quy tuyến tính và khớp đa thức — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 08_03)
t_p = np.array([-1.0, 0.0, 1.0, 2.0])
y_p = np.array([3.0, 1.0, 2.0, 5.0])
A_p = np.column_stack([np.ones_like(t_p), t_p, t_p ** 2])
coef_p = np.linalg.solve(A_p.T @ A_p, A_p.T @ y_p)
assert np.allclose(coef_p, [1.15, -0.55, 1.25])
r_p = y_p - A_p @ coef_p
assert np.isclose(np.dot(r_p, r_p), 0.05)
R2_p = 1.0 - np.dot(r_p, r_p) / np.sum((y_p - y_p.mean()) ** 2)
assert np.isclose(R2_p, 1.0 - 0.05 / 8.75)

# Periodic fit: t = 0, pi/2, pi, 3pi/2, y = 4, 2, 0, 1 -> a=1.75, b=2, c=0.5
t_w = np.array([0.0, np.pi / 2, np.pi, 1.5 * np.pi])
y_w = np.array([4.0, 2.0, 0.0, 1.0])
A_w = np.column_stack([np.ones(4), np.cos(t_w), np.sin(t_w)])
coef_w = np.linalg.solve(A_w.T @ A_w, A_w.T @ y_w)
assert np.allclose(coef_w, [1.75, 2.0, 0.5])

# Overfitting dataset: 9 noisy points from sin(pi*t)
rng = np.random.default_rng(803)
t_ov = np.linspace(0.0, 1.0, 9)
y_ov = np.sin(np.pi * t_ov) + np.array([0.04, -0.09, 0.08, -0.06, 0.05, -0.07, 0.09, -0.05, 0.03])
c_deg1 = np.polyfit(t_ov, y_ov, 1)
c_deg3 = np.polyfit(t_ov, y_ov, 3)
c_deg8 = np.polyfit(t_ov, y_ov, 8)
assert np.max(np.abs(np.polyval(c_deg8, t_ov) - y_ov)) < 1e-6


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


class LinearRegressionPolyFit(Scene):
    def construct(self):
        stars = make_starfield(85, seed=803)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · HỒI QUY & ĐA THỨC", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Khớp Đường Cong\n& Bẫy Quá Khớp", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~38s): Line -> Parabola morph on (-1,3),(0,1),(1,2),(2,5)
        # =====================================================================
        act_chip(self, "1 · Tuyến tính theo tham số: Khớp parabol", CYAN, hold=1.4)
        morph1 = ValueTracker(0.0)
        orig1 = np.array([-0.75, -2.55, 0.0])
        sx1, sy1 = 1.65, 0.90

        # Line fit to same 4 points: y = 2.4 + 0.7t
        A_lin = np.column_stack([np.ones_like(t_p), t_p])
        c_lin = np.linalg.solve(A_lin.T @ A_lin, A_lin.T @ y_p)

        def build_act1():
            s = morph1.get_value()
            g = VGroup()
            g.add(Arrow(orig1 + LEFT * 2.4, orig1 + RIGHT * 4.4, color=TEAL, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.03))
            g.add(Arrow(orig1 + DOWN * 0.4, orig1 + UP * 5.2, color=TEAL, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.03))
            ts = np.linspace(-1.25, 2.25, 80)
            pts = []
            for tv in ts:
                y1 = c_lin[0] + c_lin[1] * tv
                y2 = coef_p[0] + coef_p[1] * tv + coef_p[2] * tv ** 2
                yv = (1 - s) * y1 + s * y2
                pts.append(orig1 + np.array([tv * sx1, yv * sy1, 0.0]))
            col = MINT if s > 0.85 else CYAN
            g.add(VMobject(color=col, stroke_width=4.8).set_points_as_corners(pts))
            sse = 0.0
            for ti, yi in zip(t_p, y_p):
                y_pred = (1 - s) * (c_lin[0] + c_lin[1] * ti) + s * (coef_p[0] + coef_p[1] * ti + coef_p[2] * ti ** 2)
                sse += (yi - y_pred) ** 2
                pd = orig1 + np.array([ti * sx1, yi * sy1, 0.0])
                pl = orig1 + np.array([ti * sx1, y_pred * sy1, 0.0])
                g.add(Line(pd, pl, color=CORAL, stroke_width=3.0))
                g.add(Dot(pd, radius=0.11, color=GOLD))
            r2 = 1.0 - sse / 8.75
            g.add(Text(f"‖r‖² = {sse:.2f}   |   R² = {r2:.3f}", font=SANS, font_size=23, color=col).move_to([0, 2.55, 0]))
            return g

        stage1 = always_redraw(build_act1)
        f1 = pill("y = x₁ + x₂t + x₃t²  (tuyến tính theo x₁, x₂, x₃)", color=CYAN, y=-5.05, size=22)
        self.play(FadeIn(stage1), FadeIn(f1), run_time=1.0)
        self.wait(6.0)
        f1b = pill("y = 1.15 − 0.55t + 1.25t²  |  R² = 0.994", color=MINT, y=-5.05, size=23)
        self.play(morph1.animate.set_value(1.0), ReplacementTransform(f1, f1b), run_time=9.5, rate_func=smooth)
        self.wait(8.0)
        self.play(morph1.animate.set_value(0.0), run_time=4.5, rate_func=smooth)
        self.play(morph1.animate.set_value(1.0), run_time=4.0, rate_func=smooth)
        self.wait(2.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~36s): Periodic Wave Fit y = a + b cos t + c sin t
        # =====================================================================
        act_chip(self, "2 · Khớp hàm tuần hoàn (cos, sin)", MINT, hold=1.4)
        w_tr = ValueTracker(0.0)
        orig2 = np.array([-3.0, -2.05, 0.0])
        sx2, sy2 = 0.95, 0.92

        def build_wave():
            s = w_tr.get_value()
            g = VGroup()
            g.add(Arrow(orig2 + LEFT * 0.2, orig2 + RIGHT * 6.4, color=TEAL, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.03))
            g.add(Arrow(orig2 + DOWN * 0.8, orig2 + UP * 4.5, color=TEAL, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.03))
            ts = np.linspace(0, 2 * PI, 100)
            pts = []
            for tv in ts:
                yv = 1.75 + s * (2.0 * np.cos(tv) + 0.5 * np.sin(tv))
                pts.append(orig2 + np.array([tv * sx2, yv * sy2, 0.0]))
            g.add(VMobject(color=MINT if s > 0.85 else LAVENDER, stroke_width=4.6).set_points_as_corners(pts))
            for ti, yi in zip(t_w, y_w):
                yp = 1.75 + s * (2.0 * np.cos(ti) + 0.5 * np.sin(ti))
                pd = orig2 + np.array([ti * sx2, yi * sy2, 0.0])
                pl = orig2 + np.array([ti * sx2, yp * sy2, 0.0])
                g.add(Line(pd, pl, color=CORAL, stroke_width=3.0))
                g.add(Dot(pd, radius=0.11, color=GOLD))
            return g

        stage2 = always_redraw(build_wave)
        f2 = pill("y = a + b cos(t) + c sin(t)  →  3 cột trực giao!", color=MINT, y=-5.05, size=22)
        self.play(FadeIn(stage2), FadeIn(f2), run_time=1.0)
        self.wait(5.5)
        f2b = pill("y = 1.75 + 2 cos(t) + 0.5 sin(t)", color=GOLD, y=-5.05, size=24)
        self.play(w_tr.animate.set_value(1.0), ReplacementTransform(f2, f2b), run_time=9.5, rate_func=smooth)
        self.wait(8.0)
        self.play(w_tr.animate.set_value(0.2), run_time=4.5, rate_func=smooth)
        self.play(w_tr.animate.set_value(1.0), run_time=4.0, rate_func=smooth)
        self.wait(2.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~38s): R² = 1 - ||r||² / ||y - y_bar||² visual variance bar
        # =====================================================================
        act_chip(self, "3 · Hệ số xác định R² đo gì?", GOLD, hold=1.4)
        r2_tr = ValueTracker(0.0)

        def build_r2():
            s = r2_tr.get_value()
            g = VGroup()
            # Visual variance decomposition bar (total = 13.2, explained = 12.1*s, residual = 13.2 - 12.1*s)
            total_w = 6.6
            exp_frac = 0.917 * s
            w_exp = max(0.05, total_w * exp_frac)
            w_res = max(0.05, total_w - w_exp)
            y_bar = 0.85
            x0 = -total_w / 2
            b_exp = RoundedRectangle(width=w_exp, height=1.15, corner_radius=0.14, color=MINT, fill_color=MINT, fill_opacity=0.38, stroke_width=2.6)
            b_exp.move_to([x0 + w_exp / 2, y_bar, 0])
            b_res = RoundedRectangle(width=w_res, height=1.15, corner_radius=0.14, color=CORAL, fill_color=CORAL, fill_opacity=0.38, stroke_width=2.6)
            b_res.move_to([x0 + w_exp + w_res / 2, y_bar, 0])
            g.add(b_exp, b_res)
            g.add(Text("Tổng biến thiên ‖y − ȳ1‖² = 13.2", font=SANS, font_size=22, color=CYAN).move_to([0, y_bar + 1.15, 0]))
            g.add(Text(f"Giải thích: {exp_frac * 100:.1f}%", font=SANS, font_size=22, color=MINT).move_to([-1.6, y_bar - 1.15, 0]))
            g.add(Text(f"Phần dư: {(1 - exp_frac) * 100:.1f}%", font=SANS, font_size=22, color=CORAL).move_to([1.9, y_bar - 1.15, 0]))

            # Pythagoras triangle below showing orthogonality of (y_hat - y_bar) perp (y - y_hat)
            pA = np.array([-1.8, -2.85, 0.0])
            pB = pA + np.array([3.6 * max(0.08, np.sqrt(exp_frac)), 0.0, 0.0])
            pC = pB + np.array([0.0, 2.2 * np.sqrt(max(0.01, 1 - exp_frac)), 0.0])
            g.add(Arrow(pA, pB, color=MINT, stroke_width=4.8, buff=0))
            g.add(Arrow(pB, pC, color=CORAL, stroke_width=4.8, buff=0))
            g.add(Arrow(pA, pC, color=GOLD, stroke_width=5.0, buff=0))
            g.add(Text(f"R² = {exp_frac:.3f}", font=SANS, font_size=30, color=GOLD).move_to([0, -3.55, 0]))
            return g

        stage3 = always_redraw(build_r2)
        f3 = pill("R² = 1 − ‖y − A x̂‖² / ‖y − ȳ1‖²  ∈ [0, 1]", color=GOLD, y=-5.05, size=22)
        self.play(FadeIn(stage3), FadeIn(f3), run_time=1.0)
        self.wait(5.0)
        self.play(r2_tr.animate.set_value(1.0), run_time=10.5, rate_func=smooth)
        self.wait(8.5)
        self.play(r2_tr.animate.set_value(0.5), run_time=5.0, rate_func=smooth)
        self.play(r2_tr.animate.set_value(1.0), run_time=4.5, rate_func=smooth)
        self.wait(2.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~38s): Overfitting Trap — Degree 1 -> 3 -> 8 on noisy sin(pi*t)
        # =====================================================================
        act_chip(self, "4 · Cảnh báo: Bẫy quá khớp (Overfitting)", CORAL, hold=1.4)
        deg_tr = ValueTracker(0.0)  # 0=deg1, 1=deg3, 2=deg8
        orig4 = np.array([-3.0, -1.95, 0.0])
        sx4, sy4 = 6.0, 2.6

        def build_overfit():
            u = deg_tr.get_value()
            g = VGroup()
            g.add(Arrow(orig4 + LEFT * 0.2, orig4 + RIGHT * 6.4, color=TEAL, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.03))
            g.add(Arrow(orig4 + DOWN * 1.1, orig4 + UP * 4.0, color=TEAL, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.03))
            ts = np.linspace(0.0, 1.0, 140)
            # True dashed curve sin(pi*t)
            true_pts = [orig4 + np.array([tv * sx4, np.sin(np.pi * tv) * sy4, 0.0]) for tv in ts]
            g.add(VMobject(color=TEAL, stroke_width=2.2, stroke_opacity=0.5).set_points_as_corners(true_pts))

            pts = []
            for tv in ts:
                y1 = np.polyval(c_deg1, tv)
                y3 = np.polyval(c_deg3, tv)
                y8 = np.clip(np.polyval(c_deg8, tv), -0.45, 1.55)
                if u <= 1.0:
                    yv = (1 - u) * y1 + u * y3
                else:
                    w = u - 1.0
                    yv = (1 - w) * y3 + w * y8
                pts.append(orig4 + np.array([tv * sx4, yv * sy4, 0.0]))
            if u < 0.5:
                col, lbl = LAVENDER, "Bậc 1: Thiếu khớp (Underfit)"
            elif u < 1.5:
                col, lbl = MINT, "Bậc 3: Khớp đẹp (Vừa đủ ✓)"
            else:
                col, lbl = CORAL, "Bậc 8: R² = 1 nhưng QUÁ KHỚP! ✗"
            g.add(VMobject(color=col, stroke_width=4.6).set_points_as_corners(pts))
            for ti, yi in zip(t_ov, y_ov):
                g.add(Dot(orig4 + np.array([ti * sx4, yi * sy4, 0.0]), radius=0.09, color=GOLD))
            g.add(Text(lbl, font=SANS, font_size=23, color=col).move_to([0, 2.55, 0]))
            return g

        stage4 = always_redraw(build_overfit)
        f4 = pill("Thêm cột luôn tăng R² — cần kiểm tra dữ liệu mới!", color=CORAL, y=-5.05, size=21)
        self.play(FadeIn(stage4), FadeIn(f4), run_time=1.0)
        self.wait(4.5)
        self.play(deg_tr.animate.set_value(1.0), run_time=7.0, rate_func=smooth)
        self.wait(5.5)
        self.play(deg_tr.animate.set_value(2.0), run_time=8.5, rate_func=smooth)
        self.wait(9.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~32s): Quick Self-Check — Linear in parameters?
        # =====================================================================
        act_chip(self, "5 · Tự kiểm: Tuyến tính theo tham số?", PINK, hold=1.4)
        c1_box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=MINT, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.6).move_to([0, 1.05, 0])
        c1_t = Text("(i)  y = a + b ln(t) + c √t", font=SANS, font_size=26, color=WHITE).move_to([0, 1.35, 0])
        c1_s = Text("Tuyến tính theo a, b, c  ✓", font=SANS, font_size=22, color=MINT).move_to([0, 0.68, 0])

        c2_box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=CORAL, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.6).move_to([0, -1.45, 0])
        c2_t = Text("(ii)  y = a sin(bt + c)", font=SANS, font_size=26, color=WHITE).move_to([0, -1.15, 0])
        c2_s = Text("KHÔNG tuyến tính (b, c trong sin)  ✗", font=SANS, font_size=22, color=CORAL).move_to([0, -1.82, 0])

        f5 = pill("Chỉ cần tuyến tính theo tham số cần tìm!", color=PINK, y=-5.05, size=23)
        self.play(FadeIn(c1_box), FadeIn(c1_t), FadeIn(c2_box), FadeIn(c2_t), FadeIn(f5), run_time=1.4)
        self.wait(7.5)
        self.play(FadeIn(c1_s, shift=UP * 0.15), run_time=1.0)
        self.wait(6.0)
        f5b = pill("(i) Hợp lệ ✓   |   (ii) Phi tuyến ✗", color=MINT, y=-5.05, size=24)
        self.play(FadeIn(c2_s, shift=UP * 0.15), ReplacementTransform(f5, f5b), run_time=1.2)
        self.wait(11.5)
        clear_except(self, keep, rt=0.8)
        self.wait(1.0)
