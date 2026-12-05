"""Reel pivot-rounding (Chương 02): phần tử chốt nhỏ làm mất độ chính xác.
Hệ 0,0001x + y = 1, x + y = 2; máy tính giả định giữ 3 chữ số có nghĩa.
Render: manim -qh --fps 30 --disable_caching pivot_rounding.py PivotRounding"""
from la_theme import *

M0 = np.array([1.0, 1.0])
UU, RR, CC = 1.6, 1.9, np.array([0.0, 2.6, 0.0])


def P(x, y=None):
    """Mặt phẳng phóng to quanh điểm M0 = (1, 1): toạ độ toán (x, y) -> toạ độ cảnh."""
    if y is None:
        x, y = x[0], x[1]
    return CC + UU * np.array([x - M0[0], y - M0[1], 0.0])


def clipm(p0, d):
    seg = clip_line(np.asarray(p0, float) - M0, np.asarray(d, float), RR - 0.03)
    return seg[0] + M0, seg[1] + M0


def grid_m(step=0.5, opacity=0.14):
    g = VGroup()
    for v in np.arange(-0.5, 3.01, step):
        if M0[0] - RR <= v <= M0[0] + RR:
            g.add(Line(P(v, M0[1] - RR), P(v, M0[1] + RR), stroke_width=2 if v == 0 else 1.2,
                       color=TXT if v == 0 else SOFT, stroke_opacity=0.55 if v == 0 else opacity))
        if M0[1] - RR <= v <= M0[1] + RR:
            g.add(Line(P(M0[0] - RR, v), P(M0[0] + RR, v), stroke_width=2 if v == 0 else 1.2,
                       color=TXT if v == 0 else SOFT, stroke_opacity=0.55 if v == 0 else opacity))
    return g
EPS = 1e-4


def r3(x):
    """Làm tròn 3 chữ số có nghĩa."""
    return float(f"{x:.3g}")


# kiểm số liệu hiển thị
xt = 1 / (1 - EPS)
yt = (1 - 2 * EPS) / (1 - EPS)
m = r3(1 / EPS)
a22, b2 = r3(1 - m * 1), r3(2 - m * 1)
y_np = r3(b2 / a22)
x_np = r3(r3(1 - y_np) / EPS)
assert (m, a22, b2, y_np, x_np) == (10000.0, -10000.0, -10000.0, 1.0, 0.0)
m2 = r3(EPS / 1)
a22p, b2p = r3(1 - m2 * 1), r3(1 - m2 * 2)
y_p = r3(b2p / a22p)
x_p = r3(2 - y_p)
assert (a22p, b2p, y_p, x_p) == (1.0, 1.0, 1.0, 1.0)
assert abs(xt - 1.0001) < 1e-6 and abs(yt - 0.9999) < 1e-6
ROW_Y = [-1.15, -1.8]


def mrow(s, color=TXT, size=34):
    return Text(s, font=FONT, font_size=size, color=color)


def fall(mob, g=9.8, t_total=0.9, scale=0.35):
    """Rơi tự do: quãng đường ½ g t² (đơn vị cảnh = mét × scale), mờ dần."""
    start = mob.get_center().copy()

    def f(m, a):
        t = a * t_total
        m.move_to(start + DOWN * 0.5 * g * t * t * scale)
        m.set_opacity(1 - a)
    return UpdateFromAlphaFunc(mob, f, run_time=t_total, rate_func=linear, remover=True)


