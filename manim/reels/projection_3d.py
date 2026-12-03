"""Reel projection-3d (Chương 07): hình chiếu là điểm gần nhất.
Mặt phẳng C(A), a₁ = (1; 0; 1), a₂ = (0; 1; 0); b = (0; 1; 2); hình chiếu p = (1; 1; 1), b − p = (−1; 0; 1).
Cảnh 3D vẽ bằng phép chiếu tự tính trong Scene 2D. Render:
manim -qh --fps 30 --disable_caching projection_3d.py Projection3D"""
from la_theme import *

A = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 0.0]])
a1, a2 = A[:, 0], A[:, 1]
Bv = np.array([0.0, 1.0, 2.0])
XH = np.linalg.solve(A.T @ A, A.T @ Bv)
PH = A @ XH
assert np.allclose(XH, [1, 1]) and np.allclose(PH, [1, 1, 1]) and np.allclose(A.T @ (Bv - PH), 0)
DMIN = np.linalg.norm(Bv - PH)
C0 = np.array([0.0, 1.4, 0.0])
U = 1.05
VIEW = {"az": np.radians(-40), "el": np.radians(22)}


def proj(v):
    x, y, z = np.asarray(v, float)
    th, el = VIEW["az"], VIEW["el"]
    x1 = np.cos(th) * x - np.sin(th) * y
    y1 = np.sin(th) * x + np.cos(th) * y
    return C0 + U * np.array([x1, z * np.cos(el) + y1 * np.sin(el), 0.0])


def nf(x, d=2):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


def smooth_rf(x):
    return smooth(x)


