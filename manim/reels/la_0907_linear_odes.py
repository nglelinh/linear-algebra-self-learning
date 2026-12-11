"""Reel: Hệ phương trình vi phân tuyến tính x' = Ax — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 09_07)
A_heat = np.array([[-2.0, 1.0], [1.0, -2.0]])
vals_h, vecs_h = np.linalg.eigh(A_heat)
assert np.allclose(sorted(vals_h), [-3.0, -1.0])
# x(0) = (3, 1) = 2(1,1) + 1(1,-1)
x0_heat = np.array([3.0, 1.0])
assert np.allclose(2 * np.array([1.0, 1.0]) + 1 * np.array([1.0, -1.0]), x0_heat)

# Example 2: A = [[0, 1], [-2, -3]], lam = -1, -2
A_ex2 = np.array([[0.0, 1.0], [-2.0, -3.0]])
P_ex2 = np.array([[1.0, 1.0], [-1.0, -2.0]])
Pinv_ex2 = np.array([[2.0, 1.0], [-1.0, -1.0]])
assert np.allclose(P_ex2 @ Pinv_ex2, np.eye(2))
assert np.allclose(Pinv_ex2 @ A_ex2 @ P_ex2, np.diag([-1.0, -2.0]))

# Self-check: tr = -4, det = -5 => lam^2 + 4lam - 5 = 0 => lam = 1, -5 (saddle!)
assert 1.0 + (-5.0) == -4.0 and 1.0 * (-5.0) == -5.0


def pill(text, color=GOLD, y=-5.15, size=24):
    t = Text(text, font=SANS, font_size=size, color=color)
    if t.width > 7.4:
        t.scale_to_fit_width(7.4)
    bg = RoundedRectangle(
        width=max(t.width + 0.65, 3.6), height=0.88, corner_radius=0.22,
        color=color, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2
    )
    return VGroup(bg, t).move_to([0, y, 0])


def act_chip(scene, label, color=GOLD, hold=1.2):
    p = pill(label, color=color, y=3.75, size=25)
    scene.play(FadeIn(p, shift=DOWN * 0.15), run_time=0.6)
    scene.wait(hold)
    return p


class LinearODEs(Scene):
    def construct(self):
        self.camera.background_color = "#050b14"
        bg = make_starfield(55, seed=907)
        self.add(bg)

        # ---- TITLE (0–4.5s) ----
        title = gradient_serif("Hệ vi phân tuyến tính", size=54, colors=[CYAN, GOLD])
        sub = Text("x′ = Ax  và  bức tranh pha", font=SANS, font_size=29, color=TEAL)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.0)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.8)
        self.wait(2.2)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.6)

        # =====================================================================
        # ACT 1: TRAO ĐỔI NHIỆT HAI PHÒNG (4.6s – 41.5s)
        # =====================================================================
        c1 = act_chip(self, "1. Tách hệ ghép đôi bằng vector riêng", color=CYAN, hold=1.0)

        t_tr = ValueTracker(0.0)

        # Top: Two thermal rooms exchanging heat
        room_y = 1.65
        r1_box = RoundedRectangle(width=2.5, height=1.55, corner_radius=0.18, stroke_width=2.5).move_to([-1.85, room_y, 0])
        r2_box = RoundedRectangle(width=2.5, height=1.55, corner_radius=0.18, stroke_width=2.5).move_to([1.85, room_y, 0])
        r1_lbl = Text("Phòng 1", font=SANS, font_size=21, color=WHITE).move_to([-1.85, room_y + 0.45, 0])
        r2_lbl = Text("Phòng 2", font=SANS, font_size=21, color=WHITE).move_to([1.85, room_y + 0.45, 0])

        def heat_color(val):
            alpha = np.clip(val / 3.0, 0.0, 1.0)
            return interpolate_color(ManimColor("#1b4965"), ManimColor("#ff595e"), alpha)

        rooms_dyn = always_redraw(lambda: VGroup(
            r1_box.copy().set_color(heat_color(2 * np.exp(-t_tr.get_value()) + np.exp(-3 * t_tr.get_value())))
                  .set_fill(heat_color(2 * np.exp(-t_tr.get_value()) + np.exp(-3 * t_tr.get_value())), opacity=0.35),
            r2_box.copy().set_color(heat_color(2 * np.exp(-t_tr.get_value()) - np.exp(-3 * t_tr.get_value())))
                  .set_fill(heat_color(2 * np.exp(-t_tr.get_value()) - np.exp(-3 * t_tr.get_value())), opacity=0.35),
            Text(f"x₁ = {2*np.exp(-t_tr.get_value()) + np.exp(-3*t_tr.get_value()):.2f}", font=SANS, font_size=25, color=GOLD)
                .move_to([-1.85, room_y - 0.15, 0]),
            Text(f"x₂ = {2*np.exp(-t_tr.get_value()) - np.exp(-3*t_tr.get_value()):.2f}", font=SANS, font_size=25, color=CYAN)
                .move_to([1.85, room_y - 0.15, 0]),
        ))
        heat_arrow = DoubleArrow([-0.52, room_y, 0], [0.52, room_y, 0], buff=0, color=CORAL, stroke_width=3.2, max_tip_length_to_length_ratio=0.25)

        # Bottom: Time curves x1(t), x2(t) and mean 2e^-t
        ax1 = Axes(
            x_range=[0, 3.2, 1], y_range=[0, 3.4, 1],
            x_length=6.4, y_length=3.3,
            axis_config={"color": "#4a6572", "stroke_width": 2.0, "include_tip": True},
        ).move_to([0, -1.75, 0])
        ax1_xl = Text("t", font=SANS, font_size=20, color="#8fa8b8").next_to(ax1.x_axis, RIGHT, buff=0.12)
        ax1_yl = Text("T(t)", font=SANS, font_size=20, color="#8fa8b8").next_to(ax1.y_axis, UP, buff=0.12)

        def make_curves():
            tm = max(t_tr.get_value(), 0.02)
            ts = np.linspace(0, tm, 60)
            pts1 = [ax1.c2p(s, 2 * np.exp(-s) + np.exp(-3 * s)) for s in ts]
            pts2 = [ax1.c2p(s, 2 * np.exp(-s) - np.exp(-3 * s)) for s in ts]
            ptsm = [ax1.c2p(s, 2 * np.exp(-s)) for s in ts]
            c_1 = VMobject().set_points_as_corners(pts1).set_color(GOLD).set_stroke(width=4.0)
            c_2 = VMobject().set_points_as_corners(pts2).set_color(CYAN).set_stroke(width=4.0)
            c_m = DashedVMobject(VMobject().set_points_as_corners(ptsm).set_color(LAVENDER).set_stroke(width=2.2), num_dashes=18)
            d1 = Dot(pts1[-1], color=GOLD, radius=0.09)
            d2 = Dot(pts2[-1], color=CYAN, radius=0.09)
            return VGroup(c_m, c_1, c_2, d1, d2)

        curves_dyn = always_redraw(make_curves)
        f1 = pill("x(t) = 2e⁻ᵗ(1, 1) + e⁻³ᵗ(1, −1)", color=GOLD, y=-5.05, size=24)

        self.play(FadeIn(rooms_dyn), FadeIn(r1_lbl), FadeIn(r2_lbl), GrowArrow(heat_arrow),
                  Create(ax1), FadeIn(ax1_xl), FadeIn(ax1_yl), FadeIn(f1), run_time=1.8)
        self.add(curves_dyn)
        self.wait(4.5)
        self.play(t_tr.animate.set_value(1.0), run_time=8.0, rate_func=linear)
        self.wait(3.5)
        self.play(t_tr.animate.set_value(3.0), run_time=10.0, rate_func=linear)
        self.wait(7.0)

        clear_except(self, bg)

        # =====================================================================
        # ACT 2: BỨC TRANH PHA 4 LOẠI ĐIỂM CÂN BẰNG (41.5s – 80.5s)
        # =====================================================================
        c2 = act_chip(self, "2. Bốn bức tranh pha của hệ 2×2", color=TEAL, hold=1.0)

        p_tr = ValueTracker(0.0)
        centers = [
            np.array([-1.85, 1.25, 0]),   # Stable node
            np.array([1.85, 1.25, 0]),    # Saddle
            np.array([-1.85, -2.05, 0]),  # Stable spiral
            np.array([1.85, -2.05, 0]),   # Center
        ]
        titles = [
            ("Nút ổn định", "λ₁, λ₂ < 0", MINT),
            ("Yên ngựa", "λ₁ > 0 > λ₂", CORAL),
            ("Xoáy ổn định", "a < 0, b ≠ 0", CYAN),
            ("Tâm", "λ = ±bi", GOLD),
        ]

        panels = VGroup()
        for ctr, (nm, cond, col) in zip(centers, titles):
            box = RoundedRectangle(width=3.35, height=2.95, corner_radius=0.18, color=col,
                                   fill_color="#09151f", fill_opacity=0.85, stroke_width=2.0).move_to(ctr)
            xh = Line(ctr + LEFT * 1.35, ctr + RIGHT * 1.35, color="#294052", stroke_width=1.4)
            yv = Line(ctr + DOWN * 0.95, ctr + UP * 0.95, color="#294052", stroke_width=1.4)
            lbl = Text(nm, font=SANS, font_size=21, color=col).move_to(ctr + UP * 1.18)
            cnd = Text(cond, font=SANS, font_size=18, color="#b8d0e0").move_to(ctr + DOWN * 1.18)
            panels.add(VGroup(box, xh, yv, lbl, cnd))

        # Precompute trajectories for each of the 4 systems
        def traj_node(u0, v0, s):
            return np.array([u0 * np.exp(-0.8 * s), v0 * np.exp(-2.4 * s)])

        def traj_saddle(u0, v0, s):
            return np.array([u0 * np.exp(1.1 * s), v0 * np.exp(-1.1 * s)])

        def traj_spiral(r0, ang0, s):
            r = r0 * np.exp(-0.55 * s)
            ang = ang0 + 2.6 * s
            return np.array([r * np.cos(ang), r * np.sin(ang)])

        def traj_center(r0, ang0, s):
            ang = ang0 + 2.5 * s
            return np.array([r0 * np.cos(ang), 0.72 * r0 * np.sin(ang)])

        def make_phase_dyn():
            prog = p_tr.get_value()
            g = VGroup()
            # 1) Stable node
            for (u0, v0) in [(1.1, 0.8), (-1.1, 0.8), (1.1, -0.8), (-1.1, -0.8)]:
                ts = np.linspace(0, 2.2 * max(prog, 0.02), 36)
                pts = [centers[0] + np.array([traj_node(u0, v0, s)[0], traj_node(u0, v0, s)[1], 0]) for s in ts]
                g.add(VMobject().set_points_as_corners(pts).set_color(MINT).set_stroke(width=2.6))
                g.add(Dot(pts[-1], color=WHITE, radius=0.055))
            # 2) Saddle
            for (u0, v0) in [(0.14, 0.85), (-0.14, 0.85), (0.14, -0.85), (-0.14, -0.85)]:
                ts = np.linspace(0, 1.9 * max(prog, 0.02), 36)
                pts = [centers[1] + np.array([np.clip(traj_saddle(u0, v0, s)[0], -1.2, 1.2),
                                              np.clip(traj_saddle(u0, v0, s)[1], -0.88, 0.88), 0]) for s in ts]
                g.add(VMobject().set_points_as_corners(pts).set_color(CORAL).set_stroke(width=2.6))
                g.add(Dot(pts[-1], color=WHITE, radius=0.055))
            # 3) Stable spiral
            for ang0 in [0.0, np.pi]:
                ts = np.linspace(0, 3.2 * max(prog, 0.02), 64)
                pts = [centers[2] + np.array([traj_spiral(0.95, ang0, s)[0], traj_spiral(0.95, ang0, s)[1], 0]) for s in ts]
                g.add(VMobject().set_points_as_corners(pts).set_color(CYAN).set_stroke(width=2.6))
                g.add(Dot(pts[-1], color=WHITE, radius=0.055))
            # 4) Center
            for r0 in [0.5, 0.95]:
                ts = np.linspace(0, 2.6 * max(prog, 0.02), 64)
                pts = [centers[3] + np.array([traj_center(r0, 0.0, s)[0], traj_center(r0, 0.0, s)[1], 0]) for s in ts]
                g.add(VMobject().set_points_as_corners(pts).set_color(GOLD).set_stroke(width=2.6))
                g.add(Dot(pts[-1], color=WHITE, radius=0.055))
            return g

        phase_dyn = always_redraw(make_phase_dyn)
        f2 = pill("Trị riêng quyết định toàn bộ dáng quỹ đạo", color=TEAL, y=-5.05, size=24)

        self.play(FadeIn(panels), FadeIn(f2), run_time=1.6)
        self.add(phase_dyn)
        self.wait(3.0)
        self.play(p_tr.animate.set_value(1.0), run_time=16.0, rate_func=linear)
        self.wait(4.0)
        # Replay once smoothly for clarity
        p_tr.set_value(0.02)
        self.play(p_tr.animate.set_value(1.0), run_time=9.0, rate_func=linear)
        self.wait(3.5)

        clear_except(self, bg)

        # =====================================================================
        # ACT 3: HÀM MŨ MA TRẬN e^{At} = P e^{Dt} P⁻¹ (80.5s – 117.5s)
        # =====================================================================
        c3 = act_chip(self, "3. Hàm mũ ma trận  eᴬᵗ = PeᴰᵗP⁻¹", color=LAVENDER, hold=1.0)

        ax3 = Axes(
            x_range=[-2.4, 2.4, 1], y_range=[-2.4, 2.4, 1],
            x_length=5.6, y_length=5.6,
            axis_config={"color": "#455a64", "stroke_width": 2.0, "include_tip": True},
        ).move_to([0, -0.45, 0])

        # Eigenvector lines v1=(1,-1) slow (lam=-1), v2=(1,-2) fast (lam=-2)
        l_v1 = DashedLine(ax3.c2p(-2.0, 2.0), ax3.c2p(2.0, -2.0), color=GOLD, stroke_width=2.4)
        l_v2 = DashedLine(ax3.c2p(-1.1, 2.2), ax3.c2p(1.1, -2.2), color=PINK, stroke_width=2.4)
        lbl_v1 = Text("v₁ (λ = −1)", font=SANS, font_size=20, color=GOLD).move_to(ax3.c2p(1.55, -1.95))
        lbl_v2 = Text("v₂ (λ = −2)", font=SANS, font_size=20, color=PINK).move_to(ax3.c2p(-1.55, 1.95))

        t3 = ValueTracker(0.0)
        thetas = np.linspace(0, 2 * np.pi, 72)
        unit_pts = np.vstack([1.8 * np.cos(thetas), 1.8 * np.sin(thetas)])

        def eAt(t):
            D = np.diag([np.exp(-t), np.exp(-2 * t)])
            return P_ex2 @ D @ Pinv_ex2

        def make_exp_flow():
            t = t3.get_value()
            M = eAt(t)
            pts = M @ unit_pts
            poly = VMobject().set_points_as_corners([ax3.c2p(pts[0, i], pts[1, i]) for i in range(len(thetas))])
            poly.set_color(CYAN).set_fill(CYAN, opacity=0.18).set_stroke(width=3.8)
            # Track 2 sample points
            p_a = M @ np.array([1.8, 0.0])
            p_b = M @ np.array([0.0, 1.8])
            da = Dot(ax3.c2p(p_a[0], p_a[1]), color=GOLD, radius=0.10)
            db = Dot(ax3.c2p(p_b[0], p_b[1]), color=MINT, radius=0.10)
            badge = Text(f"t = {t:.2f}  |  det(eᴬᵗ) = e⁻³ᵗ = {np.exp(-3*t):.2f}", font=SANS, font_size=22, color=LAVENDER).move_to([0, 2.75, 0])
            return VGroup(poly, da, db, badge)

        exp_dyn = always_redraw(make_exp_flow)
        f3 = pill("x(t) = eᴬᵗ x(0) = P diag(e⁻ᵗ, e⁻²ᵗ) P⁻¹ x(0)", color=LAVENDER, y=-5.05, size=22)

        self.play(Create(ax3), Create(l_v1), Create(l_v2), FadeIn(lbl_v1), FadeIn(lbl_v2), FadeIn(f3), run_time=1.8)
        self.add(exp_dyn)
        self.wait(4.5)
        self.play(t3.animate.set_value(1.2), run_time=10.0, rate_func=linear)
        self.wait(4.0)
        self.play(t3.animate.set_value(2.4), run_time=9.0, rate_func=linear)
        self.wait(5.8)

        clear_except(self, bg)

        # =====================================================================
        # ACT 4: LÒ XO GIẢM CHẤN — TỪ TÂM SANG XOÁY SANG NÚT (117.5s – 155.5s)
        # =====================================================================
        c4 = act_chip(self, "4. Lò xo giảm chấn: vai trò hệ số ζ", color=GOLD, hold=1.0)

        # Top: Animated spring-mass horizontal
        wall = Line([-3.1, 2.35, 0], [-3.1, 1.25, 0], color="#8fa8b8", stroke_width=4.0)
        y_tr = ValueTracker(1.0)
        zeta_mode = ValueTracker(0.0)  # 0: zeta=0, 1: zeta=0.28, 2: zeta=1.4

        def make_spring_block():
            y = y_tr.get_value()
            bx = 0.0 + 1.45 * y
            # Zigzag spring from -3.1 to bx-0.42
            xs = np.linspace(-3.1, bx - 0.42, 17)
            pts = [np.array([xs[0], 1.8, 0])]
            for k in range(1, len(xs) - 1):
                pts.append(np.array([xs[k], 1.8 + (0.28 if k % 2 else -0.28), 0]))
            pts.append(np.array([xs[-1], 1.8, 0]))
            spr = VMobject().set_points_as_corners(pts).set_color(CYAN).set_stroke(width=3.0)
            blk = RoundedRectangle(width=0.84, height=0.84, corner_radius=0.12, color=GOLD,
                                   fill_color=GOLD, fill_opacity=0.45, stroke_width=2.8).move_to([bx, 1.8, 0])
            eq_line = DashedLine([0, 1.15, 0], [0, 2.45, 0], color="#4a6572", stroke_width=1.6)
            return VGroup(eq_line, spr, blk)

        spring_dyn = always_redraw(make_spring_block)

        # Bottom: Three waveforms y(t) overlaid for zeta = 0, 0.25, 1.4
        ax4 = Axes(
            x_range=[0, 10, 2], y_range=[-1.3, 1.3, 1],
            x_length=6.4, y_length=3.4,
            axis_config={"color": "#455a64", "stroke_width": 2.0, "include_tip": True},
        ).move_to([0, -1.65, 0])
        t4 = ValueTracker(0.0)

        def y_undamped(t):
            return np.cos(t)

        def y_under(t):
            wd = np.sqrt(1.0 - 0.25 ** 2)
            return np.exp(-0.25 * t) * (np.cos(wd * t) + (0.25 / wd) * np.sin(wd * t))

        def y_over(t):
            # zeta = 1.4: r1, r2 = -1.4 +- sqrt(0.96)
            sq = np.sqrt(1.4 ** 2 - 1.0)
            r1, r2 = -1.4 + sq, -1.4 - sq
            return (r2 * np.exp(r1 * t) - r1 * np.exp(r2 * t)) / (r2 - r1)

        f4 = pill("y″ + 2ζy′ + y = 0  →  λ = −ζ ± √(ζ² − 1)", color=GOLD, y=-5.05, size=23)

        self.play(Create(wall), Create(ax4), FadeIn(f4), run_time=1.4)
        self.add(spring_dyn)

        # Regime 1: zeta = 0 (Center)
        tag1 = Text("ζ = 0  (Tâm: dao động mãi)", font=SANS, font_size=22, color=GOLD).move_to([0, 0.55, 0])
        c_und = always_redraw(lambda: VMobject().set_points_as_corners(
            [ax4.c2p(s, y_undamped(s)) for s in np.linspace(0, max(t4.get_value(), 0.05), 80)]
        ).set_color(GOLD).set_stroke(width=3.2))
        self.play(FadeIn(tag1), run_time=0.5)
        self.add(c_und)

        def upd_block_und(m):
            y_tr.set_value(y_undamped(t4.get_value()))
        self.add_updater(upd_block_und)
        self.play(t4.animate.set_value(9.5), run_time=9.0, rate_func=linear)
        self.remove_updater(upd_block_und)
        c_und_static = c_und.copy().set_stroke(opacity=0.35)
        self.remove(c_und)
        self.add(c_und_static)

        # Regime 2: zeta = 0.25 (Stable spiral)
        t4.set_value(0.0)
        tag2 = Text("ζ = 0.25  (Xoáy ổn định: tắt dần)", font=SANS, font_size=22, color=CYAN).move_to([0, 0.55, 0])
        c_under = always_redraw(lambda: VMobject().set_points_as_corners(
            [ax4.c2p(s, y_under(s)) for s in np.linspace(0, max(t4.get_value(), 0.05), 80)]
        ).set_color(CYAN).set_stroke(width=3.6))
        self.play(ReplacementTransform(tag1, tag2), run_time=0.5)
        self.add(c_under)

        def upd_block_under(m):
            y_tr.set_value(y_under(t4.get_value()))
        self.add_updater(upd_block_under)
        self.play(t4.animate.set_value(9.5), run_time=10.5, rate_func=linear)
        self.remove_updater(upd_block_under)
        c_under_static = c_under.copy().set_stroke(opacity=0.45)
        self.remove(c_under)
        self.add(c_under_static)

        # Regime 3: zeta = 1.4 (Stable node)
        t4.set_value(0.0)
        tag3 = Text("ζ = 1.4  (Nút ổn định: không nảy)", font=SANS, font_size=22, color=MINT).move_to([0, 0.55, 0])
        c_over = always_redraw(lambda: VMobject().set_points_as_corners(
            [ax4.c2p(s, y_over(s)) for s in np.linspace(0, max(t4.get_value(), 0.05), 80)]
        ).set_color(MINT).set_stroke(width=3.8))
        self.play(ReplacementTransform(tag2, tag3), run_time=0.5)
        self.add(c_over)

        def upd_block_over(m):
            y_tr.set_value(y_over(t4.get_value()))
        self.add_updater(upd_block_over)
        self.play(t4.animate.set_value(9.5), run_time=9.5, rate_func=linear)
        self.remove_updater(upd_block_over)
        self.wait(3.8)

        clear_except(self, bg)

        # =====================================================================
        # ACT 5: MIỀN ỔN ĐỊNH & TỰ KIỂM (155.5s – 186s)
        # =====================================================================
        c5 = act_chip(self, "5. Miền ổn định & câu hỏi tự kiểm", color=MINT, hold=1.0)

        # Complex plane stability region: Left half-plane Re(λ) < 0
        plane = Axes(
            x_range=[-6, 3, 2], y_range=[-3, 3, 1],
            x_length=6.4, y_length=4.4,
            axis_config={"color": "#546e7a", "stroke_width": 2.0, "include_tip": True},
        ).move_to([0, 0.35, 0])
        # Left green region (Re < 0)
        p_tl = plane.c2p(-6, 3)
        p_br = plane.c2p(0, -3)
        left_rect = Rectangle(
            width=abs(p_br[0] - p_tl[0]), height=abs(p_tl[1] - p_br[1]),
            color=MINT, fill_color=MINT, fill_opacity=0.16, stroke_width=0
        ).move_to([(p_tl[0] + p_br[0]) / 2, (p_tl[1] + p_br[1]) / 2, 0])

        p_tr2 = plane.c2p(3, 3)
        right_rect = Rectangle(
            width=abs(p_tr2[0] - p_br[0]), height=abs(p_tl[1] - p_br[1]),
            color=CORAL, fill_color=CORAL, fill_opacity=0.14, stroke_width=0
        ).move_to([(p_tr2[0] + p_br[0]) / 2, (p_tl[1] + p_br[1]) / 2, 0])

        lbl_stable = Text("Re(λ) < 0\nỔn định", font=SANS, font_size=22, color=MINT).move_to(plane.c2p(-3.2, 1.9))
        lbl_unstable = Text("Re(λ) > 0\nBùng nổ", font=SANS, font_size=22, color=CORAL).move_to(plane.c2p(1.6, 1.9))

        q_box = pill("tr A = −4,  det A = −5  →  có ổn định không?", color=GOLD, y=-3.25, size=23)

        self.play(FadeIn(left_rect), FadeIn(right_rect), Create(plane), FadeIn(lbl_stable), FadeIn(lbl_unstable),
                  FadeIn(q_box), run_time=1.8)
        self.wait(7.5)

        # Reveal eigenvalues λ = -5 and λ = +1
        d_m5 = Dot(plane.c2p(-5, 0), color=MINT, radius=0.14)
        d_p1 = Dot(plane.c2p(1, 0), color=CORAL, radius=0.16)
        t_m5 = Text("λ₂ = −5", font=SANS, font_size=22, color=MINT).next_to(d_m5, DOWN, buff=0.2)
        t_p1 = Text("λ₁ = +1 !", font=SANS, font_size=22, color=CORAL).next_to(d_p1, DOWN, buff=0.2)
        ans = pill("KHÔNG! Yên ngựa (cần tr A < 0 VÀ det A > 0)", color=CORAL, y=-5.05, size=22)

        self.play(GrowFromCenter(d_m5), FadeIn(t_m5), GrowFromCenter(d_p1), FadeIn(t_p1), run_time=1.4)
        self.play(FadeIn(ans, shift=UP * 0.2), Indicate(d_p1, color=GOLD, scale_factor=1.5), run_time=1.2)
        self.wait(13.0)
