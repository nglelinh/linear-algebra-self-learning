"""Reel inverse-rewind (Chương 03): nghịch đảo là chạy phim ngược.
A = [[2,1],[1,1]] (det 1, A⁻¹ = [[1,-1],[-1,2]]); suy biến S = [[2,1],[1,1/2]]. Render:
manim -qh --fps 30 --disable_caching inverse_rewind.py InverseRewind"""
from la_theme import *

PL = Plane2D(C=(0, 2.2, 0), U=0.8, R=4.5)
P = PL.P
I2 = np.eye(2)
A = np.array([[2.0, 1.0], [1.0, 1.0]])
Ai = np.array([[1.0, -1.0], [-1.0, 2.0]])
assert np.allclose(A @ Ai, I2) and abs(np.linalg.det(A) - 1) < 1e-12
S = np.array([[2.0, 1.0], [1.0, 0.5]])
assert abs(np.linalg.det(S)) < 1e-12 and np.allclose(S @ [1, -2], 0)
PTS = [((1.0, 1.0), ACC), ((-1.0, 1.0), SOFT), ((0.5, -1.0), MINT), ((-1.0, -0.5), ROSE), ((0.0, 1.5), "#c9a3ff")]
for p, _ in PTS:
    assert np.max(np.abs(A @ p)) <= 4.0


def At(t):
    """Họ ma trận [[2,1],[1,t]]: t = 1 là A, t = 1/2 là S (suy biến); det = 2t − 1."""
    return np.array([[2.0, 1.0], [1.0, t]])


def nfmt(x, d=1):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


def mat_text(name, M, color=TXT, size=32):
    r1 = Text(f"[ {nfmt(M[0, 0]):>2}  {nfmt(M[0, 1]):>2} ]", font=FONT, font_size=size, color=color)
    r2 = Text(f"[ {nfmt(M[1, 0]):>2}  {nfmt(M[1, 1]):>2} ]", font=FONT, font_size=size, color=color)
    rows = VGroup(r1, r2).arrange(DOWN, buff=0.12)
    lab = Text(f"{name} =", font=FONT, font_size=size, color=color)
    return VGroup(lab, rows).arrange(RIGHT, buff=0.25)


def smooth_rf(x):
    return smooth(x)


