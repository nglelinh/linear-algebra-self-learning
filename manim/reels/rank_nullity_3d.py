"""Reel rank-nullity-3d (Chương 06): ép khối xuống mặt phẳng, định lý hạng – số khuyết.
T(x, y, z) = (x − z, y − z): đẩy mỗi điểm dọc hướng (1; 1; 1) xuống mặt sàn z = 0. ker T = đường t(1; 1; 1).
Cảnh 3D vẽ bằng phép chiếu tự tính trong Scene 2D. Render:
manim -qh --fps 30 --disable_caching rank_nullity_3d.py RankNullity3D"""
from la_theme import *

T = np.array([[1.0, 0.0, -1.0], [0.0, 1.0, -1.0]])
K = np.array([1.0, 1.0, 1.0])
assert np.allclose(T @ K, 0) and np.linalg.matrix_rank(T) == 2
C0 = np.array([0.0, 0.9, 0.0])
U = 1.2
EL = np.radians(24)
VIEW = {"az": np.radians(-30)}


def proj(v):
    x, y, z = np.asarray(v, float)
    th = VIEW["az"]
    x1 = np.cos(th) * x - np.sin(th) * y
    y1 = np.sin(th) * x + np.cos(th) * y
    return C0 + U * np.array([x1, z * np.cos(EL) + y1 * np.sin(EL), 0.0])


def squash(v, s):
    """s = 0: điểm gốc; s = 1: ảnh T(v) đặt trên sàn z = 0 (v − z·(1; 1; 1))."""
    v = np.asarray(v, float)
    return v - s * v[2] * K


assert np.allclose(squash([0.3, 0.7, 1.2], 1)[:2], T @ [0.3, 0.7, 1.2])


def smooth_rf(x):
    return smooth(x)


