"""Reel: Tốc độ hội tụ và trị riêng thứ hai — Motion-first (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 13_03)
P_fast = np.array([[0.8, 0.4], [0.2, 0.6]])  # lam2 = 0.4
P_slow = np.array([[0.99, 0.01], [0.01, 0.99]])  # lam2 = 0.98
assert np.isclose(np.linalg.eigvals(P_fast)[1], 0.4)
assert np.isclose(np.min(np.linalg.eigvals(P_slow)), 0.98)
x10_slow = np.linalg.matrix_power(P_slow, 10) @ np.array([1.0, 0.0])
assert np.allclose(x10_slow, [0.9085, 0.0915], atol=5e-4)

# Lazy 4-cycle: 0.5*(I + P_c4)
P_c4 = np.roll(np.eye(4), 1, axis=0)
P_lazy = 0.5 * (np.eye(4) + P_c4)
eigs_lazy = np.abs(np.linalg.eigvals(P_lazy))
assert np.isclose(sorted(eigs_lazy)[-2], np.sqrt(0.5))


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


class MarkovConvergenceLambda2(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1303)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · PHÂN TÍCH PHỔ", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Tốc Độ Hội Tự\n& Trị Riêng Thứ Hai", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~37.8s): |lambda_2|^k controls error decay
        # =====================================================================
        act_chip(self, "1 · Sai số tắt dần theo lũy thừa |λ₂|ᵏ", CYAN, hold=1.2)
        k_t = ValueTracker(0.0)

        def build_act1():
            kmax = k_t.get_value()
            g = VGroup()
            orig = np.array([-3.0, -2.5, 0.0])
            g.add(Arrow(orig, orig + [6.4, 0, 0], color=WHITE, stroke_width=2.2, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig, orig + [0, 4.5, 0], color=WHITE, stroke_width=2.2, buff=0, max_tip_length_to_length_ratio=0.05))
            g.add(Text("Bước k", font=SANS, font_size=19, color=WHITE).move_to(orig + [5.9, -0.35, 0]))
            g.add(Text("‖x_k − π‖", font=SANS, font_size=19, color=WHITE).move_to(orig + [0.8, 4.3, 0]))

            ks = np.linspace(0, max(0.2, kmax), 40)
            pts_fast = [orig + [kk * 0.35, 3.8 * (0.4 ** kk), 0] for kk in ks]
            pts_med = [orig + [kk * 0.35, 3.8 * (0.8 ** kk), 0] for kk in ks]
            g.add(VMobject(color=CYAN, stroke_width=4.0).set_points_smoothly(pts_fast))
            g.add(VMobject(color=PINK, stroke_width=3.6).set_points_smoothly(pts_med))
            g.add(Text("|λ₂| = 0.4 (nhanh)", font=SANS, font_size=20, color=CYAN).move_to([1.3, -1.6, 0]))
            g.add(Text("|λ₂| = 0.8 (chậm)", font=SANS, font_size=20, color=PINK).move_to([1.3, 0.3, 0]))
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("‖x_k − π‖ ≤ C · |λ₂|ᵏ   |   Khe phổ = 1 − |λ₂|", color=GOLD)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(k_t.animate.set_value(16.0), run_time=24.0, rate_func=linear)
        self.wait(10.6)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~37.0s): Fast chain (0.4) vs Sticky bottleneck chain (0.98)
        # =====================================================================
        act_chip(self, "2 · Cổ chai: λ₂ = 0.4 vs chuỗi kẹt λ₂ = 0.98", CORAL, hold=1.2)
        step2 = ValueTracker(0.0)

        def build_act2():
            k = int(round(step2.get_value()))
            v_f = np.linalg.matrix_power(P_fast, k) @ np.array([1.0, 0.0])
            v_s = np.linalg.matrix_power(P_slow, k) @ np.array([1.0, 0.0])
            g = VGroup()
            # Fast bar
            g.add(Text(f"Chuỗi nhanh (λ₂=0.4) ở k={k}: ({v_f[0]:.3f}, {v_f[1]:.3f})", font=SANS, font_size=22, color=CYAN).move_to([0, 1.85, 0]))
            g.add(Rectangle(width=5.6 * v_f[0], height=0.55, color=CYAN, fill_color=CYAN, fill_opacity=0.8).move_to([-2.8 + 2.8 * v_f[0], 1.15, 0]))
            g.add(Rectangle(width=5.6 * v_f[1], height=0.55, color=MINT, fill_color=MINT, fill_opacity=0.8).move_to([-2.8 + 5.6 * v_f[0] + 2.8 * v_f[1], 1.15, 0]))

            # Slow sticky bar
            g.add(Text(f"Chuỗi kẹt (λ₂=0.98) ở k={k}: ({v_s[0]:.3f}, {v_s[1]:.3f})", font=SANS, font_size=22, color=CORAL).move_to([0, -0.35, 0]))
            g.add(Rectangle(width=5.6 * v_s[0], height=0.55, color=CORAL, fill_color=CORAL, fill_opacity=0.8).move_to([-2.8 + 2.8 * v_s[0], -1.05, 0]))
            g.add(Rectangle(width=5.6 * v_s[1], height=0.55, color=GOLD, fill_color=GOLD, fill_opacity=0.8).move_to([-2.8 + 5.6 * v_s[0] + 2.8 * v_s[1], -1.05, 0]))
            g.add(Text("k = 14: sai số < 10⁻⁶        |        k ≥ 194 mới < 1%", font=SANS, font_size=20, color=WHITE).move_to([0, -2.35, 0]))
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("Thời gian trộn τ_mix ≈ 1 / (1 − |λ₂|)", color=CORAL)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(step2.animate.set_value(14.0), run_time=24.0, rate_func=linear)
        self.wait(9.8)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~37.0s): Lazy Markov Chain ½(I + P) kills λ = -1
        # =====================================================================
        act_chip(self, "3 · Chuỗi lười ½(I + P) khử trị riêng λ = −1", MINT, hold=1.2)
        lz_t = ValueTracker(0.0)

        def build_act3():
            u = lz_t.get_value()
            g = VGroup()
            c_unit = Circle(radius=1.85, color=TEAL, stroke_width=2.0, stroke_opacity=0.5).move_to([0, 0.2, 0])
            g.add(c_unit)
            g.add(Line([-2.2, 0.2, 0], [2.2, 0.2, 0], color=WHITE, stroke_width=1.4, stroke_opacity=0.4))
            g.add(Line([0, -2.0, 0], [0, 2.4, 0], color=WHITE, stroke_width=1.4, stroke_opacity=0.4))

            # Eigenvalues shifting from (-1, +i, -i, +1) to (0, 0.5+0.5i, 0.5-0.5i, +1)
            orig_eigs = [(-1.0, 0.0), (0.0, 1.0), (0.0, -1.0), (1.0, 0.0)]
            for rx, iy in orig_eigs:
                nx = (1.0 - u) * rx + u * 0.5 * (1.0 + rx)
                ny = (1.0 - u) * iy + u * 0.5 * iy
                col = GOLD if (rx == 1.0 and iy == 0.0) else (MINT if u > 0.5 else CORAL)
                g.add(Dot([nx * 1.85, 0.2 + ny * 1.85, 0], color=col, radius=0.12))
            g.add(Text("λ = −1  →  0", font=SANS, font_size=23, color=MINT).move_to([-1.6, -2.2, 0]))
            g.add(Text("|λ₂| = 1/√2 ≈ 0.707", font=SANS, font_size=23, color=CYAN).move_to([1.6, -2.2, 0]))
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("½(I + P) dịch phổ về phải: λ_mới = ½(1 + λ)", color=MINT)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(lz_t.animate.set_value(1.0), run_time=22.0, rate_func=smooth)
        self.wait(11.8)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~37.0s): Spectral gap & Cheeger bottleneck intuition
        # =====================================================================
        act_chip(self, "4 · Khe phổ 1 − |λ₂| đo độ kết nối mạng lưới", LAVENDER, hold=1.2)
        gap_t = ValueTracker(0.0)

        def build_act4():
            u = gap_t.get_value()
            g = VGroup()
            # Two clusters connected by bridge whose thickness grows with u
            c_left = np.array([-2.0, 0.4, 0.0])
            c_right = np.array([2.0, 0.4, 0.0])
            g.add(Circle(radius=1.15, color=CYAN, fill_color="#09151f", fill_opacity=0.9, stroke_width=2.8).move_to(c_left))
            g.add(Circle(radius=1.15, color=PINK, fill_color="#09151f", fill_opacity=0.9, stroke_width=2.8).move_to(c_right))
            g.add(Text("Cụm A", font=SANS, font_size=23, color=CYAN).move_to(c_left))
            g.add(Text("Cụm B", font=SANS, font_size=23, color=PINK).move_to(c_right))

            sw = 1.5 + 10.0 * u
            g.add(Line(c_left + RIGHT * 1.15, c_right + LEFT * 1.15, color=GOLD, stroke_width=sw))
            gap_val = 0.02 + 0.58 * u
            g.add(Text(f"Khe phổ 1 − |λ₂| ≈ {gap_val:.2f}", font=SANS, font_size=24, color=GOLD).move_to([0, -1.65, 0]))
            return g

        dyn4 = always_redraw(build_act4)
        f4 = pill("Cầu nối hẹp ⇒ λ₂ ≈ 1 (trộn chậm); nối rộng ⇒ trộn nhanh", color=LAVENDER)
        self.play(FadeIn(dyn4), FadeIn(f4), run_time=0.8)
        self.play(gap_t.animate.set_value(1.0), run_time=22.0, rate_func=smooth)
        self.wait(11.8)
        dyn4.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~33.0s): Bayer–Diaconis 7 riffle shuffles
        # =====================================================================
        act_chip(self, "5 · Định lý 7 lần xào bài của Bayer–Diaconis", GOLD, hold=1.2)
        c1 = RoundedRectangle(width=7.4, height=2.2, corner_radius=0.25, color=CYAN, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.5).move_to([0, 1.0, 0])
        t1 = Text("Bộ bài 52 lá: cần đúng 7 lần xào riffle", font=SANS, font_size=25, color=CYAN).move_to([0, 1.35, 0])
        t1b = Text("Trước 7 lần: phân phối còn rất lệch khỏi ngẫu nhiên", font=SANS, font_size=21, color=WHITE).move_to([0, 0.65, 0])

        c2 = RoundedRectangle(width=7.4, height=2.0, corner_radius=0.25, color=GOLD, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.5).move_to([0, -1.6, 0])
        t2 = Text("Từ lần thứ 7 trở đi: sai số giảm đột ngột (cutoff)", font=SANS, font_size=23, color=GOLD).move_to([0, -1.3, 0])
        t2b = Text("Đều do trị riêng thứ hai λ₂ quyết định!", font=SANS, font_size=21, color=MINT).move_to([0, -2.0, 0])

        f5 = pill("λ₁ = 1 giữ trạng thái dừng; λ₂ điều khiển thời gian", color=GOLD)
        self.play(FadeIn(c1), FadeIn(t1), FadeIn(t1b), run_time=1.0)
        self.wait(9.0)
        self.play(FadeIn(c2), FadeIn(t2), FadeIn(t2b), FadeIn(f5), run_time=1.0)
        self.wait(19.6)
