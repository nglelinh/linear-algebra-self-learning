"""Reel pca-covariance-eigen (Chương 11, bài 11-05): PCA là vectơ riêng của ma trận hiệp phương sai.
200 điểm có hiệp phương sai mẫu (chia n − 1) đúng bằng Σ = [10 6; 6 5].
Vết 15, định thức 14: λ² − 15λ + 14 = (λ − 14)(λ − 1); v₁ ∝ (3; 2) ở 33,69°, v₂ ∝ (2; −3).
PC1 giữ 14/15 ≈ 93,3% phương sai; trung bình bình phương khoảng cách vuông góc (chia n − 1) = λ₂ = 1.
Hồi quy y theo x: hệ số góc 6/10 = 0,6; x theo y: 5/6; PC1: 2/3 (nằm giữa).
Đổi y × 10: Σ' = [10 60; 60 500], λ ≈ 507,24 và 2,76, PC1 ở 83,1° giữ 99,5%.
Chuẩn hoá: ma trận tương quan [1 r; r 1], r = 6/√50 ≈ 0,849, PC1 ở 45° giữ (1 + r)/2 ≈ 92,4%.
Câu đố: Σ = [4 2; 2 1] có λ = 5 và 0, PC1 giữ 100%.
Render (Mac): source ~/teaching/.venv-manim/bin/activate
  manim -qh --fps 30 --disable_caching pca_covariance_eigen.py PcaCovarianceEigen
Lời dẫn và mốc giây: vo_scripts_pca_covariance_eigen.py."""
from la_theme import *

SLUG = "pca-covariance-eigen"
SIG = np.array([[10.0, 6.0], [6.0, 5.0]])
N = 200
rng = np.random.default_rng(7)
Z = []
while len(Z) < N:
    z = rng.standard_normal(2)
    if np.linalg.norm(z) < 2.4:
        Z.append(z)
Z = np.array(Z)
Z -= Z.mean(axis=0)
Lz = np.linalg.cholesky(np.cov(Z.T))
Z = Z @ np.linalg.inv(Lz).T
assert np.allclose(np.cov(Z.T), np.eye(2))
D = Z @ np.linalg.cholesky(SIG).T          # dữ liệu đã trừ trung bình
assert np.allclose(np.cov(D.T), SIG) and np.allclose(D.mean(axis=0), 0)
w_, V_ = np.linalg.eigh(SIG)
assert np.allclose(w_, [1, 14])
V1 = np.array([3.0, 2.0]) / 13 ** 0.5
V2 = np.array([2.0, -3.0]) / 13 ** 0.5
assert np.allclose(SIG @ V1, 14 * V1) and np.allclose(SIG @ V2, V2)
TH1 = np.arctan2(2, 3)
assert abs(np.degrees(TH1) - 33.69) < 0.01
perp2 = ((D @ V2) ** 2).sum() / (N - 1)
assert abs(perp2 - 1) < 1e-9
assert abs(SIG[0, 1] / SIG[0, 0] - 0.6) < 1e-12 and abs(SIG[1, 1] / SIG[0, 1] - 5 / 6) < 1e-12
S10 = np.diag([1, 10.0]) @ SIG @ np.diag([1, 10.0])
w10, V10 = np.linalg.eigh(S10)
assert abs(w10[1] / w10.sum() - 0.9946) < 1e-3 and abs(np.degrees(np.arctan2(abs(V10[1, 1]), abs(V10[0, 1]))) - 83.12) < 0.01
R_ = 6 / 50 ** 0.5
assert abs((1 + R_) / 2 - 0.924) < 1e-3
assert np.allclose(np.linalg.eigvalsh([[4, 2], [2, 1]]), [0, 5])

PL = Plane2D(C=(0, 1.5, 0), U=0.32, R=12.5)
P = PL.P


def nf(x, d=1):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


def u_at(th):
    return np.array([np.cos(th), np.sin(th)])


def var_along(th, S=SIG):
    u = u_at(th)
    return float(u @ S @ u)


def pca_of(A):
    S = np.cov(A.T)
    w, V = np.linalg.eigh(S)
    v = V[:, 1] if V[1, 1] >= 0 else -V[:, 1]
    return w, v


