"""Reel: Chuỗi biến đổi và thứ tự nhân ma trận P·V·M — Motion-first (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 12_04)
p0 = np.array([1.0, 0.0, 0.0, 1.0])
S = np.diag([2.0, 2.0, 2.0, 1.0])
R = np.array([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], dtype=float)
T = np.array([[1, 0, 0, 3], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], dtype=float)
assert np.allclose((T @ R @ S @ p0)[:3], [3.0, 2.0, 0.0])
assert np.allclose((S @ R @ T @ p0)[:3], [0.0, 8.0, 0.0])

# View transform: camera at c=(0,0,-5) -> p_world=(3,2,0) -> p_cam=(3,2,5) -> ndc=(0.6, 0.4)
c_cam = np.array([0.0, 0.0, -5.0])
p_world = np.array([3.0, 2.0, 0.0])
p_cam = p_world - c_cam
assert np.allclose(p_cam, [3.0, 2.0, 5.0])
assert np.allclose([p_cam[0] / p_cam[2], p_cam[1] / p_cam[2]], [0.6, 0.4])

# Normal matrix under non-uniform scale A = diag(2, 1, 1)
A_scale = np.diag([2.0, 1.0, 1.0])
n0 = np.array([1.0, 1.0, 0.0])
t0 = np.array([1.0, -1.0, 0.0])
assert np.dot(n0, t0) == 0.0
t_new = A_scale @ t0  # (2, -1, 0)
n_wrong = A_scale @ n0  # (2, 1, 0) -> dot = 3 != 0
n_right = np.linalg.inv(A_scale).T @ n0  # (0.5, 1, 0) -> dot = 0
assert np.dot(n_wrong, t_new) == 3.0
assert np.isclose(np.dot(n_right, t_new), 0.0)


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


class TransformOrderPVM(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1204)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · ĐỒ HỌA 3D", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Thứ Tự Nhân\nMa Trận P · V · M", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~37.8s): T·R·S vs S·R·T on p=(1,0,0)
        # =====================================================================
        act_chip(self, "1 · T·R·S đúng chuẩn vs S·R·T sai thứ tự", CYAN, hold=1.2)
        prog1 = ValueTracker(0.0)
        orig1 = np.array([-2.2, -1.5, 0.0])
        sc1 = 0.55

        def to_sc1(xy):
            return orig1 + np.array([xy[0] * sc1, xy[1] * sc1, 0.0])

        def build_act1():
            t = prog1.get_value()
            g = VGroup()
            # Grid lines
            for gx in range(-1, 6):
                g.add(Line(to_sc1([gx, -0.5]), to_sc1([gx, 8.5]), color=TEAL, stroke_width=1.0, stroke_opacity=0.25))
            for gy in range(0, 9):
                g.add(Line(to_sc1([-1.0, gy]), to_sc1([5.0, gy]), color=TEAL, stroke_width=1.0, stroke_opacity=0.25))
            g.add(Arrow(to_sc1([-0.8, 0]), to_sc1([5.2, 0]), color=WHITE, stroke_width=2.2, buff=0, max_tip_length_to_length_ratio=0.05))
            g.add(Arrow(to_sc1([0, -0.4]), to_sc1([0, 8.6]), color=WHITE, stroke_width=2.2, buff=0, max_tip_length_to_length_ratio=0.04))

            # Initial point p0 = (1, 0)
            p_start = to_sc1([1.0, 0.0])
            g.add(Dot(p_start, color=WHITE, radius=0.09))
            g.add(Text("p₀(1,0)", font=SANS, font_size=19, color=WHITE).move_to(p_start + DOWN * 0.32))

            # Path A: T·R·S (S first -> (2,0), R -> (0,2), T -> (3,2))
            if t <= 0.33:
                u = t / 0.33
                pt_a = [1.0 + u * 1.0, 0.0]
            elif t <= 0.66:
                u = (t - 0.33) / 0.33
                ang = u * np.pi / 2
                pt_a = [2.0 * np.cos(ang), 2.0 * np.sin(ang)]
            else:
                u = (t - 0.66) / 0.34
                pt_a = [3.0 * u, 2.0]

            pa = to_sc1(pt_a)
            g.add(Dot(pa, color=CYAN, radius=0.12))
            if t > 0.15:
                g.add(Line(to_sc1([1, 0]), to_sc1([2, 0]), color=CYAN, stroke_width=3.5))
            if t > 0.45:
                arc_pts = [to_sc1([2 * np.cos(a), 2 * np.sin(a)]) for a in np.linspace(0, min(1.0, (t - 0.33) / 0.33) * np.pi / 2, 20)]
                g.add(VMobject(color=CYAN, stroke_width=3.5).set_points_smoothly(arc_pts))
            if t > 0.72:
                g.add(Line(to_sc1([0, 2]), pa, color=CYAN, stroke_width=3.5))
            if t > 0.92:
                g.add(Text("T·R·S = (3, 2)", font=SANS, font_size=21, color=CYAN).move_to(pa + RIGHT * 1.25))

            # Path B: S·R·T (T first -> (4,0), R -> (0,4), S -> (0,8))
            if t <= 0.33:
                u = t / 0.33
                pt_b = [1.0 + u * 3.0, 0.0]
            elif t <= 0.66:
                u = (t - 0.33) / 0.33
                ang = u * np.pi / 2
                pt_b = [4.0 * np.cos(ang), 4.0 * np.sin(ang)]
            else:
                u = (t - 0.66) / 0.34
                pt_b = [0.0, 4.0 + u * 4.0]

            pb = to_sc1(pt_b)
            g.add(Dot(pb, color=CORAL, radius=0.12))
            if t > 0.15:
                g.add(Line(to_sc1([1, 0]), to_sc1([min(4.0, 1 + 3 * min(1, t / 0.33)), 0]), color=CORAL, stroke_width=3.0, stroke_opacity=0.85))
            if t > 0.45:
                arc_b = [to_sc1([4 * np.cos(a), 4 * np.sin(a)]) for a in np.linspace(0, min(1.0, (t - 0.33) / 0.33) * np.pi / 2, 24)]
                g.add(VMobject(color=CORAL, stroke_width=3.0, stroke_opacity=0.85).set_points_smoothly(arc_b))
            if t > 0.72:
                g.add(Line(to_sc1([0, 4]), pb, color=CORAL, stroke_width=3.0, stroke_opacity=0.85))
            if t > 0.92:
                g.add(Text("S·R·T = (0, 8)", font=SANS, font_size=21, color=CORAL).move_to(pb + RIGHT * 1.35))
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("M = T · R · S  (Áp dụng từ phải sang trái)", color=GOLD)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(prog1.animate.set_value(0.33), run_time=8.5, rate_func=smooth)
        self.wait(2.0)
        self.play(prog1.animate.set_value(0.66), run_time=9.0, rate_func=smooth)
        self.wait(2.0)
        self.play(prog1.animate.set_value(1.0), run_time=9.5, rate_func=smooth)
        self.wait(4.4)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~37.0s): Pipeline Local -> World -> Camera -> Clip (P·V·M)
        # =====================================================================
        act_chip(self, "2 · Đường ống P · V · M và ma trận nhìn V", LAVENDER, hold=1.2)
        stage = ValueTracker(0.0)

        def build_act2():
            s = stage.get_value()
            g = VGroup()
            boxes = [
                ("Local", CYAN, -2.8, 1.3),
                ("World (M)", MINT, -0.95, 1.3),
                ("View (V)", GOLD, 0.95, 1.3),
                ("Clip (P)", PINK, 2.8, 1.3),
            ]
            for idx, (lbl, col, x_c, y_c) in enumerate(boxes):
                active = s >= idx * 0.25
                op = 0.95 if active else 0.35
                rect = RoundedRectangle(
                    width=1.55, height=1.15, corner_radius=0.18,
                    color=col, fill_color="#09151f", fill_opacity=op, stroke_width=2.5 if active else 1.2
                ).move_to([x_c, y_c, 0])
                txt = Text(lbl, font=SANS, font_size=19, color=col if active else TEAL).move_to(rect.get_center())
                g.add(rect, txt)
                if idx < 3:
                    g.add(Arrow([x_c + 0.80, y_c, 0], [x_c + 1.05, y_c, 0], color=WHITE, stroke_width=2.5, buff=0))

            # Camera & Point visualization below
            cam_pos = np.array([-2.2, -1.8, 0.0])
            pt_pos = np.array([2.0, -1.2, 0.0])
            # Frustum lines
            g.add(Line(cam_pos, [3.2, -0.1, 0], color=LAVENDER, stroke_width=2.0, stroke_opacity=0.6))
            g.add(Line(cam_pos, [3.2, -3.5, 0], color=LAVENDER, stroke_width=2.0, stroke_opacity=0.6))
            g.add(Line([0.2, -0.95, 0], [0.2, -2.65, 0], color=PINK, stroke_width=3.2))
            g.add(Dot(cam_pos, color=GOLD, radius=0.13))
            g.add(Text("Camera c=(0,0,-5)", font=SANS, font_size=19, color=GOLD).move_to(cam_pos + DOWN * 0.45))
            g.add(Dot(pt_pos, color=CYAN, radius=0.13))
            g.add(Text("p_world=(3,2,0)", font=SANS, font_size=19, color=CYAN).move_to(pt_pos + UP * 0.42))

            if s > 0.5:
                g.add(DashedLine(cam_pos, pt_pos, color=MINT, stroke_width=2.2))
                proj_x = 0.2
                proj_y = cam_pos[1] + (pt_pos[1] - cam_pos[1]) * (0.2 - cam_pos[0]) / (pt_pos[0] - cam_pos[0])
                g.add(Dot([proj_x, proj_y, 0], color=PINK, radius=0.11))
                g.add(Text("NDC=(0.6, 0.4)", font=SANS, font_size=20, color=PINK).move_to([proj_x, -3.15, 0]))
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("V = C⁻¹ = R_cᵀ · T(-c)   |   p_clip = P · V · M · p", color=LAVENDER)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(stage.animate.set_value(1.0), run_time=24.0, rate_func=linear)
        self.wait(9.8)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~37.0s): Column-vector vs Row-vector transpose convention
        # =====================================================================
        act_chip(self, "3 · Véc tơ cột vs Véc tơ hàng (chuyển vị)", MINT, hold=1.2)
        swap_t = ValueTracker(0.0)

        def build_act3():
            u = swap_t.get_value()
            g = VGroup()
            # Top card: Column vector (OpenGL / GLSL)
            c_box = RoundedRectangle(width=7.4, height=2.15, corner_radius=0.22, color=CYAN, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, 1.35, 0])
            c_h = Text("Véc tơ cột (OpenGL / GLSL)", font=SANS, font_size=23, color=CYAN).move_to([0, 2.02, 0])
            c_b = Text("p' = T · R · S · p", font=SERIF, font_size=34, color=WHITE).move_to([0, 1.05, 0])
            g.add(c_box, c_h, c_b)

            # Bottom card: Row vector (DirectX / NumPy)
            r_box = RoundedRectangle(width=7.4, height=2.15, corner_radius=0.22, color=PINK, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, -1.65, 0])
            r_h = Text("Véc tơ hàng (DirectX / NumPy)", font=SANS, font_size=23, color=PINK).move_to([0, -0.98, 0])
            r_b = Text("p'ᵀ = pᵀ · Sᵀ · Rᵀ · Tᵀ", font=SERIF, font_size=34, color=WHITE).move_to([0, -1.95, 0])
            g.add(r_box, r_h, r_b)

            # Animated flip arrow
            arr = Arrow([0, 0.18, 0], [0, -0.48, 0], color=GOLD, stroke_width=4.0, buff=0)
            lbl = Text("(AB)ᵀ = Bᵀ Aᵀ", font=SANS, font_size=22, color=GOLD).move_to([1.65, -0.15, 0])
            g.add(arr, lbl)
            if u > 0.4:
                dot_x = -3.0 + 6.0 * ((u - 0.4) / 0.6)
                g.add(Dot([dot_x, -0.15, 0], color=MINT, radius=0.08))
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("Đổi quy ước cột ↔ hàng: đảo ngược thứ tự + chuyển vị", color=MINT)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(swap_t.animate.set_value(1.0), run_time=24.0, rate_func=smooth)
        self.wait(9.8)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~37.0s): Normal matrix (A^-1)^T under non-uniform scaling
        # =====================================================================
        act_chip(self, "4 · Ma trận pháp tuyến (A⁻¹)ᵀ khi co giãn lệch", PINK, hold=1.2)
        sx_t = ValueTracker(1.0)

        def build_act4():
            sx = sx_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -0.6, 0.0])
            sc = 1.35
            # Draw ellipse x^2/sx^2 + y^2 = 1
            pts = [orig + np.array([sc * sx * np.cos(a), sc * np.sin(a), 0.0]) for a in np.linspace(0, 2 * np.pi, 80)]
            g.add(VMobject(color=TEAL, stroke_width=3.0).set_points_smoothly(pts))

            # Point on surface at angle 45 deg: (sx/sqrt(2), 1/sqrt(2))
            px = sx / np.sqrt(2.0)
            py = 1.0 / np.sqrt(2.0)
            p_surf = orig + np.array([sc * px, sc * py, 0.0])
            g.add(Dot(p_surf, color=WHITE, radius=0.10))

            # Tangent vector t' = (sx, -1)
            t_vec = np.array([sx, -1.0, 0.0])
            t_unit = t_vec / np.linalg.norm(t_vec)
            g.add(Line(p_surf - t_unit * 1.1, p_surf + t_unit * 1.1, color=MINT, stroke_width=3.6))
            g.add(Text("tiếp tuyến t'", font=SANS, font_size=19, color=MINT).move_to(p_surf + t_unit * 1.35 + RIGHT * 0.2))

            # Wrong normal A*n = (sx, 1)
            if sx > 1.08:
                nw = np.array([sx, 1.0, 0.0])
                nw_u = nw / np.linalg.norm(nw)
                g.add(Arrow(p_surf, p_surf + nw_u * 1.35, color=CORAL, stroke_width=4.2, buff=0))
                g.add(Text("An (lệch!)", font=SANS, font_size=19, color=CORAL).move_to(p_surf + nw_u * 1.65))

            # Right normal (A^-1)^T n = (1/sx, 1)
            nr = np.array([1.0 / sx, 1.0, 0.0])
            nr_u = nr / np.linalg.norm(nr)
            g.add(Arrow(p_surf, p_surf + nr_u * 1.45, color=CYAN, stroke_width=4.8, buff=0))
            g.add(Text("(A⁻¹)ᵀn (⊥ t')", font=SANS, font_size=20, color=CYAN).move_to(p_surf + nr_u * 1.75 + LEFT * 0.3))
            return g

        dyn4 = always_redraw(build_act4)
        f4 = pill("A = diag(2,1,1): n' = (½, 1, 0) giữ đúng n'·t' = 0", color=PINK)
        self.play(FadeIn(dyn4), FadeIn(f4), run_time=0.8)
        self.play(sx_t.animate.set_value(2.0), run_time=18.0, rate_func=smooth)
        self.wait(15.8)
        dyn4.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~33.0s): GPU Shader takeaway
        # =====================================================================
        act_chip(self, "5 · Chốt lại: công thức chuẩn trong GPU Shader", GOLD, hold=1.2)
        c1 = RoundedRectangle(width=7.5, height=2.2, corner_radius=0.25, color=CYAN, fill_color="#09151f", fill_opacity=0.94, stroke_width=2.6).move_to([0, 1.15, 0])
        t1 = Text("gl_Position = P * V * M * vec4(pos, 1.0)", font=SANS, font_size=24, color=CYAN).move_to([0, 1.45, 0])
        t1b = Text("Co giãn → Quay → Tịnh tiến (từ phải sang trái)", font=SANS, font_size=20, color=WHITE).move_to([0, 0.72, 0])

        c2 = RoundedRectangle(width=7.5, height=2.0, corner_radius=0.25, color=PINK, fill_color="#09151f", fill_opacity=0.94, stroke_width=2.6).move_to([0, -1.65, 0])
        t2 = Text("normalMatrix = transpose(inverse(M₃ₓ₃))", font=SANS, font_size=24, color=PINK).move_to([0, -1.35, 0])
        t2b = Text("Giữ ánh sáng 3D chuẩn xác dù vật thể bị kéo giãn", font=SANS, font_size=20, color=WHITE).move_to([0, -2.05, 0])

        f5 = pill("Hiểu bản chất nhân ma trận = làm chủ đồ họa 3D", color=GOLD)
        self.play(FadeIn(c1), FadeIn(t1), FadeIn(t1b), run_time=1.0)
        self.wait(9.0)
        self.play(FadeIn(c2), FadeIn(t2), FadeIn(t2b), FadeIn(f5), run_time=1.0)
        self.wait(19.6)
