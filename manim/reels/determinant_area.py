"""Reel determinant-area (Chương 04): định thức là hệ số co giãn diện tích (có dấu).
Render: manim -qh --fps 30 --disable_caching determinant_area.py DeterminantArea"""
from la_theme import *

PL = Plane2D(C=(0, 2.2, 0), U=0.7, R=5.0)
P = PL.P
I2 = np.eye(2)
S1 = np.array([[2.0, 0.0], [0.0, 1.5]])
S2 = np.array([[2.0, 1.0], [0.0, 1.5]])
SW = S2[:, ::-1].copy()
Cm = np.array([[1.5, 0.5], [0.0, 1.2]])
Bm = np.array([[1.0, 0.5], [0.0, 2.0]])
Am = np.array([[1.5, 0.0], [0.5, 1.0]])
det = np.linalg.det
assert abs(det(S1) - 3) < 1e-12 and abs(det(S2) - 3) < 1e-12 and abs(det(SW) + 3) < 1e-12
assert abs(det(Bm) - 2) < 1e-12 and abs(det(Am) - 1.5) < 1e-12 and abs(det(Am @ Bm) - 3) < 1e-12
R2 = np.hypot(1.0, 1.5)
TH0 = np.arctan2(1.5, 1.0)
SQ = [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)]


def nfmt(x, d=2):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


def smooth_rf(x):
    return smooth(x)


def a2_of(th):
    return R2 * np.array([np.cos(th), np.sin(th)])