class InverseRewind(Scene):
    def construct(self):
        Bt = Beats(self, "inverse-rewind")
        self.add(background())
        ttl = title("Nghịch đảo là chạy phim ngược", 46)
        g0 = PL.static_grid(opacity=0.14)
        st = {"M": I2.copy()}
        grid = MovingGrid(PL, lambda: st["M"], E=1.5, n=6, opacity=0.75)
        sq = Polygon(*[P(p) for p in ((0, 0), (1, 0), (1, 1), (0, 1))], color=ACC, fill_color=ACC,
                     fill_opacity=0.25, stroke_width=2.5)
        sq.add_updater(lambda m: m.set_points_as_corners([P(st["M"] @ np.array(p, float))
                                                          for p in ((0, 0), (1, 0), (1, 1), (0, 1), (0, 0))]))
        dots = VGroup(*[glow_dot(P(p), c) for p, c in PTS])
        for d, (p, _) in zip(dots, PTS):
            d.add_updater(lambda m, p=np.array(p): m.move_to(P(st["M"] @ p)))

        def run(M_of_s, T, *anims, rf=None):
            s = ValueTracker(0.0)
            s.add_updater(lambda m: st.__setitem__("M", M_of_s(m.get_value())))
            self.add(s)
            self.play(s.animate.set_value(1.0), *anims, run_time=T, rate_func=rf or smooth_rf)
            s.clear_updaters()
            self.remove(s)

        # ----- hook -----
        Bt.mark("hook")
        cap = caption("A biến dạng mặt phẳng. Chạy ngược được không?")
        self.play(FadeIn(g0), FadeIn(ttl), FadeIn(cap), FadeIn(grid), FadeIn(sq), FadeIn(dots), run_time=1.2)
        self.play(LaggedStart(*[flash(d.get_center(), c) for d, (_, c) in zip(dots, PTS)], lag_ratio=0.2),
                  run_time=1.6)
        self.wait(2.0)

        # ----- chạy xuôi: A -----
        Bt.mark("forward")
        mA = mat_text("A", A, ACC).move_to([0, READ_Y - 0.2, 0])
        self.play(ReplacementTransform(cap, cap := caption("Chạy phim: A kéo mọi điểm đi")), FadeIn(mA), run_time=0.6)
        T = 8.0
        Mf = lambda x: I2 + (A - I2) * smooth(min(max(x / T, 0), 1))  # noqa: E731
        pens = [Pen(lambda x, p=np.array(p): P(Mf(x) @ p), color=c, trail=0.7, lit_width=2.4, lit_opacity=0.65,
                    samples=24) for p, c in PTS]
        drv = ValueTracker(0.0)
        push = Mobject()  # bộ đẩy riêng: updater không gắn lên chính tracker đang được animate
        push.add_updater(lambda m: st.__setitem__("M", Mf(drv.get_value())))
        for pp in pens:
            pp.s.add_updater(lambda m: m.set_value(drv.get_value()))
            self.add(pp.s, *pp.mobs())
        self.add(drv, push)
        self.play(drv.animate.set_value(T), run_time=T, rate_func=linear)
        r1 = readout("diện tích ô vuông vàng: det A = 2·1 − 1·1 = 1", READ2_Y - 0.3, 26, TXT)
        self.play(FadeIn(r1), run_time=0.6)
        self.wait(2.5)

        # ----- tua ngược: A⁻¹ -----
        Bt.mark("rewind")
        mAi = mat_text("A⁻¹", Ai, MINT).move_to([0, READ_Y - 0.2, 0])
        self.play(ReplacementTransform(cap, cap := caption("Tua ngược: A⁻¹ đưa từng điểm về đúng chỗ cũ")),
                  ReplacementTransform(mA, mAi), FadeOut(r1), run_time=0.6)
        self.play(drv.animate.set_value(0.0), run_time=T, rate_func=linear)
        r2 = readout("A⁻¹ A = I: làm rồi tua ngược = không làm gì", READ2_Y - 0.3, 28, MINT)
        self.play(FadeIn(r2), LaggedStart(*[flash(P(p), c) for p, c in PTS], lag_ratio=0.15), run_time=1.2)
        self.wait(2.0)
        push.clear_updaters()
        self.remove(push)
        for pp in pens:
            pp.s.clear_updaters()
            for m in pp.mobs():
                m.clear_updaters()
        self.play(FadeOut(VGroup(r2, *[m for pp in pens for m in pp.mobs()])), run_time=0.6)
        self.remove(drv, *[pp.s for pp in pens])

        # ----- cột của A⁻¹ -----
        Bt.mark("columns")
        self.play(ReplacementTransform(cap, cap := caption("Cột của A⁻¹: điểm nào bị A đưa tới e₁, e₂?")),
                  FadeOut(dots), run_time=0.6)
        for j, c in enumerate((ACC, SOFT)):
            v = Ai[:, j]
            ej = I2[:, j]
            assert np.allclose(A @ v, ej)
            vd = glow_dot(P(v), c)
            lab = Text(f"({nfmt(v[0])}; {nfmt(v[1])})", font=FONT, font_size=24, color=c)
            lab.next_to(vd, LEFT if v[0] < 0 else RIGHT, 0.15)
            self.play(FadeIn(vd, scale=0.5), FadeIn(lab), flash(P(v), c), run_time=0.8)
            pen = Pen(lambda x, v=v: P((I2 + (A - I2) * smooth(min(x / 3.0, 1))) @ v), color=c, trail=0.6,
                      lit_width=2.4, lit_opacity=0.7)
            vd.add_updater(lambda m, pen=pen: m.move_to(pen.fn(pen.s.get_value())))
            self.add(*pen.mobs())
            run(lambda s: I2 + (A - I2) * s, 3.0, pen.s.animate.set_value(3.0), rf=linear)
            rj = readout(f"A · ({nfmt(v[0])}; {nfmt(v[1])}) = ({nfmt(ej[0])}; {nfmt(ej[1])}) = e{'₁₂'[j]}",
                         READ2_Y - 0.3, 28, c)
            self.play(FadeIn(rj), flash(P(ej), c), run_time=0.7)
            self.wait(1.3)
            vd.clear_updaters()
            for m in pen.mobs():
                m.clear_updaters()
            self.play(FadeOut(VGroup(rj, vd, lab, *pen.mobs())), run_time=0.5)
            run(lambda s: A + (I2 - A) * s, 1.5)

        # ----- det tiến về 0 -----
        Bt.mark("squash")
        dots2 = VGroup(*[glow_dot(P(p), c) for p, c in PTS])
        for d, (p, _) in zip(dots2, PTS):
            d.add_updater(lambda m, p=np.array(p): m.move_to(P(st["M"] @ p)))
        self.play(ReplacementTransform(cap, cap := caption("Giờ đổi A dần dần: det tiến về 0")),
                  FadeOut(mAi), FadeIn(dots2), run_time=0.6)
        run(lambda s: I2 + (A - I2) * s, 2.5)
        tt = ValueTracker(1.0)
        push2 = Mobject()
        push2.add_updater(lambda m: st.__setitem__("M", At(tt.get_value())))
        self.add(tt, push2)

        def inv_txt():
            t = tt.get_value()
            d = 2 * t - 1
            if d < 0.02:
                return "det = 0     A⁻¹: không tồn tại"
            return f"det = {nfmt(d, 2)}     phần tử lớn nhất của A⁻¹ ≈ {nfmt(2 / d, 0)}"
        lv = live_text(lambda: f"A = [ 2  1 ; 1  {nfmt(tt.get_value(), 2)} ]", READ_Y - 0.2, 30, ACC)
        lv2 = live_text(inv_txt, READ2_Y - 0.3, 28, TXT)
        self.add(lv, lv2)
        self.play(tt.animate.set_value(0.6), run_time=5.0, rate_func=smooth_rf)
        self.wait(0.8)
        self.play(tt.animate.set_value(0.53), run_time=3.0, rate_func=smooth_rf)
        self.wait(0.8)
        self.play(tt.animate.set_value(0.5), run_time=2.0, rate_func=smooth_rf)
        push2.clear_updaters()
        self.remove(push2)
        lv.clear_updaters()
        lv2.clear_updaters()
        st["M"] = S.copy()
        self.play(flash(P(0, 0), WARN), lv2.animate.set_color(WARN), run_time=0.8)
        self.wait(2.0)

        # ----- hai điểm chồng lên nhau -----
        Bt.mark("collide")
        self.play(ReplacementTransform(cap, cap := caption("Mặt phẳng bị ép thành một đường thẳng")),
                  FadeOut(dots2), FadeOut(lv2), run_time=0.6)
        run(lambda s: S + (I2 - S) * s, 2.0)
        p, q = np.array([0.0, 1.0]), np.array([1.0, -1.0])
        assert np.allclose(S @ p, S @ q)
        pd, qd = glow_dot(P(p), SOFT), glow_dot(P(q), ROSE)
        nulls = [np.array([u, -2 * u]) for u in np.linspace(-0.75, 0.75, 7) if abs(u) > 1e-9]
        nd = VGroup(*[glow_dot(P(v), WARN).scale(0.6) for v in nulls])
        nline = DashedLine(P(-0.8, 1.6), P(0.8, -1.6), color=WARN, stroke_width=2.5, dash_length=0.12)
        self.play(FadeIn(pd, scale=0.5), FadeIn(qd, scale=0.5), FadeIn(nline), FadeIn(nd), run_time=0.8)
        for d, v in [(pd, p), (qd, q)] + list(zip(nd, nulls)):
            d.add_updater(lambda m, v=v: m.move_to(P(st["M"] @ v)))
        nline.add_updater(lambda m: m.put_start_and_end_on(P(st["M"] @ [-0.8, 1.6]),
                                                           P(st["M"] @ [0.8, -1.6]) + 1e-4 * RIGHT))
        pens2 = [Pen(lambda x, v=v: P((I2 + (S - I2) * smooth(min(x / 6.0, 1))) @ v), color=c, trail=0.8,
                     lit_width=2.4, lit_opacity=0.7) for v, c in ((p, SOFT), (q, ROSE))]
        for pp in pens2:
            self.add(*pp.mobs())
        run(lambda s: I2 + (S - I2) * s, 6.0, *[pp.s.animate.set_value(6.0) for pp in pens2], rf=linear)
        r3 = readout("(0; 1) và (1; −1) cùng rơi vào (1; 0,5); cả đường đỏ rơi vào gốc", READ2_Y - 0.3, 26, WARN)
        self.play(FadeIn(r3), flash(P(S @ p), WARN), run_time=0.8)
        self.wait(2.5)

        # ----- thử tua ngược -----
        Bt.mark("try_rewind")
        self.play(ReplacementTransform(cap, cap := caption("Tua ngược? Điểm (1; 0,5) phải về đâu?")), FadeOut(r3),
                  run_time=0.6)
        hub = P(S @ p)
        ar1 = arrow(hub, P(p), SOFT, width=4)
        ar2 = arrow(hub, P(q), ROSE, width=4)
        qm = Text("?", font=FONT, font_size=60, color=WARN).next_to(hub, UR, 0.15)
        for _ in range(2):
            self.play(FadeIn(ar1), run_time=0.6)
            self.play(FadeOut(ar1), FadeIn(ar2), run_time=0.8)
            self.play(FadeOut(ar2), run_time=0.5)
        self.play(FadeIn(qm, scale=1.6), run_time=0.6)
        r4 = readout("một điểm, nhiều điểm gốc: không có cách chạy ngược", READ2_Y - 0.3, 28, WARN)
        self.play(FadeIn(r4), run_time=0.6)
        self.wait(2.5)
        for m in [pd, qd, nline, *nd]:
            m.clear_updaters()
        for pp in pens2:
            for m in pp.mobs():
                m.clear_updaters()
        self.play(FadeOut(VGroup(pd, qd, nline, nd, qm, r4, lv, *[m for pp in pens2 for m in pp.mobs()])),
                  run_time=0.6)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        run(lambda s: S + (I2 - S) * s, 2.0)
        f1 = Text("A⁻¹ A = A A⁻¹ = I", font=FONT, font_size=40, color=TXT)
        f2 = Text("[a b; c d]⁻¹ = 1/(ad − bc) · [d −b; −c a]", font=FONT, font_size=32, color=TXT)
        f3 = Text("det A = 0  ⇒  ép mất chiều, không có A⁻¹", font=FONT, font_size=32, color=WARN)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.5), 7.2).move_to([0, 2.2, 0])
        box = SurroundingRectangle(card, buff=0.45, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.94)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeIn(box), run_time=0.8)
        self.play(LaggedStart(FadeIn(f1), FadeIn(f2), FadeIn(f3), lag_ratio=0.6), run_time=2.4)
        self.wait(5.0)

        # ================= PHẦN MỞ RỘNG (≥ 3 phút) =================
        # ----- công thức 2×2: ví dụ thứ hai -----
        Bt.mark("formula2")
        Cm = np.array([[1.0, 1.0], [-1.0, 1.0]])
        Cmi = np.array([[1.0, -1.0], [1.0, 1.0]]) / 2
        assert np.allclose(Cm @ Cmi, I2)
        self.play(ReplacementTransform(cap, cap := caption("Ví dụ: C = [1 1; −1 1] quay −45° và giãn √2")),
                  FadeOut(VGroup(box, card)), run_time=0.8)
        rf1 = readout("det C = 1·1 − 1·(−1) = 2", READ_Y, 28, TXT)
        self.play(FadeIn(rf1), run_time=0.4)
        run(lambda s: I2 + (Cm - I2) * s, 3.0)
        rf2 = readout("C⁻¹ = ½·[1 −1; 1 1]: quay ngược +45°, co 1/√2", READ2_Y, 27, MINT)
        self.play(FadeIn(rf2), run_time=0.4)
        self.wait(1.5)
        run(lambda s: Cm + (I2 - Cm) * s, 3.0)
        rf3 = readout("kiểm tra: C·C⁻¹ = ½·[1 + 1, −1 + 1; −1 + 1, 1 + 1] = I  ✓", READ2_Y - 0.6, 25, ACC)
        self.play(FadeIn(rf3), run_time=0.4)
        self.wait(3.0)
        self.play(FadeOut(VGroup(rf1, rf2, rf3)), run_time=0.5)

        # ----- Gauss–Jordan: tua ngược bằng phép biến đổi hàng -----
        Bt.mark("gaussjordan")
        E1 = np.array([[1.0, -1.0], [0.0, 1.0]])
        E2 = np.array([[1.0, 0.0], [-1.0, 1.0]])
        assert np.allclose(E2 @ E1 @ A, I2) and np.allclose(E2 @ E1, Ai)
        self.play(ReplacementTransform(cap, cap := caption("Gauss–Jordan: mỗi phép biến đổi hàng tua ngược một phần")),
                  run_time=0.6)
        run(lambda s: I2 + (A - I2) * s, 2.5)
        rg0 = readout("[A | I] = [2 1 | 1 0;  1 1 | 0 1]", READ_Y, 27, TXT)
        self.play(FadeIn(rg0), run_time=0.4)
        self.wait(1.5)
        rg1 = readout("h₁ − h₂:  [1 0 | 1 −1;  1 1 | 0 1]", READ2_Y, 27, SOFT)
        self.play(FadeIn(rg1), run_time=0.4)
        run(lambda s: A + (E1 @ A - A) * s, 3.0)
        self.wait(1.0)
        rg2 = readout("h₂ − h₁:  [1 0 | 1 −1;  0 1 | −1 2]", READ2_Y - 0.6, 27, SOFT)
        self.play(FadeIn(rg2), run_time=0.4)
        run(lambda s: E1 @ A + (I2 - E1 @ A) * s, 3.0)
        rg3 = readout("lưới về lại ô vuông: bên phải chính là A⁻¹ = [1 −1; −1 2] = E₂E₁", READ2_Y - 1.2, 24, MINT)
        self.play(FadeIn(rg3), run_time=0.4)
        self.wait(3.0)
        self.play(FadeOut(VGroup(rg0, rg1, rg2, rg3)), run_time=0.5)

        # ----- giải hệ bằng tua ngược -----
        Bt.mark("solve")
        bvec = np.array([3.0, 2.0])
        xsol = Ai @ bvec
        assert np.allclose(xsol, [1, 1]) and np.allclose(A @ xsol, bvec)
        self.play(ReplacementTransform(cap, cap := caption("Giải Ax = (3; 2): tua ngược điểm b về x")), run_time=0.6)
        run(lambda s: I2 + (A - I2) * s, 2.0)
        bdot = glow_dot(P(bvec), ROSE)
        bdot.add_updater(lambda m: m.move_to(P(st["M"] @ xsol)))
        bl_ = Text("b = (3; 2)", font=FONT, font_size=24, color=ROSE).next_to(P(bvec), UR, 0.1)
        self.play(FadeIn(bdot, scale=0.5), FadeIn(bl_), run_time=0.6)
        rs1 = readout("x = A⁻¹ b = (1·3 − 1·2;  −1·3 + 2·2) = (1; 1)", READ_Y, 27, TXT)
        self.play(FadeIn(rs1), run_time=0.4)
        self.wait(1.5)
        run(lambda s: A + (I2 - A) * s, 4.0, FadeOut(bl_))
        rs2 = readout("điểm b trở về (1; 1): góc trên của ô vuông vàng.  A(1; 1) = (3; 2) ✓", READ2_Y, 24, MINT)
        self.play(FadeIn(rs2), flash(P(xsol), MINT), run_time=0.6)
        self.wait(3.0)
        bdot.clear_updaters()
        self.play(FadeOut(VGroup(bdot, rs1, rs2)), run_time=0.5)

        # ----- thứ tự: (RA)⁻¹ = A⁻¹R⁻¹ -----
        Bt.mark("order")
        R90 = np.array([[0.0, -1.0], [1.0, 0.0]])
        self.play(ReplacementTransform(cap, cap := caption("Hai bước nối nhau: tua ngược theo thứ tự ngược lại")),
                  run_time=0.6)
        ro1 = readout("làm A trước rồi quay 90° (R):  M = R A", READ_Y, 27, TXT)
        self.play(FadeIn(ro1), run_time=0.4)
        run(lambda s: I2 + (A - I2) * s, 2.0)
        run(lambda s: A + (R90 @ A - A) * s, 2.0)
        ro2 = readout("tua: bỏ quay trước (R⁻¹), rồi mới bỏ A:  M⁻¹ = A⁻¹ R⁻¹", READ2_Y, 26, MINT)
        self.play(FadeIn(ro2), run_time=0.4)
        run(lambda s: R90 @ A + (A - R90 @ A) * s, 2.0)
        run(lambda s: A + (I2 - A) * s, 2.0)
        ro3 = readout("như mang tất rồi đi giày: cởi giày trước, cởi tất sau", READ2_Y - 0.6, 26, ACC)
        self.play(FadeIn(ro3), run_time=0.4)
        self.wait(3.0)
        self.play(FadeOut(VGroup(ro1, ro2, ro3)), run_time=0.5)

        # ----- gần suy biến: nhạy cảm -----
        Bt.mark("sensitive")
        At52 = At(0.52)
        At52i = np.linalg.inv(At52)
        assert np.allclose(At52i, [[13, -25], [-25, 50]])
        self.play(ReplacementTransform(cap, cap := caption("Gần suy biến: b nhích một chút, x nhảy rất xa")), run_time=0.6)
        rn1 = readout("A = [2 1; 1 0,52]: det = 0,04,  A⁻¹ = [13 −25; −25 50]", READ_Y, 25, TXT)
        self.play(FadeIn(rn1), run_time=0.4)
        b0 = np.array([1.0, 0.5])
        ph = ValueTracker(0.0)

        def bcur():
            return b0 + 0.05 * np.array([np.cos(ph.get_value()), np.sin(ph.get_value())])
        bd2 = always_redraw(lambda: glow_dot(P(bcur()), ROSE))
        xd2 = always_redraw(lambda: glow_dot(P(At52i @ bcur()), MINT))
        xtr = always_redraw(lambda: VMobject().set_points_as_corners(
            [P(At52i @ (b0 + 0.05 * np.array([np.cos(a), np.sin(a)]))) for a in np.linspace(0, max(ph.get_value(), 1e-3), 60)]
        ).set_stroke(MINT, 3, 0.8))
        self.play(FadeIn(bd2), FadeIn(xd2), run_time=0.6)
        self.add(xtr)
        lx = live_text(lambda: f"b = ({nfmt(bcur()[0], 2)}; {nfmt(bcur()[1], 2)})  →  x = A⁻¹b = ({nfmt((At52i @ bcur())[0], 2)}; {nfmt((At52i @ bcur())[1], 2)})",
                       READ2_Y, 25, MINT)
        self.play(FadeIn(lx), run_time=0.4)
        self.play(ph.animate.set_value(TAU), run_time=7.0, rate_func=linear)
        rn2 = readout("b dịch 0,05 mà x dịch tới gần 3: det nhỏ thì nghịch đảo khuếch đại sai số", READ2_Y - 0.6, 23, ROSE)
        self.play(FadeIn(rn2), run_time=0.4)
        self.wait(3.0)
        for m in (bd2, xd2, xtr, lx):
            m.clear_updaters()
        self.play(FadeOut(VGroup(bd2, xd2, xtr, lx, rn1, rn2)), run_time=0.5)

        # ----- câu đố -----
        Bt.mark("puzzle")
        K = A
        q = fit(Text("Ma trận [3 1; k 2].\nVới k bằng bao nhiêu thì không thể chạy phim ngược?\n"
                     "Khi đó mặt phẳng bị ép lên đường nào?", font=FONT, font_size=30, color=TXT,
                     line_spacing=1.25), 8.2).move_to([0, -2.6, 0])
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        assert np.max(np.abs(K @ [1.5, 1.5])) <= 4.5  # lưới [-1,5; 1,5]² vẫn trong khung
        for _ in range(2):
            run(lambda s: I2 + (K - I2) * s, 3.0)
            self.wait(0.6)
            run(lambda s: K + (I2 - K) * s, 3.0)
            self.wait(0.8)
        self.wait(3.5)
        Bt.save()
