"""Reel pca-rotating-axis (Chương 11, bài 11-05): PCA, hướng có phương sai lớn nhất.
Bốn điểm (3; 2), (2; 3), (0; −1), (−1; 0); tâm μ = (1; 1). Dữ liệu đã trừ trung bình:
X có hàng (2; 1), (1; 2), (−1; −2), (−2; −1). XᵀX = [10 8; 8 10], trị riêng 18 (hướng (1; 1)) và 2 (hướng (1; −1)).
Phương sai (chia n − 1 = 3): λ₁ = 6, λ₂ = 2/3; v₁ giải thích 90%.
Trục thử quay góc θ: phương sai hình chiếu = uᵀ C u.
Render: manim -qh --fps 30 --disable_caching pca_rotating_axis.py PcaRotatingAxis"""
from la_theme import *

PTS = np.array([[3.0, 2.0], [2.0, 3.0], [0.0, -1.0], [-1.0, 0.0]])
MU = PTS.mean(axis=0)
X = PTS - MU
XTX = X.T @ X
C = XTX / 3
assert np.allclose(MU, [1, 1]) and np.allclose(XTX, [[10, 8], [8, 10]])
w, V = np.linalg.eigh(C)
assert np.allclose(w, [2 / 3, 6])
V1 = np.array([1.0, 1.0]) / 2 ** 0.5
V2 = np.array([1.0, -1.0]) / 2 ** 0.5
assert np.allclose(C @ V1, 6 * V1) and np.allclose(C @ V2, 2 / 3 * V2)

PL = Plane2D(C=(0, 1.7, 0), U=0.95, R=4.2)
P = PL.P


def nf(x, d=2):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


def var_along(th):
    u = np.array([np.cos(th), np.sin(th)])
    return float(u @ C @ u)