class Cloud(VGroup):
    """N chấm sáng nhẹ; vị trí lấy từ fn() (mảng N x 2 theo đơn vị dữ liệu) qua hàm chiếu proj.
    Độ sáng chung qua tracker op (không dùng set_opacity để quầng không bị tô đặc)."""

    def __init__(self, fn, proj=P, color=TXT, halo=ACC):
        super().__init__()
        self.fn, self.proj = fn, proj
        self.op = ValueTracker(1.0)
        self.hb = np.full(N, 0.22)
        self._last = None
        for _ in range(N):
            self.add(VGroup(Circle(radius=0.085, stroke_width=0, fill_color=halo, fill_opacity=0.22),
                            Circle(radius=0.033, stroke_width=0, fill_color=color, fill_opacity=0.95)))
        self.add_updater(lambda m: m.refresh())
        self.refresh()

    def refresh(self):
        A = self.fn()
        o = self.op.get_value()
        key = (o, tuple(self.hb[:3]))
        for d, a, h in zip(self, A, self.hb):
            d.move_to(self.proj(a))
            if key != self._last:
                d[0].set_fill(opacity=h * o)
                d[1].set_fill(opacity=0.95 * o)
        self._last = key
        return self

    def tint(self, cols, base):
        for d, c in zip(self, cols):
            d[0].set_fill(c)
        self.hb[:] = base
        self._last = None
        return self


