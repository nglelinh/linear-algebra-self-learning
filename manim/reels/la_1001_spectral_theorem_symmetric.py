"""Reel: Định lý phổ cho ma trận đối xứng thực — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 10_01)
A_sym = np.array([[2.0, 1.0], [1.0, 2.0]])
w_s, Q_s = np.linalg.eigh(A_sym)
assert np.allclose(w_s, [1.0, 3.0])
assert np.isclose(np.dot([1, 1], [1, -1]), 0.0)

# Example 1: [[1, 2], [2, -2]], lam = 2, -3
A_e1 = np.array([[1.0, 2.0], [2.0, -2.0]])
assert np.allclose(A_e1 @ np.array([2.0, 1.0]), 2.0 * np.array([2.0, 1.0]))
assert np.allclose(A_e1 @ np.array([1.0, -2.0]), -3.0 * np.array([1.0, -2.0]))
assert np.isclose(np.dot([2, 1], [1, -2]), 0.0)

# Example 2: 3x3 repeated eigenvalue A = I + 11^T
A_e2 = np.ones((3, 3)) + np.eye(3)
q1_3 = np.array([1.0, 1.0, 1.0]) / np.sqrt(3)
q2_3 = np.array([1.0, -1.0, 0.0]) / np.sqrt(2)
q3_3 = np.array([1.0, 1.0, -2.0]) / np.sqrt(6)
assert np.allclose(A_e2 @ q1_3, 4 * q1_3)
assert np.allclose(A_e2 @ q2_3, q2_3)
assert np.allclose(A_e2 @ q3_3, q3_3)
assert np.isclose(np.dot(q1_3, q2_3), 0.0) and np.isclose(np.dot(q2_3, q3_3), 0.0)

# Self-check: u=(1,2,-1), v=(2,a,4) => 2 + 2a - 4 = 0 => a = 1
assert 1 * 2 + 2 * 1 + (-1) * 4 == 0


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


def iso_proj(v, az=0.65, el=0.38, scale=1.55, origin=np.array([0.0, -0.55, 0.0])):
    ca, sa = np.cos(az), np.sin(az)
    ce, se = np.cos(el), np.sin(el)
    x = -sa * v[0] + ca * v[1]
    y = -se * ca * v[0] - se * sa * v[1] + ce * v[2]
    return origin + np.array([x * scale, y * scale, 0.0])


class SpectralTheoremSymmetric(Scene):
    def construct(self):
        self.camera.background_color = "#050b14"
        bg = make_starfield(55, seed=1001)
        self.add(bg)

        # ---- TITLE (0–4.5s) ----
        title = gradient_serif("Định lý phổ", size=60, colors=[CYAN, GOLD])
        sub = Text("Ma trận đối xứng thực  Aᵀ = A", font=SANS, font_size=28, color=TEAL)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.0)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.8)
        self.wait(2.2)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.6)

        # =====================================================================
        # ACT 1: SO SÁNH 3 MA TRẬN — QUAY, TRƯỢT, ĐỐI XỨNG (4.6s – 41.0s)
        # =====================================================================
        c1 = act_chip(self, "1. Không xoay, không trượt — chỉ kéo dãn vuông góc", color=CYAN, hold=1.0)

        p_tr = ValueTracker(0.0)
        ctrs = [np.array([-2.35, -0.25, 0]), np.array([0.0, -0.25, 0]), np.array([2.35, -0.25, 0])]
        mats = [
            ("Quay 90°", "λ = ±i (ảo)", np.array([[0.0, -1.0], [1.0, 0.0]]), CORAL),
            ("Trượt", "Thiếu hướng", np.array([[1.0, 0.85], [0.0, 1.0]]), PINK),
            ("Đối xứng", "Vuông góc!", np.array([[1.45, 0.45], [0.45, 1.45]]), MINT),
        ]

        frames = VGroup()
        for ctr, (nm, st, _, col) in zip(ctrs, mats):
            b = RoundedRectangle(width=2.18, height=4.4, corner_radius=0.18, color=col,
                                 fill_color="#09151f", fill_opacity=0.85, stroke_width=2.2).move_to(ctr)
            t1 = Text(nm, font=SANS, font_size=22, color=col).move_to(ctr + UP * 1.78)
            t2 = Text(st, font=SANS, font_size=19, color="#b8d0e0").move_to(ctr + DOWN * 1.75)
            frames.add(VGroup(b, t1, t2))

        thetas = np.linspace(0, 2 * np.pi, 48)
        circ = np.vstack([0.65 * np.cos(thetas), 0.65 * np.sin(thetas)])

        def make_trio():
            alpha = p_tr.get_value()
            g = VGroup()
            for ctr, (_, _, M, col) in zip(ctrs, mats):
                Mt = (1 - alpha) * np.eye(2) + alpha * M
                pts = Mt @ circ
                poly = VMobject().set_points_as_corners([ctr + np.array([pts[0, i], pts[1, i], 0]) for i in range(len(thetas))])
                poly.set_color(col).set_fill(col, opacity=0.20).set_stroke(width=3.2)
                g.add(poly)
                # Basis vectors
                v1 = Mt @ np.array([0.65, 0.0])
                v2 = Mt @ np.array([0.0, 0.65])
                g.add(Arrow(ctr, ctr + np.array([v1[0], v1[1], 0]), buff=0, color=GOLD, stroke_width=3.0))
                g.add(Arrow(ctr, ctr + np.array([v2[0], v2[1], 0]), buff=0, color=CYAN, stroke_width=3.0))
            # Right-angle eigen-axes on symmetric panel when alpha > 0.6
            if alpha > 0.6:
                c_s = ctrs[2]
                u1 = np.array([0.85, 0.85, 0]) / np.sqrt(2)
                u2 = np.array([-0.55, 0.55, 0]) / np.sqrt(2)
                g.add(DashedLine(c_s - u1, c_s + u1, color=MINT, stroke_width=2.4))
                g.add(DashedLine(c_s - u2, c_s + u2, color=MINT, stroke_width=2.4))
            return g

        trio_dyn = always_redraw(make_trio)
        f1 = pill("Aᵀ = A  ⇒  trị riêng luôn thực & hướng riêng vuông góc", color=MINT, y=-5.05, size=22)

        self.play(FadeIn(frames), FadeIn(f1), run_time=1.6)
        self.add(trio_dyn)
        self.wait(4.0)
        self.play(p_tr.animate.set_value(1.0), run_time=11.0, rate_func=smooth)
        self.wait(6.5)
        self.play(p_tr.animate.set_value(0.0), run_time=3.5, rate_func=smooth)
        self.play(p_tr.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        self.wait(2.2)

        clear_except(self, bg)

        # =====================================================================
        # ACT 2: CHÌA KHÓA (Ax)·y = x·(Ay) & VÍ DỤ [[1,2],[2,-2]] (41.0s – 80.0s)
        # =====================================================================
        c2 = act_chip(self, "2. Quét hướng riêng trực giao của A", color=GOLD, hold=1.0)

        ax2 = Axes(
            x_range=[-3.5, 3.5, 1], y_range=[-3.5, 3.5, 1],
            x_length=5.8, y_length=5.8,
            axis_config={"color": "#455a64", "stroke_width": 2.0, "include_tip": True},
        ).move_to([0, -0.45, 0])

        ang = ValueTracker(0.0)

        def make_sweep():
            th = ang.get_value()
            v = np.array([np.cos(th), np.sin(th)])
            av = A_e1 @ v
            ar_v = Arrow(ax2.c2p(0, 0), ax2.c2p(v[0], v[1]), buff=0, color=CYAN, stroke_width=4.5)
            ar_av = Arrow(ax2.c2p(0, 0), ax2.c2p(av[0], av[1]), buff=0, color=GOLD, stroke_width=4.5)
            # Alignment glow
            cos_al = abs(np.dot(v, av) / (np.linalg.norm(av) + 1e-9))
            badge_col = MINT if cos_al > 0.992 else "#b8d0e0"
            txt = "TRÙNG HƯỚNG!" if cos_al > 0.992 else f"cos ∠(v, Av) = {np.dot(v, av)/(np.linalg.norm(av)+1e-9):.2f}"
            bdg = Text(txt, font=SANS, font_size=22, color=badge_col).move_to([0, 2.75, 0])
            return VGroup(ar_v, ar_av, bdg)

        sweep_dyn = always_redraw(make_sweep)
        f2 = pill("(Ax)·y = x·(Ay)  ⇒  (λ − μ)(u·v) = 0", color=GOLD, y=-5.05, size=23)

        self.play(Create(ax2), FadeIn(f2), run_time=1.4)
        self.add(sweep_dyn)

        th1 = np.arctan2(1.0, 2.0)           # q1 = (2,1)/sqrt(5), lam = +2
        th2 = np.arctan2(-2.0, 1.0) + 2*np.pi # q2 = (1,-2)/sqrt(5) -> angle ~ -1.107, or +pi = (-1,2)
        th2_pos = np.arctan2(2.0, -1.0)      # (-1, 2)/sqrt(5), orthogonal to (2, 1)!

        # Sweep to q1
        self.play(ang.animate.set_value(th1), run_time=7.5, rate_func=smooth)
        l_q1 = Line(ax2.c2p(-2.4, -1.2), ax2.c2p(2.4, 1.2), color=MINT, stroke_width=3.2)
        t_q1 = Text("q₁ = (2, 1)/√5  (λ = 2)", font=SANS, font_size=20, color=MINT).move_to(ax2.c2p(2.0, 1.85))
        self.play(Create(l_q1), FadeIn(t_q1), run_time=1.0)
        self.wait(4.5)

        # Sweep to q2 (exactly +90 degrees!)
        self.play(ang.animate.set_value(th2_pos), run_time=9.5, rate_func=smooth)
        l_q2 = Line(ax2.c2p(1.3, -2.6), ax2.c2p(-1.3, 2.6), color=PINK, stroke_width=3.2)
        t_q2 = Text("q₂ = (−1, 2)/√5  (λ = −3)", font=SANS, font_size=20, color=PINK).move_to(ax2.c2p(-1.8, 2.65))
        # Right angle square at origin
        u1 = np.array([2.0, 1.0]) / np.sqrt(5) * 0.42
        u2 = np.array([-1.0, 2.0]) / np.sqrt(5) * 0.42
        ra = VMobject().set_points_as_corners([
            ax2.c2p(u1[0], u1[1]),
            ax2.c2p(u1[0] + u2[0], u1[1] + u2[1]),
            ax2.c2p(u2[0], u2[1]),
        ]).set_color(GOLD).set_stroke(width=3.2)
        self.play(Create(l_q2), FadeIn(t_q2), Create(ra), run_time=1.2)
        self.wait(11.5)

        clear_except(self, bg)

        # =====================================================================
        # ACT 3: TRỊ RIÊNG LẶP TRONG ℝ³ (A = I + 11ᵀ) (80.0s – 119.0s)
        # =====================================================================
        c3 = act_chip(self, "3. Trị riêng lặp vẫn đủ trực chuẩn trong ℝ³", color=LAVENDER, hold=1.0)

        az_tr = ValueTracker(0.55)

        def make_3d_eig():
            az = az_tr.get_value()
            g = VGroup()
            # Coordinate axes
            for vec, col in [(np.array([2.2, 0, 0]), "#455a64"),
                             (np.array([0, 2.2, 0]), "#455a64"),
                             (np.array([0, 0, 2.2]), "#455a64")]:
                g.add(Line(iso_proj(-vec * 0.4, az=az), iso_proj(vec, az=az), color=col, stroke_width=1.6))

            # Eigenplane E_1: x1 + x2 + x3 = 0 spanned by q2_3, q3_3
            corners = []
            for a, b in [(-1.55, -1.55), (1.55, -1.55), (1.55, 1.55), (-1.55, 1.55)]:
                corners.append(iso_proj(a * q2_3 + b * q3_3, az=az))
            plane_poly = Polygon(*corners, color=CYAN, fill_color=CYAN, fill_opacity=0.20, stroke_width=2.4)
            g.add(plane_poly)

            # Orthonormal basis vectors q1 (gold, λ=4), q2 (mint, λ=1), q3 (pink, λ=1)
            O = iso_proj(np.zeros(3), az=az)
            p1 = iso_proj(1.75 * q1_3, az=az)
            p2 = iso_proj(1.45 * q2_3, az=az)
            p3 = iso_proj(1.45 * q3_3, az=az)
            g.add(Arrow(O, p1, buff=0, color=GOLD, stroke_width=5.0))
            g.add(Arrow(O, p2, buff=0, color=MINT, stroke_width=4.4))
            g.add(Arrow(O, p3, buff=0, color=PINK, stroke_width=4.4))

            g.add(Text("q₁ (λ = 4)", font=SANS, font_size=21, color=GOLD).next_to(p1, UP, buff=0.1))
            g.add(Text("q₂", font=SANS, font_size=21, color=MINT).next_to(p2, RIGHT, buff=0.1))
            g.add(Text("q₃", font=SANS, font_size=21, color=PINK).next_to(p3, DOWN, buff=0.1))
            return g

        d3_dyn = always_redraw(make_3d_eig)
        sub3 = Text("Mặt phẳng E₁ ⊥ q₁  →  chọn q₂ ⊥ q₃ bằng Gram–Schmidt", font=SANS, font_size=20, color=CYAN).move_to([0, 2.75, 0])
        f3 = pill("A = I + 11ᵀ:  λ₁ = 4 (đường)  ⊥  λ₂ = 1 (mặt phẳng)", color=LAVENDER, y=-5.05, size=21)

        self.play(FadeIn(sub3), FadeIn(f3), run_time=1.2)
        self.add(d3_dyn)
        self.wait(4.0)
        self.play(az_tr.animate.set_value(0.55 + 2.4), run_time=18.0, rate_func=linear)
        self.wait(4.0)
        self.play(az_tr.animate.set_value(0.55 + 3.8), run_time=8.0, rate_func=smooth)
        self.wait(1.6)

        clear_except(self, bg)

        # =====================================================================
        # ACT 4: ỨNG DỤNG TRỤC CHÍNH PCA CỦA MA TRẬN HIỆP PHƯƠNG SAI (119.0s – 155.5s)
        # =====================================================================
        c4 = act_chip(self, "4. Ứng dụng: Trục chính PCA & Quán tính", color=TEAL, hold=1.0)

        rng = np.random.default_rng(1001)
        ax4 = Axes(
            x_range=[-3.5, 3.5, 1], y_range=[-3.5, 3.5, 1],
            x_length=5.8, y_length=5.4,
            axis_config={"color": "#455a64", "stroke_width": 1.8, "include_tip": True},
        ).move_to([0, -0.45, 0])

        # Correlated cloud tilted 32 degrees
        phi = np.deg2rad(32)
        R_phi = np.array([[np.cos(phi), -np.sin(phi)], [np.sin(phi), np.cos(phi)]])
        raw_pts = np.vstack([rng.normal(0, 1.35, 95), rng.normal(0, 0.45, 95)])
        cloud = R_phi @ raw_pts
        dots = VGroup(*[Dot(ax4.c2p(cloud[0, i], cloud[1, i]), color=SKY, radius=0.055, fill_opacity=0.8) for i in range(95)])

        pc1_vec = R_phi @ np.array([2.6, 0.0])
        pc2_vec = R_phi @ np.array([0.0, 1.2])
        a_pc1 = Arrow(ax4.c2p(0, 0), ax4.c2p(pc1_vec[0], pc1_vec[1]), buff=0, color=GOLD, stroke_width=5.5)
        a_pc2 = Arrow(ax4.c2p(0, 0), ax4.c2p(pc2_vec[0], pc2_vec[1]), buff=0, color=PINK, stroke_width=5.0)
        l_pc1 = Text("Trục chính 1 (λ₁ lớn)", font=SANS, font_size=20, color=GOLD).move_to(ax4.c2p(1.5, 2.35))
        l_pc2 = Text("Trục 2 (λ₂ nhỏ)", font=SANS, font_size=20, color=PINK).move_to(ax4.c2p(-1.9, 1.7))

        # Rotating ellipse envelope
        el_pts = R_phi @ np.vstack([2.5 * np.cos(thetas), 0.95 * np.sin(thetas)])
        el_curve = VMobject().set_points_as_corners([ax4.c2p(el_pts[0, i], el_pts[1, i]) for i in range(len(thetas))])
        el_curve.set_color(TEAL).set_stroke(width=2.8)
        f4 = pill("Ma trận hiệp phương sai C = Cᵀ  ⇒  trục PCA vuông góc", color=TEAL, y=-5.05, size=21)

        self.play(Create(ax4), LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.015), FadeIn(f4), run_time=2.4)
        self.wait(4.5)
        self.play(Create(el_curve), GrowArrow(a_pc1), GrowArrow(a_pc2), FadeIn(l_pc1), FadeIn(l_pc2), run_time=2.0)
        self.wait(10.0)
        # Pulse the two orthogonal axes
        self.play(Indicate(a_pc1, color=WHITE), run_time=1.4)
        self.play(Indicate(a_pc2, color=WHITE), run_time=1.4)
        self.wait(12.2)

        clear_except(self, bg)

        # =====================================================================
        # ACT 5: TỰ KIỂM NHANH (155.5s – 186s)
        # =====================================================================
        c5 = act_chip(self, "5. Câu hỏi tự kiểm: tìm tham số trực giao", color=MINT, hold=1.0)

        card = RoundedRectangle(width=6.8, height=3.8, corner_radius=0.22, color=CYAN,
                                fill_color="#09151f", fill_opacity=0.9, stroke_width=2.4).move_to([0, 0.45, 0])
        q1 = Text("A đối xứng thực:", font=SANS, font_size=25, color=GOLD).move_to([0, 1.75, 0])
        q2 = Text("u = (1, 2, −1)   ứng với   λ = 3", font=SANS, font_size=25, color=CYAN).move_to([0, 0.92, 0])
        q3 = Text("v = (2, a, 4)    ứng với   μ = −1", font=SANS, font_size=25, color=PINK).move_to([0, 0.12, 0])
        q4 = Text("Hỏi  a  phải bằng bao nhiêu?", font=SANS, font_size=26, color=WHITE).move_to([0, -0.85, 0])

        self.play(FadeIn(card), FadeIn(q1), FadeIn(q2), FadeIn(q3), FadeIn(q4), run_time=1.8)
        self.wait(8.5)

        step = Text("λ ≠ μ  ⇒  u · v = 1·2 + 2a + (−1)·4 = 0", font=SANS, font_size=24, color=LAVENDER).move_to([0, -2.55, 0])
        ans = pill("2a − 2 = 0   ⇒   a = 1  (không cần biết A!)", color=MINT, y=-5.05, size=23)
        self.play(FadeIn(step, shift=UP * 0.2), run_time=1.2)
        self.wait(3.5)
        self.play(FadeIn(ans, shift=UP * 0.2), Indicate(ans, color=GOLD), run_time=1.2)
        self.wait(12.2)
