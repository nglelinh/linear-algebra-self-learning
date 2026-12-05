"""Reel least-squares-two-views (Chương 08, bài 08-01): bình phương tối thiểu, đường thẳng và hình chiếu.
Bốn điểm (0; 1), (1; 2), (2; 2), (3; 4). Đường tốt nhất y = 0,9 + 0,9 t, tổng bình phương 0,7.
Khung dưới: b ∈ R⁴ vẽ theo toạ độ thật trên cơ sở trực chuẩn q₁, q₂ của C(A), cộng chiều cao |b − p|.
Render: manim -qh --fps 30 --disable_caching least_squares_two_views.py LeastSquaresTwoViews"""
from la_theme import *

T = np.array([0.0, 1.0, 2.0, 3.0])
Y0 = np.array([1.0, 2.0, 2.0, 4.0])
Y1 = np.array([1.0, 2.0, 2.0, 8.0])
A = np.column_stack([np.ones(4), T])


def lsq(y):
    return np.linalg.solve(A.T @ A, A.T @ y)


X0, X1 = lsq(Y0), lsq(Y1)
assert np.allclose(X0, [0.9, 0.9]) and np.allclose(X1, [0.1, 2.1])
assert np.isclose(np.sum((Y0 - A @ X0) ** 2), 0.7) and np.isclose(np.sum((Y1 - A @ X1) ** 2), 8.7)
assert np.allclose(A.T @ A, [[4, 6], [6, 14]]) and np.allclose(A.T @ Y0, [9, 18])
Q = np.column_stack([np.ones(4) / 2, (T - 1.5) / np.sqrt(5)])
assert np.allclose(Q.T @ Q, np.eye(2)) and np.allclose(Q @ (Q.T @ A), A)
XS1 = np.array([3.0, -0.3])
XS2 = np.array([0.2, 1.6])

ST = {"lam": 0.0, "x": XS1.copy()}


def gy():
    return Y0 + (Y1 - Y0) * ST["lam"]


def gx():
    return ST["x"]


def sse(x=None, y=None):
    x = gx() if x is None else x
    y = gy() if y is None else y
    return float(np.sum((y - A @ x) ** 2))


def nf(x, d=2):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


# khung trên: dữ liệu
SX, SY, Y_BASE = 1.8, 0.42, 2.0


def tp(t, y):
    return np.array([SX * (t - 1.5), Y_BASE + SY * y, 0.0])


# khung dưới: mặt phẳng C(A) theo toạ độ (u, v) = Qᵀ(.), chiều cao = phần vuông góc
O = np.array([-2.6, -1.35, 0.0])
S = 0.6
E1, E2, UP = np.array([1.0, 0, 0]), np.array([0.5, 0.38, 0]), np.array([0, 1.0, 0])


def bp(u, v, h=0.0):
    return O + S * (u * E1 + v * E2 + h * UP)


def b_pt():
    y = gy()
    u, v = Q.T @ y
    return bp(u, v, np.linalg.norm(y - Q @ (Q.T @ y)))


def p_pt():
    u, v = Q.T @ gy()
    return bp(u, v)


def ax_pt():
    u, v = Q.T @ (A @ gx())
    return bp(u, v)


