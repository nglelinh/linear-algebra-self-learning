"""Reel: Phép quay trong R³ — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 12_02)
def Rx(th):
    c, s = np.cos(th), np.sin(th)
    return np.array([[1.0, 0.0, 0.0], [0.0, c, -s], [0.0, s, c]])

def Ry(th):
    c, s = np.cos(th), np.sin(th)
    return np.array([[c, 0.0, s], [0.0, 1.0, 0.0], [-s, 0.0, c]])

def Rz(th):
    c, s = np.cos(th), np.sin(th)
    return np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])

AB = Rx(np.pi / 2) @ Rz(np.pi / 2)
BA = Rz(np.pi / 2) @ Rx(np.pi / 2)
assert not np.allclose(AB, BA)
assert np.allclose(BA @ np.array([1.0, 0.0, 0.0]), [0.0, 1.0, 0.0])
assert np.allclose(AB @ np.array([1.0, 0.0, 0.0]), [0.0, 0.0, 1.0])

# Rodrigues: 120° around k = (1,1,1)/sqrt(3) gives permutation e1 -> e2 -> e3 -> e1 == BA!
k_diag = np.array([1.0, 1.0, 1.0]) / np.sqrt(3)
K_diag = np.array([[0, -k_diag[2], k_diag[1]], [k_diag[2], 0, -k_diag[0]], [-k_diag[1], k_diag[0], 0]])
th_120 = 2 * np.pi / 3
R_rod = np.eye(3) + np.sin(th_120) * K_diag + (1 - np.cos(th_120)) * (K_diag @ K_diag)
assert np.allclose(R_rod, BA)
assert np.isclose(np.trace(R_rod), 0.0)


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


def iso_proj(v, az=0.62, el=0.38, scale=1.05, origin=np.array([0.0, 0.0, 0.0])):
    ca, sa = np.cos(az), np.sin(az)
    ce, se = np.cos(el), np.sin(el)
    x = -sa * v[0] + ca * v[1]
    y = -se * ca * v[0] - se * sa * v[1] + ce * v[2]
    return origin + np.array([x * scale, y * scale, 0.0])


def draw_cube(R_mat, origin, scale=0.85, col_edge=CYAN):
    # Asymmetric book/box [-1,1] x [-0.7,0.7] x [-0.35,0.35] so orientation is crystal clear!
    dx, dy, dz = 1.0, 0.72, 0.36
    verts = np.array([
        [-dx, -dy, -dz], [dx, -dy, -dz], [dx, dy, -dz], [-dx, dy, -dz],
        [-dx, -dy, dz], [dx, -dy, dz], [dx, dy, dz], [-dx, dy, dz],
    ])
    tverts = (R_mat @ verts.T).T
    p2d = [iso_proj(v, scale=scale, origin=origin) for v in tverts]
    edges = [(0,1),(1,2),(2,3),(3,0), (4,5),(5,6),(6,7),(7,4), (0,4),(1,5),(2,6),(3,7)]
    g = VGroup()
    # Colored top face (4,5,6,7)
    top_poly = Polygon(p2d[4], p2d[5], p2d[6], p2d[7], color=col_edge, fill_color=col_edge, fill_opacity=0.28, stroke_width=0)
    g.add(top_poly)
    for i, j in edges:
        g.add(Line(p2d[i], p2d[j], color=col_edge, stroke_width=2.6))
    # Colored spine edge (0-3-7-4 -> front marker at +x face: 1,2,6,5)
    front_poly = Polygon(p2d[1], p2d[2], p2d[6], p2d[5], color=GOLD, fill_color=GOLD, fill_opacity=0.55, stroke_width=2.0)
    g.add(front_poly)
    return g


class RotationsInR3(Scene):
    def construct(self):
        self.camera.background_color = "#050b14"
        bg = make_starfield(55, seed=1202)
        self.add(bg)

        # ---- TITLE (0–4.5s) ----
        title = gradient_serif("Phép quay trong ℝ³", size=58, colors=[CYAN, GOLD])
        sub = Text("Nhóm SO(3), Rodrigues & không giao hoán", font=SANS, font_size=26, color=TEAL)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.0)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.8)
        self.wait(2.2)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.6)

        # =====================================================================
        # ACT 1: HAI CUỐN SÁCH KHÔNG GIAO HOÁN RxRz ≠ RzRx (4.6s – 43.0s)
        # =====================================================================
        c1 = act_chip(self, "1. Phép quay 3D KHÔNG giao hoán!", color=CORAL, hold=1.0)

        p_tr = ValueTracker(0.0)  # 0->1 first rotation, 1->2 second rotation

        def make_books():
            s = p_tr.get_value()
            # Left book: Rz(90°) first, then Rx(90°) -> AB = Rx @ Rz
            if s <= 1.0:
                RL = Rz(s * np.pi / 2)
                RR = Rx(s * np.pi / 2)
                st_t = "Bước 1: Trái quay Z 90°  |  Phải quay X 90°"
            else:
                u = s - 1.0
                RL = Rx(u * np.pi / 2) @ Rz(np.pi / 2)
                RR = Rz(u * np.pi / 2) @ Rx(np.pi / 2)
                st_t = "Bước 2: Đổi thứ tự → Hai tư thế KHÁC HẲN!" if u > 0.7 else "Bước 2: Trái quay X 90°  |  Phải quay Z 90°"

            g = VGroup()
            g.add(draw_cube(RL, origin=np.array([-1.85, -0.35, 0]), scale=1.05, col_edge=CYAN))
            g.add(draw_cube(RR, origin=np.array([1.85, -0.35, 0]), scale=1.05, col_edge=PINK))
            g.add(Text(st_t, font=SANS, font_size=21, color=GOLD).move_to([0, 2.35, 0]))
            return g

        books_dyn = always_redraw(make_books)
        lbl_l = Text("R_x(90°) · R_z(90°)", font=SANS, font_size=21, color=CYAN).move_to([-1.85, -2.55, 0])
        lbl_r = Text("R_z(90°) · R_x(90°)", font=SANS, font_size=21, color=PINK).move_to([1.85, -2.55, 0])
        f1 = pill("SO(3): RᵀR = I và det R = +1  (nhưng AB ≠ BA!)", color=CORAL, y=-5.05, size=22)

        self.play(FadeIn(lbl_l, lbl_r, f1), run_time=1.0)
        self.add(books_dyn)
        self.wait(4.0)
        self.play(p_tr.animate.set_value(1.0), run_time=9.5, rate_func=smooth)
        self.wait(3.5)
        self.play(p_tr.animate.set_value(2.0), run_time=9.5, rate_func=smooth)
        self.wait(8.5)

        clear_except(self, bg)

        # =====================================================================
        # ACT 2: QUY TẮC BÀN TAY PHẢI & BA MA TRẬN Rx, Ry, Rz (43.0s – 80.5s)
        # =====================================================================
        c2 = act_chip(self, "2. Ma trận quay quanh các trục tọa độ", color=CYAN, hold=1.0)

        mats3 = [
            ("R_x(θ)", "1    0      0\n0  cosθ  −sinθ\n0  sinθ   cosθ", CYAN, 1.85),
            ("R_y(θ)", " cosθ   0  sinθ\n  0     1   0\n−sinθ   0  cosθ", GOLD, -0.15),
            ("R_z(θ)", "cosθ  −sinθ  0\nsinθ   cosθ  0\n 0      0    1", MINT, -2.15),
        ]
        m_grp = VGroup()
        for nm, txt, col, y in mats3:
            b = RoundedRectangle(width=6.6, height=1.65, corner_radius=0.18, color=col, fill_color="#09151f", fill_opacity=0.9, stroke_width=2.2).move_to([0, y, 0])
            tn = Text(nm, font=SANS, font_size=26, color=col).move_to([-2.2, y, 0])
            tm = Text(txt, font=SANS, font_size=20, color=WHITE).move_to([1.05, y, 0])
            m_grp.add(VGroup(b, tn, tm))

        f2 = pill("Chu trình x → y → z → x  (chú ý +sinθ góc trên phải của R_y)", color=CYAN, y=-5.05, size=20)

        self.play(FadeIn(f2), run_time=0.8)
        for mg in m_grp:
            self.play(FadeIn(mg, shift=RIGHT * 0.2), run_time=1.5)
            self.wait(8.5)
        self.wait(5.0)

        clear_except(self, bg)

        # =====================================================================
        # ACT 3: CÔNG THỨC RODRIGUES QUAY 120° QUANH (1,1,1)/√3 (80.5s – 119.5s)
        # =====================================================================
        c3 = act_chip(self, "3. Rodrigues: quay θ quanh trục bất kỳ k", color=GOLD, hold=1.0)

        th3 = ValueTracker(0.0)

        def make_rod():
            th = th3.get_value()
            R_t = np.eye(3) + np.sin(th) * K_diag + (1 - np.cos(th)) * (K_diag @ K_diag)
            g = VGroup()
            O = iso_proj(np.zeros(3), origin=np.array([0, -0.45, 0]))
            # Axis k = (1,1,1)/sqrt(3)
            pk_p = iso_proj(1.75 * k_diag, origin=np.array([0, -0.45, 0]))
            pk_m = iso_proj(-1.35 * k_diag, origin=np.array([0, -0.45, 0]))
            g.add(DashedLine(pk_m, pk_p, color=GOLD, stroke_width=3.2))
            g.add(Text("k = (1,1,1)/√3", font=SANS, font_size=21, color=GOLD).next_to(pk_p, UP, buff=0.1))

            # Rotating triad e1, e2, e3
            for vec, col, nm in [
                (np.array([1.25, 0, 0]), CYAN, "e₁"),
                (np.array([0, 1.25, 0]), MINT, "e₂"),
                (np.array([0, 0, 1.25]), PINK, "e₃"),
            ]:
                rv = R_t @ vec
                pt = iso_proj(rv, origin=np.array([0, -0.45, 0]))
                g.add(Arrow(O, pt, buff=0, color=col, stroke_width=4.6))
                g.add(Text(nm, font=SANS, font_size=21, color=col).next_to(pt, UR * 0.5, buff=0.08))

            deg = np.rad2deg(th)
            g.add(Text(f"Góc quay θ = {deg:.0f}°", font=SANS, font_size=24, color=CYAN).move_to([0, 2.55, 0]))
            return g

        rod_dyn = always_redraw(make_rod)
        f3 = pill("R = I + sinθ K + (1 − cosθ) K²   (K v = k × v)", color=GOLD, y=-5.05, size=22)

        self.play(FadeIn(f3), run_time=0.8)
        self.add(rod_dyn)
        self.wait(4.5)
        self.play(th3.animate.set_value(2 * np.pi / 3), run_time=12.0, rate_func=smooth)
        self.wait(5.0)
        self.play(th3.animate.set_value(2 * np.pi), run_time=10.0, rate_func=smooth)
        self.wait(4.5)

        clear_except(self, bg)

        # =====================================================================
        # ACT 4: ĐỊNH LÝ EULER — ĐỌC NGƯỢC TRỤC & GÓC TỪ R (119.5s – 155.5s)
        # =====================================================================
        c4 = act_chip(self, "4. Định lý Euler: đọc lại trục k và góc θ", color=MINT, hold=1.0)

        box4 = RoundedRectangle(width=6.8, height=4.4, corner_radius=0.22, color=MINT,
                                fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, 0.15, 0])
        t4_1 = Text("Mọi ghép quay trong SO(3) = ĐÚNG 1 phép quay!", font=SANS, font_size=21, color=GOLD).move_to([0, 1.85, 0])
        t4_2 = Text("1. Trục quay k:  vector riêng ứng với λ = 1  (Rk = k)", font=SANS, font_size=20, color=CYAN).move_to([0, 0.95, 0])
        t4_3 = Text("2. Góc quay θ:   tr R = 1 + 2 cosθ", font=SANS, font_size=22, color=MINT).move_to([0, 0.10, 0])
        t4_4 = Text("Ví dụ:  tr R = 0  ⇒  cosθ = −½  ⇒  θ = 120°!", font=SANS, font_size=21, color=WHITE).move_to([0, -0.75, 0])
        t4_5 = Text("Hai trị riêng còn lại:  e^{±iθ}  (quay mặt phẳng ⊥ k)", font=SANS, font_size=19, color=LAVENDER).move_to([0, -1.52, 0])

        f4 = pill("Kiểm tra nhanh SO(3): RᵀR = I, det R = 1, tr R = 1 + 2cosθ", color=MINT, y=-5.05, size=20)

        self.play(FadeIn(box4, t4_1), FadeIn(f4), run_time=1.4)
        self.wait(6.5)
        self.play(FadeIn(t4_2, shift=UP * 0.15), run_time=1.4)
        self.wait(7.5)
        self.play(FadeIn(t4_3, shift=UP * 0.15), FadeIn(t4_4, shift=UP * 0.15), run_time=1.6)
        self.wait(8.5)
        self.play(FadeIn(t4_5), run_time=1.2)
        self.wait(6.0)

        clear_except(self, bg)

        # =====================================================================
        # ACT 5: GÓC EULER, KHÓA GIMBAL & QUATERNION (155.5s – 184s)
        # =====================================================================
        c5 = act_chip(self, "5. Khóa Gimbal & sức mạnh của Quaternion", color=LAVENDER, hold=1.0)

        # Gimbal rings diagram -> Quaternion formula
        r_outer = Circle(radius=1.75, color=CYAN, stroke_width=3.5).move_to([0, 0.55, 0])
        r_mid = Ellipse(width=3.0, height=1.2, color=GOLD, stroke_width=3.5).move_to([0, 0.55, 0])
        r_in = Ellipse(width=2.9, height=0.35, color=CORAL, stroke_width=3.8).move_to([0, 0.55, 0])
        g_lbl = Text("Khi pitch θ = ±90°: hai trục trùng nhau → KHÓA GIMBAL!", font=SANS, font_size=20, color=CORAL).move_to([0, -1.65, 0])

        q_card = pill("Quaternion đơn vị: q = (cos θ/2,  sin θ/2 · k)  (không bao giờ khóa!)", color=MINT, y=-3.25, size=20)
        f5 = pill("Đồ họa 3D & tàu Apollo dùng Quaternion, rồi đổi sang Rodrigues", color=LAVENDER, y=-5.05, size=20)

        self.play(Create(r_outer), Create(r_mid), Create(r_in), FadeIn(f5), run_time=1.8)
        self.wait(5.5)
        self.play(FadeIn(g_lbl), Indicate(r_in, color=GOLD), run_time=1.4)
        self.wait(6.5)
        self.play(FadeIn(q_card, shift=UP * 0.2), run_time=1.2)
        self.wait(9.8)
