"""Reel quadratic-form-ellipse (Chương 10, bài 10-03): elip, hyperbol và hướng chính của dạng toàn phương.
q(x, y) = 5x² + 4b xy + 2y², A(b) = [5 2b; 2b 2]: b từ 0 đến 1 làm elip q = 1 xoay nghiêng.
b = 1: A = [5 2; 2 2], trị riêng 6 (hướng (2; 1)) và 1 (hướng (1; −2)); nửa trục 1/√6 ≈ 0,41 và 1.
Hyperbol: x² + 4xy − 2y² = 1, A = [1 2; 2 −2], trị riêng 2 (hướng (2; 1)) và −3 (hướng (1; −2)).
Đường mức vẽ bằng toạ độ cực: r(θ)² = c / (uᵀ A u) khi uᵀ A u > 0.
Render: manim -qh --fps 30 --disable_caching quadratic_form_ellipse.py QuadraticFormEllipse"""
from la_theme import *

PL = Plane2D(C=(0, 1.6, 0), U=1.55, R=2.6)
P = PL.P


def nf(x, d=2):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


def A_of(b):
    return np.array([[5.0, 2.0 * b], [2.0 * b, 2.0]])


A1 = A_of(1.0)
AH = np.array([[1.0, 2.0], [2.0, -2.0]])
w1, V1 = np.linalg.eigh(A1)
assert np.allclose(w1, [1, 6])
wh, Vh = np.linalg.eigh(AH)
assert np.allclose(wh, [-3, 2])
Q1 = np.array([2.0, 1.0]) / 5 ** 0.5      # hướng trị riêng 6
Q2 = np.array([1.0, -2.0]) / 5 ** 0.5     # hướng trị riêng 1


def branches(Am, c=1.0, n=720):
    """Các nhánh liên tục của đường mức uᵀ A u · r² = c (c = 1) trong toạ độ cực."""
    out, cur = [], []
    for a in np.linspace(0, TAU, n, endpoint=False):
        u = np.array([np.cos(a), np.sin(a)])
        d = float(u @ Am @ u)
        if d * c > 1e-9:
            cur.append(np.sqrt(c / d) * u)
        else:
            if len(cur) > 1:
                out.append(cur)
            cur = []
    if len(cur) > 1:
        out.append(cur)
    # nối nhánh cuối với nhánh đầu nếu liên tục qua θ = 0
    if len(out) > 1:
        a0 = np.array([1.0, 0.0])
        if float(a0 @ Am @ a0) * c > 1e-9:
            out[0] = out[-1] + out[0]
            out.pop()
    return out


CLIPR = 2.9


def _clip_poly(pts, R=CLIPR):
    """Cắt đa giác điểm theo khung [-R, R]² (toạ độ toán), trả về các đoạn liên tục."""
    def inside(p):
        return abs(p[0]) <= R and abs(p[1]) <= R

    def cross(a, b):
        # điểm trên đoạn a->b ngay tại biên
        lo, hi = 0.0, 1.0
        for _ in range(40):
            mid = (lo + hi) / 2
            if inside(a + (b - a) * mid):
                lo = mid
            else:
                hi = mid
        return a + (b - a) * lo
    out, cur = [], []
    for k, p in enumerate(pts):
        if inside(p):
            if not cur and k > 0 and not inside(pts[k - 1]):
                cur.append(cross(p, pts[k - 1]))
            cur.append(p)
        else:
            if cur:
                cur.append(cross(pts[k - 1], p))
                out.append(cur)
                cur = []
    if cur:
        out.append(cur)
    return out


def level_curve(Am, color, width=4.5, c=1.0, opacity=1.0):
    g = VGroup()
    for br in branches(Am, c):
        closed = len(br) > 40 and np.linalg.norm(br[0] - br[-1]) < 0.05
        for piece in _clip_poly(list(br)):
            if len(piece) < 2:
                continue
            pts = [P(p) for p in piece]
            if closed and len(piece) == len(br):
                m = VMobject().set_points_smoothly(pts + [pts[0]])
            else:
                m = VMobject().set_points_as_corners(pts)
            m.set_stroke(color, width, opacity).set_fill(opacity=0)
            g.add(m)
    return g


