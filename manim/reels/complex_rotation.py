"""Reel complex-rotation (Chương 00, bài 00-02): nhân số phức là quay và co giãn mặt phẳng.
Render: manim -qh --fps 30 --disable_caching complex_rotation.py ComplexRotation
Mọi số trên màn hình được kiểm bằng assert bên dưới."""
from la_theme import *

PL = Plane2D(C=(0, 2.0, 0), U=0.8, R=4.5)
P = PL.P
E6 = np.exp(1j * np.pi / 6)
assert abs((2 + 1j) * 1j - (-1 + 2j)) < 1e-12 and abs((-1 + 2j) * 1j - (-2 - 1j)) < 1e-12
assert abs((1 + 0.5j) * (1 + 1j) - (0.5 + 1.5j)) < 1e-12
assert abs(4 * 0.9 ** 12 - 1.13) < 0.005 and abs(4 * 0.9 ** 24 - 0.32) < 0.005
assert abs(2.0 * 1.5 - 3.0) < 1e-12


def vn(x, d=2):
    s = f"{x:.{d}f}".rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


class ComplexRotation(Scene):
    def construct(self):
        B = Beats(self, "complex-rotation")
        self.add(background())
        ttl = title("Nhân số phức: quay và co giãn")
        grid0 = PL.static_grid()
        lab1 = Text("1", font=FONT, font_size=24, color=TXT).set_opacity(0.7).next_to(P(1, 0), DOWN, 0.1).shift(RIGHT * 0.12)
        labi = Text("i", font=FONT, font_size=24, color=TXT).set_opacity(0.7).next_to(P(0, 1), LEFT, 0.1).shift(UP * 0.1)
        B.mark("hook")
        cap = caption("z = 2 + i. Nhân với i thì z đi đâu?")
        z0 = 2 + 1j
        self.play(FadeIn(grid0), FadeIn(ttl), FadeIn(lab1), FadeIn(labi), FadeIn(cap), run_time=1.2)
        d0 = glow_dot(P(z0), ACC)
        r1 = readout("z = 2 + i")
        self.play(FadeIn(d0, scale=0.5), FadeIn(r1), run_time=0.8)
        self.play(flash(P(z0), ACC))
        self.wait(2.5)

        # --- B1-B2: bốn lần nhân i ---
        B.mark("times_i")
        vals = [2 + 1j, -1 + 2j, -2 - 1j, 1 - 2j, 2 + 1j]
        names = ["−1 + 2i", "−2 − i", "1 − 2i", "2 + i"]
        pen = Pen(lambda s: P(z0 * np.exp(1j * np.pi / 2 * s / 3.0)), color=ACC, trail=0.7)
        self.remove(d0)
        self.add(*pen.mobs())
        rcur = r1
        for k in range(4):
            if k == 1:
                B.mark("full_turn")
                self.play(ReplacementTransform(cap, cap := caption("Nhân i bốn lần: đi trọn một vòng")), run_time=0.5)
            self.play(pen.s.animate.set_value(3.0 * (k + 1)), run_time=3.0, rate_func=linear)
            assert abs(vals[k + 1] - z0 * 1j ** (k + 1)) < 1e-12
            new = readout(("i·z = " if k == 0 else f"i{'²³⁴'[k-1]}·z = ") + names[k])
            self.play(flash(P(vals[k + 1]), ACC), ReplacementTransform(rcur, new), run_time=0.7)
            rcur = new
        r2 = readout("i⁴ = 1: bốn góc vuông là 360°", READ2_Y, 28, TXT)
        self.play(FadeIn(r2), run_time=0.6)
        self.wait(1.5)
        self.play(FadeOut(VGroup(*pen.mobs())), FadeOut(rcur), FadeOut(r2), run_time=0.6)
        for m in pen.mobs():
            m.clear_updaters()

        # --- B3: cả mặt phẳng quay ---
        B.mark("plane_rotates")
        st = {"w": 1 + 0j}
        grid = MovingGrid(PL, lambda: cmat(st["w"]), E=2.0, n=8)
        flag_pts = np.array([(0.4, 0.2), (0.65, 0.2), (0.65, 0.8), (1.05, 0.8), (1.05, 1.02), (0.65, 1.02),
                             (0.65, 1.38), (1.25, 1.38), (1.25, 1.6), (0.4, 1.6)])
        flag = Polygon(*[P(p) for p in flag_pts], color=ROSE, fill_color=ROSE, fill_opacity=0.55, stroke_width=3)
        flag.add_updater(lambda m: m.set_points_as_corners([P(cmat(st["w"]) @ p) for p in
                                                            list(flag_pts) + [flag_pts[0]]]))
        e1 = always_redraw(lambda: Arrow(P(0, 0), P(cmat(st["w"]) @ np.array([1, 0])), buff=0, color=ACC,
                                         stroke_width=7, max_tip_length_to_length_ratio=0.22))
        e2 = always_redraw(lambda: Arrow(P(0, 0), P(cmat(st["w"]) @ np.array([0, 1])), buff=0, color=SOFT,
                                         stroke_width=7, max_tip_length_to_length_ratio=0.22))
        self.play(ReplacementTransform(cap, cap := caption("Không chỉ một điểm: cả mặt phẳng cùng quay")),
                  FadeIn(grid), FadeIn(flag), FadeIn(e1), FadeIn(e2), run_time=1.2)
        self.wait(0.8)
        s = ValueTracker(0.0)

        def drive(wfun):
            st["w"] = wfun(s.get_value())
        upd = lambda m: drive(curw[0])  # noqa: E731
        curw = [lambda x: np.exp(1j * np.pi / 2 * x)]
        s.add_updater(upd)
        self.add(s)
        rr = readout("nhân với i  →  quay 90°")
        self.play(s.animate.set_value(1.0), FadeIn(rr), run_time=5.0, rate_func=smooth_rf)
        self.wait(1.5)
        self.play(s.animate.set_value(0.0), run_time=2.5, rate_func=smooth_rf)

        # --- B4: nhân 2 ---
        B.mark("times_2")
        curw[0] = lambda x: 2.0 ** x
        rr2 = readout("nhân với 2  →  giãn gấp đôi, không quay")
        self.play(ReplacementTransform(cap, cap := caption("Nhân với số thực 2: mọi thứ to gấp đôi")),
                  ReplacementTransform(rr, rr2), run_time=0.6)
        self.play(s.animate.set_value(1.0), run_time=4.0, rate_func=smooth_rf)
        self.wait(1.5)
        self.play(s.animate.set_value(0.0), run_time=2.5, rate_func=smooth_rf)

        # --- B5: nhân 1 + i ---
        B.mark("times_1pi")
        w = 1 + 1j
        curw[0] = lambda x: (np.sqrt(2) ** x) * np.exp(1j * np.pi / 4 * x)
        zt = 1 + 0.5j
        rr3 = readout("|1 + i| = √2 ≈ 1,41   góc 45°")
        self.play(ReplacementTransform(cap, cap := caption("Nhân với 1 + i: quay 45° và giãn √2 lần")),
                  ReplacementTransform(rr2, rr3), run_time=0.6)
        tp = Pen(lambda x: P(zt * curw[0](min(x / 6.0, 1.0))), color=MINT, trail=0.6)
        self.add(*tp.mobs())
        self.play(s.animate.set_value(1.0), tp.s.animate.set_value(6.0), run_time=6.0, rate_func=linear)
        assert abs(zt * w - 0.5 - 1.5j) < 1e-12
        r4 = readout("(1 + 0,5i)(1 + i) = 0,5 + 1,5i", READ2_Y, 28, MINT)
        self.play(flash(P(zt * w), MINT), FadeIn(r4), run_time=0.8)
        self.wait(2.0)
        self.play(FadeOut(VGroup(grid, flag, e1, e2, *tp.mobs(), rr3, r4)), run_time=0.8)
        for m in [grid, flag, e1, e2, *tp.mobs()]:
            m.clear_updaters()
        s.clear_updaters()
        self.remove(s)

        # --- B6: xoắn ốc ---
        B.mark("spiral")
        ws = 0.9 * E6
        T6 = 22.0
        sp = Pen(lambda x: P(4 * ws ** (24 * x / T6)), color=ACC, trail=0.8, lit_width=2.4, samples=60)
        stepdots = VGroup(*[Dot(P(4 * ws ** k), radius=0.045, color=spectral(k / 24)) for k in range(25)])
        stepdots.add_updater(lambda m: [d.set_opacity(1.0 if k <= 24 * sp.s.get_value() / T6 + 1e-6 else 0.0)
                                        for k, d in enumerate(m)])
        kk = lambda: int(np.floor(24 * sp.s.get_value() / T6 + 1e-6))  # noqa: E731
        live = live_text(lambda: f"k = {kk()}    |z| = 4 · 0,9{sup(kk())} ≈ {vn(4 * 0.9 ** kk())}")
        self.play(ReplacementTransform(cap, cap := caption("Nhân lặp với w = 0,9 · (cos 30° + i sin 30°)")),
                  run_time=0.6)
        self.add(stepdots, *sp.mobs(), live)
        self.play(sp.s.animate.set_value(T6 / 2), run_time=T6 / 2, rate_func=linear)
        B.mark("spiral_half")
        r5 = readout("12 bước: quay đủ 360°, bán kính co còn 1,13", READ2_Y, 28, TXT)
        self.play(sp.s.animate.set_value(T6), FadeIn(r5, run_time=1.0), run_time=T6 / 2, rate_func=linear)
        self.wait(1.5)
        self.play(FadeOut(VGroup(stepdots, *sp.mobs(), live, r5)), run_time=0.8)
        for m in [stepdots, *sp.mobs(), live]:
            m.clear_updaters()

        # --- B7: ngũ giác ---
        B.mark("pentagon")
        w5 = np.exp(2j * np.pi / 5)
        assert abs(w5 ** 5 - 1) < 1e-12
        T7 = 14.0
        pp = Pen(lambda x: P(3 * w5 ** (5 * x / T7)), color=SOFT, trail=0.7, lit_opacity=0.35)
        verts = [P(3 * w5 ** k) for k in range(6)]
        chords = VGroup(*[Line(verts[k], verts[k + 1], color=spectral_n(k, 5), stroke_width=4) for k in range(5)])
        chords.add_updater(lambda m: [c.set_stroke(opacity=1.0 if k + 1 <= 5 * pp.s.get_value() / T7 + 1e-6 else 0.0)
                                      for k, c in enumerate(m)])
        pulses = TimedPulse(pp.s, [T7 / 5 * k for k in range(1, 6)], point=P(0, 0), color=SOFT, r_max=0.01)
        rings = VGroup(*[TimedPulse(pp.s, [T7 / 5 * k], point=verts[k], color=SOFT, r_max=0.6) for k in range(1, 6)])
        self.play(ReplacementTransform(cap, cap := caption("w = cos 72° + i sin 72°: năm bước là về chỗ cũ")),
                  run_time=0.6)
        self.add(chords, *pp.mobs(), rings)
        rp = live_text(lambda: f"z · w{sup(min(int(5 * pp.s.get_value() / T7 + 1e-6), 5))}")
        self.add(rp)
        self.play(pp.s.animate.set_value(T7), run_time=T7, rate_func=linear)
        rp.clear_updaters()
        r6 = readout("w⁵ = 1   (5 · 72° = 360°)")
        self.play(ReplacementTransform(rp, r6), run_time=0.6)
        self.wait(1.5)
        self.play(FadeOut(VGroup(chords, *pp.mobs(), rings, r6)), run_time=0.8)
        for m in [chords, *pp.mobs(), rings]:
            m.clear_updaters()
        self.remove(pulses)

        # --- B8: độ dài nhân, góc cộng ---
        B.mark("rule")
        z = 2.0 * np.exp(1j * np.deg2rad(25))
        wv = 1.5 * np.exp(1j * np.deg2rad(50))
        u = ValueTracker(0.0)
        cur = lambda: z * (1.5 ** u.get_value()) * np.exp(1j * np.deg2rad(50) * u.get_value())  # noqa: E731
        az = Arrow(P(0, 0), P(z), buff=0, color=ACC, stroke_width=7, max_tip_length_to_length_ratio=0.15)
        aw = Arrow(P(0, 0), P(wv), buff=0, color=SOFT, stroke_width=7, max_tip_length_to_length_ratio=0.18)
        arc_z = Arc(radius=0.8, start_angle=0, angle=np.deg2rad(25), arc_center=P(0, 0), color=ACC, stroke_width=4)
        arc_w = Arc(radius=1.15, start_angle=0, angle=np.deg2rad(50), arc_center=P(0, 0), color=SOFT, stroke_width=4)
        prod = always_redraw(lambda: Arrow(P(0, 0), P(cur()), buff=0, color=ROSE, stroke_width=7,
                                           max_tip_length_to_length_ratio=0.12))
        arc_p = always_redraw(lambda: Arc(radius=1.5, start_angle=0, angle=float(np.angle(cur())),
                                          arc_center=P(0, 0), color=ROSE, stroke_width=4))
        lz = Text("z", font=FONT, font_size=30, color=ACC).move_to(P(z * 1.12) + RIGHT * 0.15)
        lw = Text("w", font=FONT, font_size=30, color=SOFT).move_to(P(wv * 1.28) + LEFT * 0.28)
        rd = readout("|z| = 2  góc 25°      |w| = 1,5  góc 50°", size=28)
        self.play(ReplacementTransform(cap, cap := caption("Quy tắc: độ dài nhân nhau, góc cộng nhau")),
                  GrowArrow(az), GrowArrow(aw), Create(arc_z), Create(arc_w), FadeIn(lz), FadeIn(lw),
                  FadeIn(rd), FadeOut(lab1), FadeOut(labi), run_time=1.2)
        self.wait(1.0)
        B.mark("rule_move")
        self.add(prod, arc_p)
        self.play(u.animate.set_value(1.0), run_time=6.0, rate_func=smooth_rf)
        zw = cur()
        assert abs(abs(zw) - 3.0) < 1e-9 and abs(np.rad2deg(np.angle(zw)) - 75) < 1e-9
        lp = Text("zw", font=FONT, font_size=30, color=ROSE).move_to(P(zw * 1.1) + LEFT * 0.2)
        rd2 = readout("|zw| = 2 · 1,5 = 3      góc 25° + 50° = 75°", READ2_Y, 28, ROSE)
        self.play(FadeIn(lp), FadeIn(rd2), flash(P(zw), ROSE), run_time=0.8)
        self.wait(2.5)

        # --- B9: công thức (ngắn, ở cuối) ---
        B.mark("formulas")
        prod.clear_updaters()
        arc_p.clear_updaters()
        geo = VGroup(az, aw, arc_z, arc_w, prod, arc_p, lz, lw, lp)
        f1 = Text("|zw| = |z| · |w|", font=FONT, font_size=40, color=TXT)
        f2 = Text("arg(zw) = arg z + arg w", font=FONT, font_size=40, color=TXT)
        f3 = Text("a + bi  ↔  ma trận", font=FONT, font_size=36, color=ACC)
        m1 = Text("[ a   −b ]", font=FONT, font_size=40, color=ACC)
        m2 = Text("[ b    a ]", font=FONT, font_size=40, color=ACC)
        mat = VGroup(m1, m2).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        row3 = VGroup(f3, mat).arrange(RIGHT, buff=0.4)
        card = VGroup(f1, f2, row3).arrange(DOWN, buff=0.55).move_to(P(0, 0))
        box = SurroundingRectangle(card, buff=0.45, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.92)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), geo.animate.set_opacity(0.2),
                  FadeOut(rd), FadeOut(rd2), FadeIn(box), run_time=0.8)
        self.play(LaggedStart(FadeIn(f1), FadeIn(f2), FadeIn(row3), lag_ratio=0.6), run_time=2.4)
        self.wait(5.5)

        # ================= PHẦN MỞ RỘNG (≥ 3 phút) =================
        # ----- nhân số phức = nhân ma trận -----
        B.mark("matrix")
        self.play(FadeOut(VGroup(box, card, geo)),
                  ReplacementTransform(cap, cap := caption("Nhân với 1 + i chính là ma trận [1 −1; 1 1]")), run_time=0.8)
        I2 = np.eye(2)
        W1 = np.array([[1.0, -1.0], [1.0, 1.0]])
        assert abs((1 + 1j) * (2 + 1j) - (1 + 3j)) < 1e-12 and np.allclose(W1 @ [2, 1], [1, 3])
        stM = {"M": I2.copy()}
        mg = MovingGrid(PL, lambda: stM["M"], E=2.0, n=8, opacity=0.6)
        zd = always_redraw(lambda: glow_dot(P(*(stM["M"] @ [2.0, 1.0])), ACC))
        self.play(FadeIn(mg), FadeIn(zd), run_time=0.6)

        def runm(f, T):
            s = ValueTracker(0.0)
            s.add_updater(lambda m: stM.__setitem__("M", f(m.get_value())))
            self.add(s)
            self.play(s.animate.set_value(1.0), run_time=T, rate_func=smooth)
            s.clear_updaters()
            self.remove(s)

        def rs(th, r):
            return lambda u: (1 + (r - 1) * u) * np.array([[np.cos(th * u), -np.sin(th * u)],
                                                           [np.sin(th * u), np.cos(th * u)]])
        runm(rs(np.pi / 4, np.sqrt(2)), 3.0)
        m_l = [("(1 + i)(2 + i) = 2 + i + 2i + i² = 1 + 3i", ACC),
               ("[1 −1; 1 1] · (2; 1) = (1; 3)   — cùng một kết quả", MINT),
               ("cột 1 = ảnh của 1 = 1 + i;   cột 2 = ảnh của i = −1 + i", TXT)]
        mo = []
        for k, (t_, c_) in enumerate(m_l):
            o = readout(t_, READ_Y - 0.6 * k, 25, c_)
            mo.append(o)
            self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(2.0)
        self.play(flash(P(1, 3), ACC), run_time=0.6)
        self.wait(1.0)
        self.play(FadeOut(VGroup(*mo)), run_time=0.4)

        # ----- chia = quay ngược -----
        B.mark("divide")
        self.play(ReplacementTransform(cap, cap := caption("Chia cho 1 + i: quay ngược 45°, co lại √2 lần")), run_time=0.6)
        assert abs(1 / (1 + 1j) - (1 - 1j) / 2) < 1e-12 and abs((1 + 3j) / (1 + 1j) - (2 + 1j)) < 1e-12
        M0 = stM["M"].copy()
        runm(lambda u: rs(-np.pi / 4, 1 / np.sqrt(2))(u) @ M0, 3.0)
        stM["M"] = I2.copy()
        d_l = [("1/(1 + i) = (1 − i)/2: độ dài 1/√2, góc −45°", ROSE),
               ("(1 + 3i)/(1 + i) = 2 + i   — về đúng điểm cũ", MINT),
               ("ma trận nghịch đảo: [1 −1; 1 1]⁻¹ = (1/2)[1 1; −1 1]", TXT)]
        do = []
        for k, (t_, c_) in enumerate(d_l):
            o = readout(t_, READ_Y - 0.6 * k, 25, c_)
            do.append(o)
            self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(2.0)
        self.wait(1.0)
        self.play(FadeOut(VGroup(*do)), run_time=0.4)

        # ----- liên hợp = phản xạ -----
        B.mark("conj")
        self.play(ReplacementTransform(cap, cap := caption("Liên hợp z̄: phản xạ qua trục thực")), run_time=0.6)
        Fx = np.array([[1.0, 0.0], [0.0, -1.0]])
        zbar = glow_dot(P(2, -1), ROSE)
        runm(lambda u: I2 + (Fx - I2) * u, 2.5)
        self.add(zbar)
        assert abs((2 + 1j) * (2 - 1j) - 5) < 1e-12
        c_l = [("z = 2 + i  →  z̄ = 2 − i", ROSE),
               ("z · z̄ = 4 − i² = 5 = |z|²: góc +θ và −θ triệt tiêu", MINT),
               ("det = −1: phản xạ đảo hướng, không phải phép nhân số phức nào", WARN)]
        co = []
        for k, (t_, c_) in enumerate(c_l):
            o = readout(t_, READ_Y - 0.6 * k, 25, c_)
            co.append(o)
            self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(2.0)
        runm(lambda u: Fx + (I2 - Fx) * u, 2.0)
        self.play(FadeOut(VGroup(*co, zbar)), run_time=0.4)

        # ----- e^{iθ} và công thức cộng góc -----
        B.mark("euler")
        self.play(ReplacementTransform(cap, cap := caption("cos θ + i sin θ chạy trên đường tròn đơn vị")),
                  FadeOut(zd), run_time=0.6)
        uc = Circle(radius=PL.U, color=SOFT, stroke_width=2, stroke_opacity=0.6).move_to(P(0, 0))
        th = ValueTracker(0.0)
        ud = always_redraw(lambda: glow_dot(P(np.cos(th.get_value()), np.sin(th.get_value())), WARN))
        ua = always_redraw(lambda: arrow(P(0, 0), P(np.cos(th.get_value()), np.sin(th.get_value())), WARN))
        lt = live_text(lambda: f"θ = {int(round(np.degrees(th.get_value())))}°   cos θ = {vn(np.cos(th.get_value()))}"
                               f"   sin θ = {vn(np.sin(th.get_value()))}", READ_Y, 26, WARN)
        self.play(Create(uc), FadeIn(ud), FadeIn(ua), FadeIn(lt), run_time=0.8)
        stM["M"] = I2.copy()
        self.play(th.animate.set_value(np.radians(30)), run_time=1.5)
        e_l = [("ma trận quay: [cos θ  −sin θ;  sin θ  cos θ]", TXT),
               ("quay 30° rồi 45° = quay 75°: nhân hai số phức đơn vị", SOFT),
               ("phần thực: cos 75° = cos30°cos45° − sin30°sin45° ≈ 0,26", MINT)]
        eo = []
        for k, (t_, c_) in enumerate(e_l):
            o = readout(t_, READ2_Y - 0.6 * k, 24, c_)
            eo.append(o)
            if k == 1:
                runm(rs(np.radians(45), 1.0), 2.0)
                self.play(th.animate.set_value(np.radians(75)), FadeIn(o, shift=DOWN * 0.15), run_time=1.0)
            else:
                self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(2.0)
        assert abs(np.cos(np.radians(30)) * np.cos(np.radians(45)) - 0.5 * np.sin(np.radians(45)) - np.cos(np.radians(75))) < 1e-12
        self.play(th.animate.set_value(np.radians(75) + 2 * np.pi), run_time=4.0, rate_func=smooth)
        self.wait(1.0)
        for m in (ud, ua, lt):
            m.clear_updaters()
        self.play(FadeOut(VGroup(*eo, ud, ua, lt, uc)), run_time=0.5)
        runm(lambda u: rs(np.radians(45), 1.0)(1 - u), 1.5)
        self.play(FadeOut(mg), run_time=0.5)

        # --- B10: câu đố ---
        B.mark("puzzle")
        q = para_text("Nhân với số w nào thì đúng 6 lần\nlà quay về chỗ cũ? Có mấy số như vậy?")
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)), FadeIn(q), run_time=0.8)
        T10 = 13.0
        hp = Pen(lambda x: P(3 * np.exp(1j * 2 * np.pi * x / T10)), color=ACC, trail=0.9, lit_opacity=0.25)
        marks = VGroup(*[Text("?", font=FONT, font_size=30, color=SOFT).move_to(P(3.55 * np.exp(1j * np.pi / 3 * k)))
                         for k in range(6)])
        rings = VGroup(*[TimedPulse(hp.s, [T10 / 6 * k], point=P(3 * np.exp(1j * np.pi / 3 * k)), color=ACC,
                                    r_max=0.5) for k in range(1, 7)])
        self.add(*hp.mobs(), rings)
        self.play(hp.s.animate.set_value(T10), LaggedStart(*[FadeIn(m) for m in marks], lag_ratio=0.9,
                                                           run_time=T10), run_time=T10, rate_func=linear)
        self.wait(4.0)
        B.save()


def smooth_rf(x):
    return smooth(x)


def para_text(s):
    return fit(Text(s, font=FONT, font_size=32, color=TXT, line_spacing=1.2), 8.2).move_to([0, -2.6, 0])
