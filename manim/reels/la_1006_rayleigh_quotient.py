"""Reel: Thương Rayleigh và cực trị có ràng buộc — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 10_06)
A_rq = np.array([[5.0, 2.0], [2.0, 2.0]])
w_rq, Q_rq = np.linalg.eigh(A_rq)
# w_rq = [1, 6], q1 = (2,1)/sqrt(5), q2 = (-1,2)/sqrt(5)
assert np.allclose(w_rq, [1.0, 6.0])
q1_rq = np.array([2.0, 1.0]) / np.sqrt(5)
q2_rq = np.array([-1.0, 2.0]) / np.sqrt(5)
assert np.isclose(q1_rq @ A_rq @ q1_rq, 6.0)
assert np.isclose(q2_rq @ A_rq @ q2_rq, 1.0)

# Non-symmetric trap: A_ns = [[0, 4], [0, 0]]
A_ns = np.array([[0.0, 4.0], [0.0, 0.0]])
x_ns = np.array([1.0, 1.0]) / np.sqrt(2)
assert np.isclose(x_ns @ A_ns @ x_ns, 2.0)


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


class RayleighQuotient(Scene):
    def construct(self):
        self.camera.background_color = "#050b14"
        bg = make_starfield(55, seed=1006)
        self.add(bg)

        # ---- TITLE (0–4.5s) ----
        title = gradient_serif("Thương Rayleigh", size=58, colors=[GOLD, CYAN])
        sub = Text("Cực trị trên mặt cầu & ràng buộc trực giao", font=SANS, font_size=26, color=TEAL)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.0)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.8)
        self.wait(2.2)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.6)

        # =====================================================================
        # ACT 1: QUÉT x TRÊN ĐƯỜNG TRÒN ĐƠN VỊ & ĐO R(x) (4.6s – 43.0s)
        # =====================================================================
        c1 = act_chip(self, "1. Quét x trên đường tròn đơn vị", color=GOLD, hold=1.0)

        ax1 = Axes(
            x_range=[-1.45, 1.45, 0.5], y_range=[-1.45, 1.45, 0.5],
            x_length=4.5, y_length=4.5,
            axis_config={"color": "#455a64", "stroke_width": 1.8, "include_tip": True},
        ).move_to([0, 0.55, 0])
        circ = Circle(radius=ax1.x_axis.unit_size * 1.0, color=CYAN, stroke_width=2.6).move_to(ax1.c2p(0, 0))
        # Principal axes q1 (λ=6) and q2 (λ=1)
        l_q1 = DashedLine(ax1.c2p(-q1_rq[0]*1.25, -q1_rq[1]*1.25), ax1.c2p(q1_rq[0]*1.25, q1_rq[1]*1.25), color=GOLD, stroke_width=2.2)
        l_q2 = DashedLine(ax1.c2p(-q2_rq[0]*1.25, -q2_rq[1]*1.25), ax1.c2p(q2_rq[0]*1.25, q2_rq[1]*1.25), color=PINK, stroke_width=2.2)

        # Gauge bar from λ_min=1 to λ_max=6 at y = -2.85
        g_line = Line([-2.6, -2.85, 0], [2.6, -2.85, 0], color="#4a6572", stroke_width=4.0)
        t_min = Text("λ_min = 1", font=SANS, font_size=20, color=PINK).move_to([-2.6, -3.35, 0])
        t_max = Text("λ_max = 6", font=SANS, font_size=20, color=GOLD).move_to([2.6, -3.35, 0])

        th_tr = ValueTracker(0.0)

        def make_rq_gauge():
            th = th_tr.get_value()
            x = np.array([np.cos(th), np.sin(th)])
            rq = float(x @ A_rq @ x)
            ar = Arrow(ax1.c2p(0, 0), ax1.c2p(x[0], x[1]), buff=0, color=MINT, stroke_width=4.8)
            dot = Dot(ax1.c2p(x[0], x[1]), color=WHITE, radius=0.09)
            alpha = (rq - 1.0) / 5.0
            gx = -2.6 + alpha * 5.2
            ptr = Dot([gx, -2.85, 0], color=GOLD if rq > 5.8 else (PINK if rq < 1.2 else MINT), radius=0.14)
            r_lbl = Text(f"R(x) = xᵀAx = {rq:.2f}", font=SANS, font_size=24, color=GOLD if rq > 5.8 else MINT).move_to([0, -2.25, 0])
            return VGroup(ar, dot, ptr, r_lbl)

        rq_dyn = always_redraw(make_rq_gauge)
        f1 = pill("λ_min ≤ R(x) = (xᵀAx)/(xᵀx) ≤ λ_max", color=GOLD, y=-5.05, size=23)

        self.play(Create(ax1), Create(circ), Create(l_q1), Create(l_q2), Create(g_line), FadeIn(t_min, t_max, f1), run_time=1.8)
        self.add(rq_dyn)
        self.wait(3.5)
        th1 = np.arctan2(1.0, 2.0)
        th2 = np.arctan2(2.0, -1.0)
        self.play(th_tr.animate.set_value(th1), run_time=6.5, rate_func=smooth)
        self.wait(4.0)
        self.play(th_tr.animate.set_value(th2), run_time=7.5, rate_func=smooth)
        self.wait(4.0)
        self.play(th_tr.animate.set_value(2 * np.pi + th1), run_time=8.5, rate_func=linear)
        self.wait(1.2)

        clear_except(self, bg)

        # =====================================================================
        # ACT 2: TRUNG BÌNH CÓ TRỌNG SỐ xᵀAx = Σ λᵢ yᵢ² (43.0s – 80.5s)
        # =====================================================================
        c2 = act_chip(self, "2. Bí mật: trung bình có trọng số Σ λᵢ yᵢ²", color=CYAN, hold=1.0)

        # Weight slider w1 = y1^2 in [0, 1], w2 = 1 - w1
        w_tr = ValueTracker(0.5)

        def make_weighted():
            w1 = w_tr.get_value()
            w2 = 1.0 - w1
            val = 6.0 * w1 + 1.0 * w2
            g = VGroup()
            # Two weight bars + resultant bar
            for xpos, h_val, lbl, col in [
                (-2.2, w1 * 2.6, f"y₁² = {w1:.2f}\n(× λ₁=6)", GOLD),
                (0.0, w2 * 2.6, f"y₂² = {w2:.2f}\n(× λ₂=1)", PINK),
                (2.2, (val / 6.0) * 2.6, f"R(x) = {val:.2f}", MINT),
            ]:
                h = max(h_val, 0.06)
                b = Rectangle(width=1.35, height=h, color=col, fill_color=col, fill_opacity=0.68, stroke_width=2.2)
                b.move_to([xpos, -1.35 + h / 2, 0])
                t = Text(lbl, font=SANS, font_size=19, color=col).move_to([xpos, -2.15, 0])
                g.add(b, t)
            sum_txt = Text("y₁² + y₂² = 1  (trọng số luôn cộng bằng 100%)", font=SANS, font_size=22, color=CYAN).move_to([0, 2.25, 0])
            g.add(sum_txt)
            return g

        w_dyn = always_redraw(make_weighted)
        f2 = pill("Dồn hết trọng số vào q₁  ⇒  đạt cực đại λ₁", color=CYAN, y=-5.05, size=23)

        self.play(FadeIn(f2), run_time=0.8)
        self.add(w_dyn)
        self.wait(4.5)
        self.play(w_tr.animate.set_value(1.0), run_time=8.5, rate_func=smooth)
        self.wait(5.0)
        self.play(w_tr.animate.set_value(0.0), run_time=8.5, rate_func=smooth)
        self.wait(4.5)
        self.play(w_tr.animate.set_value(0.75), run_time=4.1, rate_func=smooth)

        clear_except(self, bg)

        # =====================================================================
        # ACT 3: RÀNG BUỘC TRỰC GIAO x ⊥ q₁ CHO λ₂ (80.5s – 118.0s)
        # =====================================================================
        c3 = act_chip(self, "3. Ràng buộc x ⊥ q₁  ⇒  cực đại rơi về λ₂", color=LAVENDER, hold=1.0)

        # 3D sphere + orthogonal equator plane
        az3 = ValueTracker(0.45)

        def iso3(v, az):
            ca, sa = np.cos(az), np.sin(az)
            el = 0.36
            ce, se = np.cos(el), np.sin(el)
            x = -sa * v[0] + ca * v[1]
            y = -se * ca * v[0] - se * sa * v[1] + ce * v[2]
            return np.array([x * 1.85, y * 1.85 - 0.35, 0.0])

        def make_sphere_const():
            az = az3.get_value()
            g = VGroup()
            # Equator circle in z=0 plane (x ⊥ q1, where q1 is z-axis!)
            ts = np.linspace(0, 2 * np.pi, 64)
            eq_pts = [iso3(np.array([np.cos(s), np.sin(s), 0.0]), az) for s in ts]
            eq = VMobject().set_points_as_corners(eq_pts).set_color(MINT).set_stroke(width=4.2)
            # Meridian circle
            mer_pts = [iso3(np.array([np.cos(s), 0.0, np.sin(s)]), az) for s in ts]
            mer = VMobject().set_points_as_corners(mer_pts).set_color("#395366").set_stroke(width=1.8)
            # Outer rim
            rim = Circle(radius=1.85, color="#2b4254", stroke_width=2.0).move_to([0, -0.35, 0])
            O = iso3(np.zeros(3), az)
            p_q1 = iso3(np.array([0, 0, 1.35]), az)
            p_q2 = iso3(np.array([1.0, 0, 0]), az)
            p_q3 = iso3(np.array([0, 1.0, 0]), az)
            g.add(rim, mer, eq)
            g.add(Arrow(O, p_q1, buff=0, color=GOLD, stroke_width=4.8))
            g.add(Arrow(O, p_q2, buff=0, color=MINT, stroke_width=4.8))
            g.add(Arrow(O, p_q3, buff=0, color=PINK, stroke_width=3.8))
            g.add(Text("q₁ (λ₁=5, cấm!)", font=SANS, font_size=20, color=GOLD).next_to(p_q1, UP, buff=0.1))
            g.add(Text("q₂ (max mới λ₂=3)", font=SANS, font_size=20, color=MINT).next_to(p_q2, RIGHT, buff=0.1))
            g.add(Text("q₃ (λ₃=2)", font=SANS, font_size=19, color=PINK).next_to(p_q3, DOWN, buff=0.1))
            return g

        sph_dyn = always_redraw(make_sphere_const)
        f3 = pill("Cấm hướng q₁ (y₁ = 0)  ⇒  max trên x ⊥ q₁ là λ₂", color=LAVENDER, y=-5.05, size=22)

        self.play(FadeIn(f3), run_time=0.8)
        self.add(sph_dyn)
        self.wait(4.0)
        self.play(az3.animate.set_value(0.45 + 3.2), run_time=24.0, rate_func=linear)
        self.wait(7.0)

        clear_except(self, bg)

        # =====================================================================
        # ACT 4: ỨNG DỤNG PCA & BẬC HAI CỦA THƯƠNG RAYLEIGH (118.0s – 155.0s)
        # =====================================================================
        c4 = act_chip(self, "4. Thành phần chính PCA & hội tụ bậc hai ε²", color=TEAL, hold=1.0)

        # Top: PCA variance curve, Bottom: quadratic error ε vs ε^2
        ax4 = Axes(
            x_range=[0, 0.55, 0.1], y_range=[0, 0.30, 0.1],
            x_length=6.0, y_length=3.5,
            axis_config={"color": "#455a64", "stroke_width": 2.0, "include_tip": True},
        ).move_to([0, -0.95, 0])
        lbl_x4 = Text("Sai số vector riêng ε", font=SANS, font_size=19, color="#8fa8b8").move_to([0, -3.15, 0])

        e_tr = ValueTracker(0.5)

        def make_quad():
            ev = e_tr.get_value()
            ts = np.linspace(0.01, max(ev, 0.02), 50)
            c_lin = VMobject().set_points_as_corners([ax4.c2p(s, 0.5 * s) for s in ts]).set_color(CORAL).set_stroke(width=3.0)
            c_sq = VMobject().set_points_as_corners([ax4.c2p(s, s * s) for s in ts]).set_color(MINT).set_stroke(width=4.2)
            d1 = Dot(ax4.c2p(ev, 0.5 * ev), color=CORAL, radius=0.09)
            d2 = Dot(ax4.c2p(ev, ev * ev), color=MINT, radius=0.11)
            info = Text(f"ε = {ev:.2f}  →  sai số R(x) chỉ cỡ ε² = {ev*ev:.4f}!", font=SANS, font_size=22, color=MINT).move_to([0, 1.55, 0])
            return VGroup(c_lin, c_sq, d1, d2, info)

        q_dyn = always_redraw(make_quad)
        pca_note = pill("PCA: max uᵀCu (‖u‖=1) cho hướng giữ phương sai lớn nhất", color=GOLD, y=2.45, size=20)
        f4 = pill("Vector lệch ε = 0.01  ⇒  R(x) chính xác tới 0.0001!", color=TEAL, y=-5.05, size=22)

        self.play(FadeIn(pca_note), Create(ax4), FadeIn(lbl_x4), FadeIn(f4), run_time=1.6)
        self.add(q_dyn)
        self.wait(4.5)
        self.play(e_tr.animate.set_value(0.05), run_time=15.0, rate_func=smooth)
        self.wait(13.0)

        clear_except(self, bg)

        # =====================================================================
        # ACT 5: BẪY MA TRẬN KHÔNG ĐỐI XỨNG (155.0s – 185s)
        # =====================================================================
        c5 = act_chip(self, "5. Cảnh báo: cần ma trận đối xứng Aᵀ = A", color=CORAL, hold=1.0)

        box5 = RoundedRectangle(width=6.8, height=3.8, corner_radius=0.22, color=CORAL,
                                fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, 0.45, 0])
        t5_1 = Text("Nếu A KHÔNG đối xứng:", font=SANS, font_size=24, color=GOLD).move_to([0, 1.75, 0])
        t5_2 = Text("A = [ 0   4 ;  0   0 ]   ⇒   λ₁ = λ₂ = 0", font=SANS, font_size=24, color=WHITE).move_to([0, 0.92, 0])
        t5_3 = Text("Nhưng với x = (1/√2, 1/√2):", font=SANS, font_size=22, color=CYAN).move_to([0, 0.08, 0])
        t5_4 = Text("R(x) = 4 x₁ x₂ = 2  >  λ_max = 0 !", font=SANS, font_size=25, color=CORAL).move_to([0, -0.78, 0])

        ans5 = pill("Thực chất R(x) đo trị riêng của phần đối xứng (A+Aᵀ)/2", color=MINT, y=-5.05, size=20)
        sub5 = Text("Phần đối xứng (A+Aᵀ)/2 = [0 2; 2 0] có trị riêng ±2", font=SANS, font_size=20, color=LAVENDER).move_to([0, -2.55, 0])

        self.play(FadeIn(box5, t5_1, t5_2, t5_3), run_time=1.6)
        self.wait(7.5)
        self.play(FadeIn(t5_4, shift=UP * 0.15), Indicate(t5_4, color=GOLD), run_time=1.4)
        self.wait(4.0)
        self.play(FadeIn(sub5), FadeIn(ans5), run_time=1.2)
        self.wait(11.5)
