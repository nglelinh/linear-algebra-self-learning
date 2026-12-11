"""Reel: Trị riêng phức và ma trận quay — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 09_05)
A_rot = np.array([[1.0, -1.0], [1.0, 1.0]])
eigs_rot = np.linalg.eigvals(A_rot)
assert np.allclose(np.sort_complex(eigs_rot), [1 - 1j, 1 + 1j])

# Example 1 & 2: A = [[1, -2], [1, 3]], P = [[-1, -1], [1, 0]], C = [[2, -1], [1, 2]]
A_ex = np.array([[1.0, -2.0], [1.0, 3.0]])
P_ex = np.array([[-1.0, -1.0], [1.0, 0.0]])
C_ex = np.array([[2.0, -1.0], [1.0, 2.0]])
assert np.allclose(A_ex @ P_ex, P_ex @ C_ex)
assert np.isclose(np.sqrt(2.0 ** 2 + 1.0 ** 2), np.sqrt(5.0))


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


class ComplexEigenvaluesRotation(Scene):
    def construct(self):
        stars = make_starfield(85, seed=905)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · TRỊ RIÊNG PHỨC & QUAY", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Trị Riêng Phức\n& Ma Trận Quay", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~38s): No Real Eigenvector! Ax always leads x by 45° & scales √2
        # =====================================================================
        act_chip(self, "1 · Mọi hướng đều bị xoay 45° — không có v thực!", CYAN, hold=1.4)
        th1 = ValueTracker(0.0)
        orig1 = np.array([0.0, -0.45, 0.0])

        def build_rot():
            th = th1.get_value()
            x = np.array([np.cos(th), np.sin(th)])
            Ax = A_rot @ x
            g = VGroup()
            g.add(Circle(radius=1.7, color=TEAL, stroke_width=1.6, stroke_opacity=0.4).move_to(orig1))
            g.add(Circle(radius=1.7 * np.sqrt(2), color=LAVENDER, stroke_width=1.6, stroke_opacity=0.4).move_to(orig1))
            px = orig1 + 1.7 * np.array([x[0], x[1], 0.0])
            pAx = orig1 + 1.7 * np.array([Ax[0], Ax[1], 0.0])
            g.add(Arc(radius=0.72, start_angle=th, angle=PI / 4, arc_center=orig1, color=GOLD, stroke_width=3.6))
            g.add(Arrow(orig1, px, color=CYAN, stroke_width=5.4, buff=0))
            g.add(Arrow(orig1, pAx, color=PINK, stroke_width=5.4, buff=0))
            g.add(Text("x", font=SANS, font_size=22, color=CYAN).move_to(px + 0.35 * np.array([x[0], x[1], 0])))
            g.add(Text("Ax (×√2)", font=SANS, font_size=21, color=PINK).move_to(pAx + 0.42 * np.array([Ax[0], Ax[1], 0]) / np.sqrt(2)))
            g.add(Text("Góc lệch luôn = 45°!", font=SANS, font_size=23, color=GOLD).move_to([0, 2.55, 0]))
            return g

        stage1 = always_redraw(build_rot)
        f1 = pill("A = [[1, −1], [1, 1]]  ⇒  λ = 1 ± i = √2 e^(±iπ/4)", color=CYAN, y=-5.05, size=22)
        self.play(FadeIn(stage1), FadeIn(f1), run_time=1.0)
        self.play(th1.animate.set_value(2 * PI), run_time=24.0, rate_func=linear)
        self.wait(10.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~36s): Complex Plane Conjugate Pair a ± bi (Modulus r & Angle φ)
        # =====================================================================
        act_chip(self, "2 · Cặp liên hợp a ± bi trên mặt phẳng phức", MINT, hold=1.4)
        phi_tr = ValueTracker(PI / 4)
        orig2 = np.array([-0.65, -0.35, 0.0])
        sc2 = 1.65

        def build_cplane():
            ph = phi_tr.get_value()
            r = np.sqrt(2.0)
            a_v, b_v = r * np.cos(ph), r * np.sin(ph)
            g = VGroup()
            g.add(Arrow(orig2 + LEFT * 2.5, orig2 + RIGHT * 4.0, color=TEAL, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.03))
            g.add(Arrow(orig2 + DOWN * 2.6, orig2 + UP * 2.6, color=TEAL, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.03))
            g.add(Text("Re", font=SANS, font_size=20, color=TEAL).move_to(orig2 + RIGHT * 4.2))
            g.add(Text("Im", font=SANS, font_size=20, color=TEAL).move_to(orig2 + UP * 2.85))
            g.add(Circle(radius=r * sc2, color=LAVENDER, stroke_width=1.8, stroke_opacity=0.45).move_to(orig2))
            p_pos = orig2 + sc2 * np.array([a_v, b_v, 0.0])
            p_neg = orig2 + sc2 * np.array([a_v, -b_v, 0.0])
            g.add(DashedLine(p_pos, p_neg, color=GOLD, stroke_width=2.2, dash_length=0.14))
            g.add(Arrow(orig2, p_pos, color=MINT, stroke_width=5.2, buff=0))
            g.add(Arrow(orig2, p_neg, color=PINK, stroke_width=5.2, buff=0))
            g.add(Arc(radius=0.68, start_angle=0, angle=ph, arc_center=orig2, color=GOLD, stroke_width=3.2))
            g.add(Text("λ = a + bi", font=SANS, font_size=21, color=MINT).move_to(p_pos + RIGHT * 1.15))
            g.add(Text("λ̄ = a − bi", font=SANS, font_size=21, color=PINK).move_to(p_neg + RIGHT * 1.15))
            deg = int(round(np.degrees(ph)))
            g.add(Text(f"r = |λ| = √(a²+b²)   |   φ = {deg}°", font=SANS, font_size=22, color=GOLD).move_to([0, -3.55, 0]))
            return g

        stage2 = always_redraw(build_cplane)
        f2 = pill("Ma trận thực: trị riêng phức luôn đi thành cặp λ, λ̄", color=MINT, y=-5.05, size=22)
        self.play(FadeIn(stage2), FadeIn(f2), run_time=1.0)
        self.wait(5.5)
        self.play(phi_tr.animate.set_value(1.15), run_time=8.5, rate_func=smooth)
        self.wait(6.0)
        self.play(phi_tr.animate.set_value(PI / 4), run_time=7.5, rate_func=smooth)
        self.wait(4.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~38s): 3 Spiral Regimes: r < 1 (In), r = 1 (Orbit), r > 1 (Out)
        # =====================================================================
        act_chip(self, "3 · Ba quỹ đạo xoắn ốc theo môđun r = |λ|", GOLD, hold=1.4)
        k_tr = ValueTracker(0.0)
        centers = [np.array([-2.35, -0.35, 0]), np.array([0.0, -0.35, 0]), np.array([2.35, -0.35, 0])]

        def build_spirals():
            kf = k_tr.get_value()  # 0 -> 14 steps
            g = VGroup()
            specs = [
                (0.86, 1.05, MINT, "r < 1", "Xoắn vào gốc"),
                (1.00, 0.85, CYAN, "r = 1", "Elip đóng"),
                (1.12, 0.28, CORAL, "r > 1", "Xoắn ra xa"),
            ]
            for idx, (r_base, r0, col, t_top, t_bot) in enumerate(specs):
                c = centers[idx]
                g.add(Dot(c, radius=0.05, color=WHITE))
                ts = np.linspace(0.0, max(0.05, kf), 70)
                pts = []
                for tv in ts:
                    rad = r0 * (r_base ** tv)
                    ang = 0.65 * tv
                    pts.append(c + np.array([rad * np.cos(ang), rad * np.sin(ang) * 0.78, 0.0]))
                g.add(VMobject(color=col, stroke_width=3.6).set_points_as_corners(pts))
                g.add(Dot(pts[-1], radius=0.10, color=GOLD))
                g.add(Text(t_top, font=SANS, font_size=24, color=col).move_to(c + UP * 1.95))
                g.add(Text(t_bot, font=SANS, font_size=19, color=col).move_to(c + DOWN * 1.85))
            return g

        stage3 = always_redraw(build_spirals)
        f3 = pill("xₖ₊₁ = A xₖ :  r < 1 ổn định  |  r = 1 tuần hoàn  |  r > 1 nổ", color=GOLD, y=-5.05, size=20)
        self.play(FadeIn(stage3), FadeIn(f3), run_time=1.0)
        self.play(k_tr.animate.set_value(12.0), run_time=18.0, rate_func=linear)
        self.wait(15.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~38s): Real Form A = P C P^-1 & Predator-Prey Oscillations
        # =====================================================================
        act_chip(self, "4 · Dạng thực A = PCP⁻¹ & Chu kỳ Thỏ – Cáo", LAVENDER, hold=1.4)
        ph4 = ValueTracker(0.0)
        orig4 = np.array([-2.95, -1.65, 0.0])

        def build_pred_prey():
            t = ph4.get_value()
            g = VGroup()
            g.add(Arrow(orig4 + LEFT * 0.2, orig4 + RIGHT * 6.3, color=TEAL, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.03))
            g.add(Arrow(orig4 + DOWN * 1.6, orig4 + UP * 3.2, color=TEAL, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.03))
            xs = np.linspace(0, 6.0, 100)
            y_mid = orig4[1] + 0.85
            pts_rab = [np.array([orig4[0] + x, y_mid + 1.15 * np.cos(1.4 * x - t), 0.0]) for x in xs]
            pts_fox = [np.array([orig4[0] + x, y_mid + 1.15 * np.sin(1.4 * x - t), 0.0]) for x in xs]
            g.add(VMobject(color=MINT, stroke_width=4.4).set_points_as_corners(pts_rab))
            g.add(VMobject(color=CORAL, stroke_width=4.4).set_points_as_corners(pts_fox))
            g.add(Text("Thỏ (lệch pha 90°)", font=SANS, font_size=21, color=MINT).move_to([-1.6, 2.35, 0]))
            g.add(Text("Cáo (săn mồi)", font=SANS, font_size=21, color=CORAL).move_to([1.8, 2.35, 0]))
            return g

        stage4 = always_redraw(build_pred_prey)
        c_box = pill("C = [[a, −b], [b, a]] = r · R_φ", color=CYAN, y=-3.75, size=24)
        f4 = pill("P = [Re v, Im v]  ⇒  A = PCP⁻¹ hoàn toàn thực!", color=LAVENDER, y=-5.05, size=22)
        self.play(FadeIn(stage4), FadeIn(c_box), FadeIn(f4), run_time=1.0)
        self.play(ph4.animate.set_value(4 * PI), run_time=24.0, rate_func=linear)
        self.wait(9.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~32s): Quick Self-Check — det A = 1 & |tr A| < 2 -> Closed Ellipse
        # =====================================================================
        act_chip(self, "5 · Tự kiểm: det A = 1 và |tr A| < 2", PINK, hold=1.4)
        q5 = pill("det(A) = 1   và   |tr(A)| < 2", color=GOLD, y=1.85, size=25)
        s1 = pill("(tr A)² < 4 det A  ⇒  Cặp trị riêng phức λ, λ̄", color=CYAN, y=0.15, size=22)
        s2 = pill("|λ|² = λ·λ̄ = det A = 1  ⇒  r = 1 (Elip đóng ✓)", color=MINT, y=-1.65, size=22)
        f5 = pill("Quỹ đạo Aᵏx₀ quay mãi trên một elip đóng!", color=PINK, y=-5.05, size=23)

        self.play(FadeIn(q5), FadeIn(f5), run_time=1.2)
        self.wait(6.5)
        self.play(FadeIn(s1, shift=UP * 0.15), run_time=1.2)
        self.wait(7.0)
        self.play(FadeIn(s2, shift=UP * 0.15), run_time=1.2)
        self.wait(11.5)
        clear_except(self, keep, rt=0.8)
        self.wait(1.0)
