"""Reel column-space-3d (Chương 05): không gian cột của ma trận 3×3 hạng 2.
a₁ = (1; 0; 1), a₂ = (0; 1; 1), a₃ = a₁ + a₂ = (1; 1; 2): ảnh của A là mặt phẳng z = x + y.
Cảnh 3D vẽ bằng phép chiếu tự tính (camera quay chậm quanh trục z) trong Scene 2D cho nhanh. Render:
manim -qh --fps 30 --disable_caching column_space_3d.py ColumnSpace3D"""
from la_theme import *

A = np.array([[1.0, 0.0, 1.0], [0.0, 1.0, 1.0], [1.0, 1.0, 2.0]])
a1, a2, a3 = A[:, 0], A[:, 1], A[:, 2]
assert np.linalg.matrix_rank(A) == 2 and np.allclose(a3, a1 + a2)
NRM = np.array([1.0, 1.0, -1.0])
assert np.allclose(NRM @ A, 0)
BIN = np.array([2.0, 1.0, 3.0])
assert np.allclose(A @ [2, 1, 0], BIN)
BOUT = np.array([1.0, 1.0, 0.0])
PROJ = BOUT - (NRM @ BOUT) / (NRM @ NRM) * NRM
assert np.allclose(PROJ, [1 / 3, 1 / 3, 2 / 3])
C0 = np.array([0.0, 1.2, 0.0])
U = 0.95
EL = np.radians(22)
VIEW = {"az": np.radians(-35)}


def proj(v):
    x, y, z = np.asarray(v, float)
    th = VIEW["az"]
    x1 = np.cos(th) * x - np.sin(th) * y
    y1 = np.sin(th) * x + np.cos(th) * y
    return C0 + U * np.array([x1, z * np.cos(EL) + y1 * np.sin(EL), 0.0])


def nf(x, d=1):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


def vec(v, d=1):
    return "(" + "; ".join(nf(c, d) for c in v) + ")"


def smooth_rf(x):
    return smooth(x)


def poly3(pts, **kw):
    return Polygon(*[proj(p) for p in pts], **kw)


