"""Reel: Không gian đa thức và không gian hàm — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 05_07)
M_exp = np.array([[1.0, 1.0], [np.e, np.e**2]])
assert abs(np.linalg.det(M_exp) - (np.e**2 - np.e)) < 1e-9
L0 = lambda x: 0.5 * (x - 1) * (x - 2)
L1 = lambda x: -x * (x - 2)
L2 = lambda x: 0.5 * x * (x - 1)
for xi, yi in [(0, 1), (1, 2), (2, 5)]:
    assert np.isclose(1 * L0(xi) + 2 * L1(xi) + 5 * L2(xi), 1 + xi**2)
D_p3 = np.array([[0, 1, 0, 0], [0, 0, 2, 0], [0, 0, 0, 3], [0, 0, 0, 0]], dtype=float)
assert np.allclose(D_p3 @ np.array([2, -1, 4, 1]), np.array([-1, 8, 3, 0]))
assert np.allclose(np.linalg.matrix_power(D_p3, 4), 0)
D_exp = np.array([[1, 1], [0, 1]], dtype=float)
assert np.allclose(np.linalg.inv(D_exp) @ np.array([0, 1]), np.array([-1, 1]))
p_q = lambda x: 3 - 2 * x + 5 * x**2
assert (p_q(-1), p_q(0), p_q(1)) == (10, 3, 6)


def pill(text, color=GOLD, y=-5.15, size=25):
    t = Text(text, font=SANS, font_size=size, color=color)
    if t.width > 7.4:
        t.scale_to_fit_width(7.4)
    bg = RoundedRectangle(
        width=max(t.width + 0.65, 3.6), height=0.88, corner_radius=0.22,
        color=color, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2
    )
    return VGroup(bg, t).move_to([0, y, 0])


def act_chip(scene, label, color=GOLD, hold=1.4):
    p = pill(label, color=color, y=3.75, size=26)
    scene.play(FadeIn(p, shift=DOWN * 0.15), run_time=0.6)
    scene.wait(hold)
    return p


class PolynomialFunctionSpaces(Scene):
    def construct(self):
        stars = make_starfield(85, seed=507)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · KHÔNG GIAN HÀM", color=GOLD, size=21, y=6.75, w=8.0)
        title = gradient_serif("Đa Thức & Hàm Số:\nĐạo Hàm Là Ma Trận", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~37s): Live Point-Evaluation Probes on Graphs (e^x, e^2x & sin trap)
        # =====================================================================
        chip1 = act_chip(self, "1 · Thế điểm kiểm tra độc lập hàm", CYAN, hold=1.4)
        ax1 = Axes(
            x_range=[-0.3, 1.35, 0.5], y_range=[-0.5, 8.2, 2],
            x_length=6.4, y_length=4.4,
            axis_config={"color": TEAL, "stroke_width": 2.0, "include_tip": True, "include_numbers": False},
        ).move_to([0, 0.45, 0])
        g_ex = ax1.plot(lambda x: np.exp(x), x_range=[-0.2, 1.2], color=CYAN, stroke_width=4.2)
        g_e2x = ax1.plot(lambda x: np.exp(2 * x), x_range=[-0.2, 1.05], color=PINK, stroke_width=4.2)
        l_ex = Text("eˣ", font=SANS, font_size=24, color=CYAN).next_to(ax1.c2p(1.15, np.exp(1.15)), RIGHT, buff=0.14)
        l_e2x = Text("e²ˣ", font=SANS, font_size=24, color=PINK).next_to(ax1.c2p(1.0, np.exp(2.0)), LEFT, buff=0.18)

        # Vertical laser probes at x=0 and x=1
        p0 = DashedLine(ax1.c2p(0, 0), ax1.c2p(0, 1.0), color=GOLD, stroke_width=3.2)
        p1 = DashedLine(ax1.c2p(1, 0), ax1.c2p(1, np.e**2), color=GOLD, stroke_width=3.2)
        dots1 = VGroup(
            Dot(ax1.c2p(0, 1), radius=0.11, color=GOLD),
            Dot(ax1.c2p(1, np.e), radius=0.11, color=CYAN),
            Dot(ax1.c2p(1, np.e**2), radius=0.11, color=PINK),
        )
        f1a = pill("det[[1, 1], [e, e²]] = e² − e ≠ 0  ⇒  Độc lập!", MINT, y=-5.05)

        self.play(Create(ax1), Create(g_ex), Create(g_e2x), FadeIn(l_ex, l_e2x), run_time=1.8)
        self.wait(2.5)
        self.play(Create(p0), Create(p1), FadeIn(dots1, f1a), run_time=1.6)
        self.wait(10.0)
        self.play(FadeOut(ax1, g_ex, g_e2x, l_ex, l_e2x, p0, p1, dots1, f1a), run_time=0.7)

        # Trap: sin(x) and sin(2x) with sliding probe
        ax1b = Axes(
            x_range=[-0.2, 3.5, 1.57], y_range=[-1.3, 1.3, 1],
            x_length=6.6, y_length=4.0,
            axis_config={"color": TEAL, "stroke_width": 2.0, "include_tip": True, "include_numbers": False},
        ).move_to([0, 0.45, 0])
        gs1 = ax1b.plot(np.sin, x_range=[0, PI + 0.15], color=CYAN, stroke_width=4.0)
        gs2 = ax1b.plot(lambda x: np.sin(2 * x), x_range=[0, PI + 0.15], color=PINK, stroke_width=4.0)
        x_pr = ValueTracker(PI)

        def build_probe():
            xv = x_pr.get_value()
            g = VGroup(
                DashedLine(ax1b.c2p(xv, -1.1), ax1b.c2p(xv, 1.1), color=GOLD, stroke_width=3.0),
                Dot(ax1b.c2p(xv, np.sin(xv)), radius=0.12, color=CYAN),
                Dot(ax1b.c2p(xv, np.sin(2 * xv)), radius=0.12, color=PINK),
            )
            return g

        probe_live = always_redraw(build_probe)
        f1b = pill("sin x, sin 2x: tại 0, π cho M=0 — đổi sang π/2, π/4!", CORAL, y=-5.05)

        self.play(Create(ax1b), Create(gs1), Create(gs2), FadeIn(probe_live, f1b), run_time=1.6)
        self.wait(3.5)
        self.play(x_pr.animate.set_value(PI / 2), run_time=3.5, rate_func=smooth)
        self.wait(2.0)
        self.play(x_pr.animate.set_value(PI / 4), run_time=3.0, rate_func=smooth)
        self.wait(6.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~44s): Live Lagrange Basis Weighted Morph -> p(x) = 1 + x^2
        # =====================================================================
        chip2 = act_chip(self, "2 · Cơ sở Lagrange ghép parabol", MINT, hold=1.4)
        ax2 = Axes(
            x_range=[-0.35, 2.4, 1], y_range=[-0.8, 5.6, 1],
            x_length=6.6, y_length=5.0,
            axis_config={"color": TEAL, "stroke_width": 2.0, "include_tip": True, "include_numbers": False},
        ).move_to([0, 0.05, 0])
        pts = [(0, 1), (1, 2), (2, 5)]
        dots_d = VGroup(*[Dot(ax2.c2p(x, y), radius=0.14, color=GOLD) for x, y in pts])
        lbl_d = VGroup(
            Text("(0,1)", font=SANS, font_size=21, color=GOLD).next_to(ax2.c2p(0, 1), RIGHT + UP, buff=0.12),
            Text("(1,2)", font=SANS, font_size=21, color=GOLD).next_to(ax2.c2p(1, 2), LEFT + UP, buff=0.12),
            Text("(2,5)", font=SANS, font_size=21, color=GOLD).next_to(ax2.c2p(2, 5), LEFT, buff=0.16),
        )
        self.play(Create(ax2), FadeIn(dots_d, lbl_d), run_time=1.3)
        self.wait(2.5)

        # Smoothly reveal L0, L1, L2 then morph weighted sum -> 1 + x^2
        w_sum = ValueTracker(0.0)
        g_L0 = ax2.plot(L0, x_range=[-0.2, 2.25], color=CYAN, stroke_width=3.6)
        g_L1 = ax2.plot(L1, x_range=[-0.2, 2.25], color=PINK, stroke_width=3.6)
        g_L2 = ax2.plot(L2, x_range=[-0.2, 2.25], color=LAVENDER, stroke_width=3.6)

        self.play(Create(g_L0), run_time=1.8)
        self.wait(1.8)
        self.play(Create(g_L1), run_time=1.8)
        self.wait(1.8)
        self.play(Create(g_L2), run_time=1.8)
        self.wait(3.5)

        def build_combo():
            s = w_sum.get_value()
            # Morph from L0 + L1 + L2 (= 1) to 1*L0 + 2*L1 + 5*L2 (= 1 + x^2)
            fn = lambda x: (1.0) * L0(x) + (1.0 + 1.0 * s) * L1(x) + (1.0 + 4.0 * s) * L2(x)
            return ax2.plot(fn, x_range=[-0.25, 2.15], color=MINT, stroke_width=5.8)

        combo = always_redraw(build_combo)
        f2 = pill("p(x) = 1·L₀ + 2·L₁ + 5·L₂ = 1 + x²", MINT, y=-5.05)
        self.play(
            g_L0.animate.set_stroke(opacity=0.25),
            g_L1.animate.set_stroke(opacity=0.25),
            g_L2.animate.set_stroke(opacity=0.25),
            FadeIn(combo, f2),
            run_time=1.4
        )
        self.play(w_sum.animate.set_value(1.0), run_time=10.0, rate_func=smooth)
        self.play(Indicate(dots_d, color=MINT, scale_factor=1.3), run_time=1.5)
        self.wait(12.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~38s): Animated Differentiation Shift Machine D -> D^2 -> D^3 -> D^4 = 0
        # =====================================================================
        chip3 = act_chip(self, "3 · Phép đạo hàm D trên P₃", LAVENDER, hold=1.4)

        # Top: 4 coordinate slots shifting left with weights ×1, ×2, ×3
        slot_x = [-2.55, -0.85, 0.85, 2.55]
        basis_lbl = ["1", "x", "x²", "x³"]
        cur_vals = [2, -1, 4, 1]

        def make_slots(vals, col=CYAN):
            g = VGroup()
            for i, (v, b) in enumerate(zip(vals, basis_lbl)):
                bx = RoundedRectangle(width=1.45, height=1.25, corner_radius=0.18, color=col, fill_color=col, fill_opacity=0.24, stroke_width=2.6).move_to([slot_x[i], 1.65, 0])
                vt = Text(str(v), font=SANS, font_size=34, color=WHITE).move_to(bx.get_center())
                bt = Text(b, font=SANS, font_size=20, color=GOLD).next_to(bx, UP, buff=0.14)
                g.add(VGroup(bx, vt, bt))
            return g

        # Curved shift arrows from slot i -> slot i-1
        arrows_d = VGroup()
        for i in range(1, 4):
            a = CurvedArrow([slot_x[i], 0.9, 0], [slot_x[i - 1], 0.9, 0], angle=-0.8, color=GOLD, stroke_width=3.2)
            t = Text(f"×{i}", font=SANS, font_size=21, color=GOLD).move_to([(slot_x[i] + slot_x[i - 1]) / 2, 0.15, 0])
            arrows_d.add(VGroup(a, t))

        # Mini live graph below showing p -> p' -> p'' -> p''' -> 0
        ax3 = Axes(
            x_range=[-1.5, 1.5, 1], y_range=[-6, 10, 4],
            x_length=6.4, y_length=3.1,
            axis_config={"color": TEAL, "stroke_width": 1.8, "include_tip": True, "include_numbers": False},
        ).move_to([0, -2.15, 0])

        polys = [
            ([2, -1, 4, 1], lambda x: 2 - x + 4 * x**2 + x**3, CYAN, "p(x) = 2 − x + 4x² + x³"),
            ([-1, 8, 3, 0], lambda x: -1 + 8 * x + 3 * x**2, MINT, "D·p = p'(x) = −1 + 8x + 3x²"),
            ([8, 6, 0, 0], lambda x: 8 + 6 * x, GOLD, "D²·p = 8 + 6x"),
            ([6, 0, 0, 0], lambda x: 6 + 0 * x, PINK, "D³·p = 6  (hằng số ∈ Nul D)"),
            ([0, 0, 0, 0], lambda x: 0 * x, CORAL, "D⁴·p = 0  ⇒  D lũy linh, không khả nghịch!"),
        ]

        s_mob = make_slots(polys[0][0], CYAN)
        g_mob = ax3.plot(polys[0][1], x_range=[-1.3, 1.3], color=CYAN, stroke_width=4.5)
        f3 = pill(polys[0][3], CYAN, y=-5.05)

        self.play(FadeIn(s_mob, arrows_d, ax3, g_mob, f3), run_time=1.5)
        self.wait(4.5)

        for vals, fn, col, txt in polys[1:]:
            ns = make_slots(vals, col)
            ng = ax3.plot(fn, x_range=[-1.3, 1.3], color=col, stroke_width=4.5)
            nf = pill(txt, col, y=-5.05)
            self.play(Transform(s_mob, ns), Transform(g_mob, ng), Transform(f3, nf), run_time=1.6)
            self.wait(4.5)

        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~38s): Invertible D^-1 on {e^x, x e^x} + Rotating Fourier Phasor Wave
        # =====================================================================
        chip4 = act_chip(self, "4 · Nghịch đảo D⁻¹ & Sóng Fourier", PINK, hold=1.4)

        # Top: Invertible cycle diagram (0, 1) <-> (-1, 1)
        box_L = RoundedRectangle(width=2.9, height=1.35, corner_radius=0.2, color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=2.6).move_to([-2.15, 1.85, 0])
        t_L = Text("x·eˣ\n(0, 1)ᵀ", font=SANS, font_size=22, color=WHITE).move_to(box_L.get_center())
        box_R = RoundedRectangle(width=2.9, height=1.35, corner_radius=0.2, color=MINT, fill_color=MINT, fill_opacity=0.22, stroke_width=2.6).move_to([2.15, 1.85, 0])
        t_R = Text("x·eˣ − eˣ\n(−1, 1)ᵀ", font=SANS, font_size=22, color=WHITE).move_to(box_R.get_center())
        a_top = CurvedArrow([-0.6, 2.35, 0], [0.6, 2.35, 0], angle=-0.5, color=GOLD, stroke_width=4.0)
        at_lbl = Text("D⁻¹", font=SANS, font_size=22, color=GOLD).next_to(a_top, UP, buff=0.1)
        a_bot = CurvedArrow([0.6, 1.35, 0], [-0.6, 1.35, 0], angle=-0.5, color=PINK, stroke_width=4.0)
        ab_lbl = Text("D", font=SANS, font_size=22, color=PINK).next_to(a_bot, DOWN, buff=0.1)

        self.play(FadeIn(box_L, t_L, box_R, t_R), Create(a_top), FadeIn(at_lbl), Create(a_bot), FadeIn(ab_lbl), run_time=1.8)
        self.wait(6.5)

        # Bottom: Animated Fourier wave + rotating 2x2 phasor circle!
        ph = ValueTracker(0.0)
        circ_c = np.array([-2.3, -1.65, 0.0])
        circ = Circle(radius=1.05, color=TEAL, stroke_width=2.5).move_to(circ_c)
        ax_f = Axes(
            x_range=[0, 2 * PI, PI / 2], y_range=[-1.8, 1.8, 1],
            x_length=4.4, y_length=2.8,
            axis_config={"color": TEAL, "stroke_width": 1.8, "include_tip": True, "include_numbers": False},
        ).move_to([1.35, -1.65, 0])

        def build_fourier():
            t = ph.get_value()
            g = VGroup()
            tip = circ_c + 1.05 * np.array([np.cos(t), np.sin(t), 0.0])
            g.add(Arrow(circ_c, tip, color=GOLD, stroke_width=4.5, buff=0))
            g.add(Dot(tip, radius=0.1, color=MINT))
            wave = ax_f.plot(lambda x: np.cos(x - t) + 0.45 * np.sin(2 * (x - t)) + 0.25 * np.cos(3 * (x - t)), x_range=[0, 2 * PI], color=CYAN, stroke_width=4.0)
            g.add(wave)
            return g

        f_live = always_redraw(build_fourier)
        f4 = pill("Chuỗi Fourier (2N+1 chiều):  D xoay [[0, k], [−k, 0]]", GOLD, y=-5.05)

        self.play(Create(circ), Create(ax_f), FadeIn(f_live, f4), run_time=1.4)
        self.play(ph.animate.set_value(2 * PI), run_time=16.5, rate_func=linear)
        self.wait(7.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~28s): Visual 3-Probe Quiz for p(x) = 3 - 2x + 5x^2
        # =====================================================================
        chip5 = act_chip(self, "5 · Tự kiểm nhanh trong 3 giây", MINT, hold=1.2)
        q_lbl = view_caption("p(x) = 3 − 2x + 5x²  ⇒  Toạ độ Lagrange tại −1, 0, 1?", color=GOLD, size=23, y=2.75, w=8.0)

        ax5 = Axes(
            x_range=[-1.4, 1.4, 1], y_range=[-1, 11.5, 5],
            x_length=6.4, y_length=4.6,
            axis_config={"color": TEAL, "stroke_width": 2.0, "include_tip": True, "include_numbers": False},
        ).move_to([0, -0.35, 0])
        gp5 = ax5.plot(p_q, x_range=[-1.15, 1.15], color=CYAN, stroke_width=4.8)

        probes5 = VGroup()
        for xi, yi, col in [(-1, 10, PINK), (0, 3, GOLD), (1, 6, MINT)]:
            ln = DashedLine(ax5.c2p(xi, 0), ax5.c2p(xi, yi), color=col, stroke_width=3.2)
            dt = Dot(ax5.c2p(xi, yi), radius=0.14, color=col)
            lb = Text(f"({xi}, {yi})", font=SANS, font_size=22, color=col).next_to(dt, UP, buff=0.14)
            probes5.add(VGroup(ln, dt, lb))

        f5 = pill("Toạ độ Lagrange = (p(−1), p(0), p(1)) = (10, 3, 6)", MINT, y=-5.05)

        self.play(FadeIn(q_lbl), Create(ax5), Create(gp5), run_time=1.8)
        self.wait(5.0)
        self.play(LaggedStart(*[FadeIn(pr_i) for pr_i in probes5], lag_ratio=0.45), run_time=2.5)
        self.play(FadeIn(f5), run_time=1.0)
        self.wait(15.5)
