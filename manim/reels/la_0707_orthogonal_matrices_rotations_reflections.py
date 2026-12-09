"""Reel: Ma trận trực giao, phép quay và phép phản xạ — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 07_07)
x_hh = np.array([3.0, 4.0])
y_hh = np.array([5.0, 0.0])
w_hh = x_hh - y_hh  # (-2, 4)
H_hh = np.eye(2) - 2.0 * np.outer(w_hh, w_hh) / np.dot(w_hh, w_hh)
assert np.allclose(H_hh, np.array([[0.6, 0.8], [0.8, -0.6]]))
assert np.allclose(H_hh @ x_hh, y_hh)
assert np.allclose(H_hh @ H_hh, np.eye(2))
assert np.isclose(np.linalg.det(H_hh), -1.0)

# Quiz: Q = (1/sqrt(2)) [[1, 1], [1, -1]]
Q_qz = np.array([[1.0, 1.0], [1.0, -1.0]]) / np.sqrt(2.0)
assert np.allclose(Q_qz.T @ Q_qz, np.eye(2))
assert np.isclose(np.linalg.det(Q_qz), -1.0)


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


class OrthogonalMatricesRotationsReflections(Scene):
    def construct(self):
        stars = make_starfield(85, seed=707)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · MA TRẬN TRỰC GIAO", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Phép Quay &\nPhản Xạ Gương", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~38s): Rigid Isometry — Preserving Lengths & Angles
        # =====================================================================
        act_chip(self, "1 · Phép đẳng cự: Giữ nguyên độ dài & góc", CYAN, hold=1.4)
        th1 = ValueTracker(0.0)
        orig1 = np.array([0.0, -0.35, 0.0])

        def build_act1():
            th = th1.get_value()
            c, s = np.cos(th), np.sin(th)
            R = np.array([[c, -s], [s, c]])
            v1 = R @ np.array([2.2, 0.4])
            v2 = R @ np.array([0.3, 2.0])
            g = VGroup()
            g.add(Circle(radius=2.24, color=TEAL, stroke_width=1.8, stroke_opacity=0.45).move_to(orig1))
            g.add(Line(orig1 + LEFT * 3.0, orig1 + RIGHT * 3.0, color=TEAL, stroke_width=1.4, stroke_opacity=0.35))
            g.add(Line(orig1 + DOWN * 2.8, orig1 + UP * 2.8, color=TEAL, stroke_width=1.4, stroke_opacity=0.35))
            p1 = orig1 + np.array([v1[0], v1[1], 0.0])
            p2 = orig1 + np.array([v2[0], v2[1], 0.0])
            tri = Polygon(orig1, p1, p2, color=CYAN, fill_color=CYAN, fill_opacity=0.16, stroke_width=2.2)
            g.add(tri)
            a1 = np.arctan2(v1[1], v1[0])
            a2 = np.arctan2(v2[1], v2[0])
            da = (a2 - a1) % (2 * PI)
            g.add(Arc(radius=0.72, start_angle=a1, angle=da, arc_center=orig1, color=GOLD, stroke_width=3.5))
            g.add(Arrow(orig1, p1, color=CYAN, stroke_width=5.4, buff=0))
            g.add(Arrow(orig1, p2, color=PINK, stroke_width=5.4, buff=0))
            g.add(Text("Qx", font=SANS, font_size=22, color=CYAN).move_to(p1 + 0.35 * (p1 - orig1) / np.linalg.norm(p1 - orig1)))
            g.add(Text("Qy", font=SANS, font_size=22, color=PINK).move_to(p2 + 0.35 * (p2 - orig1) / np.linalg.norm(p2 - orig1)))
            deg = int(round(np.degrees(th)))
            g.add(Text(f"θ = {deg}°  |  α không đổi", font=SANS, font_size=22, color=GOLD).move_to([0, -3.55, 0]))
            return g

        stage1 = always_redraw(build_act1)
        f1 = pill("QᵀQ = I  ⇔  ‖Qx‖ = ‖x‖  &  ⟨Qx, Qy⟩ = ⟨x, y⟩", color=CYAN, y=-5.05, size=21)
        self.play(FadeIn(stage1), FadeIn(f1), run_time=1.0)
        self.wait(4.5)
        self.play(th1.animate.set_value(2 * PI / 3), run_time=10.5, rate_func=smooth)
        self.wait(5.0)
        self.play(th1.animate.set_value(4 * PI / 3), run_time=9.0, rate_func=smooth)
        self.wait(5.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~36s): det Q = +1 (Rotation) vs det Q = -1 (Reflection)
        # =====================================================================
        act_chip(self, "2 · det Q = +1 (Quay)  vs  det Q = −1 (Lật)", MINT, hold=1.4)
        p2_tr = ValueTracker(0.0)
        c_left = np.array([-2.05, -0.35, 0.0])
        c_right = np.array([2.05, -0.35, 0.0])

        def build_act2():
            s = p2_tr.get_value()
            g = VGroup()
            # Left: Rotation det = +1 (preserves counterclockwise orientation)
            th = s * 1.15
            R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
            e1L = R @ np.array([1.45, 0.0])
            e2L = R @ np.array([0.0, 1.45])
            g.add(Polygon(c_left, c_left + [e1L[0], e1L[1], 0], c_left + [e2L[0], e2L[1], 0],
                          color=MINT, fill_color=MINT, fill_opacity=0.20, stroke_width=2.0))
            g.add(Arrow(c_left, c_left + [e1L[0], e1L[1], 0], color=CYAN, stroke_width=4.6, buff=0))
            g.add(Arrow(c_left, c_left + [e2L[0], e2L[1], 0], color=MINT, stroke_width=4.6, buff=0))
            g.add(Arc(radius=0.55, start_angle=th, angle=PI / 2, arc_center=c_left, color=GOLD, stroke_width=3.2))
            g.add(Text("det = +1", font=SANS, font_size=24, color=MINT).move_to(c_left + UP * 2.15))
            g.add(Text("Giữ chiều ↺", font=SANS, font_size=20, color=MINT).move_to(c_left + DOWN * 1.85))

            # Right: Reflection across y = x (flips orientation smoothly)
            e1R = (1 - s) * np.array([1.45, 0.0]) + s * np.array([0.0, 1.45])
            e2R = (1 - s) * np.array([0.0, 1.45]) + s * np.array([1.45, 0.0])
            g.add(DashedLine(c_right + [-1.3, -1.3, 0], c_right + [1.5, 1.5, 0], color=GOLD, stroke_width=2.4, dash_length=0.14))
            col_r = CORAL if s > 0.5 else LAVENDER
            g.add(Polygon(c_right, c_right + [e1R[0], e1R[1], 0], c_right + [e2R[0], e2R[1], 0],
                          color=col_r, fill_color=col_r, fill_opacity=0.22, stroke_width=2.0))
            g.add(Arrow(c_right, c_right + [e1R[0], e1R[1], 0], color=CYAN, stroke_width=4.6, buff=0))
            g.add(Arrow(c_right, c_right + [e2R[0], e2R[1], 0], color=PINK, stroke_width=4.6, buff=0))
            g.add(Text("det = −1", font=SANS, font_size=24, color=CORAL).move_to(c_right + UP * 2.15))
            st_r = "Lật chiều ↻" if s > 0.5 else "Đang lật..."
            g.add(Text(st_r, font=SANS, font_size=20, color=CORAL).move_to(c_right + DOWN * 1.85))
            return g

        stage2 = always_redraw(build_act2)
        f2 = pill("det(Q) = ±1  |  Q⁻¹ = Qᵀ", color=GOLD, y=-5.05, size=25)
        self.play(FadeIn(stage2), FadeIn(f2), run_time=1.0)
        self.wait(5.0)
        self.play(p2_tr.animate.set_value(1.0), run_time=9.5, rate_func=smooth)
        self.wait(6.5)
        self.play(p2_tr.animate.set_value(0.0), run_time=6.0, rate_func=smooth)
        self.play(p2_tr.animate.set_value(1.0), run_time=4.5, rate_func=smooth)
        self.wait(2.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~38s): Householder Reflection x=(3,4) -> y=(5,0)
        # =====================================================================
        act_chip(self, "3 · Phản xạ Householder H = I − 2uuᵀ", GOLD, hold=1.4)
        orig3 = np.array([-0.55, -0.75, 0.0])
        sc3 = 0.56
        r3 = 5.0 * sc3
        circ3 = Circle(radius=r3, color=TEAL, stroke_width=1.8, stroke_opacity=0.45).move_to(orig3)
        px = orig3 + sc3 * np.array([3.0, 4.0, 0.0])
        py = orig3 + sc3 * np.array([5.0, 0.0, 0.0])

        # Mirror line u_perp: w = (-2, 4) -> mirror direction = (2, 1)
        m_dir = np.array([2.0, 1.0, 0.0]) / np.sqrt(5.0)
        mirror = Line(orig3 - 2.6 * m_dir, orig3 + 3.4 * m_dir, color=CYAN, stroke_width=3.6)
        m_lbl = Text("Gương u⊥", font=SANS, font_size=20, color=CYAN).move_to(orig3 + 3.1 * m_dir + UP * 0.35)

        arr_x = Arrow(orig3, px, color=GOLD, stroke_width=5.4, buff=0)
        lbl_x = Text("x = (3, 4)", font=SANS, font_size=21, color=GOLD).move_to(px + UP * 0.35)
        arr_y = Arrow(orig3, py, color=MINT, stroke_width=5.4, buff=0)
        lbl_y = Text("Hx = (5, 0)", font=SANS, font_size=21, color=MINT).move_to(py + DOWN * 0.42 + RIGHT * 0.2)

        refl_t = ValueTracker(0.0)

        def build_refl():
            s = refl_t.get_value()
            pt = (1 - s) * px + s * py
            g = VGroup()
            g.add(DashedLine(px, py, color=CORAL, stroke_width=2.6, dash_length=0.14))
            g.add(Arrow(orig3, pt, color=PINK, stroke_width=5.6, buff=0))
            g.add(Dot(pt, radius=0.10, color=WHITE))
            return g

        stage3 = always_redraw(build_refl)
        f3 = pill("H = I − 2uuᵀ  |  u = (x − y) / ‖x − y‖", color=GOLD, y=-5.05, size=23)

        self.play(Create(circ3), GrowArrow(arr_x), FadeIn(lbl_x), FadeIn(f3), run_time=1.4)
        self.wait(4.5)
        self.play(Create(mirror), FadeIn(m_lbl), run_time=1.4)
        self.wait(4.0)
        self.play(FadeIn(stage3), run_time=0.6)
        self.play(refl_t.animate.set_value(1.0), run_time=7.0, rate_func=smooth)
        f3b = pill("H = (1/5)[[3, 4], [4, −3]]  ⇒  Hx = (5, 0)", color=MINT, y=-5.05, size=22)
        self.play(GrowArrow(arr_y), FadeIn(lbl_y), ReplacementTransform(f3, f3b), run_time=1.4)
        self.wait(5.0)
        # Show H^2 = I (reflecting back!)
        self.play(refl_t.animate.set_value(0.0), run_time=4.5, rate_func=smooth)
        self.play(refl_t.animate.set_value(1.0), run_time=4.0, rate_func=smooth)
        self.wait(2.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~38s): Numerical Stability — Error Ball Comparison
        # =====================================================================
        act_chip(self, "4 · Ổn định số: Không khuếch đại sai số", LAVENDER, hold=1.4)
        t4 = ValueTracker(0.0)
        cL = np.array([-2.05, -0.35, 0.0])
        cR = np.array([2.05, -0.35, 0.0])

        def build_act4():
            s = t4.get_value()
            g = VGroup()
            ths = np.linspace(0, 2 * PI, 80)
            r0 = 0.65
            # Left: Ill-conditioned matrix stretches error ball x3.2
            M_bad = (1 - s) * np.eye(2) + s * np.array([[2.6, 1.1], [0.4, 0.35]])
            ptsL = [cL + np.array([*(M_bad @ (r0 * np.array([np.cos(a), np.sin(a)]))), 0.0]) for a in ths]
            g.add(VMobject(color=CORAL, fill_color=CORAL, fill_opacity=0.25, stroke_width=3.6).set_points_as_corners(ptsL))
            g.add(Dot(cL, radius=0.07, color=WHITE))
            g.add(Text("Ma trận lệch", font=SANS, font_size=22, color=CORAL).move_to(cL + UP * 2.15))
            g.add(Text("Sai số phình to!", font=SANS, font_size=20, color=CORAL).move_to(cL + DOWN * 1.95))

            # Right: Orthogonal Q keeps error circle rigidly unchanged
            ang = s * 1.8
            Q_rot = np.array([[np.cos(ang), -np.sin(ang)], [np.sin(ang), np.cos(ang)]])
            ptsR = [cR + np.array([*(Q_rot @ (r0 * np.array([np.cos(a), np.sin(a)]))), 0.0]) for a in ths]
            g.add(VMobject(color=MINT, fill_color=MINT, fill_opacity=0.25, stroke_width=3.6).set_points_as_corners(ptsR))
            # Rotating radius spoke to show motion
            spoke = Q_rot @ np.array([r0, 0.0])
            g.add(Arrow(cR, cR + [spoke[0], spoke[1], 0], color=GOLD, stroke_width=3.5, buff=0))
            g.add(Dot(cR, radius=0.07, color=WHITE))
            g.add(Text("Ma trận trực giao Q", font=SANS, font_size=22, color=MINT).move_to(cR + UP * 2.15))
            g.add(Text("‖Q δx‖ = ‖δx‖ ✓", font=SANS, font_size=20, color=MINT).move_to(cR + DOWN * 1.95))
            return g

        stage4 = always_redraw(build_act4)
        f4 = pill("‖Q δx‖ = ‖δx‖  ⇒  Nền tảng QR & SVD ổn định", color=LAVENDER, y=-5.05, size=22)
        self.play(FadeIn(stage4), FadeIn(f4), run_time=1.0)
        self.wait(5.0)
        self.play(t4.animate.set_value(1.0), run_time=10.0, rate_func=smooth)
        self.wait(7.0)
        self.play(t4.animate.set_value(0.0), run_time=6.0, rate_func=smooth)
        self.play(t4.animate.set_value(1.0), run_time=5.0, rate_func=smooth)
        self.wait(2.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~32s): Quick Self-Check — Q = (1/√2)[[1,1],[1,-1]]
        # =====================================================================
        act_chip(self, "5 · Tự kiểm: Quay hay phản xạ?", PINK, hold=1.4)
        t5 = ValueTracker(0.0)
        orig5 = np.array([0.0, -0.35, 0.0])
        sc5 = 1.95

        def build_act5():
            s = t5.get_value()
            M = (1 - s) * np.eye(2) + s * Q_qz
            v1 = sc5 * (M @ np.array([1.0, 0.0]))
            v2 = sc5 * (M @ np.array([0.0, 1.0]))
            g = VGroup()
            g.add(Circle(radius=sc5, color=TEAL, stroke_width=1.6, stroke_opacity=0.45).move_to(orig5))
            # Mirror axis at 22.5 deg
            md = np.array([np.cos(PI / 8), np.sin(PI / 8), 0.0])
            g.add(DashedLine(orig5 - 2.6 * md, orig5 + 2.6 * md, color=GOLD, stroke_width=2.5, dash_length=0.14))
            col_sq = CORAL if s > 0.5 else CYAN
            g.add(Polygon(orig5, orig5 + [v1[0], v1[1], 0], orig5 + [v1[0] + v2[0], v1[1] + v2[1], 0],
                          orig5 + [v2[0], v2[1], 0], color=col_sq, fill_color=col_sq, fill_opacity=0.20, stroke_width=2.6))
            g.add(Arrow(orig5, orig5 + [v1[0], v1[1], 0], color=CYAN, stroke_width=5.2, buff=0))
            g.add(Arrow(orig5, orig5 + [v2[0], v2[1], 0], color=PINK, stroke_width=5.2, buff=0))
            return g

        stage5 = always_redraw(build_act5)
        q_lbl = pill("Q = (1/√2) [[1, 1], [1, −1]]", color=LAVENDER, y=-3.75, size=24)
        f5 = pill("Kiểm tra QᵀQ và det(Q)...", color=GOLD, y=-5.05, size=24)
        self.play(FadeIn(stage5), FadeIn(q_lbl), FadeIn(f5), run_time=1.0)
        self.wait(5.0)
        self.play(t5.animate.set_value(1.0), run_time=7.5, rate_func=smooth)
        f5b = pill("QᵀQ = I₂  &  det Q = −1  ⇒  Phép phản xạ!", color=PINK, y=-5.05, size=23)
        self.play(ReplacementTransform(f5, f5b), run_time=1.0)
        self.wait(13.5)
        clear_except(self, keep, rt=0.8)
        self.wait(1.0)