class RankNullity3D(Scene):
    def construct(self):
        Bt = Beats(self, "rank-nullity-3d")
        self.add(background())
        spin = Mobject()
        spin.add_updater(lambda m, dt: VIEW.__setitem__("az", VIEW["az"] + 0.045 * dt))
        self.add(spin)
        ttl = title("Ép khối xuống mặt phẳng", 48)

        def floor():
            g = VGroup()
            for k in np.arange(-2.5, 2.51, 0.5):
                g.add(Line(proj([k, -2.5, 0]), proj([k, 2.5, 0]), color=MINT, stroke_width=1.2, stroke_opacity=0.3))
                g.add(Line(proj([-2.5, k, 0]), proj([2.5, k, 0]), color=MINT, stroke_width=1.2, stroke_opacity=0.3))
            for e, t in zip(np.eye(3), "xyz"):
                g.add(Line(proj(-2.6 * e), proj(2.6 * e), color=TXT, stroke_width=2, stroke_opacity=0.55))
                g.add(Text(t, font=FONT, font_size=26, color=TXT).move_to(proj(2.9 * e)))
            return g
        fl = always_redraw(floor)

        # ----- hook -----
        Bt.mark("hook")
        cap = caption("T đưa không gian 3 chiều xuống mặt phẳng 2 chiều")
        mtx = readout("T(x, y, z) = (x − z; y − z)", READ_Y, 32, TXT)
        self.play(FadeIn(ttl), FadeIn(cap), FadeIn(fl), FadeIn(mtx), run_time=1.0)
        cube_pts = [np.array([x, y, z]) for x in np.linspace(0.2, 1.7, 4) for y in np.linspace(0.2, 1.7, 4)
                    for z in np.linspace(0.3, 1.8, 4)]
        st = {"s": 0.0}
        cols = [spectral((p[2] - 0.3) / 1.5) for p in cube_pts]
        cube = VGroup(*[Dot(proj(p), radius=0.055, color=c) for p, c in zip(cube_pts, cols)])
        for d, p in zip(cube, cube_pts):
            d.add_updater(lambda m, p=p: m.move_to(proj(squash(p, st["s"]))))
        edges = []
        for a in range(4):
            for b in range(4):
                for ax in range(3):
                    def ep(t, a=a, b=b, ax=ax):
                        v = [0.0, 0.0, 0.0]
                        others = [i for i in range(3) if i != ax]
                        lo = [0.2, 0.2, 0.3]
                        v[others[0]] = lo[others[0]] + 0.5 * a
                        v[others[1]] = lo[others[1]] + 0.5 * b
                        v[ax] = lo[ax] + t * 1.5
                        return np.array(v)
                    if a in (0, 3) and b in (0, 3):
                        edges.append(ep)
        frame = always_redraw(lambda: VGroup(*[Line(proj(squash(e(0), st["s"])), proj(squash(e(1), st["s"])),
                                                    color=SOFT, stroke_width=1.5, stroke_opacity=0.5)
                                               for e in edges]))
        self.play(FadeIn(cube), FadeIn(frame), run_time=1.5)
        self.wait(7.0)

        # ----- hạt nhân -----
        Bt.mark("kernel")
        self.play(ReplacementTransform(cap, cap := caption("Hạt nhân: mọi điểm t·(1; 1; 1) đều về gốc")),
                  cube.animate.set_opacity(0.25), run_time=0.6)
        kp = [t * K for t in np.linspace(-1.2, 1.6, 8)]
        ks = ValueTracker(0.0)
        kd = VGroup(*[glow_dot(proj(p), WARN) for p in kp])
        for d, p in zip(kd, kp):
            d.add_updater(lambda m, p=p: m.move_to(proj(squash(p, ks.get_value()))))
        kl = always_redraw(lambda: Line(proj(-1.4 * K), proj(1.8 * K), color=WARN, stroke_width=3,
                                        stroke_opacity=0.6 * (1 - ks.get_value()) + 0.05))
        self.play(FadeIn(kl), FadeIn(kd), run_time=1.0)
        self.wait(1.5)
        self.play(ks.animate.set_value(1.0), run_time=7.0, rate_func=smooth_rf)
        self.play(flash(proj([0, 0, 0]), WARN), run_time=0.8)
        r = readout("dim ker T = 1 (một đường thẳng)", READ2_Y, 30, WARN)
        self.play(FadeIn(r), run_time=0.6)
        self.wait(4.0)
        for d in kd:
            d.clear_updaters()
        kl.clear_updaters()
        self.play(FadeOut(VGroup(kd, kl, r)), run_time=0.5)

        # ----- các đường song song -----
        Bt.mark("parallel")
        self.play(ReplacementTransform(cap, cap := caption("Mỗi đường song song với hạt nhân thành đúng một điểm")),
                  run_time=0.6)
        bases = [(np.array([1.5, 0.0, 0.0]), ACC), (np.array([0.0, 1.5, 0.0]), SOFT),
                 (np.array([-1.2, 0.6, 0.0]), ROSE)]
        ps = ValueTracker(0.0)
        groups = VGroup()
        lines = VGroup()
        for b0, c in bases:
            pts = [b0 + t * K for t in np.linspace(-0.9, 1.5, 6)]
            g = VGroup(*[glow_dot(proj(p), c).scale(0.8) for p in pts])
            for d, p in zip(g, pts):
                d.add_updater(lambda m, p=p: m.move_to(proj(squash(p, ps.get_value()))))
            groups.add(g)
            lines.add(always_redraw(lambda b0=b0, c=c: Line(proj(b0 - 1.0 * K), proj(b0 + 1.6 * K), color=c,
                                                           stroke_width=2.5,
                                                           stroke_opacity=0.6 * (1 - ps.get_value()) + 0.02)))
        self.play(FadeIn(lines), FadeIn(groups), run_time=1.2)
        self.wait(1.5)
        self.play(ps.animate.set_value(1.0), run_time=8.0, rate_func=smooth_rf)
        self.play(*[flash(proj(b0), c) for b0, c in bases], run_time=0.9)
        r = readout("đường qua (1,5; 0; 0) → điểm (1,5; 0) của mặt phẳng", READ2_Y, 26, ACC)
        self.play(FadeIn(r), run_time=0.6)
        self.wait(4.0)
        for g in groups:
            for d in g:
                d.clear_updaters()
        for ln in lines:
            ln.clear_updaters()
        self.play(FadeOut(VGroup(groups, lines, r)), run_time=0.5)

        # ----- ép cả khối -----
        Bt.mark("squash")
        self.play(ReplacementTransform(cap, cap := caption("Ép cả khối lập phương xuống mặt phẳng")),
                  cube.animate.set_opacity(1.0), run_time=0.6)
        sq = ValueTracker(0.0)
        drv = Mobject()
        drv.add_updater(lambda m: st.__setitem__("s", sq.get_value()))
        self.add(drv)
        self.play(sq.animate.set_value(1.0), run_time=10.0, rate_func=smooth_rf)
        r = readout("khối 3 chiều thành một hình lục giác phẳng: ảnh 2 chiều", READ2_Y, 26, MINT)
        self.play(FadeIn(r), run_time=0.6)
        self.wait(5.0)
        self.play(sq.animate.set_value(0.0), FadeOut(r), run_time=4.0, rate_func=smooth_rf)
        self.play(sq.animate.set_value(1.0), run_time=4.0, rate_func=smooth_rf)
        self.wait(3.0)
        drv.clear_updaters()

        # ----- đếm chiều -----
        Bt.mark("count")
        self.play(ReplacementTransform(cap, cap := caption("Đếm chiều: mất 1, còn 2, tổng là 3")), run_time=0.6)
        r1 = readout("dim ker T = 1", READ2_Y, 32, WARN)
        r2 = readout("dim im T = 2", READ2_Y - 0.6, 32, MINT)
        r3 = readout("1 + 2 = 3 = số chiều không gian nguồn", READ2_Y - 1.2, 28, TXT)
        self.play(FadeIn(r1), run_time=0.6)
        self.play(FadeIn(r2), run_time=0.6)
        self.play(FadeIn(r3), run_time=0.6)
        self.wait(7.0)
        self.play(FadeOut(VGroup(r1, r2, r3)), run_time=0.5)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        f1 = Text("dim ker T + dim im T = n", font=FONT, font_size=38, color=TXT)
        f2 = Text("hạt nhân: các điểm bị ép về 0", font=FONT, font_size=32, color=WARN)
        f3 = Text("ảnh: những gì còn lại, hạng = dim im", font=FONT, font_size=32, color=MINT)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.45), 7.4).move_to([0, -3.3, 0])
        box = SurroundingRectangle(card, buff=0.4, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.94)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeOut(mtx), FadeIn(box), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(f) for f in card], lag_ratio=0.6), run_time=2.4)
        self.wait(7.0)

        # ================= PHẦN MỞ RỘNG (≥ 3 phút) =================
        # ----- giải Tv = 0 bằng khử -----
        Bt.mark("rref")
        self.play(ReplacementTransform(cap, cap := caption("Tìm hạt nhân bằng đại số: giải Tv = 0")),
                  FadeOut(box), FadeOut(card), run_time=0.8)
        kl2 = always_redraw(lambda: Line(proj(-1.4 * K), proj(1.8 * K), color=WARN, stroke_width=3, stroke_opacity=0.7))
        self.play(FadeIn(kl2), run_time=0.5)
        lines_ = [("x − z = 0,   y − z = 0", TXT),
                  ("ma trận [1 0 −1; 0 1 −1]: trụ ở cột x, y;  z là biến tự do", SOFT),
                  ("đặt z = t:  x = t,  y = t  ⇒  ker T = { t(1; 1; 1) }", WARN),
                  ("số biến tự do = 3 − số trụ = 3 − 2 = 1 = dim ker T", MINT)]
        objs = []
        for k, (t_, c_) in enumerate(lines_):
            o = readout(t_, READ_Y - 0.62 * k, 25, c_)
            objs.append(o)
            self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(2.4)
        self.wait(1.0)
        self.play(FadeOut(VGroup(*objs)), run_time=0.5)

        # ----- ảnh = không gian cột -----
        Bt.mark("columns")
        self.play(ReplacementTransform(cap, cap := caption("Ảnh của T là không gian sinh bởi các cột")), run_time=0.6)
        cv = [np.array([1.0, 0, 0]), np.array([0, 1.0, 0]), np.array([-1.0, -1.0, 0])]
        cc = [ACC, SOFT, ROSE]
        cvs = VGroup(*[always_redraw(lambda v=v, c=c: arrow(proj([0, 0, 0]), proj(v * 1.5), c, 6, 0.16))
                       for v, c in zip(cv, cc)])
        cls = VGroup(*[always_redraw(lambda v=v, c=c, n=n: Text(n, font=FONT, font_size=24, color=c)
                                     .next_to(proj(v * 1.5), UP, 0.06))
                       for v, c, n in zip(cv, cc, ["c₁", "c₂", "c₃"])])
        self.play(LaggedStart(*[FadeIn(m) for m in cvs], lag_ratio=0.4), FadeIn(cls), run_time=1.5)
        rc1 = readout("cột của T:  c₁ = (1; 0),  c₂ = (0; 1),  c₃ = (−1; −1)", READ_Y, 25, TXT)
        self.play(FadeIn(rc1), run_time=0.4)
        self.wait(2.5)
        rc2 = readout("c₁, c₂ độc lập, đã phủ cả mặt phẳng  ⇒  hạng = dim im T = 2", READ2_Y, 25, MINT)
        self.play(FadeIn(rc2), run_time=0.4)
        self.wait(2.0)
        tt = [np.zeros(3), cv[0], cv[0] + cv[1], np.zeros(3)]
        chain = VGroup(*[always_redraw(lambda a=a, b=b, c=c: arrow(proj(a), proj(b), c, 5, 0.14))
                         for a, b, c in zip(tt[:-1], tt[1:], cc)])
        self.play(FadeOut(cvs), FadeOut(cls), LaggedStart(*[FadeIn(m) for m in chain], lag_ratio=0.5), run_time=1.5)
        rc3 = readout("1·c₁ + 1·c₂ + 1·c₃ = 0: quay về gốc  ⇒  (1; 1; 1) ∈ ker T", READ2_Y - 0.6, 25, WARN)
        self.play(FadeIn(rc3), run_time=0.4)
        self.wait(3.0)
        for m in [*cvs, *cls, *chain]:
            m.clear_updaters()
        self.play(FadeOut(VGroup(chain, rc1, rc2, rc3)), run_time=0.5)

        # ----- tập nghiệm của T(v) = w -----
        Bt.mark("preimage")
        self.play(ReplacementTransform(cap, cap := caption("Giải T(v) = (1; 0,5): cả một đường thẳng nghiệm")), run_time=0.6)
        w0 = np.array([1.0, 0.5, 0.0])
        assert np.allclose(T @ (w0 + 1.0 * K), [1, 0.5])
        pre = ValueTracker(0.0)
        ppts = [w0 + t * K for t in np.linspace(-0.6, 1.4, 7)]
        pdots = VGroup(*[glow_dot(proj(p), ACC) for p in ppts])
        for d, p in zip(pdots, ppts):
            d.add_updater(lambda m, p=p: m.move_to(proj(squash(p, pre.get_value()))))
        pline = always_redraw(lambda: Line(proj(w0 - 0.8 * K), proj(w0 + 1.6 * K), color=ACC, stroke_width=3,
                                           stroke_opacity=0.7 * (1 - pre.get_value()) + 0.03))
        self.play(FadeIn(pline), FadeIn(pdots), run_time=0.8)
        rp1 = readout("ví dụ v = (2; 1,5; 1):  T(v) = (2 − 1; 1,5 − 1) = (1; 0,5)", READ_Y, 25, TXT)
        self.play(FadeIn(rp1), run_time=0.4)
        self.wait(2.0)
        self.play(pre.animate.set_value(1.0), run_time=4.0, rate_func=smooth_rf)
        self.play(flash(proj(w0), ACC), run_time=0.6)
        rp2 = readout("v = (1; 0,5; 0) + t(1; 1; 1):  nghiệm riêng + hạt nhân", READ2_Y, 26, ACC)
        self.play(FadeIn(rp2), run_time=0.4)
        self.wait(3.0)
        for d in pdots:
            d.clear_updaters()
        pline.clear_updaters()
        kl2.clear_updaters()
        self.play(FadeOut(VGroup(pdots, pline, kl2, rp1, rp2)), run_time=0.5)

        # ----- các phép biến đổi khác: hạng 1 và hạng 3 -----
        Bt.mark("rank1")
        self.play(ReplacementTransform(cap, cap := caption("Phép khác: chiếu lên đường (1; 1; 1), hạng chỉ còn 1")),
                  FadeOut(cube), FadeOut(frame), run_time=0.6)
        MS = {"M": np.outer(K, K) / 3, "s": 0.0}
        msv = ValueTracker(0.0)
        drv2 = Mobject()
        drv2.add_updater(lambda m: MS.__setitem__("s", msv.get_value()))
        self.add(drv2)

        def mapped(p):
            return (1 - MS["s"]) * p + MS["s"] * (MS["M"] @ p)
        cube2 = VGroup(*[Dot(proj(p), radius=0.055, color=c) for p, c in zip(cube_pts, cols)])
        for d, p in zip(cube2, cube_pts):
            d.add_updater(lambda m, p=p: m.move_to(proj(mapped(p))))
        frame2 = always_redraw(lambda: VGroup(*[Line(proj(mapped(e(0))), proj(mapped(e(1))), color=SOFT,
                                                     stroke_width=1.5, stroke_opacity=0.5) for e in edges]))
        self.play(FadeIn(cube2), FadeIn(frame2), run_time=0.8)
        r11 = readout("P(v) = ((x + y + z)/3)·(1; 1; 1)", READ_Y, 27, TXT)
        self.play(FadeIn(r11), run_time=0.4)
        self.play(msv.animate.set_value(1.0), run_time=5.0, rate_func=smooth_rf)
        r12 = readout("ảnh: một đường thẳng, dim im P = 1", READ2_Y, 26, MINT)
        self.play(FadeIn(r12), run_time=0.4)
        self.wait(1.5)
        b1 = np.array([1.0, -1.0, 0]) / 2 ** 0.5
        b2 = np.array([1.0, 1.0, -2.0]) / 6 ** 0.5
        kpl = always_redraw(lambda: Polygon(*[proj(1.6 * (u * b1 + v * b2)) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))],
                                            stroke_width=1.5, stroke_color=WARN, stroke_opacity=0.6,
                                            fill_color=WARN, fill_opacity=0.15))
        kv = ValueTracker(0.0)
        kpts = [1.4 * (u * b1 + v * b2) for u in np.linspace(-1, 1, 5) for v in np.linspace(-1, 1, 5)]
        kdots = VGroup(*[Dot(proj(p), radius=0.05, color=WARN) for p in kpts])
        for d, p in zip(kdots, kpts):
            d.add_updater(lambda m, p=p: m.move_to(proj((1 - kv.get_value()) * p)))
        self.play(FadeIn(kpl), FadeIn(kdots), run_time=0.8)
        r13 = readout("hạt nhân: mặt phẳng x + y + z = 0, mọi điểm của nó về gốc", READ2_Y - 0.6, 25, WARN)
        self.play(FadeIn(r13), run_time=0.4)
        self.play(kv.animate.set_value(1.0), run_time=3.5, rate_func=smooth_rf)
        r14 = readout("dim ker = 2,  dim im = 1:   2 + 1 = 3", READ2_Y - 1.2, 28, ACC)
        self.play(FadeIn(r14), run_time=0.4)
        self.wait(3.0)
        for d in kdots:
            d.clear_updaters()
        kpl.clear_updaters()
        self.play(FadeOut(VGroup(kdots, kpl, r11, r12, r13, r14)), msv.animate.set_value(0.0), run_time=1.5)

        Bt.mark("rank3")
        self.play(ReplacementTransform(cap, cap := caption("Phép trượt H(x, y, z) = (x + 0,5z; y; z): không mất chiều nào")),
                  run_time=0.6)
        MS["M"] = np.array([[1.0, 0, 0.5], [0, 1.0, 0], [0, 0, 1.0]])
        r31 = readout("det H = 1 ≠ 0: khối lập phương thành khối hộp xiên, không bẹp", READ_Y, 25, TXT)
        self.play(FadeIn(r31), run_time=0.4)
        self.play(msv.animate.set_value(1.0), run_time=4.0, rate_func=smooth_rf)
        r32 = readout("ker H = {0}: dim 0;   ảnh = cả không gian: dim 3;   0 + 3 = 3", READ2_Y, 25, MINT)
        self.play(FadeIn(r32), run_time=0.4)
        self.wait(3.0)
        r33 = readout("hạng cao thì hạt nhân nhỏ: tổng luôn bằng số chiều nguồn", READ2_Y - 0.6, 25, ACC)
        self.play(FadeIn(r33), run_time=0.4)
        self.wait(2.5)
        for d in cube2:
            d.clear_updaters()
        frame2.clear_updaters()
        drv2.clear_updaters()
        self.play(FadeOut(VGroup(cube2, frame2, r31, r32, r33)), FadeIn(cube), FadeIn(frame), run_time=0.8)

        # ----- bảng tổng kết các trường hợp -----
        Bt.mark("summary")
        self.play(ReplacementTransform(cap, cap := caption("Mọi ma trận từ R³: hạng + số khuyết = 3")), run_time=0.6)
        A35 = np.array([[1.0, 2, 0, 1, 0], [0, 0, 1, 2, 0], [0, 0, 0, 0, 1]])
        assert np.linalg.matrix_rank(A35) == 3
        sl = [("ép xuống sàn T:  hạng 2 + khuyết 1 = 3", TXT),
              ("chiếu lên một đường:  hạng 1 + khuyết 2 = 3", SOFT),
              ("trượt H:  hạng 3 + khuyết 0 = 3;   ma trận 0:  0 + 3 = 3", ACC),
              ("hệ 3 phương trình, 5 ẩn, hạng 3  ⇒  nghiệm có 5 − 3 = 2 tham số tự do", MINT)]
        so = []
        for k, (t_, c_) in enumerate(sl):
            o = readout(t_, READ_Y - 0.6 * k, 25, c_)
            so.append(o)
            self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(2.0)
        self.wait(1.0)
        self.play(FadeOut(VGroup(*so)), run_time=0.5)

        # ----- câu đố -----
        Bt.mark("puzzle")
        q = fit(Text("T(x, y, z) = (x + y; y + z).\nHạt nhân của T là đường thẳng nào?\nẢnh có mấy chiều?",
                     font=FONT, font_size=30, color=TXT, line_spacing=1.25), 8.2).move_to([0, -3.1, 0])
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        drv.add_updater(lambda m: st.__setitem__("s", sq.get_value()))
        self.play(sq.animate.set_value(0.0), run_time=4.0, rate_func=smooth_rf)
        drv.clear_updaters()
        self.wait(11.0)
        Bt.save()
