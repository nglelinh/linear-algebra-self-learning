"""Reel row-column-picture (Chương 02): một hệ phương trình, hai cách nhìn.
Hệ 2x − y = 1, x + y = 5 có nghiệm (2, 3). Render:
manim -qh --fps 30 --disable_caching row_column_picture.py RowColumnPicture"""
from la_theme import *

PL = Plane2D(C=(0, 2.2, 0), U=0.6, R=6.0)
P = PL.P
C1, C2, BV = np.array([2.0, 1.0]), np.array([-1.0, 1.0]), np.array([1.0, 5.0])
assert np.allclose(np.linalg.solve(np.c_[C1, C2], BV), [2, 3])


def vn(x, d=1):
    s = f"{x:.{d}f}"
    if float(s) == 0:
        s = s.lstrip("-")
    return s.replace(".", ",").replace("-", "−")


def line_seg(n, c, R=5.9):
    """Đường n·(x, y) = c, cắt theo khung."""
    n = np.asarray(n, float)
    p0 = c * n / np.dot(n, n)
    return clip_line(p0, np.array([-n[1], n[0]]), R)


class RowColumnPicture(Scene):
    def construct(self):
        Bt = Beats(self, "row-column-picture")
        self.add(background())
        ttl = title("Một hệ phương trình, hai cách nhìn", 46)
        g0 = PL.static_grid(opacity=0.14)
        sysA = readout("2x − y = 1", READ_Y, 36, ACC)
        sysB = readout("x + y = 5", READ2_Y, 36, SOFT)

        Bt.mark("hook")
        cap = caption("Tìm x, y thoả cả hai phương trình")
        self.play(FadeIn(g0), FadeIn(ttl), FadeIn(cap), FadeIn(sysA), FadeIn(sysB), run_time=1.2)
        self.wait(4.0)

        # ----- cách nhìn hàng: bút vẽ hai đường thẳng -----
        Bt.mark("row1")
        self.play(ReplacementTransform(cap, cap := caption("Cách nhìn hàng: mỗi phương trình là một đường thẳng")),
                  run_time=0.6)
        A1, B1 = line_seg([2, -1], 1)
        A2, B2 = line_seg([1, 1], 5)
        pen1 = Pen(lambda s: P(A1 + (B1 - A1) * s / 4.0), color=ACC, trail=0.5, lit_width=3.5)
        self.add(*pen1.mobs())
        self.play(pen1.s.animate.set_value(4.0), Indicate(sysA, color=ACC, scale_factor=1.08), run_time=4.0,
                  rate_func=linear)
        Bt.mark("row2")
        pen2 = Pen(lambda s: P(A2 + (B2 - A2) * s / 4.0), color=SOFT, trail=0.5, lit_width=3.5)
        self.add(*pen2.mobs())
        self.play(pen2.s.animate.set_value(4.0), Indicate(sysB, color=SOFT, scale_factor=1.08), run_time=4.0,
                  rate_func=linear)
        for m in [pen1.dot, pen1.trail, pen2.dot, pen2.trail]:
            m.clear_updaters()
        self.remove(pen1.dot, pen1.trail, pen2.dot, pen2.trail)

        # điểm trượt trên đường thứ nhất, đo vế trái phương trình hai
        Bt.mark("search")
        xs = ValueTracker(-0.5)
        sd = always_redraw(lambda: glow_dot(P(xs.get_value(), 2 * xs.get_value() - 1),
                                            MINT if abs(3 * xs.get_value() - 1 - 5) < 0.06 else ROSE))
        live = live_text(lambda: f"trên đường 1: x = {vn(xs.get_value())},  y = {vn(2 * xs.get_value() - 1)}"
                                 f"   →   x + y = {vn(3 * xs.get_value() - 1)}", READ2_Y, 28,
                         MINT if False else TXT)
        self.play(ReplacementTransform(cap, cap := caption("Đi dọc đường 1, chờ đến khi x + y = 5")),
                  FadeOut(sysB), FadeIn(live), FadeIn(sd), run_time=0.8)
        self.play(xs.animate.set_value(3.3), run_time=6.5, rate_func=smooth_rf)
        self.play(xs.animate.set_value(2.0), run_time=4.0, rate_func=smooth_rf)
        live.clear_updaters()
        sol = readout("giao điểm (x, y) = (2, 3)", READ2_Y, 32, MINT)
        self.play(flash(P(2, 3), MINT, r_max=1.0), ReplacementTransform(live, sol), run_time=0.9)
        self.wait(2.0)

        # ----- cách nhìn cột -----
        Bt.mark("column")
        sd.clear_updaters()
        rows = VGroup(pen1.lit, pen2.lit)
        for m in rows:
            m.clear_updaters()
        vec_eq = readout("x · (2; 1) + y · (−1; 1) = (1; 5)", READ_Y, 32, TXT)
        self.play(ReplacementTransform(cap, cap := caption("Cách nhìn cột: ghép hai cột để được vế phải")),
                  rows.animate.set_stroke(opacity=0.12), FadeOut(sd), FadeOut(sol), ReplacementTransform(sysA, vec_eq),
                  run_time=1.0)
        st = {"x": 1.0, "y": 0.0, "b": BV.copy()}
        c1 = arrow(P(0, 0), P(C1), ACC)
        c2 = arrow(P(0, 0), P(C2), SOFT)
        star = Star(5, outer_radius=0.17, color=ROSE, fill_opacity=1).move_to(P(BV))
        l1 = Text("cột 1", font=FONT, font_size=24, color=ACC).move_to(P(C1) + RIGHT * 0.55 + DOWN * 0.1)
        l2 = Text("cột 2", font=FONT, font_size=24, color=SOFT).move_to(P(C2) + LEFT * 0.6)
        lb = Text("b", font=FONT, font_size=28, color=ROSE).move_to(P(BV) + RIGHT * 0.35)
        self.play(GrowArrow(c1), GrowArrow(c2), FadeIn(l1), FadeIn(l2), FadeIn(star), FadeIn(lb), run_time=1.2)
        self.wait(1.5)

        Bt.mark("combine")
        xa = always_redraw(lambda: arrow(P(0, 0), P(st["x"] * C1), ACC))
        ya = always_redraw(lambda: arrow(P(st["x"] * C1), P(st["x"] * C1 + st["y"] * C2), SOFT))
        live2 = live_text(lambda: f"x = {vn(st['x'])}   y = {vn(st['y'])}   →   "
                                  f"({vn((st['x'] * C1 + st['y'] * C2)[0])}; {vn((st['x'] * C1 + st['y'] * C2)[1])})",
                          READ2_Y, 30, ACC)
        self.play(FadeOut(c1), FadeOut(c2), FadeIn(xa), FadeIn(ya), FadeIn(live2), run_time=0.6)
        tx = ValueTracker(1.0)
        tx.add_updater(lambda m: st.__setitem__("x", m.get_value()))
        ty = ValueTracker(0.0)
        ty.add_updater(lambda m: st.__setitem__("y", m.get_value()))
        self.add(tx, ty)
        self.play(tx.animate.set_value(2.0), run_time=3.0, rate_func=smooth_rf)
        self.play(ty.animate.set_value(3.0), run_time=4.0, rate_func=smooth_rf)
        self.play(flash(P(BV), MINT, r_max=1.0), run_time=0.9)
        sk = SkewGrid(PL, lambda: (C1, C2), K=6, opacity=0.35, R=5.9)
        self.play(FadeIn(sk), run_time=1.5)
        r_same = readout("cùng một nghiệm: x = 2, y = 3", READ2_Y, 32, MINT)
        live2.clear_updaters()
        self.play(ReplacementTransform(live2, r_same), run_time=0.6)
        self.wait(2.5)

        # vế phải chạy đi: hệ số đi theo
        Bt.mark("move_b")
        M = np.c_[C1, C2]
        bt = ValueTracker(0.0)
        bpath = lambda u: BV + np.array([2.5 * np.sin(2 * np.pi * u), -2.5 + 2.5 * np.cos(2 * np.pi * u)]) * 1.0  # noqa: E731

        def follow(m):
            b = bpath(m.get_value())
            st["b"] = b
            st["x"], st["y"] = np.linalg.solve(M, b)
        bt.add_updater(follow)
        tx.clear_updaters()
        ty.clear_updaters()
        star.add_updater(lambda m: m.move_to(P(st["b"])))
        lb.add_updater(lambda m: m.move_to(P(st["b"]) + RIGHT * 0.35))
        live3 = live_text(lambda: f"b = ({vn(st['b'][0])}; {vn(st['b'][1])})   →   x = {vn(st['x'])},  "
                                  f"y = {vn(st['y'])}", READ2_Y, 30, ACC)
        self.add(bt)
        self.play(ReplacementTransform(cap, cap := caption("Đổi vế phải b: luôn tìm được x, y")),
                  ReplacementTransform(r_same, live3), run_time=0.6)
        self.play(bt.animate.set_value(1.0), run_time=13.0, rate_func=linear)
        bt.clear_updaters()
        star.clear_updaters()
        lb.clear_updaters()
        live3.clear_updaters()
        self.wait(1.0)

        # ----- trường hợp suy biến: quay đường 2 -----
        Bt.mark("singular_row")
        sk.clear_updaters()
        self.play(FadeOut(VGroup(sk, xa, ya, star, lb, l1, l2, live3, vec_eq)), rows.animate.set_stroke(opacity=1.0),
                  ReplacementTransform(cap, cap := caption("Nếu đường 2 quay dần cho song song với đường 1?")),
                  run_time=1.0)
        xa.clear_updaters()
        ya.clear_updaters()
        sl = ValueTracker(-1.0)
        self.remove(pen2.lit)
        l2m = always_redraw(lambda: Line(P(line_seg([-sl.get_value(), 1], 5)[0]),
                                         P(line_seg([-sl.get_value(), 1], 5)[1]), color=SOFT, stroke_width=3.5))
        ip = lambda: np.array([6 / (2 - sl.get_value()), 2 * 6 / (2 - sl.get_value()) - 1])  # noqa: E731
        idot = always_redraw(lambda: glow_dot(P(ip()), MINT).set_opacity(1 if max(abs(ip())) < 5.8 else 0))
        live4 = live_text(lambda: (f"đường 2: y = 5 + {vn(sl.get_value(), 2)}·x    giao điểm x = "
                                   f"{vn(6 / (2 - sl.get_value()))}") if sl.get_value() < 1.995 else
                          "song song: không có giao điểm", READ2_Y, 28, TXT)
        self.add(l2m, idot, live4)
        self.play(sl.animate.set_value(1.0), run_time=6.0, rate_func=smooth_rf)
        self.play(sl.animate.set_value(2.0), run_time=7.0, rate_func=lambda x: 1 - (1 - x) ** 2)
        live4.clear_updaters()
        r_no = readout("2x − y = 1  và  2x − y = −5:  vô nghiệm", READ2_Y, 28, WARN)
        self.play(ReplacementTransform(live4, r_no), run_time=0.6)
        assert abs(np.linalg.det(np.array([[2, -1], [2, -1]]))) < 1e-12 and abs(2 * 1 - (2 * 1 + 5)) == 5
        self.wait(1.5)

        Bt.mark("singular_col")
        l2m.clear_updaters()
        idot.clear_updaters()
        q1, q2, qb = np.array([2.0, 2.0]), np.array([-1.0, -1.0]), np.array([1.0, -5.0])
        span_l = Line(P(clip_line(np.zeros(2), q1, 5.9)[0]), P(clip_line(np.zeros(2), q1, 5.9)[1]), color=ACC,
                      stroke_width=2).set_opacity(0.5)
        qa1, qa2 = arrow(P(0, 0), P(q1), ACC), arrow(P(0, 0), P(q2), SOFT)
        qstar = Star(5, outer_radius=0.17, color=WARN, fill_opacity=1).move_to(P(qb))
        r_col = readout("hai cột (2; 2), (−1; −1) cùng phương: b = (1; −5) nằm ngoài", READ_Y, 28, WARN)
        self.play(FadeOut(VGroup(rows, l2m, idot)),
                  ReplacementTransform(cap, cap := caption("Nhìn theo cột: hai cột cùng phương, không với tới b")),
                  Create(span_l), GrowArrow(qa1), GrowArrow(qa2), FadeIn(r_col), run_time=1.2)
        qlab = Text("b", font=FONT, font_size=28, color=WARN).move_to(P(qb) + RIGHT * 0.4)
        self.play(FadeIn(qstar), FadeIn(qlab), run_time=0.6)
        sp = Pen(lambda s: P(q1 * (-1.4 + 2.8 * (0.5 - 0.5 * np.cos(2 * np.pi * s / 6.0)))), color=ACC, trail=0.7,
                 lit=False)
        self.add(*sp.mobs())
        self.play(sp.s.animate.set_value(6.0), run_time=6.0, rate_func=linear)
        self.wait(1.0)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        f0 = Text("A x = b", font=FONT, font_size=46, color=ACC)
        f1 = Text("Hàng: giao các đường thẳng", font=FONT, font_size=34, color=TXT)
        f2 = Text("Cột: x · cột₁ + y · cột₂ = b", font=FONT, font_size=34, color=TXT)
        f3 = Text("det A = 0: hai cách nhìn cùng suy biến", font=FONT, font_size=30, color=WARN)
        card = fit(VGroup(f0, f1, f2, f3).arrange(DOWN, buff=0.45), 7.4).move_to([0, 2.2, 0])
        box = SurroundingRectangle(card, buff=0.45, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.92)
        for m in sp.mobs():
            m.clear_updaters()
        self.play(FadeOut(VGroup(*sp.mobs(), span_l, qa1, qa2, qstar, qlab, r_col, r_no)),
                  ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeIn(box), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(f) for f in card], lag_ratio=0.6), run_time=2.8)
        self.wait(6.0)

        # ================= PHẦN MỞ RỘNG (≥ 3 phút) =================
        old_all = Group(*[m_ for m_ in self.mobjects if not isinstance(m_, ImageMobject) and m_ is not ttl and m_ is not cap])
        keep_back = Group(*[m_ for m_ in old_all if m_ is not box and m_ is not card and all(m_ is not f_ for f_ in card)])
        sol_pt = np.array([2.0, 3.0])

        def eqline(a_, b_, c_, col, w=4):
            seg = line_seg([a_, b_], c_)
            return Line(P(seg[0]), P(seg[1]), color=col, stroke_width=w)

        # ----- khử Gauss trong cách nhìn hàng -----
        Bt.mark("elim_row")
        self.play(ReplacementTransform(cap, cap := caption("Khử Gauss nhìn theo hàng: đường 2 quay quanh nghiệm")),
                  FadeOut(old_all), run_time=0.8)
        gg = PL.static_grid(opacity=0.14)
        self.add(gg)
        L1 = eqline(2, -1, 1, ACC)
        ev = ValueTracker(0.0)

        def coef2():
            s_ = ev.get_value()
            return (1 - s_) * np.array([1.0, 1.0, 5.0]) + s_ * np.array([0.0, 1.5, 4.5])
        L2 = always_redraw(lambda: eqline(*coef2(), SOFT))
        sdot = glow_dot(P(sol_pt), MINT)
        self.play(Create(L1), Create(L2), FadeIn(sdot), run_time=1.0)
        e1 = readout("hàng 1:  2x − y = 1", READ_Y, 28, ACC)
        e2 = live_text(lambda: f"hàng 2:  {vn(coef2()[0], 2)}x + {vn(coef2()[1], 2)}y = {vn(coef2()[2], 2)}", READ2_Y, 28, SOFT)
        self.play(FadeIn(e1), FadeIn(e2), run_time=0.4)
        self.wait(1.0)
        rr = readout("h₂ − ½·h₁:  x biến mất, còn  1,5y = 4,5  ⇒  y = 3", READ2_Y - 0.6, 26, MINT)
        self.play(ev.animate.set_value(1.0), run_time=4.0, rate_func=smooth_rf)
        self.play(FadeIn(rr), run_time=0.4)
        self.wait(2.0)
        L2.clear_updaters()
        e2.clear_updaters()
        fv = ValueTracker(0.0)

        def coef1():
            s_ = fv.get_value()
            return (1 - s_) * np.array([2.0, -1.0, 1.0]) + s_ * np.array([2.0, 0.0, 4.0])
        L1b = always_redraw(lambda: eqline(*coef1(), ACC))
        self.remove(L1)
        self.add(L1b)
        rr2 = readout("thế ngược h₁ + ⅔·h₂:  2x = 4  ⇒  x = 2: đường 1 thành thẳng đứng", READ2_Y - 1.2, 24, ACC)
        self.play(fv.animate.set_value(1.0), FadeIn(rr2), run_time=3.5, rate_func=smooth_rf)
        rr3 = readout("phép biến đổi hàng không làm dời giao điểm (2; 3)", READ2_Y - 1.8, 25, TXT)
        self.play(FadeIn(rr3), flash(P(sol_pt), MINT), run_time=0.6)
        self.wait(2.5)
        L1b.clear_updaters()
        self.play(FadeOut(VGroup(L1b, L2, e1, e2, rr, rr2, rr3)), run_time=0.5)

        # ----- cùng phép khử nhìn theo cột -----
        Bt.mark("elim_col")
        self.play(ReplacementTransform(cap, cap := caption("Nhìn theo cột: các cột đổi, nhưng hệ số 2 và 3 giữ nguyên")),
                  FadeOut(sdot), run_time=0.6)
        cv_ = ValueTracker(0.0)

        def cols():
            s_ = cv_.get_value()
            c1 = (1 - s_) * C1 + s_ * np.array([2.0, 0.0])
            c2 = (1 - s_) * C2 + s_ * np.array([-1.0, 1.5])
            return c1, c2
        cg = always_redraw(lambda: VGroup(
            arrow(P(0, 0), P(2 * cols()[0]), ACC, 6, 0.16),
            arrow(P(2 * cols()[0]), P(2 * cols()[0] + 3 * cols()[1]), SOFT, 6, 0.16),
            glow_dot(P(2 * cols()[0] + 3 * cols()[1]), ROSE)))
        self.play(FadeIn(cg), run_time=0.6)
        lc_ = live_text(lambda: f"2·({vn(cols()[0][0], 2)}; {vn(cols()[0][1], 2)}) + 3·({vn(cols()[1][0], 2)}; {vn(cols()[1][1], 2)}) = ({vn((2 * cols()[0] + 3 * cols()[1])[0], 2)}; {vn((2 * cols()[0] + 3 * cols()[1])[1], 2)})",
                        READ_Y, 26, TXT)
        self.play(FadeIn(lc_), run_time=0.4)
        self.wait(1.0)
        self.play(cv_.animate.set_value(1.0), run_time=4.0, rate_func=smooth_rf)
        rc1 = readout("sau khử: cột (2; 0), (−1; 1,5), vế phải (1; 4,5)", READ2_Y, 26, MINT)
        self.play(FadeIn(rc1), run_time=0.4)
        self.wait(2.0)
        rc2 = readout("thành phần thứ hai: 0·2 + 1,5·3 = 4,5 — chỉ còn một ẩn y", READ2_Y - 0.6, 25, ACC)
        self.play(FadeIn(rc2), run_time=0.4)
        self.wait(2.5)
        cg.clear_updaters()
        lc_.clear_updaters()
        self.play(FadeOut(VGroup(cg, lc_, rc1, rc2)), run_time=0.5)

        # ----- quy tắc Cramer: tỉ số diện tích -----
        Bt.mark("cramer")
        self.play(ReplacementTransform(cap, cap := caption("Quy tắc Cramer: nghiệm là tỉ số hai diện tích")), run_time=0.6)
        par0 = Polygon(P(0, 0), P(C1), P(C1 + C2), P(C2), color=ACC, fill_color=ACC, fill_opacity=0.25, stroke_width=2.5)
        self.play(FadeIn(par0), run_time=0.6)
        rk1 = readout("hình bình hành của hai cột: diện tích = det A = 2·1 − (−1)·1 = 3", READ_Y, 25, ACC)
        self.play(FadeIn(rk1), run_time=0.4)
        self.wait(2.0)
        par1 = Polygon(P(0, 0), P(BV), P(BV + C2), P(C2), color=MINT, fill_color=MINT, fill_opacity=0.25, stroke_width=2.5)
        self.play(ReplacementTransform(par0.copy(), par1), run_time=1.2)
        rk2 = readout("thay cột 1 bằng b:  det [1 −1; 5 1] = 1 + 5 = 6  ⇒  x = 6/3 = 2", READ2_Y, 25, MINT)
        self.play(FadeIn(rk2), run_time=0.4)
        self.wait(2.5)
        par2 = Polygon(P(0, 0), P(C1), P(C1 + BV), P(BV), color=ROSE, fill_color=ROSE, fill_opacity=0.25, stroke_width=2.5)
        self.play(ReplacementTransform(par1, par2), run_time=1.2)
        rk3 = readout("thay cột 2 bằng b:  det [2 1; 1 5] = 10 − 1 = 9  ⇒  y = 9/3 = 3", READ2_Y - 0.6, 25, ROSE)
        self.play(FadeIn(rk3), run_time=0.4)
        self.wait(3.0)
        assert abs(np.linalg.det(np.c_[BV, C2]) - 6) < 1e-9 and abs(np.linalg.det(np.c_[C1, BV]) - 9) < 1e-9
        self.play(FadeOut(VGroup(par0, par2, rk1, rk2, rk3)), run_time=0.5)

        # ----- thêm phương trình thứ ba -----
        Bt.mark("third")
        self.play(ReplacementTransform(cap, cap := caption("Thêm phương trình thứ ba: ba đường có chung một điểm không?")),
                  run_time=0.6)
        La = eqline(2, -1, 1, ACC)
        Lb = eqline(1, 1, 5, SOFT)
        tv = ValueTracker(-1.0)
        Lc = always_redraw(lambda: eqline(1, -1, tv.get_value(), ROSE))
        self.play(Create(La), Create(Lb), Create(Lc), run_time=1.2)
        lt_ = live_text(lambda: f"x − y = {vn(tv.get_value(), 1)}", READ_Y, 30, ROSE)
        self.play(FadeIn(lt_), run_time=0.4)
        rt1 = readout("x − y = −1 đi qua (2; 3): cả ba đường gặp nhau, hệ vẫn có nghiệm", READ2_Y, 24, MINT)
        self.play(FadeIn(rt1), flash(P(sol_pt), MINT), run_time=0.6)
        self.wait(2.0)
        self.play(tv.animate.set_value(1.5), run_time=3.5, rate_func=smooth_rf)
        rt2 = readout("đổi vế phải: ba đường tạo thành tam giác, không có điểm chung", READ2_Y - 0.6, 24, WARN)
        self.play(FadeIn(rt2), run_time=0.4)
        self.wait(2.0)
        rt3 = readout("theo cột: b = (1; 5; 1,5) nằm ngoài mặt phẳng của hai cột trong 3 chiều", READ2_Y - 1.2, 23, TXT)
        self.play(FadeIn(rt3), run_time=0.4)
        self.wait(3.0)
        Lc.clear_updaters()
        lt_.clear_updaters()
        self.play(FadeOut(VGroup(La, Lb, Lc, lt_, rt1, rt2, rt3, gg)), run_time=0.5)

        # ----- cách nhìn thứ ba: x = A⁻¹ b -----
        Bt.mark("inverse")
        A_ = np.c_[C1, C2]
        Ai = np.linalg.inv(A_)
        assert np.allclose(Ai @ BV, sol_pt) and np.allclose(3 * Ai, [[1, 1], [-1, 2]])
        self.play(ReplacementTransform(cap, cap := caption("Cách nhìn thứ ba: x = A⁻¹ b")), FadeIn(gg), run_time=0.6)
        iv = ValueTracker(0.0)

        def ipt():
            s_ = iv.get_value()
            M_ = (1 - s_) * np.eye(2) + s_ * Ai
            return M_ @ BV
        iarr = always_redraw(lambda: arrow(P(0, 0), P(ipt()), ROSE, 6, 0.16))
        idot = always_redraw(lambda: glow_dot(P(ipt()), ROSE))
        self.play(FadeIn(iarr), FadeIn(idot), run_time=0.5)
        ri0 = readout("A = [2 −1; 1 1],  det A = 3,  A⁻¹ = ⅓·[1 1; −1 2]", READ_Y, 26, ACC)
        self.play(FadeIn(ri0), run_time=0.4)
        self.wait(1.5)
        self.play(iv.animate.set_value(1.0), run_time=3.5, rate_func=smooth_rf)
        ri1 = readout("A⁻¹·(1; 5) = ⅓·(1 + 5; −1 + 10) = (2; 3): đúng giao điểm", READ2_Y, 25, MINT)
        self.play(FadeIn(ri1), flash(P(sol_pt), MINT), run_time=0.6)
        self.wait(2.0)
        ri2 = readout("A⁻¹ chỉ tồn tại khi det A ≠ 0 — đúng lúc hai cách nhìn còn một nghiệm", READ2_Y - 0.6, 23, TXT)
        self.play(FadeIn(ri2), run_time=0.4)
        self.wait(2.5)
        iarr.clear_updaters()
        idot.clear_updaters()
        self.play(FadeOut(VGroup(iarr, idot, ri0, ri1, ri2, gg)), run_time=0.5)
        self.play(FadeIn(keep_back), run_time=0.6)

        # ----- câu đố -----
        Bt.mark("puzzle")
        kk = ValueTracker(2.0)
        pl1 = Line(P(line_seg([1, 2], 3)[0]), P(line_seg([1, 2], 3)[1]), color=ACC, stroke_width=3.5)
        pl2 = always_redraw(lambda: Line(P(line_seg([2, 4], kk.get_value())[0]),
                                         P(line_seg([2, 4], kk.get_value())[1]), color=SOFT, stroke_width=3.5))
        q = fit(Text("x + 2y = 3\n2x + 4y = k\nk bằng bao nhiêu thì hệ có vô số nghiệm?", font=FONT, font_size=32,
                     color=TXT, line_spacing=1.2), 8.2).move_to([0, -2.7, 0])
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)), Create(pl1), FadeIn(pl2),
                  FadeIn(q), run_time=1.0)
        self.play(kk.animate.set_value(14.0), run_time=7.0, rate_func=smooth_rf)
        self.play(kk.animate.set_value(-4.0), run_time=8.0, rate_func=smooth_rf)
        self.wait(4.0)
        Bt.save()


def smooth_rf(x):
    return smooth(x)
