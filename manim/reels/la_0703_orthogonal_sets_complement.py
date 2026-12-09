"""Reel: Họ trực giao và phần bù trực giao — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 07_03)
u1 = np.array([1.0, 1.0, 0.0])
u2 = np.array([1.0, -1.0, 0.0])
u3 = np.array([0.0, 0.0, 1.0])
x_ex = np.array([3.0, 1.0, 2.0])
assert np.dot(u1, u2) == 0 and np.dot(u1, u3) == 0 and np.dot(u2, u3) == 0
c1 = np.dot(x_ex, u1) / np.dot(u1, u1)
c2 = np.dot(x_ex, u2) / np.dot(u2, u2)
c3 = np.dot(x_ex, u3) / np.dot(u3, u3)
assert np.allclose([c1, c2, c3], [2.0, 1.0, 2.0])
assert np.allclose(c1 * u1 + c2 * u2 + c3 * u3, x_ex)

# Orthogonal complement example: W = span{(1,1,1)}, W_perp = span{(1,-1,0), (1,0,-1)}
w_vec = np.array([1.0, 1.0, 1.0])
v_p1 = np.array([1.0, -1.0, 0.0])
v_p2 = np.array([1.0, 0.0, -1.0])
assert np.dot(w_vec, v_p1) == 0 and np.dot(w_vec, v_p2) == 0

# Quiz vectors: orthogonal but not orthonormal
q1 = np.array([1.0, 0.0, -1.0])
q2 = np.array([1.0, 2.0, 1.0])
q3 = np.array([1.0, -1.0, 1.0])
assert np.dot(q1, q2) == 0 and np.dot(q1, q3) == 0 and np.dot(q2, q3) == 0
assert np.isclose(np.linalg.norm(q1), np.sqrt(2.0))
assert np.isclose(np.linalg.norm(q2), np.sqrt(6.0))
assert np.isclose(np.linalg.norm(q3), np.sqrt(3.0))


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


def iso_proj(v, az=0.62, el=0.40, scale=0.88, origin=np.array([0.0, -0.55, 0.0])):
    ca, sa = np.cos(az), np.sin(az)
    ce, se = np.cos(el), np.sin(el)
    x = -sa * v[0] + ca * v[1]
    y = -se * ca * v[0] - se * sa * v[1] + ce * v[2]
    return origin + np.array([x * scale, y * scale, 0.0])


class OrthogonalSetsComplement(Scene):
    def construct(self):
        stars = make_starfield(85, seed=703)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · TRỰC GIAO & PHẦN BÙ", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Họ Trực Giao\n& Phần Bù W⊥", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~38s): Instant coordinates via orthogonal projection
        # =====================================================================
        act_chip(self, "1 · Tọa độ tức thì không cần giải hệ", CYAN, hold=1.4)
        az1 = ValueTracker(0.58)
        prog1 = ValueTracker(0.0)
        orig1 = np.array([0.0, -0.85, 0.0])

        def build_act1():
            a = az1.get_value()
            p = prog1.get_value()
            g = VGroup()
            # Faint xyz reference axes
            for axis_v in [np.array([3.2, 0, 0]), np.array([0, 3.2, 0]), np.array([0, 0, 2.8])]:
                g.add(Line(iso_proj(-axis_v * 0.25, a, 0.42, 0.88, orig1),
                           iso_proj(axis_v, a, 0.42, 0.88, orig1),
                           color=TEAL, stroke_width=1.3, stroke_opacity=0.35))
            # Orthogonal basis vectors u1, u2, u3
            p0 = iso_proj(np.zeros(3), a, 0.42, 0.88, orig1)
            for vec, col, lbl, sh in [
                (u1, CYAN, "u₁", DOWN * 0.28 + LEFT * 0.2),
                (u2, MINT, "u₂", DOWN * 0.28 + RIGHT * 0.25),
                (u3, LAVENDER, "u₃", RIGHT * 0.42 + DOWN * 0.10),
            ]:
                pe = iso_proj(vec, a, 0.42, 0.88, orig1)
                g.add(Arrow(p0, pe, color=col, stroke_width=4.6, buff=0, max_tip_length_to_length_ratio=0.14))
                g.add(Text(lbl, font=SANS, font_size=22, color=col).move_to(pe + sh))

            # Target vector x = (3, 1, 2)
            px = iso_proj(x_ex, a, 0.42, 0.88, orig1)
            g.add(Arrow(p0, px, color=GOLD, stroke_width=5.4, buff=0, max_tip_length_to_length_ratio=0.10))
            g.add(Text("x = (3, 1, 2)", font=SANS, font_size=22, color=GOLD).move_to(px + UP * 0.55 + LEFT * 0.35))

            # Progressive orthogonal projections & reconstruction
            if p > 0.05:
                t1 = min(1.0, p / 0.30)
                v_c1 = t1 * 2.0 * u1
                pc1 = iso_proj(v_c1, a, 0.42, 0.88, orig1)
                g.add(Arrow(p0, pc1, color=CYAN, stroke_width=6.0, buff=0, max_tip_length_to_length_ratio=0.10))
                if t1 > 0.8:
                    g.add(DashedLine(px, pc1, color=CYAN, stroke_width=2.0, dash_length=0.12))
                    g.add(Text("2u₁", font=SANS, font_size=21, color=CYAN).move_to(pc1 + DOWN * 0.32))
            if p > 0.35:
                t2 = min(1.0, (p - 0.35) / 0.30)
                p_start = iso_proj(2.0 * u1, a, 0.42, 0.88, orig1)
                p_end = iso_proj(2.0 * u1 + t2 * 1.0 * u2, a, 0.42, 0.88, orig1)
                g.add(Arrow(p_start, p_end, color=MINT, stroke_width=6.0, buff=0, max_tip_length_to_length_ratio=0.12))
                if t2 > 0.8:
                    g.add(DashedLine(px, p_end, color=MINT, stroke_width=2.0, dash_length=0.12))
                    g.add(Text("+ 1u₂", font=SANS, font_size=21, color=MINT).move_to(p_end + RIGHT * 0.55))
            if p > 0.68:
                t3 = min(1.0, (p - 0.68) / 0.30)
                p_start = iso_proj(2.0 * u1 + 1.0 * u2, a, 0.42, 0.88, orig1)
                p_end = iso_proj(2.0 * u1 + 1.0 * u2 + t3 * 2.0 * u3, a, 0.42, 0.88, orig1)
                g.add(Arrow(p_start, p_end, color=LAVENDER, stroke_width=6.0, buff=0, max_tip_length_to_length_ratio=0.12))
                if t3 > 0.8:
                    g.add(Text("+ 2u₃", font=SANS, font_size=21, color=LAVENDER).move_to((p_start + p_end) / 2 + RIGHT * 0.58))
            return g

        stage1 = always_redraw(build_act1)
        f1 = pill("cᵢ = ⟨x, uᵢ⟩ / ⟨uᵢ, uᵢ⟩", color=CYAN, y=-5.05, size=25)
        self.play(FadeIn(stage1), FadeIn(f1), run_time=1.0)
        self.wait(4.0)
        self.play(prog1.animate.set_value(0.32), run_time=4.5, rate_func=smooth)
        self.wait(2.5)
        self.play(prog1.animate.set_value(0.66), run_time=4.5, rate_func=smooth)
        self.wait(2.5)
        f1b = pill("x = 2u₁ + 1u₂ + 2u₃", color=GOLD, y=-5.05, size=26)
        self.play(prog1.animate.set_value(1.0), ReplacementTransform(f1, f1b), run_time=4.5, rate_func=smooth)
        self.play(az1.animate.set_value(1.22), run_time=6.0, rate_func=smooth)
        self.wait(5.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~36s): Linear independence & Pythagoras (Orthonormal)
        # =====================================================================
        act_chip(self, "2 · Độc lập tuyến tính & Pythagoras", MINT, hold=1.4)
        th2 = ValueTracker(0.28)
        orig2 = np.array([0.0, -0.55, 0.0])

        def build_act2():
            th = th2.get_value()
            c, s = np.cos(th), np.sin(th)
            e1_dir = np.array([c, s, 0.0])
            e2_dir = np.array([-s, c, 0.0])
            v1 = 2.4 * e1_dir
            v2 = 1.8 * e2_dir
            vsum = v1 + v2
            p0 = orig2 - np.array([0.8, 0.6, 0.0])
            p1 = p0 + v1
            p2 = p0 + v2
            ps = p0 + vsum
            g = VGroup()
            # Shaded right triangle
            tri = Polygon(p0, p1, ps, color=CYAN, fill_color=CYAN, fill_opacity=0.14, stroke_width=2.0)
            g.add(tri)
            # Right angle square at p1
            r = 0.28
            sq = VMobject(color=GOLD, stroke_width=2.5).set_points_as_corners([
                p1 - r * e1_dir, p1 - r * e1_dir + r * e2_dir, p1 + r * e2_dir
            ])
            g.add(sq)
            # Vectors
            g.add(Arrow(p0, p1, color=CYAN, stroke_width=5.4, buff=0))
            g.add(Arrow(p1, ps, color=MINT, stroke_width=5.4, buff=0))
            g.add(Arrow(p0, ps, color=GOLD, stroke_width=5.8, buff=0))
            # Unit circle faint reference
            g.add(Circle(radius=1.0, color=LAVENDER, stroke_width=1.8, stroke_opacity=0.45).move_to(p0))
            # Labels
            g.add(Text("a·q₁", font=SANS, font_size=22, color=CYAN).move_to((p0 + p1) / 2 - 0.36 * e2_dir))
            g.add(Text("b·q₂", font=SANS, font_size=22, color=MINT).move_to((p1 + ps) / 2 + 0.45 * e1_dir))
            g.add(Text("x", font=SANS, font_size=25, color=GOLD).move_to((p0 + ps) / 2 + 0.38 * e2_dir))
            return g

        stage2 = always_redraw(build_act2)
        f2 = pill("⟨uᵢ, uⱼ⟩ = 0  ⇒  Độc lập tuyến tính", color=MINT, y=-5.05, size=24)
        self.play(FadeIn(stage2), FadeIn(f2), run_time=1.0)
        self.wait(6.0)
        f2b = pill("Trực chuẩn: ‖x‖² = ⟨x, q₁⟩² + ⟨x, q₂⟩²", color=GOLD, y=-5.05, size=24)
        self.play(th2.animate.set_value(0.92), ReplacementTransform(f2, f2b), run_time=8.0, rate_func=smooth)
        self.wait(5.0)
        self.play(th2.animate.set_value(0.18), run_time=7.0, rate_func=smooth)
        self.wait(6.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~38s): Orthogonal complement W_perp in R^3
        # =====================================================================
        act_chip(self, "3 · Phần bù trực giao W⊥ trong ℝ³", LAVENDER, hold=1.4)
        az3 = ValueTracker(0.55)
        t_anim = ValueTracker(0.0)
        orig3 = np.array([0.0, -0.45, 0.0])

        # Orthonormal basis of plane x1+x2+x3=0
        b1 = np.array([1.0, -1.0, 0.0]) / np.sqrt(2.0)
        b2 = np.array([1.0, 1.0, -2.0]) / np.sqrt(6.0)
        n_dir = np.array([1.0, 1.0, 1.0]) / np.sqrt(3.0)

        def build_act3():
            a = az3.get_value()
            ph = t_anim.get_value()
            g = VGroup()
            R = 2.45
            # Plane W_perp grid & fill
            corners = [
                iso_proj(s1 * R * b1 + s2 * R * b2, a, 0.44, 0.96, orig3)
                for s1, s2 in [(-1, -1), (1, -1), (1, 1), (-1, 1)]
            ]
            plane_poly = Polygon(*corners, color=CYAN, fill_color=CYAN, fill_opacity=0.18, stroke_width=2.4)
            g.add(plane_poly)
            for k in np.linspace(-0.6, 0.6, 5):
                g.add(Line(iso_proj(k * R * b1 - R * b2, a, 0.44, 0.96, orig3),
                           iso_proj(k * R * b1 + R * b2, a, 0.44, 0.96, orig3),
                           color=CYAN, stroke_width=1.0, stroke_opacity=0.35))
                g.add(Line(iso_proj(-R * b1 + k * R * b2, a, 0.44, 0.96, orig3),
                           iso_proj(R * b1 + k * R * b2, a, 0.44, 0.96, orig3),
                           color=CYAN, stroke_width=1.0, stroke_opacity=0.35))

            p0 = iso_proj(np.zeros(3), a, 0.44, 0.96, orig3)
            # Line W = span{(1,1,1)}
            p_neg = iso_proj(-2.1 * n_dir, a, 0.44, 0.96, orig3)
            p_pos = iso_proj(2.4 * n_dir, a, 0.44, 0.96, orig3)
            g.add(Line(p_neg, p0, color=GOLD, stroke_width=3.5, stroke_opacity=0.45))
            g.add(Arrow(p0, p_pos, color=GOLD, stroke_width=5.4, buff=0))
            g.add(Text("W = span{(1,1,1)}", font=SANS, font_size=21, color=GOLD).move_to([0, 2.55, 0]))

            # Rotating vector z in W_perp always perpendicular to W
            z_dir = np.cos(ph) * b1 + np.sin(ph) * b2
            pz = iso_proj(1.9 * z_dir, a, 0.44, 0.96, orig3)
            g.add(Arrow(p0, pz, color=MINT, stroke_width=5.0, buff=0))
            g.add(Text("z ∈ W⊥", font=SANS, font_size=21, color=MINT).move_to(pz + DOWN * 0.30))

            # Right angle marker between n_dir and z_dir
            r = 0.36
            sq = VMobject(color=PINK, stroke_width=2.6).set_points_as_corners([
                iso_proj(r * n_dir, a, 0.44, 0.96, orig3),
                iso_proj(r * n_dir + r * z_dir, a, 0.44, 0.96, orig3),
                iso_proj(r * z_dir, a, 0.44, 0.96, orig3),
            ])
            g.add(sq)
            g.add(Dot(p0, radius=0.09, color=WHITE))
            g.add(Text("W⊥: x₁ + x₂ + x₃ = 0", font=SANS, font_size=21, color=CYAN).move_to([0, -3.55, 0]))
            return g

        stage3 = always_redraw(build_act3)
        f3 = pill("W ∩ W⊥ = {0}  |  dim W + dim W⊥ = 1 + 2 = 3", color=LAVENDER, y=-5.05, size=22)
        self.play(FadeIn(stage3), FadeIn(f3), run_time=1.0)
        self.wait(4.5)
        self.play(t_anim.animate.set_value(2 * PI), az3.animate.set_value(1.25), run_time=14.0, rate_func=linear)
        self.wait(5.0)
        self.play(az3.animate.set_value(0.35), run_time=6.5, rate_func=smooth)
        self.wait(4.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~38s): 4 Fundamental Subspaces & Solvability Condition
        # =====================================================================
        act_chip(self, "4 · Bốn không gian con & Điều kiện có nghiệm", GOLD, hold=1.4)

        # Left pair: Row(A) perp Null(A) in R^4
        l_cx, r_cx, cy = -2.1, 2.1, 0.35
        row_box = RoundedRectangle(width=2.7, height=1.6, corner_radius=0.18, color=CYAN, fill_color=CYAN, fill_opacity=0.16, stroke_width=2.5).move_to([l_cx, cy + 1.0, 0])
        null_box = RoundedRectangle(width=2.7, height=1.6, corner_radius=0.18, color=LAVENDER, fill_color=LAVENDER, fill_opacity=0.16, stroke_width=2.5).move_to([l_cx, cy - 1.0, 0])
        col_box = RoundedRectangle(width=2.7, height=1.6, corner_radius=0.18, color=MINT, fill_color=MINT, fill_opacity=0.16, stroke_width=2.5).move_to([r_cx, cy + 1.0, 0])
        lnull_box = RoundedRectangle(width=2.7, height=1.6, corner_radius=0.18, color=CORAL, fill_color=CORAL, fill_opacity=0.16, stroke_width=2.5).move_to([r_cx, cy - 1.0, 0])

        t_row = Text("Row(A)", font=SANS, font_size=24, color=CYAN).move_to(row_box)
        t_null = Text("Null(A)", font=SANS, font_size=24, color=LAVENDER).move_to(null_box)
        t_col = Text("Col(A)", font=SANS, font_size=24, color=MINT).move_to(col_box)
        t_lnull = Text("Null(Aᵀ)", font=SANS, font_size=24, color=CORAL).move_to(lnull_box)

        perp_l = Text("⊥", font=SANS, font_size=28, color=GOLD).move_to([l_cx, cy, 0])
        perp_r = Text("⊥", font=SANS, font_size=28, color=GOLD).move_to([r_cx, cy, 0])
        map_arr = Arrow([l_cx + 1.45, cy + 1.0, 0], [r_cx - 1.45, cy + 1.0, 0], color=GOLD, stroke_width=4.0, buff=0)
        map_lbl = Text("A", font=SANS, font_size=24, color=GOLD).move_to([0, cy + 1.45, 0])
        rn_lbl = Text("ℝⁿ", font=SANS, font_size=22, color=TEAL).move_to([l_cx, cy + 2.25, 0])
        rm_lbl = Text("ℝᵐ", font=SANS, font_size=22, color=TEAL).move_to([r_cx, cy + 2.25, 0])

        # Live vector b tilting into/out of Col(A) below
        tilt = ValueTracker(0.55)
        b_orig = np.array([0.0, -3.15, 0.0])

        def build_b_test():
            ang = tilt.get_value()
            g = VGroup()
            g.add(Line(b_orig + LEFT * 2.8, b_orig + RIGHT * 2.8, color=MINT, stroke_width=3.2))
            g.add(Text("Col(A)", font=SANS, font_size=19, color=MINT).move_to(b_orig + RIGHT * 3.3))
            g.add(Arrow(b_orig, b_orig + UP * 1.4, color=CORAL, stroke_width=3.6, buff=0))
            g.add(Text("n ∈ Null(Aᵀ)", font=SANS, font_size=19, color=CORAL).move_to(b_orig + UP * 1.68))
            b_end = b_orig + 2.0 * np.array([np.cos(ang), np.sin(ang), 0.0])
            ok = abs(ang) < 0.08
            col = MINT if ok else CORAL
            g.add(Arrow(b_orig, b_end, color=col, stroke_width=5.2, buff=0))
            st = "b ⊥ Null(Aᵀ) ⇒ CÓ NGHIỆM ✓" if ok else "b ∉ Col(A) ⇒ VÔ NGHIỆM ✗"
            g.add(Text(st, font=SANS, font_size=21, color=col).move_to(b_orig + DOWN * 0.55))
            return g

        b_stage = always_redraw(build_b_test)
        f4 = pill("(Row A)⊥ = Null A  |  (Col A)⊥ = Null Aᵀ", color=GOLD, y=-5.05, size=22)

        self.play(
            FadeIn(row_box), FadeIn(null_box), FadeIn(col_box), FadeIn(lnull_box),
            FadeIn(t_row), FadeIn(t_null), FadeIn(t_col), FadeIn(t_lnull),
            FadeIn(perp_l), FadeIn(perp_r), Create(map_arr), FadeIn(map_lbl),
            FadeIn(rn_lbl), FadeIn(rm_lbl), FadeIn(f4), run_time=1.4
        )
        self.wait(6.0)
        self.play(FadeIn(b_stage), run_time=0.8)
        self.wait(5.0)
        self.play(tilt.animate.set_value(0.0), run_time=5.5, rate_func=smooth)
        self.wait(6.5)
        self.play(tilt.animate.set_value(0.45), run_time=4.0, rate_func=smooth)
        self.play(tilt.animate.set_value(0.0), run_time=3.5, rate_func=smooth)
        self.wait(3.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~32s): Quick Self-Check — Orthogonal vs Orthonormal
        # =====================================================================
        act_chip(self, "5 · Tự kiểm: Trực giao hay trực chuẩn?", PINK, hold=1.4)
        az5 = ValueTracker(0.45)
        orig5 = np.array([0.0, 0.25, 0.0])

        def build_triad():
            a = az5.get_value()
            p0 = iso_proj(np.zeros(3), a, 0.38, 0.92, orig5)
            g = VGroup()
            for vec, col, lbl, sh in [
                (q1, CYAN, "u₁=(1,0,-1)", LEFT * 1.15 + DOWN * 0.35),
                (q2, MINT, "u₂=(1,2,1)", RIGHT * 1.15 + UP * 0.35),
                (q3, GOLD, "u₃=(1,-1,1)", UP * 0.55 + RIGHT * 0.95),
            ]:
                pe = iso_proj(vec, a, 0.38, 0.92, orig5)
                g.add(Arrow(p0, pe, color=col, stroke_width=5.2, buff=0))
                g.add(Text(lbl, font=SANS, font_size=20, color=col).move_to(pe + sh))
            g.add(Dot(p0, radius=0.08, color=WHITE))
            return g

        triad5 = always_redraw(build_triad)
        # Norm comparison bars below
        bar_y = -2.85
        ref_x = -2.4
        unit_x = ref_x + 1.55
        unit_line = DashedLine([unit_x, bar_y + 0.9, 0], [unit_x, bar_y - 1.35, 0], color=PINK, stroke_width=2.4)
        unit_lbl = Text("Chuẩn = 1", font=SANS, font_size=19, color=PINK).move_to([unit_x, bar_y + 1.15, 0])

        bars = VGroup(unit_line, unit_lbl)
        for idx, (name, val, txt, col) in enumerate([
            ("‖u₁‖", np.sqrt(2), "√2 ≈ 1.41", CYAN),
            ("‖u₂‖", np.sqrt(6), "√6 ≈ 2.45", MINT),
            ("‖u₃‖", np.sqrt(3), "√3 ≈ 1.73", GOLD),
        ]):
            yy = bar_y + 0.45 - idx * 0.72
            w_bar = val * 1.55
            rect = RoundedRectangle(width=w_bar, height=0.42, corner_radius=0.10, color=col, fill_color=col, fill_opacity=0.35, stroke_width=2.2)
            rect.move_to([ref_x + w_bar / 2, yy, 0])
            l_t = Text(name, font=SANS, font_size=20, color=col).move_to([ref_x - 0.55, yy, 0])
            r_t = Text(txt, font=SANS, font_size=19, color=WHITE).move_to([ref_x + w_bar + 0.85, yy, 0])
            bars.add(rect, l_t, r_t)

        f5 = pill("uᵢ · uⱼ = 0 (i ≠ j)  ⇒  Trực giao ✓", color=MINT, y=-5.05, size=24)
        self.play(FadeIn(triad5), FadeIn(f5), run_time=1.0)
        self.play(az5.animate.set_value(1.55), run_time=7.5, rate_func=smooth)
        self.wait(4.0)
        f5b = pill("Trực giao ✓  |  KHÔNG trực chuẩn (‖uᵢ‖ ≠ 1)", color=PINK, y=-5.05, size=22)
        self.play(FadeIn(bars, shift=UP * 0.2), ReplacementTransform(f5, f5b), run_time=1.2)
        self.play(az5.animate.set_value(2.55), run_time=8.5, rate_func=smooth)
        self.wait(7.0)
        clear_except(self, keep, rt=0.8)
        self.wait(1.0)
