"""Reel: Bất đẳng thức Cauchy–Schwarz và góc — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 07_02)
u_ex = np.array([1.0, 0.0, 1.0])
v_ex = np.array([0.0, 1.0, 1.0])
assert np.isclose(np.dot(u_ex, v_ex) / (np.linalg.norm(u_ex) * np.linalg.norm(v_ex)), 0.5)
# Angle between 1 and x on [0,1]: cos theta = sqrt(3)/2 -> pi/6
assert np.isclose(0.5 / (1.0 * np.sqrt(1.0 / 3.0)), np.sqrt(3.0) / 2.0)
# Quiz: max 2x + 3y + 6z with x^2+y^2+z^2=4 -> ||(2,3,6)||*2 = 7*2 = 14
assert np.isclose(np.linalg.norm([2, 3, 6]) * 2.0, 14.0)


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


class CauchySchwarzAndAngle(Scene):
    def construct(self):
        stars = make_starfield(85, seed=702)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · CAUCHY–SCHWARZ & GÓC", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Cauchy–Schwarz\n& Khái Niệm Góc", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~39s): Live Proof — u - tv vector + synchronized parabola ||u - tv||^2 >= 0
        # =====================================================================
        act_chip(self, "1 · Chứng minh hình học từ ‖u − tv‖² ≥ 0", CYAN, hold=1.4)
        orig_top = np.array([-2.2, 0.85, 0.0])
        u_vec = np.array([2.2, 1.55, 0.0])
        v_dir = np.array([2.0, 0.0, 0.0])
        line_v = Line(orig_top + LEFT * 0.8, orig_top + RIGHT * 5.2, color=TEAL, stroke_width=2.4)
        au = Arrow(orig_top, orig_top + u_vec, color=CYAN, stroke_width=4.8, buff=0)
        av = Arrow(orig_top, orig_top + v_dir, color=PINK, stroke_width=4.8, buff=0)

        ax_p = Axes(x_range=[-0.4, 2.5, 1], y_range=[-0.4, 4.5, 2], x_length=6.2, y_length=2.3, axis_config={"color": TEAL, "stroke_width": 1.8, "include_tip": True, "include_numbers": False}).move_to([0, -2.55, 0])
        # f(t) = (2.2 - 2t)^2 + 1.55^2, scaled nicely for plot
        parab_fn = lambda t: 0.45 * ((2.2 - 2.0 * t) ** 2 + 1.55 ** 2)
        g_par = ax_p.plot(parab_fn, x_range=[-0.2, 2.3], color=GOLD, stroke_width=4.2)

        t_trk = ValueTracker(0.1)

        def build_proof():
            tv = t_trk.get_value()
            p_tv = orig_top + tv * v_dir
            err_line = Line(p_tv, orig_top + u_vec, color=CORAL, stroke_width=4.0)
            d_tv = Dot(p_tv, radius=0.12, color=GOLD)
            d_par = Dot(ax_p.c2p(tv, parab_fn(tv)), radius=0.13, color=MINT)
            return VGroup(err_line, d_tv, d_par)

        pr_live = always_redraw(build_proof)
        f1 = pill("Δ ≤ 0   ⇔   |⟨u, v⟩| ≤ ‖u‖ · ‖v‖", GOLD, y=-5.05)

        self.play(Create(line_v), GrowArrow(au), GrowArrow(av), Create(ax_p), Create(g_par), FadeIn(pr_live, f1), run_time=1.8)
        self.wait(3.0)
        self.play(t_trk.animate.set_value(2.1), run_time=7.5, rate_func=smooth)
        self.wait(2.5)
        # Snap to optimal projection t* = 1.1 where u - tv is perpendicular to v!
        self.play(t_trk.animate.set_value(1.1), run_time=5.5, rate_func=smooth)
        self.wait(15.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~38s): Live Rotating Angle + cos(theta) Gauge in [-1, 1] + Triangle
        # =====================================================================
        act_chip(self, "2 · Góc θ & Bất đẳng thức tam giác", MINT, hold=1.4)
        orig2 = np.array([-0.4, 0.25, 0.0])
        ang = ValueTracker(0.3)
        ru, rv = 2.0, 1.8

        def build_tri():
            th = ang.get_value()
            pu = orig2 + np.array([ru, 0.0, 0.0])
            pv = orig2 + np.array([rv * np.cos(th), rv * np.sin(th), 0.0])
            puv = pu + (pv - orig2)
            # Clamp visual if too far right
            g = VGroup()
            g.add(Arrow(orig2, pu, color=CYAN, stroke_width=4.8, buff=0))
            g.add(Arrow(pu, puv, color=PINK, stroke_width=4.4, buff=0))
            g.add(Arrow(orig2, puv, color=MINT, stroke_width=5.2, buff=0))
            # Live cos gauge bar at y = -2.85
            bg = RoundedRectangle(width=6.4, height=0.55, corner_radius=0.14, color=TEAL, fill_color="#08131b", fill_opacity=0.9, stroke_width=2.0).move_to([0, -2.85, 0])
            cs = np.cos(th)
            dot_c = Dot([cs * 2.9, -2.85, 0], radius=0.14, color=GOLD)
            lbl = Text(f"θ = {np.degrees(th):.0f}°   ·   cos θ = {cs:+.2f} ∈ [−1, 1]", font=SANS, font_size=23, color=GOLD).move_to([0, -3.75, 0])
            g.add(bg, dot_c, lbl)
            return g

        tri_live = always_redraw(build_tri)
        f2 = pill("‖u + v‖ ≤ ‖u‖ + ‖v‖   ·   u ⊥ v ⇔ ⟨u,v⟩ = 0", MINT, y=-5.05)

        self.play(FadeIn(tri_live, f2), run_time=1.3)
        self.play(ang.animate.set_value(PI / 2), run_time=7.0, rate_func=smooth)
        self.wait(4.5)
        self.play(ang.animate.set_value(PI * 0.92), run_time=7.0, rate_func=smooth)
        self.wait(4.5)
        self.play(ang.animate.set_value(0.05), run_time=6.5, rate_func=smooth)
        self.wait(5.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~38s): Orthogonal Functions sin(x) ⊥ cos(x) on [-pi, pi]
        # =====================================================================
        act_chip(self, "3 · Góc vuông giữa sin(x) và cos(x)", LAVENDER, hold=1.4)
        ax3 = Axes(x_range=[-PI - 0.2, PI + 0.2, PI / 2], y_range=[-1.3, 1.3, 1], x_length=6.6, y_length=4.2, axis_config={"color": TEAL, "stroke_width": 1.8, "include_tip": True, "include_numbers": False}).move_to([0, -0.2, 0])
        g_sin = ax3.plot(np.sin, x_range=[-PI, PI], color=CYAN, stroke_width=3.6)
        g_cos = ax3.plot(np.cos, x_range=[-PI, PI], color=PINK, stroke_width=3.6)
        g_prod = ax3.plot(lambda x: np.sin(x) * np.cos(x), x_range=[-PI, PI], color=GOLD, stroke_width=4.4)

        # Shade positive lobes cyan and negative lobes coral so cancellation = 0 is visually obvious!
        pos1 = ax3.get_area(g_prod, x_range=[-PI, -PI / 2], color=MINT, opacity=0.45)
        neg1 = ax3.get_area(g_prod, x_range=[-PI / 2, 0], color=CORAL, opacity=0.45)
        pos2 = ax3.get_area(g_prod, x_range=[0, PI / 2], color=MINT, opacity=0.45)
        neg2 = ax3.get_area(g_prod, x_range=[PI / 2, PI], color=CORAL, opacity=0.45)
        f3 = pill("∫₋π^π sin(x)cos(x) dx = 0   ⇒   sin x ⊥ cos x!", MINT, y=-5.05)

        self.play(Create(ax3), Create(g_sin), Create(g_cos), run_time=2.0)
        self.wait(4.5)
        self.play(g_sin.animate.set_stroke(opacity=0.25), g_cos.animate.set_stroke(opacity=0.25), Create(g_prod), run_time=1.8)
        self.wait(3.0)
        self.play(FadeIn(pos1, pos2), run_time=1.5)
        self.wait(2.5)
        self.play(FadeIn(neg1, neg2, f3), run_time=1.5)
        self.wait(19.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~38s): Cosine Similarity in AI / Document Embeddings
        # =====================================================================
        act_chip(self, "4 · Ứng dụng AI: Độ tương tự Cosin", PINK, hold=1.4)
        o4 = np.array([-2.3, -2.0, 0.0])
        ax4x = Arrow(o4, o4 + RIGHT * 5.4, color=TEAL, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.03)
        ax4y = Arrow(o4, o4 + UP * 4.6, color=TEAL, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.03)

        # Short doc d1 and long doc d2 (same topic -> tiny angle!) vs unrelated doc d3 (~80 deg)
        a_d1 = Arrow(o4, o4 + [1.5, 1.2, 0], color=CYAN, stroke_width=5.2, buff=0)
        a_d2 = Arrow(o4, o4 + [4.2, 3.6, 0], color=MINT, stroke_width=5.2, buff=0)
        a_d3 = Arrow(o4, o4 + [0.6, 3.8, 0], color=CORAL, stroke_width=5.0, buff=0)
        l_d1 = Text("Bài ngắn d₁", font=SANS, font_size=21, color=CYAN).next_to(o4 + [1.5, 1.2, 0], DOWN + RIGHT, buff=0.1)
        l_d2 = Text("Bài dài d₂ (cos ≈ 0.99)", font=SANS, font_size=21, color=MINT).move_to([1.55, 2.05, 0])
        l_d3 = Text("Khác chủ đề d₃", font=SANS, font_size=21, color=CORAL).move_to([-1.65, 2.30, 0])
        f4 = pill("Cosine Similarity: so hướng, bất biến độ dài!", GOLD, y=-5.05)

        self.play(Create(ax4x), Create(ax4y), GrowArrow(a_d1), FadeIn(l_d1), run_time=1.5)
        self.wait(3.5)
        self.play(GrowArrow(a_d2), FadeIn(l_d2), run_time=1.5)
        self.wait(5.0)
        self.play(GrowArrow(a_d3), FadeIn(l_d3, f4), run_time=1.5)
        self.play(Indicate(VGroup(a_d1, a_d2), color=GOLD), run_time=1.8)
        self.wait(21.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~28s): Visual Optimization Quiz: Max 2x + 3y + 6z on sphere r = 2
        # =====================================================================
        act_chip(self, "5 · Tự kiểm nhanh: Tìm cực đại bằng C–S", MINT, hold=1.2)
        q_lbl = view_caption("Max S = 2x + 3y + 6z  khi  x² + y² + z² = 4?", color=GOLD, size=24, y=2.55, w=8.0)

        c5 = np.array([0.0, -0.45, 0.0])
        sph = Circle(radius=1.9, color=CYAN, fill_color=CYAN, fill_opacity=0.14, stroke_width=3.5).move_to(c5)
        a_dir = ValueTracker(0.2)

        def build_opt():
            th = a_dir.get_value()
            # Fixed direction a = (2,3,6) represented at 45 deg
            pa = c5 + 2.55 * np.array([np.cos(PI / 4), np.sin(PI / 4), 0])
            pb = c5 + 1.9 * np.array([np.cos(th), np.sin(th), 0])
            val = 14.0 * np.cos(th - PI / 4)
            return VGroup(
                Arrow(c5, pa, color=GOLD, stroke_width=4.6, buff=0),
                Arrow(c5, pb, color=MINT, stroke_width=5.4, buff=0),
                Dot(pb, radius=0.13, color=MINT),
                Text(f"S = {val:.1f}", font=SANS, font_size=28, color=MINT).move_to([0, -3.25, 0]),
            )

        opt_live = always_redraw(build_opt)
        f5 = pill("Max S = ‖(2,3,6)‖ · 2 = 7 × 2 = 14  (khi b ∥ a!)", MINT, y=-5.05)

        self.play(FadeIn(q_lbl, sph, opt_live), run_time=1.5)
        self.wait(3.5)
        self.play(a_dir.animate.set_value(PI / 4), run_time=5.5, rate_func=smooth)
        self.play(FadeIn(f5), run_time=1.0)
        self.wait(13.5)