class PcaCovarianceEigen(Scene):
    def construct(self):
        Bt = Beats(self, SLUG)
        self.add(background())
        ttl = title("PCA: vectơ riêng của hiệp phương sai", 44)
        cap = caption("200 điểm: giữ một số cho mỗi điểm?")

        def swap(text, color=SOFT, extra=(), rt=0.6):
            nonlocal cap
            new = caption(text, color=color)
            self.play(ReplacementTransform(cap, new), *extra, run_time=rt)
            cap = new

        ax = PL.static_grid(step=2.0, opacity=0.12)
        # ================= 1. HOOK =================
        Bt.mark("hook")
        cl = Cloud(lambda: D)
        self.play(FadeIn(ttl), FadeIn(cap), FadeIn(ax), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in cl], lag_ratio=0.012), run_time=3.0)
        self.add(cl)
        self.wait(1.2)

        Bt.mark("hook_axis")
        th = ValueTracker(np.radians(100))
        LA = 11.0

        def tip(v):
            return P(LA * u_at(v))
        axis = always_redraw(lambda: Line(P(-LA * u_at(th.get_value())), tip(th.get_value()),
                                          color=MINT, stroke_width=3, stroke_opacity=0.85))
        head = glow_dot(tip(th.get_value()), MINT)
        head.add_updater(lambda m: m.move_to(tip(th.get_value())))
        trail = comet_trail(tip, th, color=MINT, length=0.9)

        def shadow():
            u = u_at(th.get_value())
            g = VGroup()
            for a in D[::2]:
                g.add(Dot(P((a @ u) * u), radius=0.03, color=MINT, fill_opacity=0.9))
            return g
        sh = always_redraw(shadow)
        BX = -3.9

        def vbar():
            v = var_along(th.get_value())
            return VGroup(Rectangle(width=max(v * 0.5, 0.02), height=0.22, stroke_width=0, fill_color=MINT,
                                    fill_opacity=0.9).move_to([BX + v * 0.25, -2.75, 0]),
                          Line([BX, -2.95, 0], [BX, -2.55, 0], color=TXT, stroke_width=2))
        bar = always_redraw(vbar)
        vt = live_text(lambda: f"độ trải của bóng (phương sai): {nf(var_along(th.get_value()))}", -2.2, 28, MINT)
        swap("Quay trục qua tâm: bóng khi dài, khi ngắn")
        self.play(Create(axis), FadeIn(head), FadeIn(sh), FadeIn(bar), FadeIn(vt), run_time=1.0)
        self.add(trail)
        self.play(th.animate(rate_func=linear).set_value(np.radians(100 + 300)), run_time=9.0)
        Bt.mark("hook_q")
        swap("Hướng nào giữ được nhiều thông tin nhất?", ACC)
        self.play(th.animate(rate_func=smooth).set_value(np.radians(400 + 40)), run_time=3.0)
        self.wait(1.5)
        for m in (axis, head, trail, sh, bar, vt):
            m.clear_updaters()
        self.play(FadeOut(VGroup(axis, head, trail, sh, bar, vt)), run_time=0.7)

        # ================= 2. HIỆP PHƯƠNG SAI =================
        Bt.mark("cov_x")
        swap("Độ trải theo x là 10, theo y là 5")
        sx, sy = 10 ** 0.5, 5 ** 0.5
        bx = VGroup(Line(P(-sx, -9.4), P(sx, -9.4), color=ACC, stroke_width=6),
                    Text("var(x) = 10", font=FONT, font_size=26, color=ACC).move_to(P(0, -10.6)))
        by = VGroup(Line(P(-10.6, -sy), P(-10.6, sy), color=SOFT, stroke_width=6),
                    Text("var(y) = 5", font=FONT, font_size=26, color=SOFT).rotate(PI / 2).move_to(P(-11.8, 0)))
        self.play(Create(bx[0]), FadeIn(bx[1]), run_time=1.2)
        self.play(Create(by[0]), FadeIn(by[1]), run_time=1.2)
        self.wait(2.5)

        Bt.mark("cov_xy")
        swap("cov = 6: x lớn thì y thường lớn")
        same = [ACC if a[0] * a[1] > 0 else ROSE for a in D]
        quad = VGroup(Rectangle(width=PL.U * 12, height=PL.U * 9, stroke_width=0, fill_color=ACC, fill_opacity=0.07)
                      .move_to(P(6, 4.5)),
                      Rectangle(width=PL.U * 12, height=PL.U * 9, stroke_width=0, fill_color=ACC, fill_opacity=0.07)
                      .move_to(P(-6, -4.5)))
        self.play(FadeIn(quad), run_time=0.8)
        cl.tint(same, 0.45)
        self.play(flash(P(0, 0), ACC, r_max=1.2), run_time=0.7)
        pos = sum(1 for a in D if a[0] * a[1] > 0)
        rq = readout(f"{pos} điểm ở góc phần tư I và III (vàng), {N - pos} điểm ở II và IV (hồng)", -2.3, 24, TXT)
        self.play(FadeIn(rq), run_time=0.5)
        self.wait(3.0)
        rq2 = readout("cov(x, y) = trung bình của tích x·y (chia n − 1) = 6", -3.0, 28, ACC)
        self.play(FadeIn(rq2), run_time=0.5)
        self.wait(3.0)

        Bt.mark("cov_mat")
        swap("Ghép lại: ma trận hiệp phương sai Σ")
        mat = VGroup(Text("Σ =", font=FONT, font_size=40, color=TXT),
                     Text("[ 10   6 ]\n[  6   5 ]", font=FONT, font_size=40, color=ACC, line_spacing=1.1)
                     ).arrange(RIGHT, buff=0.3).move_to([0, -3.0, 0])
        self.play(FadeOut(rq), FadeOut(rq2), FadeOut(quad), FadeIn(mat, shift=UP * 0.2),
                  run_time=1.0)
        cl.tint([ACC] * N, 0.22)
        self.wait(2.5)
        Bt.mark("cov_trace")
        tr = readout("vết = 10 + 5 = 15: tổng độ trải của dữ liệu", -4.3, 28, MINT)
        self.play(FadeIn(tr), Indicate(bx[0], color=MINT), Indicate(by[0], color=MINT), run_time=1.2)
        self.wait(3.0)
        self.play(FadeOut(VGroup(bx, by, tr)), mat.animate.scale(0.7).move_to([2.9, 5.35, 0]), run_time=0.8)

        # ================= 3. QUÉT GÓC =================
        Bt.mark("sweep")
        swap("Chiếu mọi điểm lên trục thử, đo phương sai")
        th.set_value(0.0)
        axis = always_redraw(lambda: Line(P(-LA * u_at(th.get_value())), tip(th.get_value()),
                                          color=MINT, stroke_width=3, stroke_opacity=0.85))

        def drops():
            u = u_at(th.get_value())
            g = VGroup()
            for a in D[::4]:
                f = (a @ u) * u
                g.add(Line(P(a), P(f), stroke_width=1.2, color=SOFT, stroke_opacity=0.45))
                g.add(Dot(P(f), radius=0.03, color=MINT))
            return g
        dr = always_redraw(drops)
        self.play(Create(axis), FadeIn(dr), run_time=1.0)
        vt = live_text(lambda: f"góc {nf(np.degrees(th.get_value()) % 180, 1)}°     uᵀΣu = {nf(var_along(th.get_value()), 2)}",
                       -2.3, 30, MINT)
        self.play(FadeIn(vt), run_time=0.5)
        self.play(th.animate(rate_func=smooth).set_value(np.radians(20)), run_time=3.0)
        self.wait(1.0)

        Bt.mark("sweep_curve")
        swap("Phương sai theo góc: hình hạt đậu")
        KS = 0.6   # bán kính đường cong = KS · uᵀΣu (đơn vị dữ liệu)

        def petal(v):
            return P(KS * var_along(v) * u_at(v))
        self.play(cl.op.animate.set_value(0.35), run_time=0.6)
        pen = Pen(petal, color=ACC, trail=0.7, lit=False)
        pen.s.set_value(np.radians(20))
        self.add(*pen.mobs())

        def follow(m):
            th.set_value(pen.s.get_value())
        follower = Mobject()
        follower.add_updater(follow)
        self.add(follower)
        lit = VMobject().set_stroke(ACC, 3.2, 0.9)
        a0 = np.radians(20)

        def lit_upd(m):
            s = pen.s.get_value()
            ss = np.linspace(a0, s, max(2, int((s - a0) * 60)))
            m.set_points_as_corners([petal(x) for x in ss])
        lit.add_updater(lit_upd)
        self.add(lit)
        self.play(pen.s.animate(rate_func=linear).set_value(TH1), run_time=1.6)
        Bt.mark("sweep_max")
        swap("Lớn nhất bằng 14, ở góc 33,7°", ACC)
        self.play(flash(petal(TH1), ACC, r_max=1.0), run_time=0.9)
        mx = Text("max 14", font=FONT, font_size=24, color=ACC).move_to(petal(TH1) + np.array([0.2, 0.45, 0]))
        self.play(FadeIn(mx), run_time=0.4)
        self.wait(2.0)
        self.play(pen.s.animate(rate_func=linear).set_value(TH1 + PI / 2), run_time=4.0)
        Bt.mark("sweep_min")
        swap("Nhỏ nhất bằng 1, ở hướng vuông góc", ROSE)
        self.play(flash(petal(TH1 + PI / 2), ROSE, r_max=0.7), run_time=0.9)
        mn = Text("min 1", font=FONT, font_size=24, color=ROSE).move_to(petal(TH1 + PI / 2) + np.array([-0.55, 0.25, 0]))
        self.play(FadeIn(mn), run_time=0.4)
        self.wait(1.5)
        self.play(pen.s.animate(rate_func=linear).set_value(np.radians(20) + 2 * PI), run_time=7.0)
        follower.clear_updaters()
        lit.clear_updaters()
        self.wait(1.0)
        for m in (dr, vt, axis, *pen.mobs()):
            m.clear_updaters()
        self.play(FadeOut(VGroup(lit, mx, mn, dr, vt, axis, *pen.mobs())), cl.op.animate.set_value(1.0), run_time=0.8)
        self.remove(follower)

        # ================= 4. VÌ SAO LÀ VECTƠ RIÊNG =================
        Bt.mark("eig_fan")
        swap("Cho Σ tác động lên các vectơ đơn vị")
        self.play(cl.op.animate.set_value(0.18), run_time=0.6)
        KU = 3.4     # vectơ đơn vị vẽ dài 3,4 đơn vị dữ liệu; Σu vẽ theo tỉ lệ KU/4
        s_ = ValueTracker(0.0)
        angs = np.radians(np.arange(0, 360, 22.5))

        def img(v, s):
            u = u_at(v)
            return (1 - s) * KU * u + s * (KU / 4) * (SIG @ u)

        def fan():
            s = s_.get_value()
            g = VGroup()
            for k, v in enumerate(angs):
                q = img(v, s)
                g.add(arrow(P(0, 0), P(q), spectral_n(k, len(angs)), 4, 0.16))
            return g
        fa = always_redraw(fan)
        circ = always_redraw(lambda: VMobject(stroke_color=SOFT, stroke_width=2, stroke_opacity=0.6)
                             .set_points_smoothly([P(img(v, s_.get_value())) for v in np.linspace(0, 2 * PI, 121)]))
        self.play(FadeIn(fa), Create(circ), run_time=1.2)
        self.wait(1.5)
        Bt.mark("eig_ellipse")
        swap("Tròn thành elip: mũi tên bị lệch hướng")
        self.play(s_.animate(rate_func=smooth).set_value(1.0), run_time=4.0)
        nt = readout("Σu vẽ theo tỉ lệ 1/4", -2.3, 24, SOFT)
        self.play(FadeIn(nt), run_time=0.4)
        self.wait(1.6)
        Bt.mark("eig_two")
        swap("Chỉ hai hướng giữ nguyên: (3; 2) và (2; −3)", ACC)
        e1 = DashedLine(P(-11 * V1), P(11 * V1), color=ACC, stroke_width=2.5, dash_length=0.12)
        e2 = DashedLine(P(-11 * V2), P(11 * V2), color=SOFT, stroke_width=2.5, dash_length=0.12)
        self.play(Create(e1), Create(e2), run_time=1.0)
        a1 = arrow(P(0, 0), P(KU / 4 * 14 * V1), ACC, 8, 0.25)
        a2 = arrow(P(0, 0), P(KU * V2), SOFT, 8, 0.25)
        fa.clear_updaters()
        self.play(FadeOut(fa), GrowArrow(a1), GrowArrow(a2), run_time=1.0)
        l1 = Text("× 14", font=FONT, font_size=30, color=ACC).move_to(P(KU / 4 * 14 * V1) + np.array([0.45, 0.3, 0]))
        l2 = Text("× 1", font=FONT, font_size=30, color=SOFT).move_to(P(KU / 4 * V2 * 1.0) + np.array([0.9, -0.2, 0]))
        self.play(FadeIn(l1), FadeIn(l2), flash(P(KU / 4 * 14 * V1), ACC), run_time=0.9)
        self.wait(2.2)
        Bt.mark("eig_def")
        swap("Đó là vectơ riêng: Σv = λv")
        eq = readout("Σ(3; 2) = (42; 28) = 14·(3; 2)      Σ(2; −3) = (2; −3)", -3.0, 26, TXT)
        self.play(FadeOut(nt), FadeIn(eq), run_time=0.6)
        self.wait(3.5)

        Bt.mark("eig_rayleigh")
        swap("Góc giữa u và Σu = 0 ở hai hướng đó")
        self.play(FadeOut(VGroup(a1, a2, l1, l2, eq)), run_time=0.5)
        th.set_value(np.radians(-30))
        uu = always_redraw(lambda: arrow(P(0, 0), P(KU * u_at(th.get_value())), TXT, 6, 0.2))
        su = always_redraw(lambda: arrow(P(0, 0), P(KU / 4 * SIG @ u_at(th.get_value())), ACC, 6, 0.2))

        def gap():
            u = u_at(th.get_value())
            q = SIG @ u
            return np.degrees(np.arccos(np.clip(u @ q / np.linalg.norm(q), -1, 1)))
        gt = live_text(lambda: f"góc giữa u và Σu: {nf(gap(), 1)}°", -2.3, 30, ACC)
        self.play(FadeIn(uu), FadeIn(su), FadeIn(gt), run_time=0.8)
        self.play(th.animate(rate_func=smooth).set_value(TH1), run_time=4.0)
        self.play(flash(P(KU / 4 * 14 * V1), ACC), run_time=0.8)
        self.wait(1.0)
        self.play(th.animate(rate_func=smooth).set_value(TH1 + PI / 2), run_time=4.0)
        self.play(flash(P(KU * u_at(TH1 + PI / 2)), SOFT), run_time=0.8)
        self.wait(1.0)
        Bt.mark("eig_why")
        swap("Ở đỉnh phương sai, Σu phải cùng hướng u", MINT)
        rw = readout("cực đại uᵀΣu với ‖u‖ = 1  ⇒  Σu = λu  (thương Rayleigh)", -3.0, 26, MINT)
        self.play(th.animate(rate_func=smooth).set_value(TH1), FadeIn(rw), run_time=2.5)
        self.wait(3.5)
        for m in (uu, su, gt, circ):
            m.clear_updaters()
        self.play(FadeOut(VGroup(uu, su, gt, rw, circ, e2)), cl.op.animate.set_value(1.0), run_time=0.8)

        # ================= 5. TÍNH λ =================
        Bt.mark("char")
        swap("Tìm λ: det(Σ − λI) = 0")
        cl.clear_updaters()
        self.play(FadeOut(cl), FadeOut(e1), FadeOut(ax), run_time=0.8)
        GX0, GY0 = -3.8, 1.2

        def gp(lam, p):
            return np.array([GX0 + 0.47 * lam, GY0 + 0.055 * p, 0.0])

        def poly(l):
            return l * l - 15 * l + 14
        gax = VGroup(Arrow(gp(-0.3, 0), gp(16.3, 0), buff=0, color=SOFT, stroke_width=2,
                           max_tip_length_to_length_ratio=0.03),
                     Line(gp(0, -45), gp(0, 34), color=SOFT, stroke_width=2))
        tk = VGroup(*[Text(str(v), font=FONT, font_size=20, color=SOFT).move_to(gp(v, 0) + np.array([0, -0.3, 0]))
                      for v in (5, 10, 15)])
        tk.add(Text("λ", font=FONT, font_size=26, color=SOFT).move_to(gp(16.3, 0) + np.array([0.2, 0.3, 0])))
        pe = readout("(10 − λ)(5 − λ) − 36 = λ² − 15λ + 14", -2.3, 30, TXT)
        self.play(FadeIn(gax), FadeIn(tk), FadeIn(pe), run_time=1.0)
        ppen = Pen(lambda s: gp(s, poly(s)), color=MINT, trail=0.8, lit_width=3.5)
        self.add(*ppen.mobs())
        self.play(*ppen.run(16.0), run_time=6.0)
        Bt.mark("char_roots")
        swap("Đường cong cắt trục tại λ = 1 và λ = 14", ACC)
        self.play(flash(gp(1, 0), SOFT), flash(gp(14, 0), ACC), run_time=0.9)
        r1t = Text("1", font=FONT, font_size=30, color=SOFT).move_to(gp(1, 0) + np.array([0.0, 0.45, 0]))
        r14 = Text("14", font=FONT, font_size=30, color=ACC).move_to(gp(14, 0) + np.array([-0.3, 0.45, 0]))
        self.play(FadeIn(r1t), FadeIn(r14), run_time=0.5)
        self.wait(2.0)
        Bt.mark("char_vieta")
        vi = readout("tổng 1 + 14 = 15 = vết,   tích 1 · 14 = 14 = det Σ", -3.0, 28, MINT)
        self.play(FadeIn(vi), run_time=0.5)
        self.wait(3.5)
        Bt.mark("char_share")
        swap("Hướng chính giữ 14/15 ≈ 93,3% phương sai", ACC)
        fr = ValueTracker(0.0)
        BW = 7.6

        def share():
            f = fr.get_value()
            g = VGroup(Rectangle(width=BW, height=0.4, stroke_color=TXT, stroke_width=1.5, fill_opacity=0)
                       .move_to([0, -4.0, 0]))
            w1 = BW * 14 / 15 * min(f, 1)
            if w1 > 1e-3:
                g.add(Rectangle(width=w1, height=0.4, stroke_width=0, fill_color=ACC, fill_opacity=0.9)
                      .move_to([-BW / 2 + w1 / 2, -4.0, 0]))
            if f > 1:
                w2 = BW / 15 * min(f - 1, 1)
                g.add(Rectangle(width=max(w2, 1e-3), height=0.4, stroke_width=0, fill_color=SOFT, fill_opacity=0.9)
                      .move_to([-BW / 2 + BW * 14 / 15 + w2 / 2, -4.0, 0]))
            return g
        sb = always_redraw(share)
        sl = live_text(lambda: f"λ₁ / (λ₁ + λ₂) = {nf(93.33 * min(fr.get_value(), 1), 1)}%", -4.7, 28, ACC)
        self.add(sb, sl)
        self.play(fr.animate(rate_func=smooth).set_value(2.0), run_time=3.0)
        self.wait(2.5)
        for m in ppen.mobs():
            m.clear_updaters()
        self.play(FadeOut(VGroup(gax, tk, pe, r1t, r14, vi, *ppen.mobs())), run_time=0.7)
        sb.clear_updaters()
        sl.clear_updaters()
        self.play(FadeOut(sb), FadeOut(sl), run_time=0.4)

        # ================= 6. CHIẾU VÀ BA ĐƯỜNG THẲNG =================
        Bt.mark("proj")
        swap("Chiếu xuống trục chính: hai số còn một")
        mtk = ValueTracker(0.0)
        F = np.outer(D @ V1, V1)
        cl2 = Cloud(lambda: (1 - mtk.get_value()) * D + mtk.get_value() * F)
        pc1 = Line(P(-11 * V1), P(11 * V1), color=ACC, stroke_width=3)
        self.play(FadeIn(ax), FadeIn(cl2), Create(pc1), run_time=1.0)
        self.play(mtk.animate(rate_func=smooth).set_value(1.0), run_time=3.5)
        self.wait(1.0)
        Bt.mark("proj_loss")
        swap("Phần bỏ đi: trung bình bằng λ₂ = 1", ROSE)
        res = VGroup(*[Line(P(a), P(f), color=ROSE, stroke_width=1.6, stroke_opacity=0.8) for a, f in zip(D, F)])
        self.play(mtk.animate(rate_func=smooth).set_value(0.0), Create(res, lag_ratio=0.01), run_time=3.0)
        rl = readout(f"Σ (khoảng cách)² / (n − 1) = {nf(perp2, 2)} = λ₂", -2.3, 28, ROSE)
        self.play(FadeIn(rl), run_time=0.5)
        self.wait(3.0)
        Bt.mark("reg_yx")
        swap("Hồi quy y theo x: sai số theo chiều dọc")
        idx = np.argsort(D[:, 0])[::5]
        rv = VGroup(*[Line(P(D[i]), P(D[i, 0], 0.6 * D[i, 0]), color=SOFT, stroke_width=2) for i in idx])
        ryx = Line(P(-11, -6.6), P(11, 6.6), color=SOFT, stroke_width=3)
        self.play(FadeOut(res), FadeOut(rl), Create(ryx), run_time=1.0)
        self.play(Create(rv, lag_ratio=0.03), run_time=2.0)
        ly = readout("y theo x: hệ số góc cov/var(x) = 6/10 = 0,6", -2.3, 28, SOFT)
        self.play(FadeIn(ly), run_time=0.5)
        self.wait(2.5)
        Bt.mark("reg_xy")
        swap("Hồi quy x theo y: đo theo chiều ngang", MINT)
        idy = np.argsort(D[:, 1])[::5]
        rh = VGroup(*[Line(P(D[i]), P(1.2 * D[i, 1], D[i, 1]), color=MINT, stroke_width=2) for i in idy])
        rxy = Line(P(-7.2, -6), P(7.2, 6), color=MINT, stroke_width=3)
        self.play(FadeOut(rv), Create(rxy), run_time=1.0)
        self.play(Create(rh, lag_ratio=0.03), run_time=2.0)
        lx = readout("x theo y: x = (6/5) y, hệ số góc 5/6 ≈ 0,83", -3.0, 28, MINT)
        self.play(FadeIn(lx), run_time=0.5)
        self.wait(2.5)
        Bt.mark("reg_pc")
        swap("Trục chính: hệ số góc 2/3, đo vuông góc", ACC)
        idp = idx
        rp = VGroup(*[Line(P(D[i]), P(F[i]), color=ACC, stroke_width=2.2) for i in idp])
        self.play(FadeOut(rh), Create(rp, lag_ratio=0.03), Indicate(pc1, color=ACC), run_time=2.0)
        lp = readout("0,6 < 2/3 < 0,83   (Pearson 1901)", -3.7, 26, ACC)
        self.play(FadeIn(lp), run_time=0.5)
        self.wait(3.5)
        self.play(FadeOut(VGroup(rp, ryx, rxy, ly, lx, lp, pc1)), run_time=0.7)

        # ================= 7. ĐƠN VỊ ĐO =================
        Bt.mark("scale")
        swap("Cẩn thận đơn vị: số đo y nhân 10", WARN)
        k_ = ValueTracker(1.0)
        g_ = ValueTracker(0.0)
        SDX, SDY = 10 ** 0.5, 5 ** 0.5
        STD = D / np.array([SDX, SDY]) * 3.0

        def data_now():
            k, g = k_.get_value(), g_.get_value()
            A = D * np.array([1.0, k])
            return (1 - g) * A + g * STD

        def zoom():
            A = data_now()
            return max(1.0, np.abs(A[:, 1]).max() / 8.5)

        def projz(a):
            return P(np.asarray(a) / zoom_state["z"])
        zoom_state = {"z": 1.0}
        zt = Mobject()
        zt.add_updater(lambda m: zoom_state.__setitem__("z", zoom()))
        self.add(zt)
        cl2.clear_updaters()
        self.remove(cl2)
        cl3 = Cloud(data_now, proj=projz)
        self.add(cl3)

        def pcline():
            w, v = pca_of(data_now())
            return Line(P(-11 * v), P(11 * v), color=ACC, stroke_width=3)
        pl = always_redraw(pcline)

        def pcinfo():
            w, v = pca_of(data_now())
            return f"PC1: {nf(np.degrees(np.arctan2(v[1], v[0])), 1)}°   giữ {nf(100 * w[1] / w.sum(), 1)}%"
        pinfo = live_text(pcinfo, -2.3, 32, ACC)
        self.play(Create(pl), FadeIn(pinfo), run_time=0.8)
        self.wait(1.0)
        self.play(k_.animate(rate_func=smooth).set_value(10.0), run_time=5.0)
        Bt.mark("scale_warn")
        swap("Trục dựng đứng, giữ 99,5%: do đơn vị!", WARN)
        wl = readout("Σ' = [10 60; 60 500]", -3.0, 28, WARN)
        self.play(FadeIn(wl), run_time=0.5)
        self.wait(4.0)
        Bt.mark("scale_std")
        swap("Chuẩn hoá: chia mỗi cột cho độ lệch chuẩn", MINT)
        self.play(FadeOut(wl), g_.animate(rate_func=smooth).set_value(1.0), run_time=5.0)
        sw = readout("tương quan r = 6/√50 ≈ 0,85: PC1 ở 45°, giữ (1 + r)/2", -3.0, 25, MINT)
        self.play(FadeIn(sw), run_time=0.5)
        self.wait(4.0)
        for m in (pl, pinfo, cl3, zt):
            m.clear_updaters()
        self.play(FadeOut(VGroup(pl, pinfo, sw, cl3, ax)), run_time=0.8)
        self.remove(zt)

        # ================= 8. TÓM TẮT + CÂU ĐỐ =================
        Bt.mark("summary")
        swap("Tóm tắt", ACC, extra=(FadeOut(mat),))
        steps = ["trừ trung bình", "ma trận hiệp phương sai Σ", "vectơ riêng, λ₁ ≥ λ₂ ≥ …", "chiếu lên k hướng đầu"]
        chips = VGroup()
        for i, s in enumerate(steps):
            t = Text(s, font=FONT, font_size=28, color=TXT)
            b = SurroundingRectangle(t, buff=0.22, corner_radius=0.15, color=spectral_n(i, 5), stroke_width=2.2,
                                     fill_color="#0b1330", fill_opacity=0.9)
            chips.add(VGroup(b, t))
        chips.arrange(DOWN, buff=0.55).move_to([0, 3.4, 0])
        arrs = VGroup(*[Arrow(chips[i].get_bottom(), chips[i + 1].get_top(), buff=0.05, color=SOFT, stroke_width=3,
                              max_tip_length_to_length_ratio=0.35) for i in range(3)])
        for i in range(4):
            self.play(FadeIn(chips[i], shift=UP * 0.15), *([GrowArrow(arrs[i - 1])] if i else []), run_time=0.7)
            self.wait(0.9)
        Bt.mark("summary_thm")
        th1 = Text("Hướng có phương sai lớn nhất = vectơ riêng của λ lớn nhất", font=FONT, font_size=27, color=MINT)
        th2 = Text("Phương sai giữ lại = λ₁ / (λ₁ + λ₂ + …)", font=FONT, font_size=27, color=ACC)
        thg = fit(VGroup(th1, th2).arrange(DOWN, buff=0.35), 7.6).move_to([0, -0.6, 0])
        thb = SurroundingRectangle(thg, buff=0.35, corner_radius=0.2, color="#b48cff", stroke_width=2.5,
                                   fill_color="#120f2e", fill_opacity=0.95)
        self.play(Create(thb), FadeIn(thg), run_time=1.0)
        self.wait(4.0)
        Bt.mark("history")
        hs = readout("Pearson 1901: đường khớp vuông góc\nHotelling 1933: tên gọi thành phần chính", -2.6, 26, SOFT)
        self.play(FadeIn(hs), run_time=0.6)
        self.wait(4.0)
        Bt.mark("puzzle")
        swap("Câu đố cho bạn", ACC)
        self.play(FadeOut(VGroup(chips, arrs)), VGroup(thb, thg).animate.move_to([0, 3.6, 0]),
                  hs.animate.move_to([0, 2.0, 0]), run_time=0.8)
        q = fit(Text("Σ = [ 4  2 ; 2  1 ]\nThành phần chính thứ nhất giữ bao nhiêu % phương sai?\nĐám mây dữ liệu trông thế nào?",
                     font=FONT, font_size=30, color=TXT, line_spacing=1.3), 8.0).move_to([0, -0.4, 0])
        self.play(FadeIn(q, shift=UP * 0.2), run_time=0.8)
        self.wait(14.0)
        Bt.save()