class Projection3D(Scene):
    def construct(self):
        Bt = Beats(self, "projection-3d")
        self.add(background())
        spin = Mobject()
        spin_on = {"r": 0.05}
        spin.add_updater(lambda m, dt: VIEW.__setitem__("az", VIEW["az"] + spin_on["r"] * dt))
        self.add(spin)
        ttl = title("Hình chiếu là điểm gần nhất", 48)

        def scene_bg():
            g = VGroup()
            for e, t in zip(np.eye(3), "xyz"):
                g.add(Line(proj(-2.6 * e), proj(2.6 * e), color=TXT, stroke_width=2, stroke_opacity=0.45))
                g.add(Text(t, font=FONT, font_size=26, color=TXT).move_to(proj(2.9 * e)))
            L = 2.0
            g.add(Polygon(*[proj(u * a1 + v * a2) for u, v in ((-L, -L), (L, -L), (L, L), (-L, L))],
                          stroke_width=1.5, stroke_color=MINT, stroke_opacity=0.6, fill_color=MINT,
                          fill_opacity=0.15))
            for k in np.linspace(-L, L, 9):
                g.add(Line(proj(k * a1 - L * a2), proj(k * a1 + L * a2), color=MINT, stroke_width=1,
                           stroke_opacity=0.3))
                g.add(Line(proj(-L * a1 + k * a2), proj(L * a1 + k * a2), color=MINT, stroke_width=1,
                           stroke_opacity=0.3))
            return g
        bgm = always_redraw(scene_bg)

        # ----- hook -----
        Bt.mark("hook")
        cap = caption("Điểm nào trên mặt phẳng gần b nhất?")
        bd = glow_dot(proj(Bv), ROSE)
        bd.add_updater(lambda m: m.move_to(proj(Bv)))
        bl = always_redraw(lambda: Text("b", font=FONT, font_size=30, color=ROSE).next_to(proj(Bv), UR, 0.08))
        self.play(FadeIn(ttl), FadeIn(cap), FadeIn(bgm), FadeIn(bd), FadeIn(bl), run_time=1.2)
        r0 = readout("mặt phẳng = không gian cột của A, a₁ = (1; 0; 1), a₂ = (0; 1; 0)", READ_Y, 24, MINT)
        self.play(FadeIn(r0), run_time=0.6)
        self.wait(5.0)

        # ----- p lang thang -----
        Bt.mark("wander")
        self.play(ReplacementTransform(cap, cap := caption("Cho p chạy trên mặt phẳng, đo đoạn b − p")), run_time=0.6)
        tt = ValueTracker(0.0)
        TW = 18.0

        def uv(t):
            return np.array([1 + 1.1 * np.cos(0.9 * t) * np.exp(-0.0 * t), 1 + 0.9 * np.sin(1.4 * t + 0.5)])
        pof = lambda: A @ uv(tt.get_value())  # noqa: E731
        pd = glow_dot(proj(pof()), ACC)
        pd.add_updater(lambda m: m.move_to(proj(pof())))
        seg = always_redraw(lambda: Line(proj(pof()), proj(Bv), color=ACC, stroke_width=4))
        ptr = always_redraw(lambda: VMobject().set_points_as_corners(
            [proj(A @ uv(s)) for s in np.linspace(max(0, tt.get_value() - 3), tt.get_value() + 1e-3, 30)]
        ).set_stroke(ACC, 2.5, 0.6))
        best = {"d": 9.0}

        def dtxt():
            d = np.linalg.norm(Bv - pof())
            best["d"] = min(best["d"], d)
            return f"|b − p| = {nf(d)}      nhỏ nhất đến giờ: {nf(best['d'])}"
        lv = live_text(dtxt, READ2_Y, 28, ACC)
        self.add(ptr, seg, pd, lv)
        self.play(tt.animate.set_value(TW), run_time=TW, rate_func=linear)
        assert min(np.linalg.norm(Bv - A @ uv(s)) for s in np.linspace(0, TW, 500)) >= DMIN - 1e-9

        # ----- tiến về điểm gần nhất -----
        Bt.mark("approach")
        self.play(ReplacementTransform(cap, cap := caption("Đoạn b − p ngắn nhất ở đâu?")), run_time=0.6)
        u0 = uv(TW)
        s2 = ValueTracker(0.0)
        drv = Mobject()
        drv.add_updater(lambda m: tt.set_value(TW))
        UV = {"f": lambda s: XH + (u0 - XH) * (1 - s) * np.array([np.cos(5 * s), 1.0])}
        pof2 = lambda: A @ UV["f"](s2.get_value())  # noqa: E731
        pd.clear_updaters()
        pd.add_updater(lambda m: m.move_to(proj(pof2())))
        seg.clear_updaters()
        self.remove(seg)
        seg = always_redraw(lambda: Line(proj(pof2()), proj(Bv), color=ACC, stroke_width=4))
        self.add(seg)
        ptr.clear_updaters()
        self.remove(ptr)
        lv.clear_updaters()
        self.remove(lv)
        lv = live_text(lambda: f"|b − p| = {nf(np.linalg.norm(Bv - pof2()))}", READ2_Y, 30, ACC)
        self.add(lv)
        self.play(s2.animate.set_value(1.0), run_time=8.0, rate_func=smooth_rf)
        lv.clear_updaters()
        self.play(flash(proj(PH), MINT), lv.animate.set_color(MINT), run_time=0.8)
        r1 = readout(f"p = (1; 1; 1), |b − p| = √2 ≈ {nf(DMIN)}", READ2_Y - 0.6, 28, MINT)
        self.play(FadeIn(r1), run_time=0.6)
        self.wait(5.0)

        # ----- góc vuông -----
        Bt.mark("right_angle")
        self.play(ReplacementTransform(cap, cap := caption("Ở đó, b − p vuông góc với mặt phẳng")), FadeOut(lv),
                  run_time=0.6)
        e = Bv - PH
        e_hat = e / np.linalg.norm(e)
        sq = 0.22

        def ra():
            u_hat = a2
            pts = [PH + sq * u_hat, PH + sq * u_hat + sq * e_hat, PH + sq * e_hat]
            w = (a1 / np.linalg.norm(a1))
            pts2 = [PH + sq * w, PH + sq * w + sq * e_hat, PH + sq * e_hat]
            return VGroup(VMobject().set_points_as_corners([proj(p) for p in pts]).set_stroke(TXT, 2.5),
                          VMobject().set_points_as_corners([proj(p) for p in pts2]).set_stroke(TXT, 2.5))
        ram = always_redraw(ra)
        self.play(FadeIn(ram), run_time=0.8)
        r2 = readout("a₁ · (b − p) = −1 + 1 = 0      a₂ · (b − p) = 0", READ2_Y, 28, TXT)
        self.play(FadeIn(r2), run_time=0.6)
        self.wait(7.0)

        # ----- nhìn dọc mặt phẳng -----
        Bt.mark("edge_view")
        self.play(ReplacementTransform(cap, cap := caption("Xoay camera nhìn dọc mặt phẳng: thấy rõ góc vuông")),
                  run_time=0.6)
        spin_on["r"] = 0.0
        az0, el0 = VIEW["az"], VIEW["el"]
        az1 = np.round(az0 / (2 * np.pi)) * 2 * np.pi
        cam = ValueTracker(0.0)
        cdrv = Mobject()
        cdrv.add_updater(lambda m: VIEW.update(az=az0 + (az1 - az0) * cam.get_value(),
                                               el=el0 * (1 - cam.get_value())))
        self.add(cdrv)
        self.play(cam.animate.set_value(1.0), run_time=6.0, rate_func=smooth_rf)
        self.wait(6.0)
        self.play(cam.animate.set_value(0.0), run_time=4.0, rate_func=smooth_rf)
        cdrv.clear_updaters()
        spin_on["r"] = 0.05
        self.play(FadeOut(r2), run_time=0.4)

        # ----- phương trình chuẩn -----
        Bt.mark("normal_eq")
        self.play(ReplacementTransform(cap, cap := caption("Vuông góc với mọi cột: Aᵀ(b − A x̂) = 0")), run_time=0.6)
        r3 = readout("AᵀA x̂ = Aᵀb:   [2 0; 0 1] x̂ = (2; 1)", READ2_Y, 28, TXT)
        r4 = readout("x̂ = (1; 1),   p = 1·a₁ + 1·a₂ = (1; 1; 1)", READ2_Y - 0.6, 28, MINT)
        assert np.allclose(A.T @ A, [[2, 0], [0, 1]]) and np.allclose(A.T @ Bv, [2, 1])
        self.play(FadeOut(r1), FadeIn(r3), run_time=0.6)
        self.play(FadeIn(r4), run_time=0.6)
        walk = ValueTracker(0.0)
        wp = lambda s: a1 * min(2 * s, 1) + a2 * max(0.0, 2 * s - 1)  # noqa: E731
        wd = glow_dot(proj([0, 0, 0]), MINT)
        wd.add_updater(lambda m: m.move_to(proj(wp(walk.get_value()))))
        wtr = always_redraw(lambda: VMobject().set_points_as_corners(
            [proj(wp(s)) for s in np.linspace(0, max(walk.get_value(), 1e-3), 30)]).set_stroke(MINT, 4, 0.9))
        self.add(wtr, wd)
        self.play(walk.animate.set_value(1.0), run_time=7.0, rate_func=linear)
        self.wait(5.0)
        wd.clear_updaters()
        wtr.clear_updaters()
        self.play(FadeOut(VGroup(wd, wtr, r3, r4, r0)), run_time=0.5)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        f1 = Text("p = A x̂ là điểm gần b nhất trong C(A)", font=FONT, font_size=32, color=TXT)
        f2 = Text("b − p ⊥ mọi cột:  AᵀA x̂ = Aᵀb", font=FONT, font_size=34, color=MINT)
        f3 = Text("|b − p| = khoảng cách từ b tới mặt phẳng", font=FONT, font_size=30, color=TXT)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.45), 7.6).move_to([0, -3.1, 0])
        box = SurroundingRectangle(card, buff=0.4, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.94)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeIn(box), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(f) for f in card], lag_ratio=0.6), run_time=2.4)
        self.wait(8.0)

        # ----- câu đố -----
        Bt.mark("puzzle")
        q = fit(Text("Cùng mặt phẳng đó, b = (2; 0; 0).\nHình chiếu p là điểm nào? Khoảng cách bằng bao nhiêu?",
                     font=FONT, font_size=30, color=TXT, line_spacing=1.25), 8.2).move_to([0, -3.0, 0])
        self.play(FadeOut(box), FadeOut(card), ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), FadeOut(ram), FadeOut(seg), FadeOut(pd), run_time=0.8)
        nb = glow_dot(proj([2, 0, 0]), ACC)
        nb.add_updater(lambda m: m.move_to(proj([2, 0, 0])))
        self.play(FadeIn(nb, scale=0.5), run_time=0.6)
        self.wait(14.0)
        Bt.save()
