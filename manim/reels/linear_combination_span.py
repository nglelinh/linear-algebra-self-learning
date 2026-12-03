"""Reel linear-combination-span (Chương 01, bài 01-04 và phần cuối cho 01-05).
Render: manim -qh --fps 30 --disable_caching linear_combination_span.py LinearCombinationSpan"""
from la_theme import *

PL = Plane2D(C=(0, 1.8, 0), U=0.75, R=5.0)
P = PL.P
A = np.array([2.0, 0.5])
B0 = np.array([0.5, 1.5])
TP = 1.2 * A + 1.6 * B0
TQ = -1.5 * A + 1.0 * B0
assert np.allclose(TP, [3.2, 3.0]) and np.allclose(TQ, [-2.5, 0.75])
assert abs(np.linalg.det(np.c_[A, B0]) - 2.75) < 1e-12


def vn(x, d=1):
    s = f"{x:.{d}f}"
    if s in ("-0.0", "-0"):
        s = s[1:]
    return s.replace(".", ",").replace("-", "−")


def vec(p):
    return f"({vn(p[0])}; {vn(p[1])})"


class LinearCombinationSpan(Scene):
    def construct(self):
        Bt = Beats(self, "linear-combination-span")
        self.add(background())
        ttl = title("Tổ hợp tuyến tính phủ kín mặt phẳng", 46)
        grid0 = PL.static_grid(opacity=0.16)
        st = {"c": 1.0, "d": 1.0, "b": B0.copy()}
        a_ar = always_redraw(lambda: arrow(P(0, 0), P(st["c"] * A), ACC))
        b_ar = always_redraw(lambda: arrow(P(st["c"] * A), P(st["c"] * A + st["d"] * st["b"]), SOFT))
        la = Text("a", font=FONT, font_size=32, color=ACC).move_to(P(A) + DOWN * 0.35 + RIGHT * 0.05)
        lb = Text("b", font=FONT, font_size=32, color=SOFT).move_to(P(B0) + LEFT * 0.35)

        # --- hook ---
        Bt.mark("hook")
        cap = caption("Chỉ có hai mũi tên a và b. Đi được tới đâu?")
        star = Star(5, outer_radius=0.18, color=ROSE, fill_opacity=1).move_to(P(TP))
        a0 = arrow(P(0, 0), P(A), ACC)
        b0 = arrow(P(0, 0), P(B0), SOFT)
        self.play(FadeIn(grid0), FadeIn(ttl), FadeIn(cap), run_time=1.0)
        self.play(GrowArrow(a0), GrowArrow(b0), FadeIn(la), FadeIn(lb), run_time=1.2)
        rr = readout(f"a = {vec(A)}     b = {vec(B0)}")
        self.play(FadeIn(star, scale=0.3), FadeIn(rr), run_time=0.8)
        self.wait(3.5)

        # --- co giãn a ---
        Bt.mark("scale_a")
        st["c"], st["d"] = 1.0, 0.0
        self.remove(a0)
        self.add(a_ar)
        cT = ValueTracker(1.0)
        cT.add_updater(lambda m: st.__setitem__("c", m.get_value()))
        self.add(cT)
        live = live_text(lambda: f"c · a  với  c = {vn(st['c'])}")
        self.play(ReplacementTransform(cap, cap := caption("Nhân a với một số c: dài ra, ngắn lại, đảo chiều")),
                  FadeOut(rr), FadeIn(live), FadeOut(la), FadeOut(b0), FadeOut(lb), run_time=0.6)
        trail = VGroup()
        for v, T in [(2.0, 2.5), (-1.5, 4.0), (1.0, 2.5)]:
            self.play(cT.animate.set_value(v), run_time=T, rate_func=smooth_rf)
        _s = clip_line(np.zeros(2), A, 4.9)
        line_a = DashedLine(P(_s[0]), P(_s[1]), color=ACC,
                            stroke_width=2, dash_length=0.12).set_opacity(0.6)
        self.play(Create(line_a), run_time=1.0)
        self.wait(1.0)

        # --- c·a + d·b ---
        Bt.mark("add_b")
        self.add(b_ar)
        dT = ValueTracker(0.0)
        dT.add_updater(lambda m: st.__setitem__("d", m.get_value()))
        self.add(dT)
        self.play(ReplacementTransform(cap, cap := caption("Thêm d · b nối vào đầu mũi tên c · a")),
                  live.animate.set_opacity(0), run_time=0.6)
        self.remove(live)
        live.clear_updaters()
        live2 = live_text(lambda: f"c = {vn(st['c'])}    d = {vn(st['d'])}    c·a + d·b = "
                                  f"{vec(st['c'] * A + st['d'] * st['b'])}")
        self.add(live2)
        self.play(dT.animate.set_value(1.0), run_time=2.5, rate_func=smooth_rf)
        self.wait(0.8)

        # bút vẽ đường đi của đầu mũi tên khi (c, d) chạy theo một đường cong Lissajous
        Bt.mark("wander")
        T3 = 20.0
        cd = lambda s: (1.0 + 1.4 * np.sin(2 * np.pi * s / T3) * np.cos(np.pi * s / T3) - 0.8 * smooth(s / 2.0) * 0 ,  # noqa: E731
                        1.0 + 1.0 * np.sin(2 * np.pi * s / T3 * 1.5))
        tip = lambda s: P(cd(s)[0] * A + cd(s)[1] * B0)  # noqa: E731
        pen = Pen(tip, color=MINT, trail=0.9, lit_width=2.2, lit_opacity=0.55, samples=50)
        pen.s.add_updater(lambda m: (st.__setitem__("c", cd(m.get_value())[0]),
                                     st.__setitem__("d", cd(m.get_value())[1])))
        cT.clear_updaters()
        dT.clear_updaters()
        self.add(*pen.mobs(), pen.s)
        self.play(ReplacementTransform(cap, cap := caption("Đổi c và d liên tục: đầu mũi tên đi khắp nơi")),
                  run_time=0.6)
        self.play(pen.s.animate.set_value(T3), run_time=T3, rate_func=linear)
        pen.s.clear_updaters()
        self.play(FadeOut(VGroup(*pen.mobs())), run_time=0.6)
        for m in pen.mobs():
            m.clear_updaters()

        # --- lưới nguyên ---
        Bt.mark("lattice")
        pts = [(c, d) for c in range(-5, 6) for d in range(-5, 6)]
        dots = VGroup()
        for c, d in pts:
            p = c * A + d * B0
            if max(abs(p)) <= 4.9:
                dots.add(Dot(P(p), radius=0.05, color=spectral((c + 5) / 10)))
        sk = SkewGrid(PL, lambda: (A, st["b"]), K=7, opacity=0.55)
        self.play(ReplacementTransform(cap, cap := caption("c, d nguyên: một lưới mới do a và b dựng nên")),
                  FadeOut(line_a), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in dots], lag_ratio=0.08), run_time=6.0)
        self.play(Create(sk), run_time=2.5)
        sk.resume_updating()
        self.wait(1.5)

        # --- đi tới điểm đích ---
        Bt.mark("target")
        st["c"], st["d"] = 0.0, 0.0
        self.play(ReplacementTransform(cap, cap := caption("Điểm đích cũng có toạ độ (c, d) trong lưới đó")),
                  dots.animate.set_opacity(0.35), run_time=0.6)
        k1 = ValueTracker(0.0)
        k1.add_updater(lambda m: (st.__setitem__("c", min(m.get_value(), 1.0) * 1.2),
                                  st.__setitem__("d", max(m.get_value() - 1.0, 0.0) * 1.6)))
        self.add(k1)
        self.play(k1.animate.set_value(2.0), run_time=5.0, rate_func=linear)
        r1 = readout("(3,2; 3) = 1,2 · a + 1,6 · b", READ2_Y, 30, ROSE)
        self.play(flash(P(TP), ROSE), FadeIn(r1), run_time=0.8)
        self.wait(1.5)
        star2 = Star(5, outer_radius=0.18, color=ROSE, fill_opacity=1).move_to(P(TQ))
        k1.clear_updaters()
        k2 = ValueTracker(0.0)
        k2.add_updater(lambda m: (st.__setitem__("c", 1.2 + (-1.5 - 1.2) * min(m.get_value(), 1.0)),
                                  st.__setitem__("d", 1.6 + (1.0 - 1.6) * min(m.get_value(), 1.0))))
        self.add(k2)
        self.play(FadeIn(star2, scale=0.3), run_time=0.5)
        self.play(k2.animate.set_value(1.0), run_time=4.0, rate_func=smooth_rf)
        r2 = readout("(−2,5; 0,75) = −1,5 · a + 1 · b", READ2_Y, 30, ROSE)
        self.play(flash(P(TQ), ROSE), ReplacementTransform(r1, r2), run_time=0.8)
        self.wait(1.5)
        k2.clear_updaters()

        # --- phủ kín ---
        Bt.mark("fill")
        rng = np.random.default_rng(7)
        Ainv = np.linalg.inv(np.c_[A, B0])
        cloud = VGroup()
        for _ in range(900):
            p = rng.uniform(-4.8, 4.8, 2)
            c, d = Ainv @ p
            cloud.add(Dot(P(p), radius=0.028, color=spectral((c + 3) / 6)).set_opacity(0.85))
        self.play(ReplacementTransform(cap, cap := caption("Mọi điểm đều đạt được: span{a, b} là cả mặt phẳng")),
                  FadeOut(r2), FadeOut(star), FadeOut(star2), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(d) for d in cloud], lag_ratio=0.01), run_time=7.0)
        self.wait(1.0)
        self.play(FadeOut(cloud), run_time=0.8)

        # --- b xoay về phía a: lưới dẹt ---
        Bt.mark("collapse")
        self.remove(live2)
        live2.clear_updaters()
        st["c"], st["d"] = 1.0, 1.0
        bend = 0.5 * A
        assert abs(np.linalg.det(np.c_[A, bend])) < 1e-12
        sT = ValueTracker(0.0)
        sT.add_updater(lambda m: st.__setitem__("b", B0 + (bend - B0) * m.get_value()))
        self.add(sT)
        dots.add_updater(lambda m: [d.move_to(P(c * A + dd * st["b"])).set_opacity(
            0.6 if max(abs(c * A + dd * st["b"])) <= 4.9 else 0) for d, (c, dd) in zip(m, kept)])
        kept = [(c, d) for c, d in pts if max(abs(c * A + d * B0)) <= 4.9]
        live3 = live_text(lambda: f"b = {vec(st['b'])}    diện tích một ô = "
                                  f"{vn(abs(np.linalg.det(np.c_[A, st['b']])), 2)}")
        self.add(live3)
        self.play(ReplacementTransform(cap, cap := caption("Kéo b về cùng phương với a...")), run_time=0.6)
        self.play(sT.animate.set_value(0.85), run_time=9.0, rate_func=smooth_rf)
        self.wait(0.5)
        Bt.mark("collapse_end")
        self.play(ReplacementTransform(cap, cap := caption("...lưới dẹt lại: span chỉ còn một đường thẳng",
                                                           color=WARN)),
                  sT.animate.set_value(1.0), run_time=3.0, rate_func=smooth_rf)
        self.wait(2.0)

        # --- công thức ---
        Bt.mark("formulas")
        for m in [sT, dots, sk, a_ar, b_ar, live3]:
            m.clear_updaters()
        f1 = Text("c · a + d · b", font=FONT, font_size=44, color=ACC)
        f2 = Text("span{a, b} = ℝ²  ⇔  a, b không cùng phương", font=FONT, font_size=34, color=TXT)
        f3 = Text("⇔  det[a b] ≠ 0", font=FONT, font_size=34, color=TXT)
        card = VGroup(f1, f2, f3).arrange(DOWN, buff=0.5).move_to(P(0, 0))
        fit(card, 7.6)
        box = SurroundingRectangle(card, buff=0.45, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.92)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeOut(live3),
                  VGroup(sk, dots, a_ar, b_ar).animate.set_opacity(0.2), FadeIn(box), run_time=0.8)
        self.play(LaggedStart(FadeIn(f1), FadeIn(f2), FadeIn(f3), lag_ratio=0.6), run_time=2.4)
        self.wait(5.0)

        # --- câu đố ---
        Bt.mark("puzzle")
        self.play(FadeOut(VGroup(box, card, sk, dots, a_ar, b_ar)), run_time=0.8)
        qa, qb, qp = np.array([1.0, 2.0]), np.array([2.0, 4.0]), np.array([3.0, 5.0])
        assert abs(np.linalg.det(np.c_[qa, qb])) < 1e-12 and abs(np.linalg.det(np.c_[qa, qp])) > 0.5
        A1 = arrow(P(0, 0), P(qa), ACC)
        A2 = arrow(P(0, 0), P(qb), SOFT, width=4)
        st3 = Star(5, outer_radius=0.18, color=ROSE, fill_opacity=1).move_to(P(qp))
        q = fit(Text("a = (1; 2), b = (2; 4).\nĐiểm (3; 5) có nằm trong span{a, b} không?",
                     font=FONT, font_size=32, color=TXT, line_spacing=1.2), 8.2).move_to([0, -2.6, 0])
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)), GrowArrow(A2),
                  GrowArrow(A1), FadeIn(st3), FadeIn(q), run_time=1.0)
        T9 = 12.0
        hp = Pen(lambda s: P(qa * (-1.2 + 3.6 * (0.5 - 0.5 * np.cos(2 * np.pi * s / T9)))), color=ACC, trail=0.9,
                 lit_opacity=0.3)
        self.add(*hp.mobs())
        self.play(hp.s.animate.set_value(T9), run_time=T9, rate_func=linear)
        self.wait(4.0)
        Bt.save()


def smooth_rf(x):
    return smooth(x)
