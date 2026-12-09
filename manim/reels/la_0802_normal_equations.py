"""Reel: Phương trình chuẩn — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 08_02)
t_pts = np.array([0.0, 1.0, 2.0, 3.0, 4.0])
y_pts = np.array([1.0, 3.0, 4.0, 4.0, 6.0])
A_ols = np.column_stack([np.ones_like(t_pts), t_pts])
AtA = A_ols.T @ A_ols
Atb = A_ols.T @ y_pts
assert np.allclose(AtA, [[5.0, 10.0], [10.0, 30.0]])
assert np.allclose(Atb, [18.0, 47.0])
x_hat = np.linalg.solve(AtA, Atb)
assert np.allclose(x_hat, [1.4, 1.1])
r_ols = y_pts - A_ols @ x_hat
assert np.isclose(np.dot(r_ols, r_ols), 1.1)
assert np.isclose(np.sum(r_ols), 0.0)
assert np.isclose(np.dot(t_pts, r_ols), 0.0)
# Centroid (2, 3.6) lies on y = 1.4 + 1.1t
assert np.isclose(1.4 + 1.1 * 2.0, 3.6)

# Example 2: Dependent columns
A_dep = np.array([[1.0, 2.0], [2.0, 4.0], [0.0, 0.0]])
b_dep = np.array([5.0, 5.0, 2.0])
for s_val in [-1.0, 0.0, 1.5, 3.0]:
    xs = np.array([3.0 - 2.0 * s_val, s_val])
    assert np.allclose(A_dep @ xs, [3.0, 6.0, 0.0])
    assert np.isclose(np.linalg.norm(b_dep - A_dep @ xs) ** 2, 9.0)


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


def iso_proj(v, az=0.62, el=0.40, scale=0.92, origin=np.array([0.0, -0.55, 0.0])):
    ca, sa = np.cos(az), np.sin(az)
    ce, se = np.cos(el), np.sin(el)
    x = -sa * v[0] + ca * v[1]
    y = -se * ca * v[0] - se * sa * v[1] + ce * v[2]
    return origin + np.array([x * scale, y * scale, 0.0])


class NormalEquations(Scene):
    def construct(self):
        stars = make_starfield(85, seed=802)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · BÌNH PHƯƠNG TỐI THIỂU", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Phương Trình Chuẩn\nAᵀA x̂ = Aᵀb", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~38s): Geometry of r = b - Ax_hat perp Col(A)
        # =====================================================================
        act_chip(self, "1 · Hình học trực giao: r ⊥ Col(A)", CYAN, hold=1.4)
        az1 = ValueTracker(0.58)
        slide1 = ValueTracker(1.0)  # 1.0 = off-optimal trial, 0.0 = optimal projection
        orig1 = np.array([0.0, -0.85, 0.0])

        def build_act1():
            a = az1.get_value()
            s = slide1.get_value()
            g = VGroup()
            R = 2.6
            corners = [
                iso_proj(np.array([u, v, 0.0]), a, 0.44, 0.95, orig1)
                for u, v in [(-R, -R), (R, -R), (R, R), (-R, R)]
            ]
            g.add(Polygon(*corners, color=CYAN, fill_color=CYAN, fill_opacity=0.18, stroke_width=2.4))
            for k in [-1.5, 0.0, 1.5]:
                g.add(Line(iso_proj(np.array([k, -R, 0]), a, 0.44, 0.95, orig1),
                           iso_proj(np.array([k, R, 0]), a, 0.44, 0.95, orig1),
                           color=CYAN, stroke_width=1.0, stroke_opacity=0.3))
                g.add(Line(iso_proj(np.array([-R, k, 0]), a, 0.44, 0.95, orig1),
                           iso_proj(np.array([R, k, 0]), a, 0.44, 0.95, orig1),
                           color=CYAN, stroke_width=1.0, stroke_opacity=0.3))

            p0 = iso_proj(np.zeros(3), a, 0.44, 0.95, orig1)
            b_v = np.array([1.2, 1.0, 2.3])
            p_opt = np.array([1.2, 1.0, 0.0])
            ax_v = p_opt + s * np.array([-2.2, 0.8, 0.0])
            pb = iso_proj(b_v, a, 0.44, 0.95, orig1)
            pax = iso_proj(ax_v, a, 0.44, 0.95, orig1)
            pp = iso_proj(p_opt, a, 0.44, 0.95, orig1)

            g.add(Arrow(p0, pb, color=GOLD, stroke_width=5.4, buff=0))
            g.add(Text("b", font=SANS, font_size=24, color=GOLD).move_to(pb + UP * 0.32))
            g.add(Arrow(p0, pax, color=MINT if s < 0.06 else LAVENDER, stroke_width=5.0, buff=0))
            lbl_ax = "p = A x̂" if s < 0.06 else "Ax"
            g.add(Text(lbl_ax, font=SANS, font_size=22, color=MINT if s < 0.06 else LAVENDER).move_to(pax + DOWN * 0.35))
            # Residual segment
            res_col = MINT if s < 0.06 else CORAL
            g.add(Arrow(pax, pb, color=res_col, stroke_width=4.8, buff=0))
            err_val = np.linalg.norm(b_v - ax_v)
            g.add(Text(f"‖r‖ = {err_val:.2f}", font=SANS, font_size=21, color=res_col).move_to((pax + pb) / 2 + RIGHT * 0.85))
            if s < 0.06:
                r = 0.34
                sq = VMobject(color=GOLD, stroke_width=2.6).set_points_as_corners([
                    iso_proj(p_opt + np.array([-r, 0, 0]), a, 0.44, 0.95, orig1),
                    iso_proj(p_opt + np.array([-r, 0, r]), a, 0.44, 0.95, orig1),
                    iso_proj(p_opt + np.array([0, 0, r]), a, 0.44, 0.95, orig1),
                ])
                g.add(sq)
            g.add(Text("Col(A)", font=SANS, font_size=21, color=CYAN).move_to(corners[1] + DOWN * 0.32))
            return g

        stage1 = always_redraw(build_act1)
        f1 = pill("Aᵀ(b − A x̂) = 0  ⇔  AᵀA x̂ = Aᵀb", color=CYAN, y=-5.05, size=24)
        self.play(FadeIn(stage1), FadeIn(f1), run_time=1.0)
        self.wait(5.0)
        self.play(slide1.animate.set_value(0.0), run_time=8.5, rate_func=smooth)
        self.wait(5.0)
        self.play(az1.animate.set_value(1.25), run_time=8.5, rate_func=smooth)
        self.wait(6.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~36s): Calculus view — Rolling to the bottom of paraboloid
        # =====================================================================
        act_chip(self, "2 · Giải tích: Đáy mặt paraboloid lồi", MINT, hold=1.4)
        az2 = ValueTracker(0.55)
        roll = ValueTracker(1.0)
        orig2 = np.array([0.0, -1.55, 0.0])

        def build_paraboloid():
            a = az2.get_value()
            s = roll.get_value()
            g = VGroup()
            # Draw paraboloid wireframe rings & meridians
            for rad in [0.6, 1.2, 1.8, 2.3]:
                pts = [iso_proj(np.array([rad * np.cos(t), rad * np.sin(t), 0.55 * rad ** 2]), a, 0.38, 0.92, orig2)
                       for t in np.linspace(0, 2 * PI, 48)]
                g.add(VMobject(color=CYAN, stroke_width=1.8, stroke_opacity=0.45).set_points_as_corners(pts))
            for ang in np.linspace(0, 2 * PI, 10, endpoint=False):
                pts = [iso_proj(np.array([r * np.cos(ang), r * np.sin(ang), 0.55 * r ** 2]), a, 0.38, 0.92, orig2)
                       for r in np.linspace(0, 2.3, 18)]
                g.add(VMobject(color=TEAL, stroke_width=1.4, stroke_opacity=0.35).set_points_as_corners(pts))

            # Ball rolling down spiral to bottom (0, 0, 0)
            rad_b = 2.1 * s
            ang_b = 2.2 * s
            bx = np.array([rad_b * np.cos(ang_b), rad_b * np.sin(ang_b), 0.55 * rad_b ** 2])
            pb = iso_proj(bx, a, 0.38, 0.92, orig2)
            col_b = MINT if s < 0.05 else GOLD
            g.add(Dot(pb, radius=0.16, color=col_b))
            lbl = "x̂ (∇E = 0)" if s < 0.05 else "E(x) = ‖Ax − b‖²"
            g.add(Text(lbl, font=SANS, font_size=22, color=col_b).move_to(pb + UP * 0.42))
            return g

        stage2 = always_redraw(build_paraboloid)
        f2 = pill("∇‖Ax − b‖² = 2(AᵀAx − Aᵀb) = 0", color=MINT, y=-5.05, size=24)
        self.play(FadeIn(stage2), FadeIn(f2), run_time=1.0)
        self.wait(4.5)
        self.play(roll.animate.set_value(0.0), az2.animate.set_value(1.25), run_time=12.0, rate_func=smooth)
        self.wait(6.5)
        self.play(az2.animate.set_value(0.45), run_time=6.5, rate_func=smooth)
        self.wait(3.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~38s): Live OLS Line Fit on 5 Real Points + Centroid (2, 3.6)
        # =====================================================================
        act_chip(self, "3 · Khớp 5 điểm dữ liệu thực tế", GOLD, hold=1.4)
        fit_t = ValueTracker(0.0)
        orig3 = np.array([-2.65, -2.55, 0.0])
        sx, sy = 1.32, 0.78

        def pt2scr(t, y):
            return orig3 + np.array([t * sx, y * sy, 0.0])

        def build_ols():
            s = fit_t.get_value()
            # Interpolate from poor line y = 2.6 + 0.4t to OLS y = 1.4 + 1.1t
            C = (1 - s) * 2.6 + s * 1.4
            D = (1 - s) * 0.4 + s * 1.1
            g = VGroup()
            g.add(Arrow(orig3 + LEFT * 0.3, orig3 + RIGHT * 6.0, color=TEAL, stroke_width=2.0, buff=0, max_tip_length_to_length_ratio=0.03))
            g.add(Arrow(orig3 + DOWN * 0.3, orig3 + UP * 5.2, color=TEAL, stroke_width=2.0, buff=0, max_tip_length_to_length_ratio=0.03))
            # Regression line
            pL = pt2scr(-0.2, C + D * (-0.2))
            pR = pt2scr(4.3, C + D * 4.3)
            line_col = MINT if s > 0.95 else CYAN
            g.add(Line(pL, pR, color=line_col, stroke_width=4.6))
            # Residuals & data dots
            sse = 0.0
            for ti, yi in zip(t_pts, y_pts):
                y_pred = C + D * ti
                sse += (yi - y_pred) ** 2
                p_data = pt2scr(ti, yi)
                p_line = pt2scr(ti, y_pred)
                g.add(Line(p_data, p_line, color=CORAL, stroke_width=3.2))
                g.add(Dot(p_data, radius=0.11, color=GOLD))
            # Centroid (2, 3.6)
            pc = pt2scr(2.0, 3.6)
            g.add(Dot(pc, radius=0.14, color=PINK))
            if s > 0.8:
                g.add(Text("Trọng tâm (2, 3.6)", font=SANS, font_size=19, color=PINK).move_to(pc + RIGHT * 1.55 + DOWN * 0.35))
            g.add(Text(f"y = {C:.2f} + {D:.2f}t   |   ‖r‖² = {sse:.2f}", font=SANS, font_size=22, color=line_col).move_to([0, 2.45, 0]))
            return g

        stage3 = always_redraw(build_ols)
        f3 = pill("AᵀA = [[5, 10], [10, 30]]  |  Aᵀb = [18, 47]ᵀ", color=CYAN, y=-5.05, size=22)
        self.play(FadeIn(stage3), FadeIn(f3), run_time=1.0)
        self.wait(5.5)
        f3b = pill("y = 1.4 + 1.1t  |  ‖r‖² = 1.1 tối thiểu", color=MINT, y=-5.05, size=23)
        self.play(fit_t.animate.set_value(1.0), ReplacementTransform(f3, f3b), run_time=9.5, rate_func=smooth)
        self.wait(8.5)
        self.play(fit_t.animate.set_value(0.25), run_time=4.5, rate_func=smooth)
        self.play(fit_t.animate.set_value(1.0), run_time=4.0, rate_func=smooth)
        self.wait(2.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~38s): Dependent Columns -> Infinitely many x_hat, 1 projection
        # =====================================================================
        act_chip(self, "4 · Cột phụ thuộc: Vô số x̂, 1 hình chiếu", LAVENDER, hold=1.4)
        s_tr = ValueTracker(-0.4)
        cL = np.array([-2.05, -0.35, 0.0])
        cR = np.array([2.05, -0.35, 0.0])

        def build_act4():
            sv = s_tr.get_value()
            g = VGroup()
            # Left panel: Line of solutions x_hat = (3 - 2s, s)
            g.add(Line(cL + LEFT * 1.6, cL + RIGHT * 1.6, color=TEAL, stroke_width=1.4, stroke_opacity=0.4))
            g.add(Line(cL + DOWN * 1.8, cL + UP * 1.8, color=TEAL, stroke_width=1.4, stroke_opacity=0.4))
            pA = cL + np.array([1.25, -0.75, 0.0])
            pB = cL + np.array([-1.25, 1.25, 0.0])
            g.add(Line(pA, pB, color=GOLD, stroke_width=4.0))
            frac = (sv + 0.5) / 2.5
            p_cur = (1 - frac) * pA + frac * pB
            g.add(Dot(p_cur, radius=0.14, color=PINK))
            g.add(Text("Miền x̂ (vô số)", font=SANS, font_size=21, color=GOLD).move_to(cL + UP * 2.15))
            g.add(Text(f"s = {sv:.1f}", font=SANS, font_size=20, color=PINK).move_to(cL + DOWN * 2.05))

            # Center arrow A
            g.add(Arrow([-0.35, -0.35, 0], [0.45, -0.35, 0], color=CYAN, stroke_width=4.4, buff=0))
            g.add(Text("A", font=SANS, font_size=24, color=CYAN).move_to([0.05, 0.12, 0]))

            # Right panel: Fixed single projection p = (3, 6, 0) on Col(A)
            g.add(Line(cR + [-1.2, -1.5, 0], cR + [1.2, 1.5, 0], color=CYAN, stroke_width=3.8))
            p_fix = cR + np.array([0.45, 0.56, 0.0])
            p_b = cR + np.array([1.35, -0.20, 0.0])
            g.add(DashedLine(p_b, p_fix, color=CORAL, stroke_width=3.2, dash_length=0.12))
            g.add(Dot(p_fix, radius=0.15, color=MINT))
            g.add(Dot(p_b, radius=0.12, color=GOLD))
            g.add(Text("p duy nhất!", font=SANS, font_size=21, color=MINT).move_to(cR + UP * 2.15))
            g.add(Text("‖r‖² = 9 không đổi", font=SANS, font_size=19, color=CORAL).move_to(cR + DOWN * 2.05))
            return g

        stage4 = always_redraw(build_act4)
        f4 = pill("x̂ = (3 − 2s, s)  →  p = (3, 6, 0) duy nhất", color=LAVENDER, y=-5.05, size=22)
        self.play(FadeIn(stage4), FadeIn(f4), run_time=1.0)
        self.wait(4.5)
        self.play(s_tr.animate.set_value(1.9), run_time=11.0, rate_func=smooth)
        self.wait(5.0)
        self.play(s_tr.animate.set_value(-0.3), run_time=8.5, rate_func=smooth)
        self.wait(5.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~32s): Quick Self-Check — 5x3 system -> A^T A is 3x3, ALWAYS consistent
        # =====================================================================
        act_chip(self, "5 · Tự kiểm: AᵀA x̂ = Aᵀb có thể vô nghiệm?", PINK, hold=1.4)
        # Visual matrix dimension blocks: A^T (3x5) * A (5x3) -> A^T A (3x3)
        b_At = RoundedRectangle(width=2.4, height=1.35, corner_radius=0.16, color=LAVENDER, fill_color=LAVENDER, fill_opacity=0.22, stroke_width=2.6).move_to([-2.45, 0.45, 0])
        t_At = Text("Aᵀ\n3 × 5", font=SANS, font_size=22, color=LAVENDER).move_to(b_At)
        b_A = RoundedRectangle(width=1.35, height=2.4, corner_radius=0.16, color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=2.6).move_to([-0.25, 0.45, 0])
        t_A = Text("A\n5 × 3", font=SANS, font_size=22, color=CYAN).move_to(b_A)
        eq_t = Text("=", font=SANS, font_size=34, color=GOLD).move_to([1.05, 0.45, 0])
        b_AtA = RoundedRectangle(width=1.75, height=1.75, corner_radius=0.18, color=MINT, fill_color=MINT, fill_opacity=0.28, stroke_width=3.2).move_to([2.45, 0.45, 0])
        t_AtA = Text("AᵀA\n3 × 3", font=SANS, font_size=24, color=MINT).move_to(b_AtA)

        ans_box = RoundedRectangle(width=7.1, height=1.45, corner_radius=0.22, color=MINT, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.6).move_to([0, -2.25, 0])
        ans_t = Text("LUÔN có ít nhất 1 nghiệm!\n(vì hình chiếu p ∈ Col(A) luôn tồn tại)", font=SANS, font_size=23, color=MINT, line_spacing=1.25).move_to(ans_box)

        f5 = pill("A kích thước 5 × 3  →  AᵀA vuông 3 × 3", color=GOLD, y=-5.05, size=23)
        self.play(FadeIn(b_At), FadeIn(t_At), FadeIn(b_A), FadeIn(t_A), FadeIn(f5), run_time=1.4)
        self.wait(5.5)
        self.play(FadeIn(eq_t), FadeIn(b_AtA, scale=0.85), FadeIn(t_AtA), run_time=1.4)
        self.wait(5.5)
        f5b = pill("AᵀA x̂ = Aᵀb KHÔNG BAO GIỜ vô nghiệm ✓", color=MINT, y=-5.05, size=23)
        self.play(FadeIn(ans_box, shift=UP * 0.2), FadeIn(ans_t), ReplacementTransform(f5, f5b), run_time=1.4)
        self.wait(13.0)
        clear_except(self, keep, rt=0.8)
        self.wait(1.0)
