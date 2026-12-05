"""Reel dot-product-shadow (Chương 01, bài 01-02): tích vô hướng là cái bóng.
Render: manim -qh --fps 30 --disable_caching dot_product_shadow.py DotProductShadow"""
from la_theme import *

PL = Plane2D(C=(0, 3.0, 0), U=0.8, R=3.2)
P = PL.P
GY, GH, GX = -0.55, 0.65, 3.5      # đồ thị nhỏ: tâm y, nửa chiều cao, nửa chiều rộng
assert abs(np.dot([3, 0], [2, 2]) - 6) < 1e-12 and abs(np.dot([2, 1], [1, 2]) - 4) < 1e-12


def vn(x, d=2):
    s = f"{x:.{d}f}"
    if float(s) == 0:
        s = s.lstrip("-")
    return s.replace(".", ",").replace("-", "−")


class DotProductShadow(Scene):
    def construct(self):
        Bt = Beats(self, "dot-product-shadow")
        self.add(background())
        ttl = title("Tích vô hướng là cái bóng", 50)
        g0 = PL.static_grid(opacity=0.14)
        T = {k: ValueTracker(v) for k, v in dict(aang=0.0, alen=3.0, bang=45.0, blen=2 * np.sqrt(2), clock=0.0).items()}
        a = lambda: T["alen"].get_value() * np.array([np.cos(np.deg2rad(T["aang"].get_value())),  # noqa: E731
                                                      np.sin(np.deg2rad(T["aang"].get_value()))])
        b = lambda: T["blen"].get_value() * np.array([np.cos(np.deg2rad(T["bang"].get_value())),  # noqa: E731
                                                      np.sin(np.deg2rad(T["bang"].get_value()))])
        dot = lambda: float(np.dot(a(), b()))  # noqa: E731
        proj = lambda: dot() / np.dot(a(), a()) * a()  # noqa: E731
        theta = lambda: (T["bang"].get_value() - T["aang"].get_value())  # noqa: E731
        uhat = lambda: a() / np.linalg.norm(a())  # noqa: E731
        nhat = lambda: np.array([-uhat()[1], uhat()[0]])  # noqa: E731

        a_line = always_redraw(lambda: Line(P(-3.15 * uhat()), P(3.15 * uhat()), stroke_width=2, color=ACC,
                                            stroke_opacity=0.35))
        a_ar = always_redraw(lambda: arrow(P(0, 0), P(a()), ACC))
        b_ar = always_redraw(lambda: arrow(P(0, 0), P(b()), SOFT))
        drop = always_redraw(lambda: DashedLine(P(b()), P(proj()), stroke_width=2, color=TXT, dash_length=0.08)
                             .set_opacity(0.6 if np.linalg.norm(b() - proj()) > 0.05 else 0))
        shadow = always_redraw(lambda: Line(P(0, 0), P(proj()) + 1e-4 * RIGHT, stroke_width=12,
                                            color=MINT if dot() >= -1e-9 else WARN).set_opacity(0.9))
        la = Text("a", font=FONT, font_size=30, color=ACC)
        la.add_updater(lambda m: m.move_to(P(a()) + 0.3 * DOWN + 0.25 * RIGHT))
        lb = Text("b", font=FONT, font_size=30, color=SOFT)
        lb.add_updater(lambda m: m.move_to(P(b() * 1.13 + 0.12 * b() / np.linalg.norm(b()))))

        # tia sáng vuông góc với a + "hạt sáng" rơi theo tia
        nray = 9
        rays = VGroup(*[Line(ORIGIN, RIGHT, stroke_width=1.5, color="#fffeb0") for _ in range(nray)])
        photons = VGroup(*[Dot(radius=0.035, color="#fffeb0") for _ in range(nray * 3)])

        def ray_upd(m):
            for k, ln in enumerate(m):
                x = -3.0 + 6.0 * k / (nray - 1)
                p0 = x * uhat() + 3.1 * nhat()
                p1 = x * uhat()
                ln.put_start_and_end_on(P(p0), P(p1))
                ln.set_stroke(opacity=0.16 * m.op)
        rays.op = 0.0
        rays.add_updater(ray_upd)

        def ph_upd(m):
            t = T["clock"].get_value()
            for j, d in enumerate(m):
                k, r = j % nray, j // nray
                x = -3.0 + 6.0 * k / (nray - 1)
                h = 3.1 * (1 - ((t * 0.55 + r / 3 + 0.13 * k) % 1.0))
                d.move_to(P(x * uhat() + h * nhat()))
                d.set_opacity(0.7 * m.op * min(1, h / 0.4))
        photons.op = 0.0
        photons.add_updater(ph_upd)
        T["clock"].add_updater(lambda m, dt: m.increment_value(dt))
        self.add(T["clock"])

        # ----- hook -----
        Bt.mark("hook")
        cap = caption("a · b là một con số. Nó đo cái gì?")
        self.play(FadeIn(g0), FadeIn(ttl), FadeIn(cap), FadeIn(a_line), run_time=1.0)
        self.play(GrowArrow(a_ar), GrowArrow(b_ar), FadeIn(la), FadeIn(lb), run_time=1.2)
        r1 = readout("a = (3; 0)   b = (2; 2)")
        r2 = readout("a · b = 3·2 + 0·2 = 6", READ2_Y, 30, TXT)
        self.play(FadeIn(r1), FadeIn(r2), run_time=0.8)
        self.wait(4.5)

        # ----- chiếu đèn -----
        Bt.mark("light")
        self.add(rays, photons)
        fade = ValueTracker(0.0)
        fade.add_updater(lambda m: (setattr(rays, "op", m.get_value()), setattr(photons, "op", m.get_value())))
        self.add(fade)
        self.play(ReplacementTransform(cap, cap := caption("Đèn chiếu vuông góc với a: b in bóng lên a")),
                  fade.animate.set_value(1.0), run_time=1.5)
        self.add(drop)
        self.play(Create(shadow), run_time=1.5)
        r3 = readout("bóng của b = 2", READ_Y, 34, MINT)
        r4 = readout("|a| × bóng = 3 × 2 = 6   =  a · b", READ2_Y, 30, TXT)
        self.play(ReplacementTransform(r1, r3), ReplacementTransform(r2, r4), run_time=0.8)
        self.wait(5.5)

        # ----- quay b + đồ thị -----
        Bt.mark("rotate")
        axis = Line([-GX, GY, 0], [GX, GY, 0], stroke_width=1.5, color=TXT, stroke_opacity=0.5)
        yax = Line([-GX, GY - GH, 0], [-GX, GY + GH, 0], stroke_width=1.5, color=TXT, stroke_opacity=0.5)
        k0 = 3 * 2 * np.sqrt(2)
        cosc = VMobject().set_points_as_corners([[-GX + 2 * GX * th / 180, GY + GH * np.cos(np.deg2rad(th)), 0]
                                                 for th in np.linspace(0, 180, 121)]).set_stroke(SOFT, 2, 0.35)
        g_lab = VGroup(Text("0°", font=FONT, font_size=20, color=TXT).move_to([-GX, GY - GH - 0.2, 0]),
                       Text("90°", font=FONT, font_size=20, color=TXT).move_to([0, GY - GH - 0.2, 0]),
                       Text("180°", font=FONT, font_size=20, color=TXT).move_to([GX, GY - GH - 0.2, 0]),
                       Text("a·b", font=FONT, font_size=22, color=TXT).move_to([-GX + 0.35, GY + GH + 0.15, 0]))
        gdot = always_redraw(lambda: glow_dot([-GX + 2 * GX * np.clip(theta(), 0, 180) / 180,
                                               GY + GH * dot() / k0, 0], MINT if dot() >= 0 else WARN))
        live = live_text(lambda: f"θ = {theta():.0f}°    bóng = {vn(dot() / np.linalg.norm(a()))}    "
                                 f"a · b = {vn(dot())}", READ_Y, 32, ACC)
        self.play(ReplacementTransform(cap, cap := caption("Quay b: bóng ngắn dần, về 0, rồi đổi chiều")),
                  FadeOut(r3), FadeOut(r4), FadeIn(VGroup(axis, yax, cosc, g_lab)), FadeIn(live), run_time=1.0)
        self.add(gdot)
        r90 = readout("θ = 90°:  a · b = 0  ⇔  a ⊥ b", READ2_Y, 30, MINT)
        self.play(T["bang"].animate.set_value(90.0), run_time=9.0, rate_func=smooth_rf)
        self.play(flash(P(0, 0), MINT), FadeIn(r90), run_time=0.9)
        self.wait(1.5)
        Bt.mark("obtuse")
        r_neg = readout("θ > 90°: bóng ngược chiều a, a · b < 0", READ2_Y, 30, WARN)
        self.play(T["bang"].animate.set_value(150.0), ReplacementTransform(r90, r_neg), run_time=8.0,
                  rate_func=smooth_rf)
        self.play(T["bang"].animate.set_value(180.0), run_time=3.5, rate_func=smooth_rf)
        self.wait(1.0)
        self.play(T["bang"].animate.set_value(60.0), FadeOut(r_neg), run_time=7.0, rate_func=smooth_rf)

        # ----- đổi độ dài b -----
        Bt.mark("length")
        k60 = 3 * np.cos(np.deg2rad(60))
        r5 = readout("θ = 60° giữ nguyên: bóng tỉ lệ với |b|", READ2_Y, 30, TXT)
        self.play(ReplacementTransform(cap, cap := caption("Giữ góc, kéo dài b: bóng và a · b dài theo")),
                  FadeIn(r5), run_time=0.6)
        self.play(T["blen"].animate.set_value(3.4), run_time=4.0, rate_func=smooth_rf)
        self.play(T["blen"].animate.set_value(1.2), run_time=4.5, rate_func=smooth_rf)
        assert abs(1.2 * k60 * 1.0 - 1.8) < 1e-9
        self.wait(2.0)

        # ----- nghiêng a: so với công thức toạ độ -----
        Bt.mark("tilt")
        self.play(FadeOut(VGroup(axis, yax, cosc, g_lab, gdot, r5)), run_time=0.6)
        gdot.clear_updaters()
        self.remove(gdot)
        self.play(T["bang"].animate.set_value(np.rad2deg(np.arctan2(2, 1))), T["blen"].animate.set_value(np.sqrt(5)),
                  run_time=2.5, rate_func=smooth_rf)
        live.clear_updaters()
        live2 = live_text(lambda: f"a = ({vn(a()[0], 1)}; {vn(a()[1], 1)})   b = (1; 2)   "
                                  f"a₁b₁ + a₂b₂ = {vn(dot())}", READ_Y, 30, ACC)
        live3 = live_text(lambda: f"|a| × bóng = {vn(np.linalg.norm(a()))} × {vn(dot() / np.linalg.norm(a()))}"
                                  f" = {vn(dot())}", READ2_Y, 30, MINT)
        self.play(ReplacementTransform(cap, cap := caption("Nghiêng a: hai cách tính vẫn luôn bằng nhau")),
                  FadeOut(live), FadeIn(live2), FadeIn(live3), run_time=0.8)
        self.play(T["aang"].animate.set_value(np.rad2deg(np.arctan2(1, 2))), T["alen"].animate.set_value(np.sqrt(5)),
                  run_time=7.0, rate_func=smooth_rf)
        assert np.allclose(a(), [2, 1]) and np.allclose(b(), [1, 2]) and abs(dot() - 4) < 1e-9
        self.play(flash(P(proj()), MINT), run_time=0.8)
        self.wait(1.0)
        self.play(T["aang"].animate.set_value(-20.0), run_time=5.0, rate_func=smooth_rf)
        self.play(T["aang"].animate.set_value(np.rad2deg(np.arctan2(1, 2))), run_time=3.0, rate_func=smooth_rf)
        self.wait(1.5)

        # ----- công thức -----
        Bt.mark("formulas")
        for m in [live2, live3]:
            m.clear_updaters()
        f1 = Text("a · b = a₁b₁ + a₂b₂", font=FONT, font_size=40, color=TXT)
        f2 = Text("a · b = |a| · |b| · cos θ", font=FONT, font_size=40, color=TXT)
        f3 = Text("a · b = 0  ⇔  a ⊥ b", font=FONT, font_size=40, color=MINT)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.5), 7.4).move_to([0, 2.0, 0])
        box = SurroundingRectangle(card, buff=0.45, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.92)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeOut(live2), FadeOut(live3),
                  fade.animate.set_value(0.25), FadeIn(box), run_time=0.8)
        self.play(LaggedStart(FadeIn(f1), FadeIn(f2), FadeIn(f3), lag_ratio=0.6), run_time=2.4)
        self.wait(5.0)

        # ================= PHẦN MỞ RỘNG (≥ 3 phút) =================
        # ----- góc giữa hai vectơ -----
        Bt.mark("angle")
        self.play(ReplacementTransform(cap, cap := caption("Từ tích vô hướng ra góc: a = (2; 1), b = (1; 2)")),
                  FadeOut(VGroup(box, card)), fade.animate.set_value(0.0), run_time=0.8)
        arc = always_redraw(lambda: Arc(radius=1.0 * PL.U, start_angle=np.deg2rad(T["aang"].get_value()),
                                        angle=np.deg2rad(theta()), arc_center=P(0, 0), color=ROSE, stroke_width=4))
        self.play(Create(arc), run_time=0.8)
        ra1 = readout("|a| = |b| = √5,   a · b = 2·1 + 1·2 = 4", READ_Y, 28, TXT)
        self.play(FadeIn(ra1), run_time=0.4)
        self.wait(2.0)
        ra2 = readout("cos θ = a · b / (|a|·|b|) = 4 / 5 = 0,8   ⇒   θ ≈ 36,9°", READ2_Y, 27, ROSE)
        self.play(FadeIn(ra2), run_time=0.4)
        self.wait(2.5)
        assert abs(np.degrees(np.arccos(0.8)) - 36.87) < 0.01
        ra3 = readout("không cần thước đo góc: chỉ nhân và cộng", READ2_Y - 0.6, 26, MINT)
        self.play(FadeIn(ra3), run_time=0.4)
        self.wait(2.5)
        self.play(FadeOut(VGroup(ra1, ra2, ra3)), run_time=0.5)

        # ----- vectơ chiếu và phần vuông góc -----
        Bt.mark("projvec")
        self.play(ReplacementTransform(cap, cap := caption("Bóng thành vectơ: p = (a · b / a · a)·a")), FadeOut(arc),
                  run_time=0.6)
        arc.clear_updaters()
        rem = always_redraw(lambda: arrow(P(proj()), P(b()), ROSE, 5, 0.14))
        rp1 = readout("p = (4/5)·(2; 1) = (1,6; 0,8)", READ_Y, 28, MINT)
        self.play(FadeIn(rp1), flash(P(proj()), MINT), run_time=0.6)
        self.wait(2.0)
        self.play(FadeIn(rem), run_time=0.6)
        rp2 = readout("phần còn lại b − p = (−0,6; 1,2):  a · (b − p) = −1,2 + 1,2 = 0", READ2_Y, 25, ROSE)
        self.play(FadeIn(rp2), run_time=0.4)
        self.wait(2.5)
        rp3 = readout("b = p + (b − p): một phần dọc a, một phần vuông góc a", READ2_Y - 0.6, 26, TXT)
        self.play(FadeIn(rp3), run_time=0.4)
        self.wait(2.5)
        self.play(FadeOut(VGroup(rp1, rp2, rp3)), run_time=0.5)

        # ----- bất đẳng thức Cauchy–Schwarz -----
        Bt.mark("cauchy")
        self.play(ReplacementTransform(cap, cap := caption("Quay b một vòng: a · b không bao giờ vượt |a|·|b| = 5")),
                  FadeOut(rem), run_time=0.6)
        rem.clear_updaters()
        BY, BW = -0.9, 3.4
        bax = VGroup(Line([-BW, BY, 0], [BW, BY, 0], color=TXT, stroke_width=1.5, stroke_opacity=0.5),
                     Text("−5", font=FONT, font_size=20, color=WARN).move_to([-BW, BY - 0.3, 0]),
                     Text("0", font=FONT, font_size=20, color=TXT).move_to([0, BY - 0.3, 0]),
                     Text("5", font=FONT, font_size=20, color=MINT).move_to([BW, BY - 0.3, 0]))
        bar = always_redraw(lambda: Rectangle(width=max(abs(dot()) / 5 * BW, 0.01), height=0.3, stroke_width=0,
                                              fill_color=MINT if dot() >= 0 else WARN, fill_opacity=0.8)
                            .move_to([dot() / 10 * BW, BY, 0]))
        lc = live_text(lambda: f"θ = {theta() % 360:.0f}°:   a · b = {vn(dot())},   cos θ = {vn(dot() / 5)}", READ_Y, 28, ACC)
        self.play(FadeIn(bax), FadeIn(bar), FadeIn(lc), run_time=0.6)
        b0ang = T["bang"].get_value()
        self.play(T["bang"].animate.set_value(b0ang + 360.0), run_time=9.0, rate_func=linear)
        rc1 = readout("|a · b| ≤ |a|·|b|: bằng nhau chỉ khi b cùng phương với a", READ2_Y, 26, MINT)
        self.play(FadeIn(rc1), run_time=0.4)
        self.wait(2.5)
        T["bang"].set_value(b0ang)
        bar.clear_updaters()
        lc.clear_updaters()
        self.play(FadeOut(VGroup(bax, bar, lc, rc1)), run_time=0.5)

        # ----- đường mức a · x = c -----
        Bt.mark("levels")
        self.play(ReplacementTransform(cap, cap := caption("Mọi x có cùng a · x = c nằm trên một đường vuông góc với a")),
                  FadeOut(VGroup(b_ar, lb, shadow, drop)), run_time=0.6)
        av = np.array([2.0, 1.0])
        nv = np.array([-1.0, 2.0]) / 5 ** 0.5
        lvl = VGroup()
        for c in range(-4, 5):
            base = c * av / 5
            col = MINT if c > 0 else (WARN if c < 0 else TXT)
            lvl.add(Line(P(base - 2.4 * nv), P(base + 2.4 * nv), color=col, stroke_width=2, stroke_opacity=0.45))
        self.play(LaggedStart(*[Create(m) for m in lvl], lag_ratio=0.1), run_time=1.5)
        cv = ValueTracker(-4.0)
        hl = always_redraw(lambda: Line(P(cv.get_value() * av / 5 - 2.4 * nv), P(cv.get_value() * av / 5 + 2.4 * nv),
                                        color=ACC, stroke_width=5))
        ld = always_redraw(lambda: glow_dot(P(cv.get_value() * av / 5 + 1.2 * np.sin(2 * cv.get_value()) * nv), ACC))
        ll = live_text(lambda: f"a · x = {vn(cv.get_value(), 1)}:  đường cách gốc {vn(cv.get_value() / 5 ** 0.5)} theo hướng a",
                       READ_Y, 26, ACC)
        self.play(FadeIn(hl), FadeIn(ld), FadeIn(ll), run_time=0.5)
        self.play(cv.animate.set_value(4.0), run_time=6.0, rate_func=smooth_rf)
        rl1 = readout("x trượt dọc đường thì bóng trên a không đổi: a · x giữ nguyên", READ2_Y, 25, TXT)
        self.play(FadeIn(rl1), run_time=0.4)
        self.play(cv.animate.set_value(1.0), run_time=2.5, rate_func=smooth_rf)
        rl2 = readout("đây là phương trình đường thẳng 2x + y = c, a là vectơ pháp tuyến", READ2_Y - 0.6, 25, MINT)
        self.play(FadeIn(rl2), run_time=0.4)
        self.wait(2.5)
        for m in (hl, ld, ll):
            m.clear_updaters()
        self.play(FadeOut(VGroup(lvl, hl, ld, ll, rl1, rl2)), FadeIn(VGroup(b_ar, lb, shadow, drop)), run_time=0.6)

        # ----- nhân ma trận = các tích vô hướng -----
        Bt.mark("matvec")
        r2v = np.array([-1.0, 3.0])
        Mx = np.array([[2.0, 1.0], [-1.0, 3.0]])
        assert np.allclose(Mx @ [1, 2], [4, 5])
        self.play(ReplacementTransform(cap, cap := caption("Nhân ma trận với vectơ: mỗi hàng là một tích vô hướng")),
                  run_time=0.6)
        r2a = arrow(P(0, 0), P(r2v), ROSE)
        r2l = Text("hàng 2 = (−1; 3)", font=FONT, font_size=22, color=ROSE).next_to(P(r2v), LEFT, 0.1)
        r1l = Text("hàng 1 = a", font=FONT, font_size=22, color=ACC).next_to(P(av), DR, 0.05)
        sh2 = Line(P(0, 0), P((r2v @ [1, 2]) / (r2v @ r2v) * r2v), color=MINT, stroke_width=10).set_opacity(0.8)
        dr2 = DashedLine(P(1, 2), P((r2v @ [1, 2]) / (r2v @ r2v) * r2v), color=TXT, stroke_width=2, dash_length=0.08)
        self.play(GrowArrow(r2a), FadeIn(r2l), FadeIn(r1l), run_time=0.8)
        rm1 = readout("[2 1; −1 3]·(1; 2) = (hàng 1 · b;  hàng 2 · b)", READ_Y, 27, TXT)
        self.play(FadeIn(rm1), run_time=0.4)
        self.wait(1.5)
        self.play(Create(dr2), Create(sh2), run_time=1.0)
        rm2 = readout("= (2 + 2;  −1 + 6) = (4; 5)", READ2_Y, 28, MINT)
        self.play(FadeIn(rm2), run_time=0.4)
        self.wait(2.0)
        rm3 = readout("hàng 2 · b = |hàng 2| × bóng = √10 × 5/√10 = 5", READ2_Y - 0.6, 26, ROSE)
        self.play(FadeIn(rm3), run_time=0.4)
        self.wait(3.0)
        self.play(FadeOut(VGroup(r2a, r2l, r1l, sh2, dr2, rm1, rm2, rm3)), run_time=0.6)

        # ----- công của lực và phép thử vuông góc -----
        Bt.mark("work")
        self.play(ReplacementTransform(cap, cap := caption("Vật lý: công = lực · quãng đường")),
                  T["aang"].animate.set_value(0.0), T["alen"].animate.set_value(3.0),
                  T["bang"].animate.set_value(float(np.rad2deg(np.arctan2(1, 3)))),
                  T["blen"].animate.set_value(float(np.sqrt(10))), run_time=1.5)
        assert np.isclose(np.dot([3, 1], [3, 0]), 9) and np.isclose(np.dot([2, 1], [-1, 2]), 0)
        wl = [("đi d = (3; 0), lực F = (3; 1):  F · d = 9 + 0 = 9", ACC),
              ("chỉ phần lực dọc theo đường đi (bóng = 3) mới sinh công", MINT)]
        wo = []
        for k, (t_, c_) in enumerate(wl):
            o = readout(t_, READ_Y - 0.6 * k, 25, c_)
            wo.append(o)
            self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(1.8)
        self.play(T["bang"].animate.set_value(90.0), T["blen"].animate.set_value(1.5), run_time=1.5)
        w3 = readout("lực vuông góc đường đi: bóng = 0, công = 0", READ2_Y - 0.6, 25, ROSE)
        self.play(FadeIn(w3), run_time=0.4)
        self.wait(1.5)
        self.play(T["aang"].animate.set_value(float(np.rad2deg(np.arctan2(1, 2)))), T["alen"].animate.set_value(float(np.sqrt(5))),
                  T["bang"].animate.set_value(float(np.rad2deg(np.arctan2(2, -1)))), T["blen"].animate.set_value(float(np.sqrt(5))),
                  run_time=1.5)
        w4 = readout("(2; 1) · (−1; 2) = −2 + 2 = 0  ⇒  vuông góc, không cần đo góc", READ2_Y - 1.2, 25, WARN)
        self.play(FadeIn(w4), run_time=0.4)
        self.wait(2.5)
        self.play(FadeOut(VGroup(*wo, w3, w4)), run_time=0.5)

        # ----- câu đố -----
        Bt.mark("puzzle")
        self.play(T["aang"].animate.set_value(np.rad2deg(np.arctan2(1.6, 1.2))), T["alen"].animate.set_value(2.0),
                  T["blen"].animate.set_value(2.5), T["bang"].animate.set_value(140.0), fade.animate.set_value(0.0),
                  run_time=1.5)
        circ = Circle(radius=2.5 * PL.U, color=SOFT, stroke_width=2, fill_opacity=0).move_to(P(0, 0)).set_stroke(opacity=0.4)
        q = fit(Text("a = (1,2; 1,6) và |b| = 2,5.\nHướng nào của b cho a · b lớn nhất?\nGiá trị lớn nhất bằng bao nhiêu?",
                     font=FONT, font_size=32, color=TXT, line_spacing=1.2), 8.2).move_to([0, -1.0, 0])
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)), Create(circ), FadeIn(q),
                  run_time=1.0)
        self.play(T["bang"].animate.set_value(140.0 + 360.0), run_time=16.0, rate_func=linear)
        self.wait(4.0)
        Bt.save()


def smooth_rf(x):
    return smooth(x)