class DeterminantArea(Scene):
    def construct(self):
        Bt = Beats(self, "determinant-area")
        self.add(background())
        ttl = title("Định thức là hệ số co giãn diện tích", 44)
        g0 = PL.static_grid(opacity=0.14)
        st = {"M": I2.copy()}
        grid = MovingGrid(PL, lambda: st["M"], E=1.5, n=6, opacity=0.6)

        def par_color():
            d = det(st["M"])
            return ACC if d > 1e-3 else (WARN if d < -1e-3 else TXT)
        par = Polygon(*[P(p) for p in SQ[:-1]], color=ACC, fill_color=ACC, fill_opacity=0.35, stroke_width=3)

        def par_upd(m):
            m.set_points_as_corners([P(st["M"] @ np.array(p, float)) for p in SQ])
            c = par_color()
            m.set_stroke(c, 3).set_fill(c, 0.35)
        par.add_updater(par_upd)
        c1 = always_redraw(lambda: arrow(P(0, 0), P(st["M"][:, 0]), ACC, width=6))
        c2 = always_redraw(lambda: arrow(P(0, 0), P(st["M"][:, 1]), SOFT, width=6))

        def orient():
            a, b = st["M"][:, 0], st["M"][:, 1]
            t1 = np.arctan2(a[1], a[0])
            dt = (np.arctan2(b[1], b[0]) - t1 + np.pi) % (2 * np.pi) - np.pi
            if abs(dt) < 0.08 or np.linalg.norm(a) < 1e-6:
                return VMobject()
            arc = Arc(radius=0.55 * PL.U, start_angle=t1 + 0.12 * np.sign(dt), angle=dt - 0.24 * np.sign(dt),
                      arc_center=P(0, 0), color=par_color(), stroke_width=3)
            arc.add_tip(tip_length=0.14, tip_width=0.14)
            return arc
        ori = always_redraw(orient)

        def det_txt():
            M = st["M"]
            a, b, c, d = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
            pf = lambda x: f"({nfmt(x)})" if nfmt(x).startswith("−") else nfmt(x)  # noqa: E731
            return f"det = {pf(a)}·{pf(d)} − {pf(b)}·{pf(c)} = {nfmt(det(M))}"

        def run(M_of_s, T, *anims, rf=None):
            s = ValueTracker(0.0)
            s.add_updater(lambda m: st.__setitem__("M", M_of_s(m.get_value())))
            self.add(s)
            self.play(s.animate.set_value(1.0), *anims, run_time=T, rate_func=rf or smooth_rf)
            s.clear_updaters()
            self.remove(s)

        lerp = lambda X, Y: (lambda s: X + (Y - X) * s)  # noqa: E731

        # ----- hook -----
        Bt.mark("hook")
        cap = caption("Ma trận làm ô vuông đơn vị to ra bao nhiêu?")
        self.play(FadeIn(g0), FadeIn(ttl), FadeIn(cap), FadeIn(grid), FadeIn(par), FadeIn(c1), FadeIn(c2),
                  run_time=1.2)
        self.play(flash(P(0.5, 0.5), ACC), run_time=1.0)
        self.wait(2.5)

        # ----- kéo giãn -----
        Bt.mark("stretch")
        self.play(ReplacementTransform(cap, cap := caption("Kéo giãn: cột 1 dài 2, cột 2 dài 1,5")), run_time=0.6)
        dl = live_text(det_txt, READ_Y - 0.1, 32, ACC)
        self.add(dl)
        run(lerp(I2, S1), 5.0)
        r1 = readout("ô vuông → hình chữ nhật 2 × 1,5: diện tích 3", READ2_Y - 0.3, 28, TXT)
        self.play(FadeIn(r1), run_time=0.6)
        self.wait(2.5)

        # ----- trượt: diện tích giữ nguyên -----
        Bt.mark("shear")
        self.play(ReplacementTransform(cap, cap := caption("Trượt cột 2 sang ngang: đáy và chiều cao không đổi")),
                  FadeOut(r1), run_time=0.6)
        run(lerp(S1, S2), 5.0)
        r2 = readout("hình bình hành: đáy 2 × cao 1,5 = 3", READ2_Y - 0.3, 28, TXT)
        h = DashedLine(P(1, 1.5), P(1, 0), color=TXT, stroke_width=2.5, dash_length=0.1)
        self.play(FadeIn(r2), Create(h), run_time=0.8)
        self.wait(2.5)
        self.play(FadeOut(r2), FadeOut(h), run_time=0.5)

        # ----- quay cột 2: det theo góc -----
        Bt.mark("drag")
        self.add(ori)
        self.play(ReplacementTransform(cap, cap := caption("Quay cột 2: diện tích = đáy × chiều cao")), run_time=0.6)
        th = ValueTracker(TH0)
        drv = Mobject()  # bộ đẩy riêng: không gắn updater lên chính tracker đang được animate
        drv.add_updater(lambda m: st.__setitem__("M", np.column_stack([[2.0, 0.0], a2_of(th.get_value())])))
        self.add(drv)
        tip_pen = Pen(lambda x: P(a2_of(TH0 + (np.radians(120) - TH0) * x / 4.0) if x <= 4 else
                                  a2_of(np.radians(120) + (np.radians(0) - np.radians(120)) * (x - 4) / 6.0)),
                      color=SOFT, trail=0.6, lit_width=2.0, lit_opacity=0.5)
        self.add(th, *tip_pen.mobs())
        self.play(th.animate.set_value(np.radians(120)), tip_pen.s.animate.set_value(4.0), run_time=4.0,
                  rate_func=linear)
        self.wait(0.8)

        # ----- thẳng hàng: det = 0 -----
        Bt.mark("collinear")
        self.play(ReplacementTransform(cap, cap := caption("Hai cột thẳng hàng: hình bẹp lại, diện tích 0")),
                  run_time=0.6)
        self.play(th.animate.set_value(0.0), tip_pen.s.animate.set_value(10.0), run_time=6.0, rate_func=linear)
        assert abs(det(np.column_stack([[2.0, 0.0], a2_of(0.0)]))) < 1e-12
        self.play(flash(P(R2, 0), WARN), run_time=0.8)
        self.wait(2.2)

        # ----- qua bên kia: det âm -----
        Bt.mark("negative")
        self.play(ReplacementTransform(cap, cap := caption("Quay tiếp: hình lật mặt, diện tích mang dấu âm")),
                  run_time=0.6)
        self.play(th.animate.set_value(np.radians(-50)), run_time=4.0, rate_func=smooth_rf)
        r3 = readout("mũi tên định hướng đổi chiều: det < 0", READ2_Y - 0.3, 28, WARN)
        self.play(FadeIn(r3), run_time=0.6)
        self.wait(2.0)
        self.play(th.animate.set_value(TH0), FadeOut(r3), run_time=3.0, rate_func=smooth_rf)
        drv.clear_updaters()
        self.remove(drv)
        for m in tip_pen.mobs():
            m.clear_updaters()
        self.play(FadeOut(VGroup(*tip_pen.mobs())), run_time=0.4)
        self.remove(th, tip_pen.s)
        st["M"] = S2.copy()

        # ----- đổi chỗ hai cột -----
        Bt.mark("swap")
        self.play(ReplacementTransform(cap, cap := caption("Đổi chỗ hai cột: cùng hình, nhưng ngược dấu")),
                  run_time=0.6)
        run(lerp(S2, SW), 4.0)
        r4 = readout("det(a₂, a₁) = −det(a₁, a₂) = −3", READ2_Y - 0.3, 28, WARN)
        self.play(FadeIn(r4), run_time=0.6)
        self.wait(2.0)
        run(lerp(SW, S2), 3.0, FadeOut(r4))

        # ----- mọi hình đều co giãn cùng hệ số -----
        Bt.mark("blob")
        self.play(ReplacementTransform(cap, cap := caption("Mọi hình đều nhân diện tích với det")),
                  FadeOut(ori), run_time=0.6)
        run(lerp(S2, I2), 2.5)
        circ_pts = [np.array([0.9 * np.cos(t) - 0.6, 0.9 * np.sin(t) - 0.4]) for t in np.linspace(0, 2 * np.pi, 72)]
        disk = Polygon(*[P(p) for p in circ_pts], color=MINT, fill_color=MINT, fill_opacity=0.3, stroke_width=3)
        disk.add_updater(lambda m: m.set_points_as_corners([P(st["M"] @ p) for p in circ_pts + [circ_pts[0]]]))
        self.play(FadeIn(disk), run_time=0.6)
        bl = readout(f"hình tròn: π · 0,9² ≈ 2,54  →  2,54 × {nfmt(det(Cm))} ≈ {nfmt(np.pi * 0.81 * det(Cm))}",
                     READ2_Y - 0.3, 26, MINT)
        run(lerp(I2, Cm), 5.0)
        self.play(FadeIn(bl), run_time=0.6)
        self.wait(2.5)
        disk.clear_updaters()
        self.play(FadeOut(VGroup(disk, bl)), run_time=0.5)
        run(lerp(Cm, I2), 2.0)

        # ----- hai phép liên tiếp -----
        Bt.mark("product")
        self.play(ReplacementTransform(cap, cap := caption("Làm B rồi làm A: diện tích nhân hai lần")), run_time=0.6)
        steps = live_text(lambda: f"diện tích: 1 → {nfmt(det(st['M']))}", READ2_Y - 0.3, 30, MINT)
        self.add(steps)
        run(lerp(I2, Bm), 4.0)
        steps.clear_updaters()
        self.play(steps.animate.become(readout("diện tích: 1 → 2 (det B = 2)", READ2_Y - 0.3, 30, MINT)),
                  run_time=0.4)
        self.wait(1.2)
        run(lambda s: (I2 + (Am - I2) * s) @ Bm, 4.0)
        self.play(steps.animate.become(readout("1 → 2 → 3 = 2 × 1,5:  det(AB) = det A · det B",
                                               READ2_Y - 0.3, 28, MINT)), flash(P(Am @ Bm @ [0.5, 0.5]), MINT),
                  run_time=0.8)
        self.wait(3.0)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        dl.clear_updaters()
        ori.clear_updaters()
        f1 = Text("det [a b; c d] = ad − bc", font=FONT, font_size=38, color=TXT)
        f2 = Text("|det| = hệ số co giãn; det < 0: hình bị lật", font=FONT, font_size=30, color=TXT)
        f3 = Text("det(AB) = det A · det B", font=FONT, font_size=34, color=MINT)
        f4 = Text("cột thẳng hàng  ⇔  det = 0", font=FONT, font_size=32, color=WARN)
        card = fit(VGroup(f1, f2, f3, f4).arrange(DOWN, buff=0.45), 7.4).move_to([0, 2.2, 0])
        box = SurroundingRectangle(card, buff=0.4, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.94)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeIn(box), FadeOut(steps), FadeOut(dl),
                  run_time=0.8)
        self.play(LaggedStart(*[FadeIn(f) for f in (f1, f2, f3, f4)], lag_ratio=0.5), run_time=2.6)
        self.wait(5.5)

        # ----- câu đố -----
        Bt.mark("puzzle")
        q = fit(Text("Ma trận [3 1; 2 k].\nk bằng bao nhiêu thì diện tích bằng 0?\nk nào thì ô vuông bị lật?",
                     font=FONT, font_size=30, color=TXT, line_spacing=1.25), 8.2).move_to([0, -2.6, 0])
        self.play(FadeOut(VGroup(box, card)), ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        M_end = Am @ Bm
        for _ in range(2):
            run(lerp(M_end, I2), 3.0)
            self.wait(0.6)
            run(lerp(I2, M_end), 3.0)
            self.wait(0.6)
        self.wait(4.0)
        Bt.save()
