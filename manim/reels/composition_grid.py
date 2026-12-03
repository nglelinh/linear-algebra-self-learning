"""Reel composition-grid (Chương 03): nhân ma trận là hợp các phép biến đổi.
A = trượt [[1,1],[0,1]], B = quay 90° [[0,-1],[1,0]]. Render:
manim -qh --fps 30 --disable_caching composition_grid.py CompositionGrid"""
from la_theme import *

PL = Plane2D(C=(0, 2.2, 0), U=0.8, R=4.5)
P = PL.P
I2 = np.eye(2)
A = np.array([[1.0, 1.0], [0.0, 1.0]])
B = np.array([[0.0, -1.0], [1.0, 0.0]])
BA, AB = B @ A, A @ B
assert np.allclose(BA, [[0, -1], [1, 1]]) and np.allclose(AB, [[1, -1], [1, 0]])
FLAG = np.array([(0.4, 0.2), (0.65, 0.2), (0.65, 0.8), (1.05, 0.8), (1.05, 1.02), (0.65, 1.02),
                 (0.65, 1.38), (1.25, 1.38), (1.25, 1.6), (0.4, 1.6)])


def rot(th):
    return np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])


def nfmt(x):
    x = 0.0 if abs(x) < 5e-3 else x
    s = f"{x:.1f}".rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


def mat_text(name, M, color=TXT, size=32):
    r1 = Text(f"[ {nfmt(M[0, 0]):>2}  {nfmt(M[0, 1]):>2} ]", font=FONT, font_size=size, color=color)
    r2 = Text(f"[ {nfmt(M[1, 0]):>2}  {nfmt(M[1, 1]):>2} ]", font=FONT, font_size=size, color=color)
    rows = VGroup(r1, r2).arrange(DOWN, buff=0.12)
    lab = Text(f"{name} =", font=FONT, font_size=size, color=color)
    return VGroup(lab, rows).arrange(RIGHT, buff=0.25)


