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
        # ================= PHẦN MỞ RỘNG (≥ 3 phút) =================
        # ----- tính C từng bước -----
        Bt.mark("matrix")
        old_all = Group(*[m for m in self.mobjects if not isinstance(m, ImageMobject) and m is not ttl and m is not cap])
        self.play(ReplacementTransform(cap, cap := caption("Tính ma trận hiệp phương sai C từng bước")),
                  FadeOut(old_all), run_time=0.8)
        lines = [("dữ liệu đã trừ trung bình:  (2; 1), (1; 2), (−1; −2), (−2; −1)", TXT),
                 ("Σ x² = 4 + 1 + 1 + 4 = 10,   Σ y² = 1 + 4 + 4 + 1 = 10", SOFT),
                 ("Σ xy = 2 + 2 + 2 + 2 = 8", SOFT),
                 ("C = XᵀX / (n − 1) = (1/3)·[10 8; 8 10]", ACC),
                 ("det(C − λI) = 0:  λ = (10 ± 8)/3  ⇒  λ₁ = 6,  λ₂ = 2/3", MINT),
                 ("tỉ lệ phương sai giải thích: 6 / (6 + 2/3) = 90%", TXT)]
        objs = []
        for k, (t_, c_) in enumerate(lines):
            o = readout(t_, 4.8 - 0.85 * k, 26, c_)
            objs.append(o)
            self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(2.4)
        # biểu đồ cột phương sai
        bars = VGroup()
        for i, (v, col, nm) in enumerate([(6.0, ACC, "λ₁ = 6"), (2 / 3, SOFT, "λ₂ = 2/3")]):
            xx = -1.5 + 3.0 * i
            h = 3.2 * v / 6
            bars.add(Rectangle(width=1.6, height=h, stroke_width=0, fill_color=col, fill_opacity=0.85).move_to(
                [xx, -5.6 + h / 2, 0]))
            bars.add(Text(nm, font=FONT, font_size=24, color=col).move_to([xx, -5.95, 0]))
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) if isinstance(b, Rectangle) else FadeIn(b) for b in bars],
                              lag_ratio=0.2), run_time=1.5)
        self.wait(3.0)
        self.play(FadeOut(VGroup(*objs, bars)), run_time=0.6)

        # ----- đám mây điểm -----
        Bt.mark("cloud")
        rng = np.random.default_rng(5)
        Z = rng.multivariate_normal([0, 0], [[3, 1.6], [1.6, 1.2]], 160)
        Z = Z - Z.mean(axis=0)
        SZ = np.cov(Z.T)
        wz, Vz = np.linalg.eigh(SZ)
        lz1, lz2 = wz[1], wz[0]
        vz1 = Vz[:, 1] * np.sign(Vz[0, 1])
        vz2 = np.array([-vz1[1], vz1[0]])
        PL3 = Plane2D(C=(0, 1.7, 0), U=0.75, R=5.5)
        Q = PL3.P
        self.play(ReplacementTransform(cap, cap := caption("160 điểm: quay trục thử, đo phương sai của hình chiếu")),
                  run_time=0.6)
        axc = VGroup(Line(Q(-5.5, 0), Q(5.5, 0), color=TXT, stroke_width=1.5, stroke_opacity=0.35),
                     Line(Q(0, -4.5), Q(0, 4.5), color=TXT, stroke_width=1.5, stroke_opacity=0.35))
        dots = VGroup(*[Dot(Q(*z), radius=0.045, color=SOFT, fill_opacity=0.8) for z in Z])
        self.play(FadeIn(axc), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.01), run_time=2.0)
        th = ValueTracker(0.0)

        def ud():
            return np.array([np.cos(th.get_value()), np.sin(th.get_value())])
        tline = always_redraw(lambda: Line(Q(*(-5.2 * ud())), Q(*(5.2 * ud())), color=ACC, stroke_width=3))
        live = live_text(lambda: f"θ = {int(round(np.degrees(th.get_value())))}°     phương sai = {nf(float(ud() @ SZ @ ud()), 2)}",
                         -2.6, 27, TXT)
        self.play(FadeIn(tline), FadeIn(live), run_time=0.5)
        ang1 = float(np.arctan2(vz1[1], vz1[0]))
        self.play(th.animate.set_value(PI), run_time=6.0, rate_func=linear)
        self.play(th.animate.set_value(ang1), run_time=2.0, rate_func=smooth)
        tline.clear_updaters()
        live.clear_updaters()
        r_c1 = readout(f"lớn nhất ở θ ≈ {int(round(np.degrees(ang1)))}°:  λ₁ ≈ {nf(lz1, 2)};  vuông góc: λ₂ ≈ {nf(lz2, 2)}",
                       -3.3, 25, ACC)
        self.play(FadeIn(r_c1), run_time=0.4)
        self.wait(2.5)
        # elip hiệp phương sai
        ell = VGroup()
        for k_, op in [(1, 0.9), (2, 0.5)]:
            ts = np.linspace(0, TAU, 120)
            pts = [Q(*(k_ * (np.sqrt(lz1) * np.cos(t) * vz1 + np.sqrt(lz2) * np.sin(t) * vz2))) for t in ts]
            ell.add(VMobject(color=MINT, stroke_width=3, stroke_opacity=op).set_points_smoothly(pts))
        a1 = arrow(Q(0, 0), Q(*(2 * np.sqrt(lz1) * vz1)), ACC, 5, 0.16)
        a2 = arrow(Q(0, 0), Q(*(2 * np.sqrt(lz2) * vz2)), ROSE, 5, 0.14)
        self.play(Create(ell), GrowArrow(a1), GrowArrow(a2), run_time=1.5)
        r_c2 = readout(f"elip 1σ, 2σ: nửa trục √λ theo v₁, v₂;  v₁ giải thích {int(round(100 * lz1 / (lz1 + lz2)))}%",
                       -4.0, 24, MINT)
        self.play(FadeIn(r_c2), run_time=0.4)
        self.wait(3.0)

        # ----- nén về 1 chiều -----
        Bt.mark("compress")
        self.play(ReplacementTransform(cap, cap := caption("Nén 2 chiều → 1 chiều: chiếu mỗi điểm lên v₁")),
                  FadeOut(ell), FadeOut(a2), FadeOut(r_c1), FadeOut(r_c2), FadeOut(live), run_time=0.6)
        proj_pts = [(z @ vz1) * vz1 for z in Z]
        res = VGroup(*[Line(Q(*z), Q(*pp), color=ROSE, stroke_width=1, stroke_opacity=0.6) for z, pp in zip(Z, proj_pts)])
        self.play(Create(res), run_time=1.5)
        self.play(*[d.animate.move_to(Q(*pp)).set_color(ACC) for d, pp in zip(dots, proj_pts)], run_time=3.0)
        err = float(np.mean([np.sum((z - pp) ** 2) for z, pp in zip(Z, proj_pts)]) * 160 / 159)
        r_k1 = readout("mỗi điểm chỉ còn một số: điểm số z = v₁ᵀx", -3.0, 25, TXT)
        r_k2 = readout(f"sai số bình phương trung bình ≈ {nf(err, 2)} = λ₂: phần phương sai bị bỏ đi", -3.7, 24, ROSE)
        self.play(FadeIn(r_k1), run_time=0.4)
        self.wait(2.5)
        self.play(FadeIn(r_k2), run_time=0.4)
        self.wait(3.0)
        self.play(FadeOut(VGroup(dots, res, a1, tline, axc, r_k1, r_k2)), run_time=0.6)

        # ----- 3 chiều -----
        Bt.mark("pca3d")
        rng3 = np.random.default_rng(11)
        Rm = np.linalg.qr(rng3.normal(size=(3, 3)))[0]
        Y = rng3.normal(size=(120, 3)) @ np.diag([2.2, 1.2, 0.25]) @ Rm.T
        Y = Y - Y.mean(axis=0)
        w3, V3 = np.linalg.eigh(np.cov(Y.T))
        w3, V3 = w3[::-1], V3[:, ::-1]
        az = ValueTracker(0.3)
        EL3 = np.radians(20)
        C3 = np.array([0.0, 1.6, 0.0])
        U3 = 0.62

        def p3(v):
            a = az.get_value()
            x1 = np.cos(a) * v[0] - np.sin(a) * v[1]
            y1 = np.sin(a) * v[0] + np.cos(a) * v[1]
            return C3 + U3 * np.array([x1, v[2] * np.cos(EL3) + y1 * np.sin(EL3), 0.0])

        def cloud3():
            g = VGroup()
            for y in Y:
                g.add(Dot(p3(y), radius=0.04, color=SOFT, fill_opacity=0.8))
            for k_, col in zip(range(3), [ACC, MINT, ROSE]):
                g.add(arrow(p3(np.zeros(3)), p3(2 * np.sqrt(w3[k_]) * V3[:, k_]), col, 5, 0.14))
            return g
        cl3 = always_redraw(cloud3)
        self.play(ReplacementTransform(cap, cap := caption("3 chiều: 120 điểm, ba thành phần chính v₁, v₂, v₃")),
                  FadeIn(cl3), run_time=0.8)
        self.play(az.animate.set_value(0.3 + TAU / 2), run_time=8.0, rate_func=linear)
        r_31 = readout(f"λ ≈ {nf(w3[0], 2)},  {nf(w3[1], 2)},  {nf(w3[2], 3)}:  v₃ (hồng) rất ngắn", -3.0, 25, TXT)
        self.play(FadeIn(r_31), run_time=0.4)
        self.play(az.animate.set_value(0.3 + TAU), run_time=8.0, rate_func=linear)
        sh = [100 * w / w3.sum() for w in w3]
        r_32 = readout(f"tỉ lệ: {int(round(sh[0]))}% + {int(round(sh[1]))}% + {nf(sh[2], 1)}%:  dữ liệu gần như nằm trên một mặt phẳng",
                       -3.7, 23, MINT)
        self.play(FadeIn(r_32), run_time=0.4)
        self.wait(2.5)
        r_33 = readout("giữ v₁, v₂: nén 3 số còn 2 số mà gần như không mất thông tin", -4.4, 24, ACC)
        self.play(FadeIn(r_33), run_time=0.4)
        self.wait(3.0)
        cl3.clear_updaters()
        self.play(FadeOut(VGroup(cl3, r_31, r_32, r_33)), run_time=0.6)

        # ----- tái tạo bốn điểm ban đầu từ một thành phần -----
        Bt.mark("recon")
        self.play(ReplacementTransform(cap, cap := caption("Quay lại bốn điểm: giữ một số mỗi điểm rồi dựng lại")),
                  run_time=0.6)
        hdr = ["x (đã trừ TB)", "z = v₁ᵀx", "x̂ = z·v₁", "sai số x − x̂"]
        rows_ = [["(2; 1)", "3/√2 ≈ 2,12", "(1,5; 1,5)", "(0,5; −0,5)"],
                 ["(1; 2)", "3/√2 ≈ 2,12", "(1,5; 1,5)", "(−0,5; 0,5)"],
                 ["(−1; −2)", "−3/√2", "(−1,5; −1,5)", "(0,5; −0,5)"],
                 ["(−2; −1)", "−3/√2", "(−1,5; −1,5)", "(−0,5; 0,5)"]]
        for xv, row in zip(X, rows_):
            zz = xv @ V1
            assert np.allclose(zz * V1 + (xv - zz * V1), xv) and abs(abs(zz) - 3 / 2 ** 0.5) < 1e-9
        xs_ = [-3.0, -0.9, 1.1, 3.1]
        tbl = VGroup()
        for j_, h in enumerate(hdr):
            tbl.add(Text(h, font=FONT, font_size=21, color=SOFT).move_to([xs_[j_], 4.4, 0]))
        self.play(FadeIn(tbl), run_time=0.5)
        for i_, row in enumerate(rows_):
            rr = VGroup(*[Text(t_, font=FONT, font_size=23, color=(TXT, ACC, MINT, ROSE)[j_])
                          .move_to([xs_[j_], 3.6 - 0.7 * i_, 0]) for j_, t_ in enumerate(row)])
            tbl.add(rr)
            self.play(FadeIn(rr, shift=DOWN * 0.1), run_time=0.5)
            self.wait(1.6)
        r_e1 = readout("mỗi sai số có bình phương độ dài 0,25 + 0,25 = 0,5", 0.2, 25, ROSE)
        self.play(FadeIn(r_e1), run_time=0.4)
        self.wait(2.0)
        r_e2 = readout("tổng 4 · 0,5 = 2, chia (n − 1) = 3:  2/3 = λ₂ đúng như dự đoán", -0.5, 25, MINT)
        self.play(FadeIn(r_e2), run_time=0.4)
        self.wait(3.0)
        self.play(FadeOut(VGroup(tbl, r_e1, r_e2)), run_time=0.6)

        Bt.mark("puzzle")
        q = fit(Text("Câu hỏi: ba điểm (0; −1), (−1; 0), (1; 1) (đã là dữ liệu trừ trung bình).\nThành phần chính thứ nhất theo hướng nào?",
                     font=FONT, font_size=28, color=TXT, line_spacing=1.25), 8.2).move_to([0, -3.8, 0])
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        self.wait(15.0)
        Bt.save()