class PivotRounding(Scene):
    def construct(self):
        Bt = Beats(self, "pivot-rounding")
        self.add(background())
        ttl = title("Phần tử chốt nhỏ làm hỏng phép khử", 46)
        g0 = grid_m()
        ax_l = VGroup(Text("1", font=FONT, font_size=22, color=TXT).move_to(P(1, 0) + DOWN * 0.22 + RIGHT * 0.12),
                      Text("2", font=FONT, font_size=22, color=TXT).move_to(P(2, 0) + DOWN * 0.22),
                      Text("1", font=FONT, font_size=22, color=TXT).move_to(P(0, 1) + LEFT * 0.22),
                      Text("2", font=FONT, font_size=22, color=TXT).move_to(P(0, 2) + LEFT * 0.22)).set_opacity(0.7)
        R1 = mrow("0,0001 x  +  y  =  1", ACC).move_to([0, ROW_Y[0], 0])
        R2 = mrow("x  +  y  =  2", SOFT).move_to([0, ROW_Y[1], 0])

        Bt.mark("hook")
        cap = caption("Máy tính chỉ giữ 3 chữ số có nghĩa. Giải hệ này?")
        self.play(FadeIn(g0), FadeIn(ax_l), FadeIn(ttl), FadeIn(cap), FadeIn(R1), FadeIn(R2), run_time=1.2)
        A1, B1 = clipm([0, 1.0], [1, -EPS])
        A2, B2 = clipm([0, 2.0], [1, -1.0])
        p1 = Pen(lambda s: P(A1 + (B1 - A1) * s / 4.0), ACC, trail=0.5, lit_width=3.5)
        p2 = Pen(lambda s: P(A2 + (B2 - A2) * s / 4.0), SOFT, trail=0.5, lit_width=3.5)
        self.add(*p1.mobs())
        self.play(p1.s.animate.set_value(4.0), run_time=4.0, rate_func=linear)
        self.add(*p2.mobs())
        self.play(p2.s.animate.set_value(4.0), run_time=4.0, rate_func=linear)
        for pp in (p1, p2):
            for mm in (pp.dot, pp.trail):
                mm.clear_updaters()
                self.remove(mm)
            pp.lit.clear_updaters()
        true_dot = glow_dot(P(1, 1), MINT)
        info = readout("nghiệm đúng: x = 1,0001…, y = 0,9999…", READ2_Y - 0.2, 28, MINT)
        self.play(FadeIn(true_dot), flash(P(1, 1), MINT), FadeIn(info), run_time=0.9)
        self.wait(4.0)

        # ----- khử không đổi hàng -----
        Bt.mark("no_pivot")
        mtxt = readout("hệ số nhân m = 1 / 0,0001 = 10 000", READ2_Y - 0.2, 28, WARN)
        self.play(ReplacementTransform(cap, cap := caption("Khử ngay, chốt là 0,0001: hệ số nhân khổng lồ")),
                  ReplacementTransform(info, mtxt), Indicate(R1[0:6], color=WARN), run_time=1.2)
        self.wait(1.5)
        R2e = mrow("−9 999 y  =  −9 998", SOFT).move_to([0, ROW_Y[1], 0])
        self.play(ReplacementTransform(R2, R2e), run_time=1.0)
        # hàng 2 mới (−9999 y = −9998) là đường gần như nằm ngang qua đúng giao điểm: quay đường 2 về nằm ngang
        ang = ValueTracker(0.0)
        l2 = always_redraw(lambda: Line(
            P(clipm([xt, yt], [np.cos(-np.pi / 4 * (1 - ang.get_value())),
                               np.sin(-np.pi / 4 * (1 - ang.get_value()))])[0]),
            P(clipm([xt, yt], [np.cos(-np.pi / 4 * (1 - ang.get_value())),
                               np.sin(-np.pi / 4 * (1 - ang.get_value()))])[1]),
            color=SOFT, stroke_width=3.5))
        self.remove(p2.lit)
        self.add(l2)
        self.play(ang.animate.set_value(1.0), run_time=3.0, rate_func=smooth_rf)
        self.wait(1.0)

        Bt.mark("round")
        self.play(ReplacementTransform(cap, cap := caption("Làm tròn 3 chữ số: phần đuôi rơi mất")), run_time=0.6)
        tail_a = R2e[2:5].copy().set_color(WARN)
        tail_b = R2e[-3:].copy().set_color(WARN)
        self.play(R2e[2:5].animate.set_color(WARN), R2e[-3:].animate.set_color(WARN), run_time=0.6)
        self.add(tail_a, tail_b)
        R2r = mrow("−1,00·10⁴ y  =  −1,00·10⁴", SOFT).move_to([0, ROW_Y[1], 0])
        self.play(fall(tail_a), fall(tail_b), FadeOut(R2e), FadeIn(R2r), run_time=0.9)
        yinfo = readout("y = (−1,00·10⁴) / (−1,00·10⁴) = 1,00   (đúng là 0,9999…)", READ2_Y - 0.2, 26, TXT)
        self.play(ReplacementTransform(mtxt, yinfo), run_time=0.6)
        self.wait(2.0)

        Bt.mark("back_sub")
        self.play(ReplacementTransform(cap, cap := caption("Thế ngược vào hàng 1: 0,0001 x = 1 − y = 0")),
                  run_time=0.6)
        xs = ValueTracker(xt)
        bad = always_redraw(lambda: glow_dot(P(xs.get_value(), 1 - EPS * xs.get_value()), WARN))
        self.add(bad)
        live = live_text(lambda: f"x = {xs.get_value():.4f}".replace(".", ","), READ2_Y - 0.2, 30, WARN)
        self.play(FadeOut(yinfo), FadeIn(live), run_time=0.4)
        self.play(xs.animate.set_value(0.0), run_time=6.0, rate_func=smooth_rf)
        live.clear_updaters()
        res = readout("máy tính ra x = 0, y = 1   ✗   (đúng: x ≈ 1)", READ2_Y - 0.2, 28, WARN)
        self.play(ReplacementTransform(live, res), flash(P(0, 1), WARN), run_time=0.8)
        self.wait(1.5)
        Bt.mark("why")
        brace = BraceBetweenPoints(P(0, 1), P(1, 1), direction=UP, color=WARN).shift(UP * 0.2)
        btxt = Text("sai 1 theo x", font=FONT, font_size=24, color=WARN).next_to(brace, UP, 0.08)
        why = readout("đường 1 gần nằm ngang: sai 0,0001 theo y  →  sai 1 theo x", READ2_Y - 0.2, 26, TXT)
        self.play(ReplacementTransform(cap, cap := caption("Vì sao? Chốt nhỏ khuếch đại sai số gấp 10 000 lần")),
                  FadeIn(brace), FadeIn(btxt), ReplacementTransform(res, why), run_time=1.0)
        self.wait(4.0)

        # ----- quét chốt ε từ 10⁻¹ xuống 10⁻⁶ (số học 3 chữ số, không đổi hàng) -----
        Bt.mark("sweep")
        self.play(FadeOut(VGroup(brace, btxt, bad, why)), run_time=0.5)
        bad.clear_updaters()
        lk = ValueTracker(-1.0)

        def solve_np(e):
            mm = r3(1 / e)
            yy = r3(r3(2 - mm) / r3(1 - mm))
            return r3(r3(1 - yy) / e), yy
        assert solve_np(1e-3) == (1.0, 0.999) and solve_np(5e-4)[0] == 0.0 and abs(solve_np(0.1)[0] - 1.11) < 1e-12
        ep = lambda: 10 ** lk.get_value()  # noqa: E731
        l1s = always_redraw(lambda: Line(P(clipm([0, 1.0], [1, -ep()])[0]), P(clipm([0, 1.0], [1, -ep()])[1]),
                                         color=ACC, stroke_width=3.5))
        ok_d = always_redraw(lambda: glow_dot(P(1 / (1 - ep()), (1 - 2 * ep()) / (1 - ep())), MINT))
        np_d = always_redraw(lambda: glow_dot(P(*solve_np(ep())), WARN))
        lv = live_text(lambda: f"ε = {fmt_e(ep())}" +
                       f"     máy: x = {solve_np(ep())[0]:.2f}".replace(".", ",") +
                       f"     đúng: x = {1 / (1 - ep()):.4f}".replace(".", ","), READ2_Y - 0.2, 30, TXT)
        self.remove(p1.lit, true_dot)
        self.add(l1s, ok_d, np_d, lv)
        self.play(ReplacementTransform(cap, cap := caption("Quét chốt ε nhỏ dần: tới đâu thì máy tính sai?")),
                  run_time=0.6)
        self.play(lk.animate.set_value(-6.0), run_time=14.0, rate_func=linear)
        self.play(lk.animate.set_value(-4.0), run_time=3.0, rate_func=smooth_rf)
        for mm in (l1s, ok_d, np_d, lv):
            mm.clear_updaters()
        self.play(FadeOut(VGroup(l1s, ok_d, np_d, lv)), FadeIn(p1.lit), FadeIn(true_dot), run_time=0.8)

        # ----- đổi hàng: pivot từng phần -----
        Bt.mark("pivot")
        l2.clear_updaters()
        R2b = mrow("x  +  y  =  2", SOFT).move_to([0, ROW_Y[1], 0])
        self.play(FadeOut(l2), FadeOut(R2r), FadeIn(R2b),
                  ReplacementTransform(cap, cap := caption("Cách sửa: đổi hàng, chọn chốt có trị tuyệt đối lớn nhất")),
                  run_time=1.0)
        self.add(p2.lit)
        self.play(R1.animate.move_to([0, ROW_Y[1], 0]), R2b.animate.move_to([0, ROW_Y[0], 0]),
                  path_arc=PI * 0.8, run_time=1.6)
        minfo = readout("hệ số nhân m = 0,0001 / 1 = 0,0001", READ2_Y - 0.2, 28, MINT)
        self.play(FadeIn(minfo), Indicate(R2b[0], color=MINT), run_time=1.0)
        self.wait(1.0)
        R1e = mrow("0,9999 y  =  0,9998", ACC).move_to([0, ROW_Y[1], 0])
        self.play(ReplacementTransform(R1, R1e), run_time=1.0)
        tail_c = R1e[4:6].copy().set_color(WARN)
        tail_d = R1e[-2:].copy().set_color(WARN)
        R1r = mrow("1,00 y  =  1,00", ACC).move_to([0, ROW_Y[1], 0])
        self.play(R1e[4:6].animate.set_color(WARN), R1e[-2:].animate.set_color(WARN), run_time=0.5)
        self.add(tail_c, tail_d)
        self.play(fall(tail_c), fall(tail_d), FadeOut(R1e), FadeIn(R1r), run_time=0.9)
        self.wait(1.0)
        Bt.mark("pivot_back")
        ys = ValueTracker(0.0)
        good = always_redraw(lambda: glow_dot(P(2 - ys.get_value(), ys.get_value()), MINT))
        self.add(good)
        live2 = live_text(lambda: f"trên x + y = 2:  y = {ys.get_value():.2f},  x = {2 - ys.get_value():.2f}"
                          .replace(".", ","), READ2_Y - 0.2, 28, MINT)
        self.play(ReplacementTransform(cap, cap := caption("y = 1,00; thế vào x + y = 2 (dốc vừa phải)")),
                  ReplacementTransform(minfo, live2), run_time=0.6)
        self.play(ys.animate.set_value(1.0), run_time=4.0, rate_func=smooth_rf)
        live2.clear_updaters()
        ok = readout("x = 1,00, y = 1,00   ✓   sai số chỉ cỡ 0,0001", READ2_Y - 0.2, 28, MINT)
        self.play(ReplacementTransform(live2, ok), flash(P(1, 1), MINT), run_time=0.8)
        self.wait(2.5)

        # ----- so sánh hệ số nhân trên thang log -----
        Bt.mark("log_bars")
        good.clear_updaters()
        self.play(FadeOut(VGroup(good, true_dot, p1.lit, p2.lit, ax_l)), g0.animate.set_opacity(0.05),
                  ReplacementTransform(cap, cap := caption("Độ lớn hệ số nhân, thang log")), run_time=0.8)
        base_y = 0.6
        unit = 0.55   # mỗi bậc 10
        axis = Line([-3.6, base_y, 0], [3.6, base_y, 0], color=TXT, stroke_width=1.5).set_opacity(0.6)
        ticks = VGroup()
        for k in range(-4, 5):
            ticks.add(Line([-3.6, base_y + k * unit, 0], [3.6, base_y + k * unit, 0], color=SOFT,
                           stroke_width=1).set_opacity(0.15))
            ticks.add(Text(f"10{sup(k) if k >= 0 else '⁻' + sup(-k)}", font=FONT, font_size=20, color=TXT)
                      .move_to([-3.95 + 0.0, base_y + k * unit, 0]).set_opacity(0.7))
        h = ValueTracker(0.0)
        bar1 = always_redraw(lambda: Rectangle(width=1.6, height=max(4 * unit * h.get_value(), 1e-3), stroke_width=0,
                                               fill_color=WARN, fill_opacity=0.85)
                             .move_to([-1.4, base_y + 2 * unit * h.get_value(), 0]))
        bar2 = always_redraw(lambda: Rectangle(width=1.6, height=max(4 * unit * h.get_value(), 1e-3), stroke_width=0,
                                               fill_color=MINT, fill_opacity=0.85)
                             .move_to([1.4, base_y - 2 * unit * h.get_value(), 0]))
        lab1 = Text("không đổi hàng\nm = 10⁴", font=FONT, font_size=24, color=WARN, line_spacing=1.1).move_to([-1.4, base_y + 4 * unit + 0.55, 0])
        lab2 = Text("đổi hàng\nm = 10⁻⁴", font=FONT, font_size=24, color=MINT, line_spacing=1.1).move_to([1.4, base_y - 4 * unit - 0.55, 0])
        self.play(FadeOut(ok), FadeOut(R2b), FadeOut(R1r), FadeIn(axis), FadeIn(ticks), run_time=0.6)
        self.add(bar1, bar2)
        self.play(h.animate.set_value(1.0), run_time=3.0, rate_func=smooth_rf)
        self.play(FadeIn(lab1), FadeIn(lab2), run_time=0.6)
        rule = readout("pivot từng phần: luôn có |m| ≤ 1", READ2_Y - 0.2, 30, ACC)
        self.play(FadeIn(rule), run_time=0.6)
        self.wait(4.0)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        bar1.clear_updaters()
        bar2.clear_updaters()
        f1 = Text("m = a₂₁ / a₁₁", font=FONT, font_size=40, color=TXT)
        f2 = Text("|a₁₁| nhỏ  ⇒  |m| lớn  ⇒  sai số bị khuếch đại", font=FONT, font_size=30, color=WARN)
        f3 = Text("Đổi hàng để |chốt| lớn nhất trong cột  ⇒  |m| ≤ 1", font=FONT, font_size=30, color=MINT)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.5), 7.0).move_to([0, 2.5, 0])
        box = SurroundingRectangle(card, buff=0.45, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.94)
        self.play(FadeOut(VGroup(axis, ticks, bar1, bar2, lab1, lab2, rule)),
                  ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeIn(box), run_time=0.8)
        self.play(LaggedStart(FadeIn(f1), FadeIn(f2), FadeIn(f3), lag_ratio=0.6), run_time=2.4)
        self.wait(6.5)

        # ================= PHẦN MỞ RỘNG (≥ 3 phút) =================
        old_all = Group(*[m_ for m_ in self.mobjects if not isinstance(m_, ImageMobject) and m_ is not ttl and m_ is not cap])
        keep_back = Group(*[m_ for m_ in old_all if m_ is not box and m_ is not card and all(m_ is not f_ for f_ in card)])

        # ----- bảng: chốt ε nhỏ dần -----
        Bt.mark("table")
        self.play(ReplacementTransform(cap, cap := caption("3 chữ số, không đổi hàng: thử nhiều chốt ε")),
                  FadeOut(old_all), run_time=0.8)
        hdr = ["chốt ε", "m = 1/ε", "y máy tính", "x máy tính", "x đúng"]
        xs_ = [-3.3, -1.7, 0.0, 1.7, 3.3]
        tb = VGroup(*[Text(h, font=FONT, font_size=23, color=SOFT).move_to([xs_[j], 4.6, 0]) for j, h in enumerate(hdr)])
        self.play(FadeIn(tb), run_time=0.5)
        for i_, (e, lab) in enumerate([(1e-1, "0,1"), (1e-3, "0,001"), (1e-4, "0,0001"), (1e-5, "0,00001")]):
            mm = r3(1 / e)
            yy = r3(r3(2 - mm) / r3(1 - mm))
            xx = r3(r3(1 - yy) / e)
            xtrue = 1 / (1 - e)
            bad = abs(xx - xtrue) > 0.05
            vals = [lab, f"{int(mm):,}".replace(",", " "), nf_(yy), nf_(xx), nf_(xtrue, 5)]
            row = VGroup(*[Text(v, font=FONT, font_size=24, color=(WARN if (bad and j == 3) else (MINT if j == 3 else TXT)))
                           .move_to([xs_[j], 3.8 - 0.75 * i_, 0]) for j, v in enumerate(vals)])
            tb.add(row)
            self.play(FadeIn(row, shift=DOWN * 0.1), run_time=0.5)
            self.wait(1.8)
        rt = readout("ε càng nhỏ, m càng lớn: tới 10⁻⁴ thì phần đuôi của y rơi mất, x sai hoàn toàn", 0.3, 24, WARN)
        self.play(FadeIn(rt), run_time=0.4)
        self.wait(3.0)
        self.play(FadeOut(VGroup(tb, rt)), run_time=0.5)

        # ----- đổi hàng ghi lại bằng PA = LU -----
        Bt.mark("plu")
        self.play(ReplacementTransform(cap, cap := caption("Ghi lại phép đổi hàng: PA = LU")), run_time=0.6)
        lines = [("A = [0,0001 1; 1 1]", TXT),
                 ("P = [0 1; 1 0]: đổi hàng 1 và 2  →  PA = [1 1; 0,0001 1]", SOFT),
                 ("L = [1 0; 0,0001 1]: hệ số nhân m = 0,0001 nằm dưới đường chéo", MINT),
                 ("U = [1 1; 0 0,9999]: tam giác trên, chốt 1 và ≈ 1", MINT),
                 ("giải Ly = Pb rồi Ux = y: mọi hệ số nhân |m| ≤ 1", ACC)]
        objs = []
        for k, (t_, c_) in enumerate(lines):
            o = readout(t_, 4.4 - 0.75 * k, 25, c_)
            objs.append(o)
            self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(2.0)
        assert np.allclose(np.array([[1, 0], [1e-4, 1]]) @ np.array([[1, 1], [0, 1 - 1e-4]]), [[1, 1], [1e-4, 1]])
        self.wait(1.0)
        self.play(FadeOut(VGroup(*objs)), run_time=0.5)

        # ----- ma trận 3×3 với pivot từng phần -----
        Bt.mark("three")
        self.play(ReplacementTransform(cap, cap := caption("Hệ 3×3: mỗi cột chọn chốt có |giá trị| lớn nhất")), run_time=0.6)
        A3 = np.array([[1.0, 2.0, 1.0], [4.0, 1.0, 0.0], [2.0, 5.0, 3.0]])

        def mat3(M_, hi_row=None, hi_col=None, y0=3.2):
            g = VGroup()
            for i in range(3):
                for j in range(3):
                    col = ACC if (i == hi_row and j == hi_col) else TXT
                    g.add(Text(nf_(M_[i, j], 3), font=FONT, font_size=28, color=col).move_to([-1.6 + 1.6 * j, y0 - 0.75 * i, 0]))
            br = VGroup(Text("[", font=FONT, font_size=110, color=SOFT).move_to([-2.6, y0 - 0.75, 0]),
                        Text("]", font=FONT, font_size=110, color=SOFT).move_to([2.6, y0 - 0.75, 0]))
            return VGroup(g, br)
        m0 = mat3(A3, 1, 0)
        self.play(FadeIn(m0), run_time=0.6)
        s1 = readout("cột 1: |4| lớn nhất ở hàng 2  →  đổi hàng 1 ↔ 2", 0.6, 25, ACC)
        self.play(FadeIn(s1), run_time=0.4)
        self.wait(2.0)
        B1 = A3[[1, 0, 2]]
        B2 = B1.copy()
        B2[1] = B1[1] - 0.25 * B1[0]
        B2[2] = B1[2] - 0.5 * B1[0]
        m1 = mat3(B2, 2, 1)
        s2 = readout("khử: h₂ − ¼h₁,  h₃ − ½h₁  (|m| ≤ 1)", -0.1, 25, MINT)
        self.play(ReplacementTransform(m0, m1), FadeIn(s2), run_time=1.0)
        self.wait(2.0)
        s3 = readout("cột 2: |4,5| > |1,75|  →  đổi hàng 2 ↔ 3, rồi h₃ − (1,75/4,5)h₂", -0.8, 24, ACC)
        self.play(FadeIn(s3), run_time=0.4)
        self.wait(1.5)
        B3 = B2[[0, 2, 1]]
        B3[2] = B3[2] - (B3[2, 1] / B3[1, 1]) * B3[1]
        assert abs(B3[2, 1]) < 1e-12 and abs(abs(np.prod(np.diag(B3))) - abs(np.linalg.det(A3))) < 1e-9
        m2 = mat3(B3)
        self.play(ReplacementTransform(m1, m2), run_time=1.0)
        s4 = readout(f"U tam giác trên: |det A| = 4 · 4,5 · {nf_(abs(B3[2, 2]), 3)} = {nf_(abs(np.linalg.det(A3)), 3)}", -1.5, 24, TXT)
        self.play(FadeIn(s4), run_time=0.4)
        self.wait(3.0)
        self.play(FadeOut(VGroup(m2, s1, s2, s3, s4)), run_time=0.5)

        # ----- khi đổi hàng cũng không cứu được -----
        Bt.mark("illcond")
        self.play(ReplacementTransform(cap, cap := caption("Hệ gần suy biến: đổi hàng cũng không cứu được")), run_time=0.6)
        QC, QU = np.array([0.0, 2.4, 0.0]), 1.3

        def Q(x_, y_):
            return QC + QU * np.array([x_ - 1, y_ - 1, 0.0])
        qg = VGroup(*[Line(Q(v, -1.0), Q(v, 3.0), color=SOFT, stroke_width=1, stroke_opacity=0.15) for v in np.arange(-0.5, 2.6, 0.5)],
                    *[Line(Q(-1.0, v), Q(3.0, v), color=SOFT, stroke_width=1, stroke_opacity=0.15) for v in np.arange(-0.5, 2.6, 0.5)])
        db = ValueTracker(0.0)
        la_ = Line(Q(-0.9, 2.9), Q(2.9, -0.9), color=ACC, stroke_width=4)

        def l2():
            c = 2.0001 + db.get_value()
            # x + 1,0001 y = c
            return Line(Q(c - 1.0001 * 2.9, 2.9), Q(c + 1.0001 * 0.9, -0.9), color=SOFT, stroke_width=4)
        lb_ = always_redraw(l2)

        def sol():
            c = 2.0001 + db.get_value()
            y_ = (c - 2) / 0.0001
            return np.array([2 - y_, y_])
        sd = always_redraw(lambda: glow_dot(Q(*np.clip(sol(), -0.9, 2.9)), MINT))
        self.play(FadeIn(qg), Create(la_), Create(lb_), FadeIn(sd), run_time=1.0)
        lv = live_text(lambda: f"x + y = 2,   x + 1,0001y = {nf_(2.0001 + db.get_value(), 5)}   →   (x; y) = ({nf_(sol()[0], 2)}; {nf_(sol()[1], 2)})",
                       -0.5, 23, TXT)
        self.play(FadeIn(lv), run_time=0.4)
        self.play(db.animate.set_value(0.0001), run_time=4.0, rate_func=smooth_rf)
        ri1 = readout("vế phải đổi 0,0001 mà nghiệm nhảy từ (1; 1) tới (0; 2)", -1.2, 24, WARN)
        self.play(FadeIn(ri1), run_time=0.4)
        self.wait(2.0)
        self.play(db.animate.set_value(0.0), run_time=2.5, rate_func=smooth_rf)
        ri2 = readout("hai đường gần song song: số điều kiện lớn, lỗi do bài toán chứ không do thuật toán", -1.9, 22, MINT)
        self.play(FadeIn(ri2), run_time=0.4)
        self.wait(3.0)
        for m_ in (lb_, sd, lv):
            m_.clear_updaters()
        self.play(FadeOut(VGroup(qg, la_, lb_, sd, lv, ri1, ri2)), run_time=0.5)

        # ----- kiểm tra bằng phần dư r = b − A·x̂ -----
        Bt.mark("residual")
        self.play(ReplacementTransform(cap, cap := caption("Kiểm tra đáp số: phần dư r = b − A·x̂")), run_time=0.6)
        Ar = np.array([[EPS, 1.0], [1.0, 1.0]])
        br_ = np.array([1.0, 2.0])
        r_np = br_ - Ar @ np.array([0.0, 1.0])
        r_p = br_ - Ar @ np.array([1.0, 1.0])
        assert np.allclose(r_np, [0.0, 1.0]) and np.allclose(r_p, [-EPS, 0.0])
        t1 = readout("không đổi hàng: x̂ = (0; 1)  →  r = (0; 1)", 4.4, 26, WARN)
        t2 = readout("có đổi hàng: x̂ = (1; 1)  →  r = (−0,0001; 0)", 2.4, 26, MINT)
        base_x = -3.2
        gr = ValueTracker(0.0)
        BW = 6.4

        def rbar(val, y_, col):
            w_ = max(BW * val * gr.get_value(), 0.02)
            return Rectangle(width=w_, height=0.42, stroke_width=0, fill_color=col, fill_opacity=0.85
                             ).move_to([base_x + w_ / 2, y_, 0])
        rb1 = always_redraw(lambda: rbar(np.linalg.norm(r_np), 3.6, WARN))
        rb2 = always_redraw(lambda: rbar(np.linalg.norm(r_p), 1.6, MINT))
        self.play(FadeIn(t1), FadeIn(t2), run_time=0.6)
        self.add(rb1, rb2)
        self.play(gr.animate.set_value(1.0), run_time=2.5, rate_func=smooth_rf)
        rr1 = readout("|r| = 1: nghiệm không đổi hàng không thoả phương trình 2", 0.6, 24, WARN)
        rr2 = readout("|r| = 0,0001: gần như vô hình, đúng tới cỡ làm tròn", -0.1, 24, MINT)
        self.play(FadeIn(rr1), run_time=0.4)
        self.wait(2.0)
        self.play(FadeIn(rr2), run_time=0.4)
        self.wait(2.0)
        rr3 = readout("thế ngược lại vào hệ là cách rẻ nhất để bắt lỗi làm tròn", -0.8, 24, ACC)
        self.play(FadeIn(rr3), run_time=0.4)
        self.wait(3.0)
        rb1.clear_updaters()
        rb2.clear_updaters()
        self.play(FadeOut(VGroup(t1, t2, rb1, rb2, rr1, rr2, rr3)), run_time=0.5)
        self.play(FadeIn(keep_back), run_time=0.6)

        # ----- câu đố -----
        Bt.mark("puzzle")
        q = fit(Text("Vẫn 3 chữ số, không đổi hàng, nhưng chốt là 0,01:\n0,01x + y = 1,  x + y = 2.\n"
                     "Máy tính ra x bằng bao nhiêu? Sai bao nhiêu phần trăm?", font=FONT, font_size=30, color=TXT,
                     line_spacing=1.25), 8.2).move_to([0, -1.6, 0])
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)), FadeIn(q), run_time=1.0)
        T9 = 14.0
        e2 = 0.01
        qp = Pen(lambda s: P(-0.85 + 3.7 * s / T9, 1 - e2 * (-0.85 + 3.7 * s / T9)), ACC, trail=0.8, lit_opacity=0.4)
        q.set_z_index(5)
        self.add(*qp.mobs())
        self.play(qp.s.animate.set_value(T9), run_time=T9, rate_func=linear)
        self.wait(4.0)
        Bt.save()


def nf_(x, d=3):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


def fmt_e(e):
    mant, ex = f"{e:.1e}".split("e")
    k = int(ex)
    return mant.replace(".", ",") + "·10" + ("⁻" + sup(-k) if k < 0 else sup(k))


def smooth_rf(x):
    return smooth(x)