class ColumnSpace3D(Scene):
    def construct(self):
        Bt = Beats(self, "column-space-3d")
        self.add(background())
        spin = Mobject()
        spin.add_updater(lambda m, dt: VIEW.__setitem__("az", VIEW["az"] + 0.05 * dt))
        self.add(spin)
        ttl = title("Không gian cột: một mặt phẳng", 46)

        def floor():
            g = VGroup()
            for k in range(-3, 4):
                g.add(Line(proj([k, -3, 0]), proj([k, 3, 0]), color=SOFT, stroke_width=1, stroke_opacity=0.18))
                g.add(Line(proj([-3, k, 0]), proj([3, k, 0]), color=SOFT, stroke_width=1, stroke_opacity=0.18))
            for e, t in zip(np.eye(3), "xyz"):
                g.add(Line(proj(-3 * e), proj(3 * e), color=TXT, stroke_width=2, stroke_opacity=0.55))
                g.add(Text(t, font=FONT, font_size=26, color=TXT).move_to(proj(3.35 * e)))
            return g
        fl = always_redraw(floor)

        def plane():
            L = 1.7
            g = VGroup(poly3([u * a1 + v * a2 for u, v in ((-L, -L), (L, -L), (L, L), (-L, L))],
                             stroke_width=1.5, stroke_color=MINT, stroke_opacity=0.6, fill_color=MINT,
                             fill_opacity=0.16))
            for k in np.linspace(-L, L, 7):
                g.add(Line(proj(k * a1 - L * a2), proj(k * a1 + L * a2), color=MINT, stroke_width=1,
                           stroke_opacity=0.35))
                g.add(Line(proj(-L * a1 + k * a2), proj(L * a1 + k * a2), color=MINT, stroke_width=1,
                           stroke_opacity=0.35))
            return g

        def col(v, c):
            return always_redraw(lambda: arrow(proj([0, 0, 0]), proj(v), c, width=6))

        # ----- hook -----
        Bt.mark("hook")
        cap = caption("Ma trận A có 3 cột trong không gian 3 chiều")
        mtx = readout("A = [1 0 1; 0 1 1; 1 1 2]", READ_Y, 32, TXT)
        self.play(FadeIn(ttl), FadeIn(cap), FadeIn(fl), FadeIn(mtx), run_time=1.0)
        c1, c2, c3 = col(a1, ACC), col(a2, SOFT), col(a3, ROSE)
        for c, lab, colr in ((c1, "a₁ = (1; 0; 1)", ACC), (c2, "a₂ = (0; 1; 1)", SOFT), (c3, "a₃ = (1; 1; 2)", ROSE)):
            r = readout(lab, READ2_Y, 30, colr)
            self.play(FadeIn(c), FadeIn(r), run_time=1.0)
            self.wait(1.2)
            self.play(FadeOut(r), run_time=0.3)

        # ----- mặt phẳng -----
        Bt.mark("plane")
        self.play(ReplacementTransform(cap, cap := caption("a₃ = a₁ + a₂: cả ba cột nằm trên một mặt phẳng")),
                  run_time=0.6)
        d1 = always_redraw(lambda: DashedLine(proj(a1), proj(a3), color=SOFT, stroke_width=2.5))
        d2 = always_redraw(lambda: DashedLine(proj(a2), proj(a3), color=ACC, stroke_width=2.5))
        self.play(Create(d1), Create(d2), run_time=1.5)
        pl = always_redraw(plane)
        self.play(FadeIn(pl), run_time=2.0)
        r = readout("mặt phẳng z = x + y", READ2_Y, 32, MINT)
        self.play(FadeIn(r), run_time=0.6)
        self.wait(6.0)
        self.play(FadeOut(r), FadeOut(d1), FadeOut(d2), run_time=0.5)

        # ----- x quét khối cầu -----
        Bt.mark("sweep")
        self.play(ReplacementTransform(cap, cap := caption("Cho x chạy khắp nơi: Ax vẫn không rời mặt phẳng")),
                  run_time=0.6)
        tt = ValueTracker(0.0)
        T = 26.0

        def xof(t):
            th, ph = 1.9 * t, 0.9 * np.sin(0.7 * t) + 0.3
            r0 = 0.6 + 0.15 * np.sin(1.3 * t)
            return r0 * np.array([np.cos(th) * np.cos(ph), np.sin(th) * np.cos(ph), np.sin(ph)])
        assert max(np.max(np.abs(A @ xof(t))) for t in np.linspace(0, T, 400)) < 2.6
        dot = glow_dot(proj(A @ xof(0)), ACC)
        dot.add_updater(lambda m: m.move_to(proj(A @ xof(tt.get_value()))))

        def trail():
            t = tt.get_value()
            ts = np.linspace(max(0, t - 3.0), t, 40)
            if t < 0.05:
                return VMobject()
            m = VMobject().set_points_as_corners([proj(A @ xof(s)) for s in ts])
            return m.set_stroke(ACC, 3, 0.75)
        tr = always_redraw(trail)
        lv = live_text(lambda: f"x = {vec(xof(tt.get_value()), 2)}    Ax = {vec(A @ xof(tt.get_value()), 2)}",
                       READ2_Y, 26, ACC)
        lz = live_text(lambda: "kiểm tra: z − x − y = " + nf(-(NRM @ (A @ xof(tt.get_value()))), 2),
                       READ2_Y - 0.6, 26, MINT)
        self.add(tr, dot, lv, lz)
        self.play(tt.animate.set_value(T), run_time=T, rate_func=linear)
        for m in (dot, lv, lz, tr):
            m.clear_updaters()
        self.play(FadeOut(VGroup(dot, tr, lv, lz)), run_time=0.6)

        # ----- b trong mặt phẳng -----
        Bt.mark("b_in")
        self.play(ReplacementTransform(cap, cap := caption("b = (2; 1; 3) nằm trên mặt phẳng: Ax = b có nghiệm")),
                  run_time=0.6)
        bd = glow_dot(proj(BIN), MINT)
        bd.add_updater(lambda m: m.move_to(proj(BIN)))
        s2 = ValueTracker(0.0)
        wpos = lambda s: 2 * a1 * min(s * 2, 1) + a2 * max(0.0, s * 2 - 1)  # noqa: E731
        wd = glow_dot(proj([0, 0, 0]), ACC)
        wd.add_updater(lambda m: m.move_to(proj(wpos(s2.get_value()))))
        wtr = always_redraw(lambda: VMobject().set_points_as_corners(
            [proj(wpos(s)) for s in np.linspace(0, max(s2.get_value(), 1e-3), 30)]).set_stroke(ACC, 4, 0.9))
        self.play(FadeIn(bd, scale=0.5), run_time=0.6)
        self.add(wtr, wd)
        self.play(s2.animate.set_value(1.0), run_time=8.0, rate_func=linear)
        r = readout("2·a₁ + 1·a₂ + 0·a₃ = (2; 1; 3)", READ2_Y, 30, MINT)
        self.play(FadeIn(r), run_time=0.6)
        self.wait(4.0)
        wd.clear_updaters()
        wtr.clear_updaters()
        self.play(FadeOut(VGroup(wd, wtr, r)), run_time=0.5)

        # ----- b' ngoài mặt phẳng -----
        Bt.mark("b_out")
        self.play(ReplacementTransform(cap, cap := caption("b' = (1; 1; 0) nằm ngoài: Ax = b' vô nghiệm")),
                  run_time=0.6)
        bo = glow_dot(proj(BOUT), WARN)
        bo.add_updater(lambda m: m.move_to(proj(BOUT)))
        pr = glow_dot(proj(PROJ), TXT)
        pr.add_updater(lambda m: m.move_to(proj(PROJ)))
        gap = always_redraw(lambda: DashedLine(proj(BOUT), proj(PROJ), color=WARN, stroke_width=3))
        self.play(FadeIn(bo, scale=0.5), run_time=0.6)
        self.play(FadeIn(gap), FadeIn(pr), run_time=1.5)
        r = readout("z − x − y = −2 ≠ 0: các cột không tới được b'", READ2_Y, 26, WARN)
        self.play(FadeIn(r), run_time=0.6)
        self.wait(7.0)
        self.play(FadeOut(r), run_time=0.4)

        # ----- hạng 2 -----
        Bt.mark("rank")
        self.play(ReplacementTransform(cap, cap := caption("Hạng 2: ảnh chỉ có 2 chiều, mất 1 chiều")), run_time=0.6)
        nu = NRM / np.linalg.norm(NRM)
        nl = always_redraw(lambda: Line(proj(-1.8 * nu), proj(1.8 * nu), color=WARN, stroke_width=4))
        self.play(Create(nl), run_time=1.5)
        r = readout("x = t·(1; 1; −1) đều cho Ax = 0: chiều bị mất", READ2_Y, 28, WARN)
        r2 = readout("hạng 2 + số khuyết 1 = 3 cột", READ2_Y - 0.6, 28, TXT)
        self.play(FadeIn(r), run_time=0.6)
        self.play(FadeIn(r2), run_time=0.6)
        self.wait(7.0)
        self.play(FadeOut(VGroup(r, r2, nl, bo, pr, gap)), run_time=0.5)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        f1 = Text("C(A) = mọi tổ hợp của các cột", font=FONT, font_size=34, color=TXT)
        f2 = Text("Ax = b có nghiệm  ⇔  b ∈ C(A)", font=FONT, font_size=34, color=MINT)
        f3 = Text("dim C(A) = hạng A = 2", font=FONT, font_size=34, color=TXT)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.45), 7.4).move_to([0, -3.1, 0])
        box = SurroundingRectangle(card, buff=0.4, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.94)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeOut(mtx), FadeIn(box), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(f) for f in card], lag_ratio=0.6), run_time=2.4)
        self.wait(7.0)

        # ================= PHẦN MỞ RỘNG (≥ 3 phút) =================
        # ----- tổ hợp nguyên của các cột -----
        Bt.mark("combos")
        self.play(ReplacementTransform(cap, cap := caption("Các tổ hợp u·a₁ + v·a₂ với u, v nguyên: lưới điểm trên mặt phẳng")),
                  FadeOut(box), FadeOut(card), run_time=0.8)
        lat = [(u, v) for u in range(-2, 3) for v in range(-2, 3)]
        ld = VGroup(*[glow_dot(proj(u * a1 + v * a2), spectral((u + v + 4) / 8), 0.05, 0.16) for u, v in lat])
        for d, (u, v) in zip(ld, lat):
            d.add_updater(lambda m, u=u, v=v: m.move_to(proj(u * a1 + v * a2)))
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in ld], lag_ratio=0.05), run_time=2.5)
        rc1 = readout("ví dụ u = 2, v = −1:  (2; 0; 2) + (0; −1; −1) = (2; −1; 1)", READ_Y, 25, TXT)
        self.play(FadeIn(rc1), run_time=0.4)
        self.wait(2.5)
        rc2 = readout("cho u, v chạy khắp số thực: các điểm lấp kín mặt phẳng = span(a₁, a₂)", READ2_Y, 24, MINT)
        self.play(FadeIn(rc2), run_time=0.4)
        self.wait(3.0)
        rc3 = readout("thêm a₃ không lấp thêm gì: a₃ = a₁ + a₂ là điểm (1; 1) của lưới", READ2_Y - 0.6, 24, ROSE)
        self.play(FadeIn(rc3), Indicate(ld[lat.index((1, 1))], color=ROSE, scale_factor=2.5), run_time=1.0)
        self.wait(2.5)
        for d in ld:
            d.clear_updaters()
        self.play(FadeOut(VGroup(ld, rc1, rc2, rc3)), run_time=0.5)

        # ----- khử Gauss tìm cột trụ -----
        Bt.mark("elim")
        self.play(ReplacementTransform(cap, cap := caption("Khử Gauss: cột trụ cho một cơ sở của C(A)")), run_time=0.6)
        steps = [("A = [1 0 1; 0 1 1; 1 1 2]", TXT),
                 ("hàng 3 − hàng 1:  [0 1 1]", SOFT),
                 ("hàng 3 − hàng 2:  [0 0 0]   →   [1 0 1; 0 1 1; 0 0 0]", SOFT),
                 ("trụ ở cột 1 và 2  ⇒  a₁, a₂ là cơ sở của C(A), hạng 2", MINT),
                 ("cột 3 không trụ: a₃ = 1·a₁ + 1·a₂ (đọc từ cột 3 của dạng rút gọn)", ROSE)]
        objs = []
        for k, (t_, c_) in enumerate(steps):
            o = readout(t_, READ_Y - 0.6 * k, 24, c_)
            objs.append(o)
            self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(2.2)
        self.wait(1.0)
        self.play(FadeOut(VGroup(*objs)), run_time=0.5)

        # ----- vô số nghiệm -----
        Bt.mark("solutions")
        self.play(ReplacementTransform(cap, cap := caption("Ax = (2; 1; 3) có vô số nghiệm: nhiều đường đi tới b")),
                  run_time=0.6)
        sv = ValueTracker(0.0)
        legs = [3 * a1, 2 * a2, -1 * a3]
        assert np.allclose(sum(legs), BIN)

        def wp(s):
            p_ = np.zeros(3)
            for k, lg in enumerate(legs):
                f = min(max(s * 3 - k, 0.0), 1.0)
                p_ = p_ + f * lg
            return p_
        wd2 = glow_dot(proj([0, 0, 0]), ROSE)
        wd2.add_updater(lambda m: m.move_to(proj(wp(sv.get_value()))))
        wt2 = always_redraw(lambda: VMobject().set_points_as_corners(
            [proj(wp(s)) for s in np.linspace(0, max(sv.get_value(), 1e-3), 45)]).set_stroke(ROSE, 4, 0.9))
        rs1 = readout("x = (2; 1; 0): đường cũ.   x = (3; 2; −1):  3a₁ + 2a₂ − a₃", READ_Y, 24, TXT)
        self.play(FadeIn(rs1), run_time=0.4)
        self.add(wt2, wd2)
        self.play(sv.animate.set_value(1.0), run_time=6.0, rate_func=linear)
        self.play(flash(proj(BIN), MINT), run_time=0.6)
        rs2 = readout("= (3 − 1; 2 − 1; 3 + 2 − 2) = (2; 1; 3)  ✓", READ2_Y, 26, MINT)
        self.play(FadeIn(rs2), run_time=0.4)
        self.wait(2.0)
        rs3 = readout("mọi nghiệm: x = (2; 1; 0) + t·(1; 1; −1),  t tuỳ ý", READ2_Y - 0.6, 26, ACC)
        self.play(FadeIn(rs3), run_time=0.4)
        self.wait(3.0)
        wd2.clear_updaters()
        wt2.clear_updaters()
        self.play(FadeOut(VGroup(wd2, wt2, rs1, rs2, rs3)), run_time=0.5)

        # ----- hạng 1 và hạng 3 -----
        Bt.mark("rank1")
        dvec = np.array([1.0, 0.5, 1.0])
        M1 = np.column_stack([dvec, 2 * dvec, -dvec])
        assert np.linalg.matrix_rank(M1) == 1
        self.play(ReplacementTransform(cap, cap := caption("Ma trận khác: ba cột cùng phương, hạng 1")),
                  FadeOut(c1), FadeOut(c2), FadeOut(c3), FadeOut(pl), FadeOut(bd), run_time=0.6)
        e1c = [always_redraw(lambda v=v, c=c: arrow(proj([0, 0, 0]), proj(v), c, 6, 0.16))
               for v, c in ((dvec, ACC), (2 * dvec, SOFT), (-dvec, ROSE))]
        dl = always_redraw(lambda: DashedLine(proj(-2.2 * dvec), proj(2.4 * dvec), color=MINT, stroke_width=2.5))
        self.play(*[FadeIn(m) for m in e1c], Create(dl), run_time=1.0)
        r11 = readout("cột (1; 0,5; 1), (2; 1; 2), (−1; −0,5; −1):  C(A) là một đường thẳng", READ_Y, 23, TXT)
        self.play(FadeIn(r11), run_time=0.4)
        t1 = ValueTracker(0.0)

        def xo(t):
            return 0.7 * np.array([np.cos(1.7 * t), np.sin(1.3 * t), np.sin(0.9 * t + 1)])
        dd1 = glow_dot(proj(M1 @ xo(0)), ACC)
        dd1.add_updater(lambda m: m.move_to(proj(M1 @ xo(t1.get_value()))))
        self.add(dd1)
        self.play(t1.animate.set_value(8.0), run_time=6.0, rate_func=linear)
        r12 = readout("x chạy khắp nơi, Ax chỉ trượt dọc đường: dim C(A) = 1", READ2_Y, 25, MINT)
        self.play(FadeIn(r12), run_time=0.4)
        self.wait(2.5)
        for m in [*e1c, dl, dd1]:
            m.clear_updaters()
        self.play(FadeOut(VGroup(*e1c, dl, dd1, r11, r12)), run_time=0.5)

        Bt.mark("rank3")
        M3 = np.array([[1.0, 0, 0.5], [0, 1.0, 0.5], [0, 0, 1.0]])
        self.play(ReplacementTransform(cap, cap := caption("Hạng 3: ba cột độc lập, C(A) là cả không gian")), run_time=0.6)
        e3c = [always_redraw(lambda v=M3[:, k], c=c: arrow(proj([0, 0, 0]), proj(1.5 * v), c, 6, 0.16))
               for k, c in zip(range(3), (ACC, SOFT, ROSE))]
        self.play(*[FadeIn(m) for m in e3c], run_time=0.8)
        CUBE8 = [np.array([x_, y_, z_]) for x_ in (-1, 1) for y_ in (-1, 1) for z_ in (-1, 1)]
        ED = [(i, j) for i in range(8) for j in range(i + 1, 8) if np.sum(np.abs(CUBE8[i] - CUBE8[j])) == 2]
        gv = ValueTracker(0.0)

        def box3():
            Mg = (1 - gv.get_value()) * np.eye(3) + gv.get_value() * M3
            return VGroup(*[Line(proj(0.9 * Mg @ CUBE8[i]), proj(0.9 * Mg @ CUBE8[j]), color=MINT, stroke_width=2.5,
                                 stroke_opacity=0.8) for i, j in ED])
        bx3 = always_redraw(box3)
        self.play(FadeIn(bx3), run_time=0.6)
        self.play(gv.animate.set_value(1.0), run_time=3.0, rate_func=smooth_rf)
        r31 = readout("A = [1 0 ½; 0 1 ½; 0 0 1]: khối lập phương thành khối hộp, không bẹp", READ_Y, 23, TXT)
        self.play(FadeIn(r31), run_time=0.4)
        self.wait(2.0)
        r32 = readout("mọi b đều đạt được: Ax = b luôn có đúng một nghiệm", READ2_Y, 25, MINT)
        self.play(FadeIn(r32), run_time=0.4)
        self.wait(3.0)
        for m in [*e3c, bx3]:
            m.clear_updaters()
        self.play(FadeOut(VGroup(*e3c, bx3, r31, r32)), FadeIn(c1), FadeIn(c2), FadeIn(c3), FadeIn(pl), FadeIn(bd),
                  run_time=0.8)

        # ----- phép thử nhanh bằng pháp tuyến -----
        Bt.mark("normaltest")
        self.play(ReplacementTransform(cap, cap := caption("Phép thử nhanh: b nằm trong C(A) ⇔ n · b = 0")), run_time=0.6)
        for v in ([2, 1, 3], [3, -1, 2]):
            assert np.isclose(NRM @ np.array(v, float), 0)
        assert np.allclose(3 * a1 - 1 * a2, [3, -1, 2]) and not np.isclose(NRM @ BOUT, 0)
        tl = [("n = (1; 1; −1) vuông góc với a₁, a₂, a₃", TXT),
              ("b = (2; 1; 3):  2 + 1 − 3 = 0  ⇒  nằm trong", MINT),
              ("b = (1; 1; 0):  1 + 1 − 0 = 2 ≠ 0  ⇒  nằm ngoài", ROSE),
              ("b = (3; −1; 2):  3 − 1 − 2 = 0  ⇒  b = 3a₁ − a₂", ACC)]
        to = []
        for k, (t_, c_) in enumerate(tl):
            o = readout(t_, READ_Y - 0.6 * k, 25, c_)
            to.append(o)
            self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(1.8)
        self.wait(1.0)
        self.play(FadeOut(VGroup(*to)), run_time=0.5)

        # ----- câu đố -----
        Bt.mark("puzzle")
        q = fit(Text("Với a₁, a₂, a₃ như trên, số k nào để\nb = (1; 2; k) nằm trong không gian cột?",
                     font=FONT, font_size=30, color=TXT, line_spacing=1.25), 8.2).move_to([0, -3.0, 0])
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), FadeOut(bd), run_time=0.8)
        kd = ValueTracker(-1.0)
        qd = glow_dot(proj([1, 2, -1]), ACC)
        qd.add_updater(lambda m: m.move_to(proj([1, 2, kd.get_value()])))
        self.add(qd)
        self.play(kd.animate.set_value(2.0), run_time=5.0, rate_func=smooth_rf)
        self.play(kd.animate.set_value(0.0), run_time=4.0, rate_func=smooth_rf)
        self.wait(9.0)
        Bt.save()