class CompositionGrid(Scene):
    def construct(self):
        Bt = Beats(self, "composition-grid")
        self.add(background())
        ttl = title("Nhân ma trận là hợp hai phép biến đổi", 44)
        g0 = PL.static_grid(opacity=0.14)
        st = {"M": I2.copy()}
        grid = MovingGrid(PL, lambda: st["M"], E=2.0, n=8, opacity=0.75)
        flag = Polygon(*[P(p) for p in FLAG], color=ROSE, fill_color=ROSE, fill_opacity=0.55, stroke_width=3)
        flag.add_updater(lambda m: m.set_points_as_corners([P(st["M"] @ p) for p in list(FLAG) + [FLAG[0]]]))
        e1 = always_redraw(lambda: arrow(P(0, 0), P(st["M"] @ [1, 0]), ACC))
        e2 = always_redraw(lambda: arrow(P(0, 0), P(st["M"] @ [0, 1]), SOFT))

        Bt.mark("hook")
        cap = caption("Làm A rồi làm B: kết quả có phải một ma trận?")
        self.play(FadeIn(g0), FadeIn(ttl), FadeIn(cap), FadeIn(grid), FadeIn(flag), FadeIn(e1), FadeIn(e2),
                  run_time=1.2)
        self.wait(3.0)

        def run(M_of_s, T, *anims, rf=None):
            s = ValueTracker(0.0)
            s.add_updater(lambda m: st.__setitem__("M", M_of_s(m.get_value())))
            self.add(s)
            self.play(s.animate.set_value(1.0), *anims, run_time=T, rate_func=rf or smooth_rf)
            s.clear_updaters()
            self.remove(s)

        # ----- A: trượt -----
        Bt.mark("apply_A")
        mA = mat_text("A", A, ACC).move_to([0, READ_Y - 0.2, 0])
        self.play(ReplacementTransform(cap, cap := caption("Bước 1: A trượt mặt phẳng sang ngang")), FadeIn(mA),
                  run_time=0.6)
        # bút sáng theo đầu e1 và e2 suốt hai bước
        path_e = lambda v: (lambda u: P((I2 + (A - I2) * smooth(min(u, 1))) @ v) if u <= 1 else  # noqa: E731
                            P(rot(np.pi / 2 * smooth(min(u - 1, 1))) @ A @ v))
        pens = [Pen(lambda x, f=path_e(np.array(v)): f(x / 5.0), color=c, trail=0.5, lit_width=2.4,
                    lit_opacity=0.7) for v, c in (((1, 0), ACC), ((0, 1), SOFT))]
        for pp in pens:
            self.add(*pp.mobs())
        run(lambda s: I2 + (A - I2) * s, 5.0, *[pp.s.animate.set_value(5.0) for pp in pens], rf=linear)
        r1 = readout("cột của A = ảnh của e₁, e₂: (1; 0) và (1; 1)", READ2_Y - 0.3, 26, TXT)
        self.play(FadeIn(r1), run_time=0.6)
        self.wait(3.0)

        # ----- B: quay 90° -----
        Bt.mark("apply_B")
        mB = mat_text("B", B, SOFT).move_to([0, READ_Y - 0.2, 0])
        self.play(ReplacementTransform(cap, cap := caption("Bước 2: B quay tất cả thêm 90°")),
                  ReplacementTransform(mA, mB), FadeOut(r1), run_time=0.6)
        run(lambda s: rot(np.pi / 2 * s) @ A, 5.0, *[pp.s.animate.set_value(10.0) for pp in pens], rf=linear)
        mBA = mat_text("BA", BA, MINT).move_to([0, READ_Y - 0.2, 0])
        r2 = readout("e₁ → (1; 0) → (0; 1)      e₂ → (1; 1) → (−1; 1)", READ2_Y - 0.3, 26, TXT)
        self.play(ReplacementTransform(mB, mBA), FadeIn(r2), *[flash(P(BA @ v), MINT) for v in ([1, 0], [0, 1])],
                  run_time=0.9)
        self.wait(3.5)

        # ----- một ma trận duy nhất -----
        Bt.mark("single")
        ghost = flag.copy().clear_updaters().set_fill(opacity=0).set_stroke(MINT, 3, 0.9)
        ghost_d = DashedVMobject(ghost, num_dashes=40)
        for pp in pens:
            for m in pp.mobs():
                m.clear_updaters()
        self.add(ghost_d)
        self.play(FadeOut(VGroup(*[m for pp in pens for m in pp.mobs()])), FadeOut(r2),
                  ReplacementTransform(cap, cap := caption("Làm lại trong một bước bằng ma trận BA")), run_time=0.8)
        run(lambda s: BA + (I2 - BA) * s, 2.5)
        self.wait(0.6)
        run(lambda s: I2 + (BA - I2) * s, 6.0)
        self.play(flash(P(BA @ [1.25, 1.6]), MINT), run_time=0.8)
        r3 = readout("trùng khít: (BA)x = B(Ax)", READ2_Y - 0.3, 30, MINT)
        self.play(FadeIn(r3), run_time=0.6)
        self.wait(2.5)

        # ----- đổi thứ tự -----
        Bt.mark("reverse")
        self.play(ReplacementTransform(cap, cap := caption("Đổi thứ tự: quay trước, trượt sau?")), FadeOut(r3),
                  run_time=0.6)
        run(lambda s: BA + (I2 - BA) * s, 2.5)
        mB2 = mat_text("B", B, SOFT).move_to([0, READ_Y - 0.2, 0])
        self.play(ReplacementTransform(mBA, mB2), run_time=0.5)
        run(lambda s: rot(np.pi / 2 * s), 5.0)
        mA2 = mat_text("A", A, ACC).move_to([0, READ_Y - 0.2, 0])
        self.play(ReplacementTransform(mB2, mA2), run_time=0.5)
        run(lambda s: (I2 + (A - I2) * s) @ B, 5.0)
        mAB = mat_text("AB", AB, WARN).move_to([0, READ_Y - 0.2, 0])
        r4 = readout("lá cờ nằm chỗ khác: AB ≠ BA", READ2_Y - 0.3, 30, WARN)
        self.play(ReplacementTransform(mA2, mAB), FadeIn(r4), run_time=0.8)
        self.wait(3.0)

        # ----- cột của tích -----
        Bt.mark("columns")
        run(lambda s: AB + (BA - AB) * s, 3.0)
        mBA2 = mat_text("BA", BA, MINT).move_to([0, READ_Y - 0.2, 0])
        self.play(ReplacementTransform(mAB, mBA2), FadeOut(r4),
                  ReplacementTransform(cap, cap := caption("Cột j của BA = B nhân cột j của A")), run_time=0.6)
        for j, (v, c) in enumerate((((1, 0), ACC), ((1, 1), SOFT))):
            Av = A @ np.array(v, float)
            col = arrow(P(0, 0), P(Av), c, width=5)
            self.play(GrowArrow(col), run_time=0.6)
            self.play(Rotate(col, angle=np.pi / 2, about_point=P(0, 0)), run_time=2.0)
            rj = readout(f"cột {j + 1}:  B · ({nfmt(Av[0])}; {nfmt(Av[1])}) = ({nfmt((B @ Av)[0])}; "
                         f"{nfmt((B @ Av)[1])})", READ2_Y - 0.3, 28, c)
            self.play(FadeIn(rj), flash(P(B @ Av), c), run_time=0.7)
            self.wait(1.2)
            self.play(FadeOut(rj), FadeOut(col), run_time=0.5)

        # ----- lặp BA: sáu lần thì về chỗ cũ -----
        Bt.mark("power")
        Mp = [np.linalg.matrix_power(BA, k) for k in range(7)]
        assert np.allclose(Mp[3], -I2) and np.allclose(Mp[6], I2)
        TIP = FLAG[8]
        STEP = 2.4

        def Mof(x):
            k = min(int(x // STEP), 5)
            u = smooth(min(max(x / STEP - k, 0.0), 1.0))
            return Mp[k] @ (I2 + (BA - I2) * u)
        tip_pen = Pen(lambda x: P(Mof(x) @ TIP), color=MINT, trail=0.8, lit_width=2.6, lit_opacity=0.75, samples=30)
        tip_pen.s.add_updater(lambda m: st.__setitem__("M", Mof(m.get_value())))
        kk = live_text(lambda: f"đã áp dụng BA: {min(int((tip_pen.s.get_value() + 0.3) // STEP), 6)} lần",
                       READ2_Y - 0.3, 28, MINT)
        self.play(ReplacementTransform(cap, cap := caption("Lặp lại BA nhiều lần: lá cờ đi đâu?")), FadeIn(kk),
                  FadeOut(ghost_d), run_time=0.6)
        self.add(tip_pen.s, *tip_pen.mobs())
        for k in range(6):
            self.play(tip_pen.s.animate.set_value(STEP * (k + 1)), run_time=STEP, rate_func=linear)
            if k == 2:
                r5 = readout("3 lần: (BA)³ = −I, lá cờ lộn ngược qua gốc", READ2_Y - 0.9, 26, ACC)
                self.play(FadeIn(r5), flash(P(-TIP), ACC), run_time=0.7)
                self.wait(1.0)
                self.play(FadeOut(r5), run_time=0.4)
        tip_pen.s.clear_updaters()
        st["M"] = I2.copy()
        r6 = readout("6 lần: (BA)⁶ = I, về đúng chỗ cũ", READ2_Y - 0.9, 28, MINT)
        self.play(FadeIn(r6), flash(P(TIP), MINT), run_time=0.8)
        self.wait(2.0)
        for m in tip_pen.mobs():
            m.clear_updaters()
        self.play(FadeOut(VGroup(r6, kk, *tip_pen.mobs())), run_time=0.6)
        self.remove(tip_pen.s)
        run(lambda s: I2 + (BA - I2) * s, 2.0)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        f1 = Text("(BA) x = B (A x)", font=FONT, font_size=40, color=TXT)
        f2 = Text("cột j của BA = B · (cột j của A)", font=FONT, font_size=34, color=TXT)
        f3 = Text("AB ≠ BA (thường là vậy)", font=FONT, font_size=34, color=WARN)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.5), 7.0).move_to([0, 2.2, 0])
        box = SurroundingRectangle(card, buff=0.45, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.94)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeIn(box), run_time=0.8)
        self.play(LaggedStart(FadeIn(f1), FadeIn(f2), FadeIn(f3), lag_ratio=0.6), run_time=2.4)
        self.wait(5.5)

        # ----- câu đố -----
        Bt.mark("puzzle")
        F = np.array([[1.0, 0.0], [0.0, -1.0]])
        q = fit(Text("Quay 90° rồi lật qua trục hoành,\nhay lật trước rồi mới quay:\nlá cờ có về cùng một chỗ không?",
                     font=FONT, font_size=32, color=TXT, line_spacing=1.2), 8.2).move_to([0, -2.6, 0])
        self.play(FadeOut(VGroup(box, card, mBA2)), ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        run(lambda s: BA + (I2 - BA) * s, 2.5)
        run(lambda s: rot(np.pi / 2 * s), 3.5)
        run(lambda s: (I2 + (F - I2) * s) @ B, 3.5)
        self.wait(1.0)
        run(lambda s: (F @ B) + (I2 - F @ B) * s, 2.5)
        self.wait(5.0)
        Bt.save()


def smooth_rf(x):
    return smooth(x)
