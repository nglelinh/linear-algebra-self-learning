"""Reel: Ma trận xác định dương — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 10_04)
A_pd = np.array([[2.0, -1.0], [-1.0, 2.0]])
assert np.allclose(np.linalg.eigvalsh(A_pd), [1.0, 3.0])
# Completing the square: 2x^2 - 2xy + 2y^2 = 2(x - y/2)^2 + 1.5 y^2
for x, y in [(1, 2), (-1, 3), (2, -1)]:
    v = np.array([x, y], dtype=float)
    assert np.isclose(v @ A_pd @ v, 2 * (x - y / 2) ** 2 + 1.5 * y ** 2)

A_sad = np.array([[1.0, 2.0], [2.0, 1.0]])
assert np.allclose(np.linalg.eigvalsh(A_sad), [-1.0, 3.0])

A_psd = np.array([[1.0, 1.0], [1.0, 1.0]])
assert np.allclose(np.linalg.eigvalsh(A_psd), [0.0, 2.0])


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


def iso_proj(v, az=0.62, el=0.44, scale=1.15, origin=np.array([0.0, -0.75, 0.0])):
    ca, sa = np.cos(az), np.sin(az)
    ce, se = np.cos(el), np.sin(el)
    x = -sa * v[0] + ca * v[1]
    y = -se * ca * v[0] - se * sa * v[1] + ce * v[2]
    return origin + np.array([x * scale, y * scale, 0.0])


def make_wireframe(z_func, az, origin, scale=1.05, r=1.45, n=9, col_hi=MINT, col_lo=CORAL):
    g = VGroup()
    xs = np.linspace(-r, r, n)
    ys = np.linspace(-r, r, n)
    # U-lines
    for xv in xs:
        pts = [iso_proj(np.array([xv, yv, z_func(xv, yv)]), az=az, scale=scale, origin=origin) for yv in ys]
        zm = np.mean([z_func(xv, yv) for yv in ys])
        col = col_hi if zm >= 0 else col_lo
        g.add(VMobject().set_points_as_corners(pts).set_color(col).set_stroke(width=2.0, opacity=0.82))
    # V-lines
    for yv in ys:
        pts = [iso_proj(np.array([xv, yv, z_func(xv, yv)]), az=az, scale=scale, origin=origin) for xv in xs]
        zm = np.mean([z_func(xv, yv) for xv in xs])
        col = col_hi if zm >= 0 else col_lo
        g.add(VMobject().set_points_as_corners(pts).set_color(col).set_stroke(width=2.0, opacity=0.82))
    return g


class PositiveDefinite(Scene):
    def construct(self):
        self.camera.background_color = "#050b14"
        bg = make_starfield(55, seed=1004)
        self.add(bg)

        # ---- TITLE (0–4.5s) ----
        title = gradient_serif("Ma trận xác định dương", size=50, colors=[MINT, GOLD])
        sub = Text("xᵀAx > 0   ⇔   mọi trị riêng λᵢ > 0", font=SANS, font_size=26, color=CYAN)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.0)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.8)
        self.wait(2.2)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.6)

        # =====================================================================
        # ACT 1: CÁI BÁT 3D z = 2x² − 2xy + 2y² (4.6s – 41.0s)
        # =====================================================================
        c1 = act_chip(self, "1. Xác định dương: cái bát hướng lên", color=MINT, hold=1.0)

        az1 = ValueTracker(0.45)

        def z_bowl(x, y):
            return 0.22 * (2 * x * x - 2 * x * y + 2 * y * y) - 0.75

        bowl_dyn = always_redraw(lambda: VGroup(
            make_wireframe(z_bowl, az1.get_value(), origin=np.array([0, -1.15, 0]), scale=1.12, r=1.25, n=10, col_hi=MINT, col_lo=CYAN),
            Dot(iso_proj(np.array([0, 0, -0.75]), az=az1.get_value(), scale=1.12, origin=np.array([0, -1.15, 0])), color=GOLD, radius=0.12),
        ))
        top1 = Text("z = 2x² − 2xy + 2y²   (λ₁ = 1, λ₂ = 3 > 0)", font=SANS, font_size=22, color=GOLD).move_to([0, 2.65, 0])
        f1 = pill("Mọi hướng rời gốc đều leo dốc  ⇒  cực tiểu chặt!", color=MINT, y=-5.05, size=23)

        self.play(FadeIn(top1), FadeIn(f1), run_time=1.2)
        self.add(bowl_dyn)
        self.wait(3.0)
        self.play(az1.animate.set_value(0.45 + 3.2), run_time=24.0, rate_func=linear)
        self.wait(5.8)

        clear_except(self, bg)

        # =====================================================================
        # ACT 2: SO SÁNH 3 MẶT: BÁT — MÁNG — YÊN NGỰA (41.0s – 81.0s)
        # =====================================================================
        c2 = act_chip(self, "2. Bát, Máng và Yên ngựa theo dấu λ", color=GOLD, hold=1.0)

        az2 = ValueTracker(0.55)
        ctrs2 = [np.array([0.0, 1.55, 0]), np.array([-1.9, -1.75, 0]), np.array([1.9, -1.75, 0])]

        def make_trio_3d():
            az = az2.get_value()
            g = VGroup()
            # 1) Bowl: λ1=3, λ2=1
            g.add(make_wireframe(lambda x, y: 0.45 * (x * x + y * y) - 0.3, az, ctrs2[0], scale=0.82, r=1.15, n=7, col_hi=MINT, col_lo=MINT))
            # 2) Trough (PSD): (x+y)^2 / 2 => λ1=2, λ2=0
            g.add(make_wireframe(lambda x, y: 0.38 * (x + y) ** 2 - 0.35, az, ctrs2[1], scale=0.72, r=1.15, n=7, col_hi=CYAN, col_lo=CYAN))
            # 3) Saddle (Indefinite): 0.55*(x^2 - y^2) => λ1>0, λ2<0
            g.add(make_wireframe(lambda x, y: 0.52 * (x * x - y * y), az, ctrs2[2], scale=0.72, r=1.15, n=7, col_hi=GOLD, col_lo=CORAL))
            return g

        trio3d = always_redraw(make_trio_3d)
        l_bowl = Text("Xác định dương (λ₁, λ₂ > 0)", font=SANS, font_size=21, color=MINT).move_to([0, 0.25, 0])
        l_psd = Text("Nửa XĐ dương\nλ₁ > 0, λ₂ = 0", font=SANS, font_size=19, color=CYAN).move_to([-1.9, -3.45, 0])
        l_sad = Text("Không xác định\nλ₁ > 0 > λ₂", font=SANS, font_size=19, color=CORAL).move_to([1.9, -3.45, 0])
        f2 = pill("xᵀAx = λ₁y₁² + λ₂y₂²   (dấu trị riêng quyết định hết)", color=GOLD, y=-5.05, size=22)

        self.play(FadeIn(l_bowl), FadeIn(l_psd), FadeIn(l_sad), FadeIn(f2), run_time=1.4)
        self.add(trio3d)
        self.play(az2.animate.set_value(0.55 + 3.4), run_time=28.0, rate_func=linear)
        self.wait(8.2)

        clear_except(self, bg)

        # =====================================================================
        # ACT 3: KIỂM TRA NHANH 2×2 & BÙ BÌNH PHƯƠNG (81.0s – 117.5s)
        # =====================================================================
        c3 = act_chip(self, "3. Kiểm tra nhanh 2×2 & bù bình phương", color=CYAN, hold=1.0)

        # Left: 2x2 shortcut box; Right: Completing square energy bars
        b_top = RoundedRectangle(width=6.8, height=1.55, corner_radius=0.18, color=CYAN,
                                 fill_color="#09151f", fill_opacity=0.9, stroke_width=2.3).move_to([0, 1.85, 0])
        t_top1 = Text("Ma trận đối xứng 2×2 xác định dương  ⇔", font=SANS, font_size=22, color=WHITE).move_to([0, 2.20, 0])
        t_top2 = Text("a₁₁ > 0    VÀ    det A > 0", font=SANS, font_size=28, color=MINT).move_to([0, 1.52, 0])

        # Animated energy bars for 2(x - y/2)^2 + (3/2)y^2 as (x, y) moves around unit circle
        ang3 = ValueTracker(0.0)

        def make_bars():
            th = ang3.get_value()
            x, y = np.cos(th), np.sin(th)
            e1 = 2.0 * (x - 0.5 * y) ** 2
            e2 = 1.5 * y ** 2
            tot = e1 + e2
            g = VGroup()
            base_y = -2.85
            sc = 1.05
            # Bar 1, Bar 2, Total
            for idx, (val, col, nm, xpos) in enumerate([
                (e1, CYAN, "2(x−y/2)²", -2.1),
                (e2, PINK, "1.5 y²", 0.0),
                (tot, MINT, "Tổng q(x,y)", 2.1),
            ]):
                h = max(val * sc, 0.06)
                bar = Rectangle(width=1.3, height=h, color=col, fill_color=col, fill_opacity=0.65, stroke_width=2.2)
                bar.move_to([xpos, base_y + h / 2, 0])
                vtxt = Text(f"{val:.2f}", font=SANS, font_size=21, color=col).next_to(bar, UP, buff=0.12)
                ntxt = Text(nm, font=SANS, font_size=19, color=WHITE).move_to([xpos, base_y - 0.35, 0])
                g.add(bar, vtxt, ntxt)
            info = Text(f"(x, y) = ({x:+.2f}, {y:+.2f})  →  luôn ≥ 1.00 > 0!", font=SANS, font_size=21, color=GOLD).move_to([0, 0.45, 0])
            g.add(info)
            return g

        bars_dyn = always_redraw(make_bars)
        f3 = pill("2x² − 2xy + 2y² = 2(x − y/2)² + (3/2)y² > 0", color=CYAN, y=-5.05, size=22)

        self.play(FadeIn(b_top, t_top1, t_top2), FadeIn(f3), run_time=1.4)
        self.add(bars_dyn)
        self.wait(4.0)
        self.play(ang3.animate.set_value(2 * np.pi), run_time=21.0, rate_func=linear)
        self.wait(7.6)

        clear_except(self, bg)

        # =====================================================================
        # ACT 4: MA TRẬN GRAM AᵀA & DỊCH CHUYỂN RIDGE (117.5s – 155.5s)
        # =====================================================================
        c4 = act_chip(self, "4. Ma trận Gram AᵀA & dịch chuyển Ridge", color=LAVENDER, hold=1.0)

        # Lift a flat trough (λ2 = 0) upward into a strict bowl (λ2 = λ > 0)
        lift_tr = ValueTracker(0.0)
        az4 = ValueTracker(0.60)

        def make_gram_lift():
            lam = lift_tr.get_value()
            az = az4.get_value()
            wf = make_wireframe(
                lambda x, y: 0.20 * (x + y) ** 2 + 0.28 * lam * (x * x + y * y) - 0.75,
                az, origin=np.array([0, -1.20, 0]), scale=1.08, r=1.2, n=9,
                col_hi=MINT if lam > 0.25 else CYAN, col_lo=CYAN
            )
            st_txt = f"λ = {lam:.2f}  |  xᵀ(AᵀA + λI)x = ‖Ax‖² + λ‖x‖²"
            col = MINT if lam > 0.25 else GOLD
            bdg = Text(st_txt, font=SANS, font_size=21, color=col).move_to([0, 2.55, 0])
            tag = Text("Xác định dương chặt!" if lam > 0.25 else "Nửa XĐ dương (máng phẳng)", font=SANS, font_size=21, color=col).move_to([0, 1.98, 0])
            return VGroup(wf, bdg, tag)

        gram_dyn = always_redraw(make_gram_lift)
        f4 = pill("AᵀA luôn nửa XĐ dương; cộng λI kéo thành bát chặt!", color=LAVENDER, y=-5.05, size=21)

        self.play(FadeIn(f4), run_time=0.8)
        self.add(gram_dyn)
        self.wait(4.5)
        self.play(az4.animate.set_value(0.60 + 1.4), run_time=8.5, rate_func=linear)
        self.play(lift_tr.animate.set_value(0.9), az4.animate.set_value(0.60 + 2.8), run_time=12.0, rate_func=smooth)
        self.wait(9.8)

        clear_except(self, bg)

        # =====================================================================
        # ACT 5: TỐI ƯU HESSIAN & BẪY TƯ DUY (155.5s – 186s)
        # =====================================================================
        c5 = act_chip(self, "5. Hessian lồi chặt & bẫy phần tử dương", color=CORAL, hold=1.0)

        # Trap card: A = [[1, 2], [2, 1]] has all positive entries, yet indefinite!
        trap = RoundedRectangle(width=6.8, height=3.6, corner_radius=0.22, color=CORAL,
                                fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, 0.55, 0])
        tq1 = Text("Mọi phần tử đều dương có suy ra XĐ dương?", font=SANS, font_size=19, color=GOLD).move_to([0, 1.80, 0])
        tq2 = Text("A = [ 1   2 ;  2   1 ]", font=SANS, font_size=28, color=WHITE).move_to([0, 0.95, 0])
        tq3 = Text("aᵢⱼ > 0  nhưng  det A = 1 − 4 = −3 < 0", font=SANS, font_size=22, color=CORAL).move_to([0, 0.12, 0])
        tq4 = Text("Với x = (1, −1):   xᵀAx = −2 < 0  (Yên ngựa!)", font=SANS, font_size=19, color=PINK).move_to([0, -0.72, 0])

        ans5 = pill("Phải kiểm tra dấu TRỊ RIÊNG hoặc det A > 0!", color=MINT, y=-5.05, size=23)
        note5 = Text("Tối ưu hóa: Hessian H ≻ 0  ⇒  hàm lồi chặt, cực tiểu duy nhất", font=SANS, font_size=20, color=CYAN).move_to([0, -2.65, 0])

        self.play(FadeIn(trap, tq1, tq2), run_time=1.4)
        self.wait(7.5)
        self.play(FadeIn(tq3, shift=UP * 0.15), FadeIn(tq4, shift=UP * 0.15), run_time=1.4)
        self.play(FadeIn(note5), FadeIn(ans5), Indicate(tq3, color=GOLD), run_time=1.4)
        self.wait(16.0)