assert len(branches(A1)) == 1 and len(branches(AH)) == 2


def curve_pen_path(Am, start_angle=0.0):
    """Đường elip tham số theo góc cực, bắt đầu từ start_angle, để bút sáng chạy quanh."""
    def fn(t):
        a = start_angle + TAU * min(max(t, 0.0), 1.0)
        u = np.array([np.cos(a), np.sin(a)])
        return P(u / np.sqrt(float(u @ Am @ u)))
    return fn


class QuadraticFormEllipse(Scene):
    def construct(self):
        Bt = Beats(self, "quadratic-form-ellipse")
        self.add(background())
        ttl = title("Elip, hyperbol và hướng chính", 48)

        def axes(op=0.35):
            lines = VGroup(Line(P(-2.6, 0), P(2.6, 0), color=TXT, stroke_width=1.5, stroke_opacity=op),
                           Line(P(0, -2.6), P(0, 2.6), color=TXT, stroke_width=1.5, stroke_opacity=op))
            labs = VGroup()
            for k in (-2, -1, 1, 2):
                labs.add(Text(str(k).replace("-", "−"), font=FONT, font_size=18, color=TXT).set_opacity(0.5)
                         .next_to(P(k, 0), DOWN, 0.06))
                labs.add(Text(str(k).replace("-", "−"), font=FONT, font_size=18, color=TXT).set_opacity(0.5)
                         .next_to(P(0, k), LEFT, 0.06))
            return VGroup(lines, labs)
        ax = axes()
        ax_lines, ax_labs = ax[0], ax[1]

        # ----- hook -----
        Bt.mark("hook")
        cap = caption("Đường 5x² + 2y² = 1 là hình gì? Còn nếu thêm số hạng xy?")
        self.play(FadeIn(ttl), FadeIn(cap), FadeIn(ax), run_time=1.0)
        b = ValueTracker(0.0)
        base = level_curve(A_of(0.0), SOFT, 4)
        self.play(Create(base), run_time=2.5)
        r0 = readout("không có số hạng xy:  5x² + 2y² = 1   →   elip nằm trên các trục toạ độ", -3.0, 26, SOFT)
        self.play(FadeIn(r0), run_time=0.6)
        self.wait(3.5)

        # ----- thêm số hạng chéo -----
        Bt.mark("cross")
        self.play(ReplacementTransform(cap, cap := caption("Thêm số hạng chéo 4xy: elip bị xoay nghiêng")),
                  run_time=0.6)
        ell = always_redraw(lambda: level_curve(A_of(b.get_value()), ACC, 5))
        self.remove(base)
        self.add(ell)
        qf = live_text(lambda: f"q = 5x² + {nf(4 * b.get_value(), 1)}xy + 2y² = 1", -3.0, 30, ACC)
        self.play(FadeOut(r0), FadeIn(qf), run_time=0.5)
        self.play(b.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        self.wait(3.0)

        # ----- ma trận -----
        Bt.mark("matrix")
        self.play(ReplacementTransform(cap, cap := caption("Viết q dưới dạng xᵀ A x với A đối xứng")), run_time=0.6)
        r1 = readout("q = 5x² + 4xy + 2y²  →  A = [5 2; 2 2]   (hệ số xy chia đôi)", -3.7, 28, TXT)
        self.play(FadeOut(qf), FadeIn(r1), run_time=0.6)
        self.wait(5.0)

        # ----- hướng chính -----
        Bt.mark("principal")
        self.play(ReplacementTransform(cap, cap := caption("Trục của elip là vectơ riêng của A")), run_time=0.6)
        e1 = DashedLine(P(-1.3 * Q1), P(1.3 * Q1), color=MINT, stroke_width=3)
        e2 = DashedLine(P(-1.6 * Q2), P(1.6 * Q2), color=ROSE, stroke_width=3)
        # nửa trục: từ tâm tới giao với elip dọc hướng riêng
        s1 = Line(P(0, 0), P(Q1 / 6 ** 0.5), color=MINT, stroke_width=7)
        s2 = Line(P(0, 0), P(Q2 * 1.0), color=ROSE, stroke_width=7)
        l1 = Text("1/√6 ≈ 0,41", font=FONT, font_size=22, color=MINT).move_to(P(1.05 * Q1) + np.array([0.75, -0.25, 0]))
        l2 = Text("1", font=FONT, font_size=24, color=ROSE).move_to(P(1.25 * Q2) + np.array([0.25, 0.2, 0]))
        assert np.allclose(A1 @ [2, 1], [12, 6]) and np.allclose(A1 @ [1, -2], [1, -2])
        self.play(Create(e1), Create(e2), run_time=1.5)
        self.play(Create(s1), Create(s2), FadeIn(l1), FadeIn(l2), run_time=1.2)
        pen = Pen(curve_pen_path(A1, np.arctan2(Q2[1], Q2[0])), color=ACC, trail=0.08, lit=False)
        self.add(*pen.mobs())
        self.play(pen.s.animate.set_value(1.0), run_time=5.0, rate_func=linear)
        self.play(FadeOut(VGroup(*pen.mobs())), run_time=0.4)
        r2 = readout("A (2; 1) = 6·(2; 1)   trị riêng 6   →   nửa trục ngắn 1/√6", -4.3, 26, MINT)
        r3 = readout("A (1; −2) = 1·(1; −2)   trị riêng 1   →   nửa trục dài 1", -4.9, 26, ROSE)
        self.play(FadeOut(r1), FadeIn(r2), run_time=0.5)
        self.wait(2.5)
        self.play(FadeIn(r3), run_time=0.5)
        self.wait(5.0)

        # ----- xoay hệ trục -----
        Bt.mark("rotate")
        self.play(ReplacementTransform(cap, cap := caption("Xoay cả hình cho trục chính trùng trục toạ độ")),
                  FadeOut(l1), FadeOut(l2), FadeOut(ax_labs), FadeOut(qf), run_time=0.6)
        grp = VGroup(ell.copy(), ax_lines.copy(), e1, e2, s1, s2)
        ell.clear_updaters()
        self.remove(ell, ax_lines)
        self.add(grp)
        th = np.arctan2(Q1[1], Q1[0])
        self.play(Rotate(grp, angle=-th, about_point=P(0, 0)), run_time=4.0, rate_func=smooth)
        r4 = readout("toạ độ mới y = Qᵀ x:   q = 6y₁² + y₂²   (không còn số hạng chéo)", -5.5, 26, ACC)
        self.play(FadeOut(r2), FadeOut(r3), FadeIn(r4), run_time=0.6)
        self.wait(5.0)

        # ----- nhiều đường mức -----
        Bt.mark("levels")
        self.play(ReplacementTransform(cap, cap := caption("Các đường mức khác: cùng hình dạng, to nhỏ khác nhau")),
                  run_time=0.6)
        lv_in = level_curve(A1, SOFT, 3.5, c=0.5, opacity=0.85)
        lv_out = level_curve(A1, ROSE, 3.5, c=2.0, opacity=0.85)
        for m in (lv_in, lv_out):
            m.rotate(-th, about_point=P(0, 0))
        lin = Text("q = 0,5", font=FONT, font_size=22, color=SOFT).move_to(P(0.0, 0.35))
        lout = Text("q = 2", font=FONT, font_size=22, color=ROSE).move_to(P(1.1, 1.3))
        lq1 = Text("q = 1", font=FONT, font_size=22, color=ACC).move_to(P(0.86, 0.95))
        self.play(Create(lv_in), Create(lv_out), FadeIn(lin), FadeIn(lout), FadeIn(lq1), run_time=2.5)
        r7 = readout("q = c:  6y₁² + y₂² = c,  nửa trục √(c/6) và √c   (cùng tỷ lệ 1 : √6)", -4.9, 26, TXT)
        self.play(FadeOut(r4), FadeIn(r7), run_time=0.6)
        self.wait(6.0)

        # ----- hyperbol -----
        Bt.mark("hyperbola")
        self.play(FadeOut(grp), FadeOut(r7), FadeOut(lv_in), FadeOut(lv_out), FadeOut(VGroup(lin, lout, lq1)),
                  ReplacementTransform(cap, cap := caption("Đổi dấu một trị riêng: elip thành hyperbol")),
                  run_time=0.8)
        ax2 = axes()
        self.play(FadeIn(ax2), run_time=0.5)
        t = ValueTracker(0.0)   # nội suy A1 -> AH
        hyp = always_redraw(lambda: level_curve((1 - t.get_value()) * A1 + t.get_value() * AH, ACC, 5))
        self.add(hyp)
        hq = live_text(lambda: "5x² + 4xy + 2y² = 1" if t.get_value() < 0.5 else "x² + 4xy − 2y² = 1", -3.0, 30, ACC)
        self.play(FadeIn(hq), run_time=0.5)
        self.play(t.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        hyp.clear_updaters()
        h1 = DashedLine(P(-2.4 * Q1), P(2.4 * Q1), color=MINT, stroke_width=3)
        h2 = DashedLine(P(-2.4 * Q2), P(2.4 * Q2), color=ROSE, stroke_width=3)
        self.play(Create(h1), Create(h2), run_time=1.2)
        r5 = readout("A = [1 2; 2 −2]:  trị riêng 2 (hướng (2; 1)) và −3 (hướng (1; −2))", -3.7, 26, TXT)
        r6 = readout("2y₁² − 3y₂² = 1:  hyperbol, đỉnh trên trục (2; 1), cách tâm 1/√2", -4.3, 26, MINT)
        assert np.allclose(AH @ [2, 1], [4, 2]) and np.allclose(AH @ [1, -2], [-3, 6])
        self.play(FadeIn(r5), run_time=0.5)
        self.wait(2.5)
        self.play(FadeIn(r6), run_time=0.5)
        self.wait(5.0)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        hyp.clear_updaters()
        f1 = Text("q(x) = xᵀ A x,   A đối xứng = Q Λ Qᵀ", font=FONT, font_size=32, color=TXT)
        f2 = Text("q = λ₁y₁² + λ₂y₂²   (trục chính = vectơ riêng)", font=FONT, font_size=30, color=MINT)
        f3 = Text("cùng dấu: elip, nửa trục 1/√λ    trái dấu: hyperbol", font=FONT, font_size=28, color=TXT)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.4), 7.6).move_to([0, -3.9, 0])
        box = SurroundingRectangle(card, buff=0.35, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.95)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeOut(VGroup(r5, r6, hq)),
                  FadeIn(box), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(f) for f in card], lag_ratio=0.6), run_time=2.4)
        self.wait(8.0)

        # ================= PHẦN MỞ RỘNG (≥ 3 phút) =================
        # ----- q trên đường tròn đơn vị -----
        Bt.mark("rayleigh")
        old_all = Group(*[m for m in self.mobjects if not isinstance(m, ImageMobject) and m is not ttl and m is not cap])
        self.play(ReplacementTransform(cap, cap := caption("Cho u chạy trên đường tròn đơn vị: q(u) đi từ 1 tới 6")),
                  FadeOut(old_all), run_time=0.8)
        ax3 = axes()
        ellr = level_curve(A1, ACC, 4)
        circ = Circle(radius=PL.U, color=SOFT, stroke_width=2, stroke_opacity=0.6).move_to(P(0, 0))
        self.play(FadeIn(ax3), Create(circ), Create(ellr), run_time=1.2)
        tq = ValueTracker(0.0)

        def uq():
            a = tq.get_value()
            return np.array([np.cos(a), np.sin(a)])

        def qv(a):
            u = np.array([np.cos(a), np.sin(a)])
            return float(u @ A1 @ u)
        uarr = always_redraw(lambda: arrow(P(0, 0), P(*uq()), SOFT, 5, 0.14))
        rdot = always_redraw(lambda: glow_dot(P(*(uq() / np.sqrt(qv(tq.get_value())))), ACC, 0.06, 0.2))
        GX0, GX1, GYb = -3.6, 3.6, -7.4

        def gq(a, v):
            return np.array([GX0 + (GX1 - GX0) * a / PI, GYb + 0.38 * v, 0.0])
        gax = VGroup(Line(gq(0, 0), gq(PI, 0), color=SOFT, stroke_width=1.5, stroke_opacity=0.5),
                     Line(gq(0, 0), gq(0, 6.5), color=SOFT, stroke_width=1.5, stroke_opacity=0.5))
        for v in (1, 6):
            gax.add(DashedLine(gq(0, v), gq(PI, v), color=SOFT, stroke_width=1, stroke_opacity=0.35, dash_length=0.06))
            gax.add(Text(str(v), font=FONT, font_size=19, color=SOFT).move_to(gq(0, v) + LEFT * 0.25))
        gax.add(Text("θ", font=SERIF, font_size=22, color=SOFT).move_to(gq(PI, 0) + RIGHT * 0.3))
        gcur = always_redraw(lambda: VMobject(color=ROSE, stroke_width=4).set_points_as_corners(
            [gq(a, qv(a)) for a in np.linspace(0, max(tq.get_value(), 0.02), 60)]))
        live = live_text(lambda: f"θ = {int(round(np.degrees(tq.get_value())))}°:  q(u) = uᵀAu = {nf(qv(tq.get_value()), 2)},  điểm elip ở khoảng cách 1/√q",
                         -3.1, 22, TXT)
        self.play(FadeIn(uarr), FadeIn(rdot), FadeIn(gax), FadeIn(gcur), FadeIn(live), run_time=0.6)
        self.play(tq.animate.set_value(PI), run_time=8.0, rate_func=linear)
        a1, a2 = float(np.arctan2(1, 2)), float(np.arctan2(1, 2) + PI / 2)
        mk = VGroup(glow_dot(gq(a1, 6), MINT, 0.07, 0.25), glow_dot(gq(a2, 1), ROSE, 0.07, 0.25))
        self.play(FadeIn(mk), run_time=0.4)
        r_r1 = readout("lớn nhất 6 tại θ ≈ 26,6° (hướng (2; 1)), nhỏ nhất 1 tại θ ≈ 116,6° (hướng (1; −2))",
                       -3.75, 22, MINT)
        self.play(FadeIn(r_r1), run_time=0.4)
        self.wait(2.5)
        r_r2 = readout("max và min của uᵀAu trên |u| = 1 chính là λ lớn nhất và λ nhỏ nhất", -4.35, 23, ACC)
        self.play(FadeIn(r_r2), run_time=0.4)
        self.wait(3.0)
        for m in (uarr, rdot, gcur, live):
            m.clear_updaters()
        self.play(FadeOut(VGroup(uarr, rdot, gcur, live, gax, mk, r_r1, r_r2, circ, ellr)), run_time=0.6)

        # ----- ví dụ thứ hai -----
        Bt.mark("worked")
        AW = np.array([[1.0, 0.5], [0.5, 1.0]])
        assert np.allclose(np.linalg.eigvalsh(AW), [0.5, 1.5])
        self.play(ReplacementTransform(cap, cap := caption("Ví dụ: x² + xy + y² = 1, giải từng bước")), run_time=0.6)
        lines = [("A = [1 ½; ½ 1]   (hệ số xy chia đôi)", TXT),
                 ("det(A − λI) = (1 − λ)² − ¼ = 0  ⇒  λ = 3/2,  λ = 1/2", SOFT),
                 ("λ = 3/2: hướng (1; 1);   λ = 1/2: hướng (1; −1)", MINT),
                 ("q = (3/2)y₁² + (1/2)y₂²  ⇒  nửa trục √(2/3) ≈ 0,82 và √2 ≈ 1,41", ACC)]
        objs = []
        for k, (t_, c_) in enumerate(lines):
            o = readout(t_, -3.1 - 0.65 * k, 24, c_)
            objs.append(o)
            self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(2.2)
        d1 = np.array([1.0, 1.0]) / 2 ** 0.5
        d2 = np.array([1.0, -1.0]) / 2 ** 0.5
        ew = level_curve(AW, ACC, 5)
        g1 = DashedLine(P(-1.7 * d1), P(1.7 * d1), color=MINT, stroke_width=3)
        g2 = DashedLine(P(-2.0 * d2), P(2.0 * d2), color=ROSE, stroke_width=3)
        sg1 = Line(P(0, 0), P(d1 * (2 / 3) ** 0.5), color=MINT, stroke_width=7)
        sg2 = Line(P(0, 0), P(d2 * 2 ** 0.5), color=ROSE, stroke_width=7)
        self.play(Create(g1), Create(g2), run_time=1.0)
        self.play(Create(ew), Create(sg1), Create(sg2), run_time=2.0)
        r_w = readout("kiểm tra điểm (1; −1): 1 − 1 + 1 = 1 ✓  (đầu nửa trục dài √2)", -5.75, 23, TXT)
        self.play(FadeIn(r_w), run_time=0.4)
        self.wait(3.0)
        self.play(FadeOut(VGroup(*objs, r_w, ew, g1, g2, sg1, sg2)), run_time=0.6)

        # ----- cho λ₂ chạy qua 0 -----
        Bt.mark("degen")
        self.play(ReplacementTransform(cap, cap := caption("Giữ λ₁ = 6, cho λ₂ giảm từ 1 qua 0 xuống −3")), run_time=0.6)
        l2t = ValueTracker(1.0)
        P1, P2 = np.outer(Q1, Q1), np.outer(Q2, Q2)

        def Al():
            return 6 * P1 + l2t.get_value() * P2
        dg = always_redraw(lambda: level_curve(Al(), ACC, 5))

        def kind():
            l = l2t.get_value()
            if l > 1e-6:
                return "xác định dương: elip"
            if l > -1e-6:
                return "nửa xác định: hai đường thẳng song song"
            return "không xác định: hyperbol"
        live2 = live_text(lambda: f"λ₁ = 6,  λ₂ = {nf(l2t.get_value(), 2)}:  {kind()}", -3.1, 25, TXT)
        self.add(dg)
        self.play(FadeIn(live2), run_time=0.5)
        self.play(l2t.animate.set_value(0.15), run_time=4.0, rate_func=smooth)
        r_g1 = readout("λ₂ nhỏ: nửa trục 1/√λ₂ dài ra, elip kéo dài theo hướng (1; −2)", -3.75, 23, SOFT)
        self.play(FadeIn(r_g1), run_time=0.4)
        self.play(l2t.animate.set_value(0.0), run_time=1.5, rate_func=smooth)
        r_g2 = readout("λ₂ = 0: q = 6y₁² = 1  ⇒  y₁ = ±1/√6, hai đường thẳng", -4.35, 23, MINT)
        self.play(FadeIn(r_g2), run_time=0.4)
        self.wait(2.5)
        self.play(l2t.animate.set_value(-3.0), run_time=4.0, rate_func=smooth)
        r_g3 = readout("λ₂ < 0: hyperbol;  cả hai λ < 0 thì q = 1 không có điểm nào", -4.95, 23, ROSE)
        self.play(FadeIn(r_g3), run_time=0.4)
        self.wait(3.0)
        dg.clear_updaters()
        live2.clear_updaters()
        self.play(FadeOut(VGroup(dg, live2, r_g1, r_g2, r_g3, ax3)), run_time=0.6)

        # ----- mặt q(x, y) trong 3D -----
        Bt.mark("surface")
        self.play(ReplacementTransform(cap, cap := caption("Đồ thị z = q(x, y): cái bát, và mặt yên ngựa")), run_time=0.6)
        azs = ValueTracker(-0.6)
        mt = ValueTracker(0.0)
        EL = np.radians(28)
        C3 = np.array([0.0, 0.9, 0.0])

        def Am3():
            return (1 - mt.get_value()) * A1 + mt.get_value() * AH

        def p3(x, y, z):
            a = azs.get_value()
            x1 = np.cos(a) * x - np.sin(a) * y
            y1 = np.sin(a) * x + np.cos(a) * y
            return C3 + 1.7 * np.array([x1, 0.3 * z * np.cos(EL) + y1 * np.sin(EL), 0.0])

        def surf():
            M = Am3()
            g = VGroup()
            ss = np.linspace(-1, 1, 25)
            for k_ in np.linspace(-1, 1, 9):
                for pts in ([(k_, s) for s in ss], [(s, k_) for s in ss]):
                    q_ = [float(np.array(p) @ M @ np.array(p)) for p in pts]
                    g.add(VMobject(stroke_color=SOFT, stroke_width=1.6, stroke_opacity=0.7).set_points_as_corners(
                        [p3(px, py, min(max(qq, -4), 7)) for (px, py), qq in zip(pts, q_)]))
            for br in branches(M):
                pts = [p_ for p_ in br if abs(p_[0]) <= 1 and abs(p_[1]) <= 1]
                if len(pts) > 2:
                    g.add(VMobject(stroke_color=ACC, stroke_width=4).set_points_as_corners(
                        [p3(p_[0], p_[1], 1.0) for p_ in pts]))
            return g
        sf = always_redraw(surf)
        self.play(FadeIn(sf), run_time=0.8)
        r_s1 = readout("bát (λ₁, λ₂ > 0): cắt ở độ cao z = 1 được đúng elip q = 1 (vàng)", -4.6, 23, ACC)
        self.play(FadeIn(r_s1), run_time=0.4)
        self.play(azs.animate.set_value(-0.6 + PI), run_time=7.0, rate_func=linear)
        self.play(mt.animate.set_value(1.0), run_time=3.0, rate_func=smooth)
        r_s2 = readout("λ₂ < 0: yên ngựa, lên theo (2; 1), xuống theo (1; −2); lát cắt z = 1 là hyperbol", -5.25, 22, ROSE)
        self.play(FadeIn(r_s2), run_time=0.4)
        self.play(azs.animate.set_value(-0.6 + 2 * PI), run_time=7.0, rate_func=linear)
        sf.clear_updaters()
        self.play(FadeOut(VGroup(sf, r_s1, r_s2)), run_time=0.6)

        # ----- gradient descent trên elip dẹt -----
        Bt.mark("descent")
        self.play(ReplacementTransform(cap, cap := caption("Gradient descent trên q = xᵀAx: bước zigzag theo elip dẹt")),
                  run_time=0.6)
        ax4 = axes()
        lvls = VGroup(*[level_curve(A1, SOFT, 2.5, c=c_, opacity=0.6) for c_ in (0.25, 1.0, 2.0, 4.0)])
        self.play(FadeIn(ax4), Create(lvls), run_time=1.5)
        xk = np.array([1.6, -1.6])
        path = [xk.copy()]
        for _ in range(14):
            xk = xk - 0.15 * (2 * A1 @ xk)
            path.append(xk.copy())
        assert np.linalg.norm(path[-1]) < 0.06
        r_d1 = readout("x ← x − η·∇q = x − 0,15·2Ax,  bắt đầu tại (1,6; −1,6)", -3.1, 24, TXT)
        self.play(FadeIn(r_d1), run_time=0.4)
        dotg = glow_dot(P(*path[0]), ACC, 0.07, 0.25)
        self.play(FadeIn(dotg), run_time=0.3)
        segs = VGroup()
        for a_, b_ in zip(path[:-1], path[1:]):
            sgm = Line(P(*a_), P(*b_), color=ACC, stroke_width=3)
            segs.add(sgm)
            self.play(Create(sgm), dotg.animate.move_to(P(*b_)), run_time=0.45)
        r_d2 = readout("theo (2; 1) nhân −0,8 mỗi bước (zigzag), theo (1; −2) nhân 0,7", -3.75, 23, MINT)
        self.play(FadeIn(r_d2), run_time=0.4)
        self.wait(2.5)
        r_d3 = readout("tỉ số λ_max/λ_min = 6 càng lớn, elip càng dẹt, hội tụ càng chậm", -4.35, 23, ROSE)
        self.play(FadeIn(r_d3), run_time=0.4)
        self.wait(3.0)
        self.play(FadeOut(VGroup(ax4, lvls, segs, dotg, r_d1, r_d2, r_d3)),
                  FadeIn(Group(*[m for m in old_all if m is not box and m is not card and all(m is not f for f in card)])), run_time=0.8)
        self.wait(1.0)

        # ----- câu đố -----
        Bt.mark("puzzle")
        q = fit(Text("Câu hỏi: 3x² + 2xy + 3y² = 1.\nTrục chính theo hướng nào, nửa trục dài bao nhiêu?",
                     font=FONT, font_size=30, color=TXT, line_spacing=1.25), 8.2).move_to([0, -3.8, 0])
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        self.wait(15.0)
        Bt.save()
