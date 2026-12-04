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

        # ----- câu đố -----
        Bt.mark("puzzle")
        q = fit(Text("Câu hỏi: 3x² + 2xy + 3y² = 1.\nTrục chính theo hướng nào, nửa trục dài bao nhiêu?",
                     font=FONT, font_size=30, color=TXT, line_spacing=1.25), 8.2).move_to([0, -3.8, 0])
        self.play(FadeOut(box), FadeOut(card), ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        self.wait(15.0)
        Bt.save()