class PcaRotatingAxis(Scene):
    def construct(self):
        Bt = Beats(self, "pca-rotating-axis")
        self.add(background())
        ttl = title("PCA: hướng có phương sai lớn nhất", 46)

        def axes(op=0.35):
            return VGroup(Line(P(-4.0, 0), P(4.0, 0), color=TXT, stroke_width=1.5, stroke_opacity=op),
                          Line(P(0, -3.6), P(0, 3.6), color=TXT, stroke_width=1.5, stroke_opacity=op))
        ax = axes()

        # ----- hook -----
        Bt.mark("hook")
        cap = caption("Bốn điểm dữ liệu. Nếu chỉ giữ một số cho mỗi điểm, chọn hướng nào?")
        self.play(FadeIn(ttl), FadeIn(cap), FadeIn(ax), run_time=1.0)
        dots = VGroup(*[glow_dot(P(p), ACC) for p in PTS])
        labs = VGroup()
        for p, off in zip(PTS, [[0.45, -0.3, 0], [-0.1, 0.38, 0], [-0.5, -0.3, 0], [-0.45, 0.3, 0]]):
            labs.add(Text(f"({int(p[0])}; {int(p[1])})", font=FONT, font_size=22, color=SOFT).move_to(P(p) + np.array(off)))
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.25),
                  LaggedStart(*[FadeIn(l) for l in labs], lag_ratio=0.25), run_time=2.5)
        self.wait(3.5)

        # ----- trừ trung bình -----
        Bt.mark("center")
        self.play(ReplacementTransform(cap, cap := caption("Trừ trung bình μ = (1; 1): đưa tâm dữ liệu về gốc")),
                  run_time=0.6)
        mu_dot = glow_dot(P(MU), ROSE)
        mu_lab = Text("μ", font=FONT, font_size=26, color=ROSE).next_to(P(MU), UR, 0.08)
        self.play(FadeIn(mu_dot), FadeIn(mu_lab), run_time=0.6)
        shift = ValueTracker(0.0)
        grp_pts = VGroup(dots, labs)
        start_pos = [m.get_center().copy() for m in grp_pts]
        # dịch cả đám điểm (và nhãn) đi −μ
        delta = P(0, 0) - P(MU)

        def mv(m):
            a = shift.get_value()
            for mob, s0 in zip(grp_pts, start_pos):
                mob.move_to(s0 + a * delta)
        drv = Dot().set_opacity(0)
        drv.add_updater(mv)
        self.add(drv)
        ax_new_origin = None
        self.play(shift.animate.set_value(1.0), FadeOut(mu_dot), FadeOut(mu_lab), run_time=3.0, rate_func=smooth)
        drv.clear_updaters()
        new_labs = VGroup()
        for x, old_l in zip(X, labs):
            new_labs.add(Text(f"({int(x[0])}; {int(x[1])})", font=FONT, font_size=22, color=SOFT).move_to(old_l.get_center()))
        self.play(*[ReplacementTransform(a, b) for a, b in zip(labs, new_labs)], run_time=0.8)
        labs = new_labs
        r1 = readout("dữ liệu đã trừ trung bình: (2; 1), (1; 2), (−1; −2), (−2; −1)", -3.0, 26, TXT)
        self.play(FadeIn(r1), run_time=0.6)
        self.wait(4.0)

        # ----- trục thử quay -----
        Bt.mark("rotate")
        self.play(ReplacementTransform(cap, cap := caption("Quay một trục thử: chiếu các điểm lên trục, đo độ trải")),
                  run_time=0.6)
        th = ValueTracker(0.0)
        L = 3.6

        def u_of():
            return np.array([np.cos(th.get_value()), np.sin(th.get_value())])
        axis = always_redraw(lambda: Line(P(-L * u_of()), P(L * u_of()), color=MINT, stroke_width=3))
        self.play(Create(axis), run_time=0.8)

        # đồ thị phương sai theo góc trục (phía dưới)
        GX0, GX1, GY0, GY1 = -3.4, 3.4, -5.9, -3.9

        def gp(deg, v):
            return np.array([GX0 + (GX1 - GX0) * deg / 180.0, GY0 + (GY1 - GY0) * v / 6.5, 0.0])
        gaxes = VGroup(arrow(gp(0, 0) + LEFT * 0.1, gp(180, 0) + RIGHT * 0.25, SOFT, 2, 0.12),
                       arrow(gp(0, 0), gp(0, 6.5) + UP * 0.2, SOFT, 2, 0.12))
        gticks = VGroup()
        for dg in (0, 45, 90, 135, 180):
            gticks.add(Line(gp(dg, 0), gp(dg, 0) + DOWN * 0.08, color=SOFT, stroke_width=1.5))
            gticks.add(Text(f"{dg}°", font=FONT, font_size=18, color=SOFT).next_to(gp(dg, 0), DOWN, 0.08))
        gticks.add(Text("phương sai", font=FONT, font_size=20, color=SOFT).next_to(gp(0, 6.5), LEFT, 0.1).shift(UP * 0.1 + RIGHT * 0.25))
        curve = VMobject(color=MINT, stroke_width=3)
        curve.set_points_smoothly([gp(dg, var_along(np.radians(dg))) for dg in np.linspace(0, 180, 181)])
        maxdot = glow_dot(gp(45, 6), ACC, radius=0.03)
        maxlab = Text("lớn nhất: 6", font=FONT, font_size=18, color=ACC).next_to(gp(45, 6), UP, 0.08)
        mindot = glow_dot(gp(135, 2 / 3), ROSE, radius=0.03)
        minlab = Text("nhỏ nhất: 2/3", font=FONT, font_size=18, color=ROSE).next_to(gp(135, 2 / 3), DOWN, 0.08)
        gdot = always_redraw(lambda: glow_dot(gp(np.degrees(th.get_value()), var_along(th.get_value())), TXT, radius=0.035))

        def shadows():
            g = VGroup()
            u = u_of()
            for x in X:
                t = float(x @ u)
                foot = t * u
                g.add(DashedLine(P(x), P(foot), color=SOFT, stroke_width=2, dash_length=0.08))
                g.add(glow_dot(P(foot), MINT, radius=0.03))
            return g
        sh = always_redraw(shadows)
        self.play(FadeIn(sh), run_time=0.8)
        vr = live_text(lambda: f"góc trục: {nf(np.degrees(th.get_value()), 0)}°      phương sai hình chiếu = {nf(var_along(th.get_value()))}",
                       -3.0, 28, MINT)
        self.play(FadeOut(r1), FadeIn(vr), run_time=0.5)
        self.play(FadeIn(gaxes), FadeIn(gticks), run_time=0.8)
        self.add(gdot)
        self.play(th.animate.set_value(np.radians(45)), Create(curve), run_time=6.0, rate_func=smooth)
        self.play(flash(P(0, 0), MINT), FadeIn(maxdot), FadeIn(maxlab), run_time=0.8)
        self.wait(2.0)
        self.play(th.animate.set_value(np.radians(135)), run_time=5.0, rate_func=smooth)
        self.play(FadeIn(mindot), FadeIn(minlab), run_time=0.6)
        self.wait(1.5)
        self.play(th.animate.set_value(np.radians(45)), run_time=3.0, rate_func=smooth)
        self.wait(2.0)

        # ----- thành phần chính -----
        Bt.mark("principal")
        gdot.clear_updaters()
        self.play(ReplacementTransform(cap, cap := caption("Lớn nhất ở 45°: thành phần chính v₁ = (1; 1)/√2")),
                  FadeOut(gaxes), FadeOut(gticks), FadeOut(curve), FadeOut(maxdot), FadeOut(maxlab),
                  FadeOut(mindot), FadeOut(minlab), FadeOut(gdot), run_time=0.6)
        pc2 = DashedLine(P(-2.2 * V2), P(2.2 * V2), color=ROSE, stroke_width=2.5)
        self.play(Create(pc2), run_time=0.8)
        r2 = readout("C = (1/3) [10 8; 8 10]:  λ₁ = 6 theo (1; 1),   λ₂ = 2/3 theo (1; −1)", -3.7, 26, TXT)
        r3 = readout("v₁ giải thích 6 / (6 + 2/3) = 90% phương sai", -4.3, 28, MINT)
        self.play(FadeOut(vr), FadeIn(r2), run_time=0.5)
        self.wait(3.0)
        self.play(FadeIn(r3), run_time=0.5)
        self.wait(4.0)

        # ----- điểm số và đường khớp tốt nhất -----
        Bt.mark("scores")
        self.play(ReplacementTransform(cap, cap := caption("Giữ một số cho mỗi điểm: toạ độ hình chiếu lên v₁")),
                  run_time=0.6)
        self.play(th.animate.set_value(np.radians(45)), FadeOut(vr), FadeOut(r2), FadeOut(r3),
                  run_time=1.2)
        axis.clear_updaters()
        feet = [float(x @ V1) for x in X]
        scores = ["3/√2", "3/√2", "−3/√2", "−3/√2"]
        assert np.allclose([f * 2 ** 0.5 for f in feet], [3, 3, -3, -3])
        perp = VGroup(*[DashedLine(P(x), P(float(x @ V1) * V1), color=ROSE, stroke_width=2.5, dash_length=0.08)
                        for x in X])
        self.play(FadeIn(perp), run_time=0.8)
        slabs = VGroup()
        for f, sc, off in zip(feet[:1] + feet[2:3], scores[:1] + scores[2:3], [[1.0, 0.45, 0], [-1.0, -0.45, 0]]):
            slabs.add(Text(sc, font=FONT, font_size=22, color=MINT).move_to(P(f * V1) + np.array(off)))
        self.play(LaggedStart(*[FadeIn(l) for l in slabs], lag_ratio=0.3), run_time=1.6)
        rs1 = readout("điểm số theo v₁:  X v₁ = (3; 3; −3; −3)/√2", -3.2, 28, MINT)
        self.play(FadeIn(rs1), run_time=0.6)
        self.wait(4.0)
        rs2 = readout("tổng bình phương khoảng cách vuông góc (hồng) nhỏ nhất trong mọi đường qua gốc", -3.9, 24, ROSE)
        self.play(FadeIn(rs2), run_time=0.6)
        self.wait(4.0)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        f1 = Text("trừ trung bình → hiệp phương sai C → vectơ riêng của C", font=FONT, font_size=28, color=TXT)
        f2 = Text("thành phần chính v₁: hướng có phương sai lớn nhất", font=FONT, font_size=30, color=MINT)
        f3 = Text("cũng là đường thẳng khớp tốt nhất theo khoảng cách vuông góc", font=FONT, font_size=26, color=TXT)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.4), 7.6).move_to([0, -3.9, 0])
        box = SurroundingRectangle(card, buff=0.35, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.95)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeOut(rs1), FadeOut(rs2), FadeOut(slabs),
                  FadeIn(box), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(f) for f in card], lag_ratio=0.6), run_time=2.4)
        self.wait(8.0)

        # ----- câu đố -----
        Bt.mark("puzzle")
        q = fit(Text("Câu hỏi: ba điểm (0; −1), (−1; 0), (1; 1) (đã là dữ liệu trừ trung bình).\nThành phần chính thứ nhất theo hướng nào?",
                     font=FONT, font_size=28, color=TXT, line_spacing=1.25), 8.2).move_to([0, -3.8, 0])
        self.play(FadeOut(box), FadeOut(card), ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        self.wait(15.0)
        Bt.save()
