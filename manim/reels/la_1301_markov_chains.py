"""Reel: Chuỗi Markov và ma trận chuyển — Motion-first (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 13_01)
P_w = np.array([[0.8, 0.4], [0.2, 0.6]])
x0 = np.array([1.0, 0.0])
x1 = P_w @ x0
x2 = P_w @ x1
x3 = P_w @ x2
pi_w = np.array([2.0 / 3.0, 1.0 / 3.0])
assert np.allclose(x1, [0.8, 0.2])
assert np.allclose(x2, [0.72, 0.28])
assert np.allclose(x3, [0.688, 0.312])
assert np.allclose(P_w @ pi_w, pi_w)

# Periodic 3-node random walk
P_rw = np.array([[0.0, 0.5, 0.0], [1.0, 0.0, 1.0], [0.0, 0.5, 0.0]])
rw0 = np.array([0.0, 1.0, 0.0])
rw1 = P_rw @ rw0
rw2 = P_rw @ rw1
assert np.allclose(rw1, [0.5, 0.0, 0.5])
assert np.allclose(rw2, [0.0, 1.0, 0.0])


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


class MarkovChains(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1301)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · QUÁ TRÌNH NGẪU NHIÊN", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Chuỗi Markov\n& Ma Trận Chuyển", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~37.8s): 2-state Weather chain & transition graph
        # =====================================================================
        act_chip(self, "1 · Mô hình thời tiết 2 trạng thái Nắng — Mưa", CYAN, hold=1.2)
        k_t = ValueTracker(0.0)

        def build_act1():
            k = k_t.get_value()
            g = VGroup()
            c_sun = np.array([-2.1, 1.2, 0.0])
            c_rain = np.array([2.1, 1.2, 0.0])
            g.add(Circle(radius=0.82, color=GOLD, fill_color="#1c1808", fill_opacity=0.9, stroke_width=3.2).move_to(c_sun))
            g.add(Text("Nắng", font=SANS, font_size=26, color=GOLD).move_to(c_sun))
            g.add(Circle(radius=0.82, color=CYAN, fill_color="#081826", fill_opacity=0.9, stroke_width=3.2).move_to(c_rain))
            g.add(Text("Mưa", font=SANS, font_size=26, color=CYAN).move_to(c_rain))

            # Transition arcs
            a1 = CurvedArrow(c_sun + UP * 0.65 + RIGHT * 0.55, c_rain + UP * 0.65 + LEFT * 0.55, angle=-0.5, color=PINK, stroke_width=3.0)
            a2 = CurvedArrow(c_rain + DOWN * 0.65 + LEFT * 0.55, c_sun + DOWN * 0.65 + RIGHT * 0.55, angle=-0.5, color=MINT, stroke_width=3.0)
            g.add(a1, a2)
            g.add(Text("0.2", font=SANS, font_size=21, color=PINK).move_to([0, 2.45, 0]))
            g.add(Text("0.4", font=SANS, font_size=21, color=MINT).move_to([0, -0.05, 0]))
            g.add(Text("ở lại: 0.8", font=SANS, font_size=20, color=GOLD).move_to(c_sun + DOWN * 1.15))
            g.add(Text("ở lại: 0.6", font=SANS, font_size=20, color=CYAN).move_to(c_rain + DOWN * 1.15))

            # Animated probability bars below
            n_step = int(round(k))
            vec = np.linalg.matrix_power(P_w, n_step) @ x0
            p_sun, p_rain = vec[0], vec[1]
            bar_y = -2.55
            g.add(Rectangle(width=3.2 * p_sun, height=0.55, color=GOLD, fill_color=GOLD, fill_opacity=0.75).move_to([-1.8, bar_y, 0]))
            g.add(Rectangle(width=3.2 * p_rain, height=0.55, color=CYAN, fill_color=CYAN, fill_opacity=0.75).move_to([1.8, bar_y, 0]))
            g.add(Text(f"x_{n_step} = ({p_sun:.3f}, {p_rain:.3f})", font=SANS, font_size=24, color=WHITE).move_to([0, -1.65, 0]))
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("P = [[0.8, 0.4], [0.2, 0.6]]  |  x_k = Pᵏ x₀", color=GOLD)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        for target_k, dt in [(1.0, 5.5), (2.0, 5.5), (3.0, 5.5), (8.0, 8.0)]:
            self.play(k_t.animate.set_value(target_k), run_time=dt, rate_func=linear)
            self.wait(1.5)
        self.wait(5.3)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~37.0s): Convergence to stationary distribution pi = (2/3, 1/3)
        # =====================================================================
        act_chip(self, "2 · Hội tụ về phân phối dừng π = (2/3, 1/3)", MINT, hold=1.2)
        step_t = ValueTracker(0.0)

        def build_act2():
            s = step_t.get_value()
            g = VGroup()
            orig = np.array([-3.0, -2.5, 0.0])
            ax_x = Arrow(orig, orig + [6.4, 0, 0], color=WHITE, stroke_width=2.2, buff=0, max_tip_length_to_length_ratio=0.04)
            ax_y = Arrow(orig, orig + [0, 4.6, 0], color=WHITE, stroke_width=2.2, buff=0, max_tip_length_to_length_ratio=0.05)
            g.add(ax_x, ax_y)
            g.add(Text("k (ngày)", font=SANS, font_size=19, color=WHITE).move_to(orig + [5.8, -0.35, 0]))
            g.add(Text("Xác suất", font=SANS, font_size=19, color=WHITE).move_to(orig + [0.65, 4.4, 0]))

            # Stationary asymptotes
            y_pi1 = orig[1] + 4.0 * (2.0 / 3.0)
            y_pi2 = orig[1] + 4.0 * (1.0 / 3.0)
            g.add(DashedLine([orig[0], y_pi1, 0], [orig[0] + 6.0, y_pi1, 0], color=GOLD, stroke_width=2.0))
            g.add(DashedLine([orig[0], y_pi2, 0], [orig[0] + 6.0, y_pi2, 0], color=CYAN, stroke_width=2.0))
            g.add(Text("π₁ = 2/3", font=SANS, font_size=19, color=GOLD).move_to([orig[0] + 5.3, y_pi1 + 0.30, 0]))
            g.add(Text("π₂ = 1/3", font=SANS, font_size=19, color=CYAN).move_to([orig[0] + 5.3, y_pi2 - 0.30, 0]))

            max_k = int(s)
            pts1, pts2 = [], []
            for kk in range(max_k + 1):
                v = np.linalg.matrix_power(P_w, kk) @ x0
                px = orig[0] + kk * 0.58
                pts1.append([px, orig[1] + 4.0 * v[0], 0.0])
                pts2.append([px, orig[1] + 4.0 * v[1], 0.0])
                g.add(Dot(pts1[-1], color=GOLD, radius=0.07))
                g.add(Dot(pts2[-1], color=CYAN, radius=0.07))
            if len(pts1) >= 2:
                g.add(VMobject(color=GOLD, stroke_width=3.2).set_points_as_corners(pts1))
                g.add(VMobject(color=CYAN, stroke_width=3.2).set_points_as_corners(pts2))
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("Pπ = π  (λ = 1 luôn tồn tại vì tổng cột = 1)", color=MINT)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(step_t.animate.set_value(10.0), run_time=24.0, rate_func=linear)
        self.wait(9.8)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~37.0s): Column-stochastic property 1^T P = 1^T
        # =====================================================================
        act_chip(self, "3 · Tổng cột bằng 1 bảo toàn tổng xác suất", LAVENDER, hold=1.2)
        t3 = ValueTracker(0.0)

        def build_act3():
            u = t3.get_value()
            g = VGroup()
            # Two column bars showing sum = 1.0
            for idx, (col_vals, x_c, col, lbl) in enumerate([
                ([0.8, 0.2], -1.8, GOLD, "Cột 1: 0.8 + 0.2 = 1"),
                ([0.4, 0.6], 1.8, CYAN, "Cột 2: 0.4 + 0.6 = 1"),
            ]):
                h1 = 2.8 * col_vals[0] * min(1.0, u * 1.5)
                h2 = 2.8 * col_vals[1] * min(1.0, u * 1.5)
                b1 = Rectangle(width=1.4, height=max(0.05, h1), color=col, fill_color=col, fill_opacity=0.8).move_to([x_c, -1.2 + h1 / 2, 0])
                b2 = Rectangle(width=1.4, height=max(0.05, h2), color=PINK, fill_color=PINK, fill_opacity=0.8).move_to([x_c, -1.2 + h1 + h2 / 2, 0])
                g.add(b1, b2)
                g.add(Text(lbl, font=SANS, font_size=21, color=WHITE).move_to([x_c, -1.75, 0]))
            g.add(DashedLine([-3.2, 1.6, 0], [3.2, 1.6, 0], color=MINT, stroke_width=2.4))
            g.add(Text("Tổng = 100%", font=SANS, font_size=20, color=MINT).move_to([0, 1.95, 0]))
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("1ᵀ P = 1ᵀ  ⇒  |λ| ≤ 1 và mọi x_k có tổng = 1", color=LAVENDER)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(t3.animate.set_value(1.0), run_time=20.0, rate_func=smooth)
        self.wait(13.8)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~37.0s): Periodic 3-node Random Walk (no convergence!)
        # =====================================================================
        act_chip(self, "4 · Bước đi ngẫu nhiên chu kỳ 2: dao động mãi", CORAL, hold=1.2)
        rw_t = ValueTracker(0.0)

        def build_act4():
            k = int(round(rw_t.get_value()))
            vec = np.linalg.matrix_power(P_rw, k) @ rw0
            g = VGroup()
            xs = [-2.4, 0.0, 2.4]
            for idx, x_pos in enumerate(xs):
                prob = vec[idx]
                rad = 0.55 + 0.40 * prob
                col = GOLD if prob > 0.4 else TEAL
                g.add(Circle(radius=rad, color=col, fill_color="#09151f", fill_opacity=0.92, stroke_width=3.2).move_to([x_pos, 0.6, 0]))
                g.add(Text(f"Nút {idx + 1}", font=SANS, font_size=21, color=WHITE).move_to([x_pos, 0.78, 0]))
                g.add(Text(f"{prob:.1f}", font=SANS, font_size=23, color=col).move_to([x_pos, 0.38, 0]))
            g.add(Arrow([-1.65, 0.6, 0], [-0.75, 0.6, 0], color=CYAN, stroke_width=2.6, buff=0))
            g.add(Arrow([1.65, 0.6, 0], [0.75, 0.6, 0], color=CYAN, stroke_width=2.6, buff=0))
            g.add(Text(f"Bước k = {k}   |   x_{k} = ({vec[0]:.1f}, {vec[1]:.1f}, {vec[2]:.1f})", font=SANS, font_size=23, color=CORAL).move_to([0, -1.65, 0]))
            return g

        dyn4 = always_redraw(build_act4)
        f4 = pill("λ = −1 khiến (0,1,0) ↔ (0.5,0,0.5) dao động vô hạn", color=CORAL)
        self.play(FadeIn(dyn4), FadeIn(f4), run_time=0.8)
        for target in [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]:
            self.play(rw_t.animate.set_value(target), run_time=2.5, rate_func=linear)
            self.wait(2.2)
        self.wait(5.8)
        dyn4.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~33.0s): Chapman-Kolmogorov & Applications
        # =====================================================================
        act_chip(self, "5 · Chapman–Kolmogorov & ứng dụng thực tế", GOLD, hold=1.2)
        c1 = RoundedRectangle(width=7.5, height=1.8, corner_radius=0.22, color=CYAN, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, 1.45, 0])
        t1 = Text("Chapman–Kolmogorov: P^(k+l) = P^k · P^l", font=SANS, font_size=24, color=CYAN).move_to([0, 1.45, 0])

        c2 = RoundedRectangle(width=7.5, height=1.8, corner_radius=0.22, color=MINT, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, -0.65, 0])
        t2 = Text("Ngôn ngữ (Pushkin): xác suất chuyển nguyên/phụ âm", font=SANS, font_size=22, color=MINT).move_to([0, -0.65, 0])

        c3 = RoundedRectangle(width=7.5, height=1.8, corner_radius=0.22, color=PINK, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, -2.75, 0])
        t3 = Text("MCMC & PageRank: lấy mẫu và xếp hạng từ phân phối dừng", font=SANS, font_size=21, color=PINK).move_to([0, -2.75, 0])

        f5 = pill("Tương lai chỉ phụ thuộc hiện tại — sức mạnh của Markov", color=GOLD)
        self.play(FadeIn(c1), FadeIn(t1), run_time=0.9)
        self.wait(8.0)
        self.play(FadeIn(c2), FadeIn(t2), run_time=0.9)
        self.wait(8.0)
        self.play(FadeIn(c3), FadeIn(t3), FadeIn(f5), run_time=0.9)
        self.wait(11.9)