class LeastSquaresTwoViews(Scene):
    def construct(self):
        Bt = Beats(self, "least-squares-two-views")
        self.add(background())
        ttl = title("Bình phương tối thiểu: hai góc nhìn", 46)
        drv = Mobject()
        self.add(drv)

        def frame_top():
            g = VGroup(Line(tp(-0.4, 0), tp(3.45, 0), color=TXT, stroke_width=2, stroke_opacity=0.5),
                       Line(tp(-0.4, 0), tp(-0.4, 8.6), color=TXT, stroke_width=2, stroke_opacity=0.5))
            for k in range(4):
                g.add(Text(str(k), font=FONT, font_size=22, color=TXT).set_opacity(0.6)
                      .next_to(tp(k, 0), DOWN, 0.08))
            for k in (2, 4, 6, 8):
                g.add(Line(tp(-0.4, k), tp(3.45, k), color=TXT, stroke_width=1, stroke_opacity=0.12))
                g.add(Text(str(k), font=FONT, font_size=20, color=TXT).set_opacity(0.5)
                      .next_to(tp(-0.4, k), LEFT, 0.08))
            return g
        top = frame_top()
        dots = always_redraw(lambda: VGroup(*[glow_dot(tp(t, y), ACC) for t, y in zip(T, gy())]))

        def fit_line():
            c, d = gx()
            return Line(tp(-0.4, c - 0.4 * d), tp(3.45, c + 3.45 * d), color=MINT, stroke_width=4)
        OPS = {"res": ValueTracker(0.0), "sq": ValueTracker(0.0)}

        def residuals():
            g = VGroup()
            c, d = gx()
            for t, y in zip(T, gy()):
                yl = c + d * t
                g.add(Line(tp(t, y), tp(t, yl), color=ROSE, stroke_width=3,
                           stroke_opacity=OPS["res"].get_value()))
                r = abs(y - yl) * SY
                if r > 1e-3:
                    lo = min(y, yl)
                    g.add(Square(r).move_to(tp(t, lo) + np.array([r / 2, r / 2, 0]))
                          .set_stroke(ROSE, 1.5, 0.8 * OPS["sq"].get_value())
                          .set_fill(ROSE, 0.22 * OPS["sq"].get_value()))
            return g

        # ----- hook -----
        Bt.mark("hook")
        cap = caption("Đường thẳng nào đi gần bốn điểm này nhất?")
        self.play(FadeIn(ttl), FadeIn(cap), FadeIn(top), FadeIn(dots), run_time=1.2)
        r0 = readout("(0; 1)   (1; 2)   (2; 2)   (3; 4)", -2.9, 28, ACC)
        self.play(FadeIn(r0), run_time=0.6)
        self.wait(5.0)

        # ----- phần dư -----
        Bt.mark("residuals")
        self.play(ReplacementTransform(cap, cap := caption("Thử một đường: đo khoảng hở dọc tới từng điểm")),
                  run_time=0.6)
        ln = always_redraw(fit_line)
        res = always_redraw(residuals)
        self.play(FadeIn(ln), run_time=0.8)
        self.add(res)
        self.play(OPS["res"].animate.set_value(1.0), run_time=1.0)
        self.wait(2.0)
        self.play(ReplacementTransform(cap, cap := caption("Bình phương mỗi khoảng hở thành một hình vuông")),
                  OPS["sq"].animate.set_value(1.0), run_time=1.2)
        lv = live_text(lambda: f"y = {nf(gx()[0])} + {nf(gx()[1])}·t      tổng bình phương = {nf(sse())}",
                       -3.5, 26, ROSE)
        self.play(FadeIn(lv), run_time=0.6)
        self.wait(6.0)

        # ----- trượt đường thẳng -----
        Bt.mark("slide")
        self.play(ReplacementTransform(cap, cap := caption("Trượt đường thẳng cho tổng diện tích nhỏ nhất")),
                  run_time=0.6)
        s = ValueTracker(0.0)

        def path(x_start):
            return lambda v: X0 + (x_start - X0) * (1 - v) * np.array([np.cos(3 * v), 1.0])
        P = {"f": path(XS1)}
        drv.add_updater(lambda m: ST.__setitem__("x", P["f"](s.get_value())))
        self.play(s.animate.set_value(1.0), run_time=11.0, rate_func=smooth)
        self.play(flash(tp(1.5, 0.9 + 0.9 * 1.5), MINT), lv.animate.set_color(MINT), run_time=0.8)
        self.wait(4.0)

        # ----- góc nhìn vectơ -----
        Bt.mark("vector")
        self.play(ReplacementTransform(cap, cap := caption("Bốn số y ghép thành một vectơ b trong R⁴")),
                  FadeOut(r0), run_time=0.6)
        LU, LV = (-0.5, 7.2), (-1.2, 5.2)
        plane = Polygon(bp(LU[0], LV[0]), bp(LU[1], LV[0]), bp(LU[1], LV[1]), bp(LU[0], LV[1]),
                        stroke_color=SOFT, stroke_width=1.5, stroke_opacity=0.6, fill_color=SOFT, fill_opacity=0.12)
        plab = Text("C(A): mọi A x", font=FONT, font_size=22, color=SOFT).move_to(bp(6.0, -0.75))
        barr = always_redraw(lambda: arrow(O, b_pt(), ACC, 6))
        blab = always_redraw(lambda: Text("b", font=FONT, font_size=28, color=ACC).next_to(b_pt(), UP, 0.08))
        self.play(FadeIn(plane), FadeIn(plab), run_time=0.8)
        self.play(FadeIn(barr), FadeIn(blab), run_time=0.8)
        axd = always_redraw(lambda: glow_dot(ax_pt(), MINT))
        axl = always_redraw(lambda: Text("Ax", font=FONT, font_size=24, color=MINT).next_to(ax_pt(), DR, 0.05))
        rseg = always_redraw(lambda: Line(ax_pt(), b_pt(), color=ROSE, stroke_width=4))
        self.play(ReplacementTransform(cap, cap := caption("Mỗi đường thẳng là một điểm A x trên mặt phẳng")),
                  run_time=0.6)
        drv.clear_updaters()
        s.set_value(0.0)
        P["f"] = path(XS2)
        ST["x"] = XS2.copy()
        self.play(FadeIn(axd), FadeIn(axl), FadeIn(rseg), run_time=0.8)
        lv2 = live_text(lambda: f"|b − Ax| = √(tổng bình phương) = {nf(np.sqrt(sse()))}", -4.1, 26, ROSE)
        self.play(FadeIn(lv2), run_time=0.6)
        self.wait(3.0)
        drv.add_updater(lambda m: ST.__setitem__("x", P["f"](s.get_value())))
        self.play(s.animate.set_value(1.0), run_time=9.0, rate_func=smooth)
        drv.clear_updaters()
        ST["x"] = X0.copy()
        self.wait(1.5)

        # ----- vuông góc -----
        Bt.mark("perp")
        self.play(ReplacementTransform(cap, cap := caption("Gần nhất khi b − A x̂ vuông góc với mặt phẳng")),
                  run_time=0.6)
        sq = 0.16
        ram = VMobject().set_points_as_corners([p_pt() + sq * UP, p_pt() + sq * UP + sq * E1, p_pt() + sq * E1]) \
            .set_stroke(TXT, 2.5)
        self.play(FadeIn(ram), flash(p_pt(), MINT), lv2.animate.set_color(MINT), run_time=0.8)
        self.play(FadeOut(lv), run_time=0.4)
        r1 = readout("Aᵀ(b − A x̂) = 0:   [4 6; 6 14] x̂ = (9; 18)", -2.9, 26, TXT)
        r2 = readout("x̂ = (0,9; 0,9): y = 0,9 + 0,9 t,  tổng bình phương 0,7", -3.5, 26, MINT)
        self.play(FadeIn(r1), run_time=0.6)
        self.wait(2.0)
        self.play(FadeIn(r2), run_time=0.6)
        self.wait(4.5)
        Bt.mark("trial")
        # ví dụ số: một đường thử khác, cho thấy phần dư không vuông góc nếu không tối ưu
        s.set_value(1.0)
        P["f"] = path(XS1)
        drv.add_updater(lambda m: ST.__setitem__("x", P["f"](s.get_value())))
        self.play(ReplacementTransform(cap, cap := caption("Thử lại đường y = 3 − 0,3 t: phần dư không còn vuông góc")),
                  FadeOut(r1), FadeOut(r2), run_time=0.6)
        self.play(s.animate.set_value(0.0), run_time=3.0, rate_func=smooth)
        r4 = readout("Aᵀ(b − Ax) = (−1,2; 4,2) ≠ 0: chưa phải đường tốt nhất", -4.7, 26, ROSE)
        chk = A.T @ (Y0 - A @ XS1)
        assert np.allclose(chk, [-1.2, 4.2]), chk
        self.play(FadeIn(r4), run_time=0.6)
        self.wait(4.0)
        self.play(s.animate.set_value(1.0), FadeOut(r4), FadeIn(r1), FadeIn(r2),
                  ReplacementTransform(cap, cap := caption("Quay lại đường tốt nhất: phần dư vuông góc với mặt phẳng")),
                  run_time=2.5)
        self.wait(3.0)

        # ----- điểm ngoại lai -----
        Bt.mark("outlier")
        self.play(ReplacementTransform(cap, cap := caption("Kéo điểm cuối lên 8: đường thẳng bị kéo theo")),
                  FadeOut(r1), FadeOut(r2), FadeOut(ram), run_time=0.6)
        drv.clear_updaters()
        s.set_value(1.0)
        lam = ValueTracker(0.0)
        drv.add_updater(lambda m: (ST.__setitem__("lam", lam.get_value()), ST.__setitem__("x", lsq(gy()))))
        lv3 = live_text(lambda: f"y = {nf(gx()[0])} + {nf(gx()[1])}·t      tổng bình phương = {nf(sse())}",
                        -3.5, 26, ROSE)
        self.play(FadeIn(lv3), lv2.animate.set_color(ROSE), run_time=0.6)
        self.play(lam.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        drv.clear_updaters()
        ram2 = VMobject().set_points_as_corners([p_pt() + sq * UP, p_pt() + sq * UP + sq * E1, p_pt() + sq * E1]) \
            .set_stroke(TXT, 2.5)
        self.play(FadeIn(ram2), run_time=0.6)
        r3 = readout("một điểm xa kéo cả đường: bình phương phạt nặng khoảng hở lớn", -2.9, 24, WARN)
        self.play(FadeIn(r3), run_time=0.6)
        self.wait(8.0)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        f1 = Text("cực tiểu |b − A x|²  ⇔  b − A x̂ ⊥ C(A)", font=FONT, font_size=32, color=TXT)
        f2 = Text("AᵀA x̂ = Aᵀb", font=FONT, font_size=36, color=MINT)
        f3 = Text("A x̂ = hình chiếu của b lên C(A)", font=FONT, font_size=30, color=TXT)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.4), 7.6).move_to([0, -3.75, 0])
        box = SurroundingRectangle(card, buff=0.35, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.95)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeOut(r3), FadeOut(lv3), FadeOut(lv2),
                  FadeIn(box), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(f) for f in card], lag_ratio=0.6), run_time=2.4)
        self.wait(7.0)

        # ================= PHẦN MỞ RỘNG (≥ 3 phút) =================
        # ----- phần dư của đường tốt nhất -----
        Bt.mark("residvec")
        self.play(FadeOut(box), FadeOut(card), FadeOut(ram2),
                  ReplacementTransform(cap, cap := caption("Đưa điểm cuối về 4: nhìn kỹ phần dư của đường tốt nhất")),
                  run_time=0.8)
        lam_b = ValueTracker(1.0)
        drv.add_updater(lambda m: (ST.__setitem__("lam", lam_b.get_value()), ST.__setitem__("x", lsq(gy()))))
        self.play(lam_b.animate.set_value(0.0), run_time=3.0, rate_func=smooth)
        drv.clear_updaters()
        ST["lam"], ST["x"] = 0.0, X0.copy()
        E = Y0 - A @ X0
        assert np.allclose(E, [0.1, 0.2, -0.7, 0.4]) and np.isclose(E.sum(), 0) and np.isclose(T @ E, 0)
        ram3 = VMobject().set_points_as_corners([p_pt() + sq * UP, p_pt() + sq * UP + sq * E1, p_pt() + sq * E1]) \
            .set_stroke(TXT, 2.5)
        self.play(FadeIn(ram3), run_time=0.5)
        e_lines = [("e = b − A x̂ = (0,1; 0,2; −0,7; 0,4)", ROSE),
                   ("cột 1 · e = 0,1 + 0,2 − 0,7 + 0,4 = 0", TXT),
                   ("cột 2 · e = 0·0,1 + 1·0,2 + 2·(−0,7) + 3·0,4 = 0", TXT),
                   ("|e|² = 0,01 + 0,04 + 0,49 + 0,16 = 0,7  ✓", MINT)]
        eo = []
        for k, (t_, c_) in enumerate(e_lines):
            o = readout(t_, -2.9 - 0.6 * k, 24, c_)
            eo.append(o)
            self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(1.8)
        self.wait(1.5)

        # ----- đi qua điểm trung bình -----
        Bt.mark("centroid")
        self.play(FadeOut(VGroup(*eo)),
                  ReplacementTransform(cap, cap := caption("Tổng phần dư bằng 0 ⇒ đường đi qua điểm trung bình")),
                  run_time=0.6)
        mpt = glow_dot(tp(1.5, 2.25), WARN)
        self.play(FadeIn(mpt), flash(tp(1.5, 2.25), WARN), run_time=0.8)
        rc1 = readout("trung bình: t̄ = 1,5,  ȳ = (1 + 2 + 2 + 4)/4 = 2,25", -2.9, 25, WARN)
        rc2 = readout("0,9 + 0,9 · 1,5 = 2,25  ✓", -3.5, 26, MINT)
        self.play(FadeIn(rc1), run_time=0.4)
        self.wait(1.5)
        self.play(FadeIn(rc2), run_time=0.4)
        self.wait(1.0)
        # xoay đường quanh điểm trung bình: tổng bình phương chỉ tăng
        lvc = live_text(lambda: f"y = {nf(gx()[0])} + {nf(gx()[1])}·t      tổng bình phương = {nf(sse())}",
                        -4.1, 25, ROSE)
        self.play(FadeIn(lvc), run_time=0.4)
        ang = ValueTracker(0.0)

        def piv(a):
            d = 0.9 + 0.6 * np.sin(a)
            return np.array([2.25 - 1.5 * d, d])
        drv.add_updater(lambda m: ST.__setitem__("x", piv(ang.get_value())))
        self.play(ang.animate.set_value(2 * np.pi), run_time=6.0, rate_func=smooth)
        drv.clear_updaters()
        ST["x"] = X0.copy()
        self.wait(1.5)
        self.play(FadeOut(VGroup(rc1, rc2, lvc, mpt)), run_time=0.4)

        # ----- giải phương trình chuẩn -----
        Bt.mark("solve")
        self.play(ReplacementTransform(cap, cap := caption("Giải AᵀA x̂ = Aᵀb từng bước")), run_time=0.6)
        s_lines = [("4c + 6d = 9      6c + 14d = 18", TXT),
                   ("nhân pt 1 với 1,5:   6c + 9d = 13,5", SOFT),
                   ("trừ đi:   5d = 4,5   ⇒   d = 0,9", ACC),
                   ("4c = 9 − 6 · 0,9 = 3,6   ⇒   c = 0,9", MINT)]
        so = []
        for k, (t_, c_) in enumerate(s_lines):
            o = readout(t_, -2.9 - 0.6 * k, 25, c_)
            so.append(o)
            self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(2.0)
        self.play(flash(tp(1.5, 2.25), MINT), run_time=0.6)
        self.wait(1.0)
        self.play(FadeOut(VGroup(*so)), run_time=0.4)

        # ----- ma trận chiếu -----
        Bt.mark("pmat")
        PM = A @ np.linalg.inv(A.T @ A) @ A.T
        assert np.allclose(PM @ Y0, [0.9, 1.8, 2.7, 3.6]) and np.allclose(PM @ PM, PM)
        self.play(ReplacementTransform(cap, cap := caption("Ma trận chiếu P = A(AᵀA)⁻¹Aᵀ đưa b về A x̂")),
                  run_time=0.6)
        p_lines = [("P = (1/20) [14 8 2 −4; 8 6 4 2; 2 4 6 8; −4 2 8 14]", TXT),
                   ("P b = (0,9; 1,8; 2,7; 3,6): đúng các điểm trên đường thẳng", MINT),
                   ("P² = P: chiếu hai lần cũng như chiếu một lần", ACC)]
        po = []
        for k, (t_, c_) in enumerate(p_lines):
            o = readout(t_, -2.9 - 0.6 * k, 23, c_)
            po.append(o)
            self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(2.2)
        self.play(flash(p_pt(), MINT), run_time=0.6)
        self.wait(1.0)
        self.play(FadeOut(VGroup(*po)), run_time=0.4)

        # ----- thêm cột t²: parabol -----
        Bt.mark("parabola")
        A3 = np.column_stack([np.ones(4), T, T ** 2])
        X3 = np.linalg.solve(A3.T @ A3, A3.T @ Y0)
        assert np.allclose(X3, [1.15, 0.15, 0.25]) and np.isclose(np.sum((Y0 - A3 @ X3) ** 2), 0.45)
        self.play(ReplacementTransform(cap, cap := caption("Thêm cột t² vào A: khớp một parabol y = c + dt + et²")),
                  run_time=0.6)
        mix = ValueTracker(0.0)

        def curve():
            w = mix.get_value()
            co = (1 - w) * np.array([X0[0], X0[1], 0.0]) + w * X3
            return ParametricFunction(lambda t: tp(t, co[0] + co[1] * t + co[2] * t * t),
                                      t_range=[-0.4, 3.45, 0.05], color=WARN, stroke_width=4)
        cv = always_redraw(curve)
        self.play(FadeIn(cv), OPS["sq"].animate.set_value(0.0), run_time=0.6)
        self.play(mix.animate.set_value(1.0), run_time=3.0, rate_func=smooth)
        q_lines = [("AᵀA = [4 6 14; 6 14 36; 14 36 98],  Aᵀb = (9; 18; 46)", TXT),
                   ("x̂ = (1,15; 0,15; 0,25):  y = 1,15 + 0,15 t + 0,25 t²", WARN),
                   ("tổng bình phương 0,45 < 0,7: C(A) to hơn nên b gần hơn", MINT)]
        qo = []
        for k, (t_, c_) in enumerate(q_lines):
            o = readout(t_, -2.9 - 0.6 * k, 23, c_)
            qo.append(o)
            self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(2.2)
        self.wait(1.5)
        self.play(FadeOut(VGroup(*qo)), FadeOut(cv), FadeOut(ram3), OPS["sq"].animate.set_value(1.0),
                  FadeIn(ram2), run_time=0.8)
        lam_c = ValueTracker(0.0)
        drv.add_updater(lambda m: (ST.__setitem__("lam", lam_c.get_value()), ST.__setitem__("x", lsq(gy()))))
        self.play(lam_c.animate.set_value(1.0), run_time=2.0, rate_func=smooth)
        drv.clear_updaters()

        # ----- câu đố -----
        Bt.mark("puzzle")
        q = fit(Text("Ba điểm (0; 0), (1; 1), (2; 1).\nĐường thẳng bình phương tối thiểu là gì?",
                     font=FONT, font_size=30, color=TXT, line_spacing=1.25), 8.2).move_to([0, -3.4, 0])
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        self.wait(15.0)
        Bt.save()
