"""Reel determinant-properties (Chương 04, bài 04-02): định thức đổi thế nào khi biến đổi hàng.
Hai hàng của ma trận 2x2 là hai vectơ; |det| là diện tích hình bình hành, dấu là hướng.
Render: manim -qh --fps 30 --disable_caching determinant_properties.py DeterminantProperties"""
from rkit import *

R1_0, R2_0 = np.array([2.0, 0.0]), np.array([1.0, 2.0])


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


assert cross(R1_0, R2_0) == 4
# số liệu cho phần cộng tính
VA, VB = np.array([1.0, 0.0]), np.array([1.5, 0.5])
assert abs(cross(VA, R2_0) + cross(VB, R2_0) - cross(VA + VB, R2_0)) < 1e-12
# ví dụ khử 3x3
M3 = np.array([[3, 6, 9], [1, 0, 2], [2, 1, 1]], float)
assert abs(np.linalg.det(M3) - 21) < 1e-9
S1 = np.array([[1, 2, 3], [1, 0, 2], [2, 1, 1]], float)
S2 = np.array([[1, 2, 3], [0, -2, -1], [0, -3, -5]], float)
S3 = np.array([[1, 2, 3], [0, -2, -1], [0, 0, -3.5]], float)
assert abs(np.linalg.det(S3) - 7) < 1e-9 and abs(3 * 7 - 21) < 1e-9
UT = np.array([[2, 5, -1], [0, 3, 4], [0, 0, -1]], float)
assert abs(np.linalg.det(UT) + 6) < 1e-9


def sci_i(x):
    x = int(x)
    if x < 10 ** 6:
        return f"{x:,}".replace(",", " ")
    m, e = f"{x:.1e}".split("e")
    return m.replace(".", ",") + "·10" + sup(int(e))


class DeterminantProperties(ReelScene):
    SLUG = "determinant-properties"
    TITLE = "Định thức và các phép biến đổi hàng"

    def construct(self):
        self.begin(44)
        pl = Plane2D((0, 2.3, 0), 0.8, 4.0)
        gg = pl.static_grid(1.0, 0.12)
        r1 = ValueTracker(0.0)   # tham số cho từng phần; các hàm bên dưới đọc từ biến trạng thái
        st = {"r1": R1_0.copy(), "r2": R2_0.copy()}

        def col():
            return ACC if cross(st["r1"], st["r2"]) >= 0 else ROSE
        para = always_redraw(lambda: Polygon(pl.P(0, 0), pl.P(st["r1"]), pl.P(st["r1"] + st["r2"]), pl.P(st["r2"]),
                                             color=col(), fill_color=col(), fill_opacity=0.28, stroke_width=2.5))
        a1 = always_redraw(lambda: arrow(pl.P(0, 0), pl.P(st["r1"]), MINT, 7, 0.18))
        a2 = always_redraw(lambda: arrow(pl.P(0, 0), pl.P(st["r2"]), SOFT, 7, 0.18))
        l1 = always_redraw(lambda: T("hàng 1", 24, MINT).move_to(pl.P(st["r1"]) + 0.5 * UP + 0.3 * RIGHT))
        l2 = always_redraw(lambda: T("hàng 2", 24, SOFT).move_to(pl.P(st["r2"]) + 0.5 * UP + 0.3 * LEFT))
        dtxt = live_text(lambda: f"det = {nf(cross(st['r1'], st['r2']))}", READ_Y, 40, ACC)
        mtxt = live_text(lambda: f"A = [ {nf(st['r1'][0])}  {nf(st['r1'][1])} ;  {nf(st['r2'][0])}  {nf(st['r2'][1])} ]",
                         READ2_Y, 30, TXT)

        # ----- 1. mở đầu -----
        self.sec("hook", "Hai hàng của A dựng một hình bình hành")
        self.play(FadeIn(gg), FadeIn(para), FadeIn(a1), FadeIn(a2), FadeIn(l1), FadeIn(l2), run_time=1.2)
        self.play(FadeIn(dtxt), FadeIn(mtxt), run_time=0.5)
        self.note("diện tích = |det|, đáy 2 · chiều cao 2 = 4", 2, TXT, 26, 3.5)
        self.note("hỏi: biến đổi hàng làm det thay đổi thế nào?", 3, MINT, 27, 3.0)
        self.clear_notes(0.4)

        def tween(key, target, T_, rf=smooth):
            """Nội suy st[key] về target trong T_ giây (dùng một ValueTracker tạm)."""
            tr = ValueTracker(0.0)
            a = st[key].copy()
            tr.add_updater(lambda m: st.__setitem__(key, (1 - m.get_value()) * a + m.get_value() * np.asarray(target, float)))
            self.add(tr)
            self.play(tr.animate.set_value(1.0), run_time=T_, rate_func=rf)
            tr.clear_updaters()
            st[key] = np.asarray(target, float).copy()
            self.remove(tr)

        # ----- 2. nhân một hàng với c -----
        self.sec("scale", "Nhân một hàng với c: det nhân với c")
        self.note("hàng 2 ← 2 · hàng 2: đáy giữ nguyên, chiều cao gấp đôi", 2, ACC, 25, 0.3)
        tween("r2", 2 * R2_0, 3.0)
        self.wait(1.2)
        assert cross(st["r1"], st["r2"]) == 8
        self.note("det = 8 = 2 · 4", 3, MINT, 28, 2.0)
        tween("r2", 0.5 * R2_0, 3.5)
        self.wait(1.0)
        self.note("nhân 0,5: det = 2 = 0,5 · 4", 4, MINT, 28, 2.0)
        self.clear_notes(0.3)
        self.note("nhân −1: hình bình hành lật sang phía bên kia, det đổi dấu", 2, ROSE, 25, 0.3)
        tween("r2", -R2_0, 4.0)
        self.wait(1.5)
        self.note("det = −4: màu hồng là hướng ngược", 3, ROSE, 28, 2.0)
        tween("r2", R2_0, 2.5)
        self.clear_notes(0.3)

        # ----- 3. cộng bội hàng này vào hàng kia -----
        self.sec("shear", "Cộng k lần hàng 1 vào hàng 2: det không đổi")
        hline = always_redraw(lambda: DashedLine(pl.P(st["r2"]), pl.P(np.array([st["r2"][0], 0.0])), color=SOFT, stroke_width=2.5))
        hl = always_redraw(lambda: T("cao", 22, SOFT).move_to(pl.P(np.array([st["r2"][0], st["r2"][1] / 2])) + 0.4 * RIGHT))
        self.play(FadeIn(hline), FadeIn(hl), run_time=0.5)
        self.note("hàng 2 ← hàng 2 + k · hàng 1: đỉnh trượt song song với đáy", 2, ACC, 24, 0.3)
        tween("r2", R2_0 + 1.5 * R1_0, 3.5)
        self.wait(1.3)
        tween("r2", R2_0 - 1.0 * R1_0, 4.0)
        self.wait(1.3)
        self.note("đáy và chiều cao đều giữ nguyên, nên diện tích và dấu giữ nguyên", 3, MINT, 24, 3.0)
        tween("r2", R2_0, 2.0)
        self.clear_notes(0.3)
        hline.clear_updaters()
        hl.clear_updaters()
        self.play(FadeOut(hline), FadeOut(hl), run_time=0.4)

        # ----- 4. đổi chỗ hai hàng, hai hàng bằng nhau -----
        self.sec("swap", "Đổi chỗ hai hàng: det đổi dấu")
        self.note("đổi chỗ hàng 1 và hàng 2: hai mũi tên nội suy cho nhau", 2, ACC, 25, 0.3)
        sw = ValueTracker(0.0)
        sw.add_updater(lambda m: (st.__setitem__("r1", (1 - m.get_value()) * R1_0 + m.get_value() * R2_0),
                                  st.__setitem__("r2", (1 - m.get_value()) * R2_0 + m.get_value() * R1_0)))
        self.add(sw)
        self.play(sw.animate.set_value(0.5), run_time=3.0, rate_func=linear)
        self.note("giữa chừng hai hàng bằng nhau: hình bình hành bẹp, det = 0", 3, WARN, 25, 2.5)
        self.play(sw.animate.set_value(1.0), run_time=3.0, rate_func=linear)
        sw.clear_updaters()
        self.remove(sw)
        st["r1"], st["r2"] = R2_0.copy(), R1_0.copy()
        assert cross(st["r1"], st["r2"]) == -4
        self.note("đổi xong: det = −4, bằng −(4)", 4, ROSE, 27, 2.0)
        self.note("hệ quả: hai hàng bằng nhau thì det = −det, nên det = 0", 5, TXT, 25, 3.0)
        self.clear_notes(0.3)
        st["r1"], st["r2"] = R1_0.copy(), R2_0.copy()
        self.wait(0.5)

        # ----- 5. tuyến tính theo một hàng: chiều cao cộng được -----
        self.sec("linear", "Tuyến tính theo một hàng: chiều cao cộng lại")
        for m in (para, a1, a2, l1, l2, dtxt, mtxt):
            m.clear_updaters()
        self.clear(para, a1, a2, l1, l2, dtxt, mtxt, rt=0.5)
        st["r2"] = R2_0.copy()
        ua = R2_0 / np.linalg.norm(R2_0)
        nrm = np.array([-ua[1], ua[0]])

        def hgt(v):
            return float(v @ nrm)
        a_, b_ = VA, VB
        arrB = arrow(pl.P(0, 0), pl.P(R2_0), SOFT, 7, 0.18)
        lB = T("hàng 2 cố định", 22, SOFT).move_to(pl.P(R2_0) + 0.5 * UP + 0.4 * LEFT)
        arrA = arrow(pl.P(0, 0), pl.P(a_), MINT, 7, 0.18)
        arrBv = arrow(pl.P(a_), pl.P(a_ + b_), ROSE, 7, 0.18)
        arrS = arrow(pl.P(0, 0), pl.P(a_ + b_), ACC, 8, 0.2)
        la = T("a", 26, MINT).move_to(pl.P(a_) + 0.4 * DOWN)
        lb = T("b", 26, ROSE).move_to(pl.P(a_ + 0.5 * b_) + 0.4 * DOWN + 0.2 * RIGHT)
        ls = T("a + b", 26, ACC).move_to(pl.P(a_ + b_) + 0.45 * UP + 0.2 * RIGHT)
        self.play(FadeIn(arrB), FadeIn(lB), run_time=0.6)
        self.play(FadeIn(arrA), FadeIn(la), run_time=0.5)
        self.play(FadeIn(arrBv), FadeIn(lb), run_time=0.5)
        self.play(FadeIn(arrS), FadeIn(ls), run_time=0.6)
        lineR = Line(pl.P(-1.5 * R2_0), pl.P(4.5 * R2_0), color=SOFT, stroke_width=2, stroke_opacity=0.6)
        self.play(Create(lineR), run_time=0.5)
        drops = VGroup()
        for p, c in ((a_, MINT), (a_ + b_, ACC)):
            foot = (p @ ua) * ua
            drops.add(DashedLine(pl.P(p), pl.P(foot), color=c, stroke_width=2.5))
        self.play(Create(drops), run_time=0.8)
        ha, hb, hs = hgt(a_), hgt(b_), hgt(a_ + b_)
        assert abs(ha + hb - hs) < 1e-12
        self.note(f"khoảng cách tới đường của hàng 2:  a: {nf(ha)}   b: {nf(hb)}   a + b: {nf(hs)}", 0, TXT, 24, 2.5)
        self.note("khoảng cách cộng được, đáy giữ nguyên, nên diện tích cộng được", 1, MINT, 25, 2.5)
        self.note(f"det(a, hàng 2) + det(b, hàng 2) = {nf(cross(a_, R2_0))} + {nf(cross(b_, R2_0))} = {nf(cross(a_ + b_, R2_0))} = det(a + b, hàng 2)", 2, ACC, 22, 3.5)
        self.clear_notes(0.3)
        self.clear(arrB, lB, arrA, arrBv, arrS, la, lb, ls, lineR, drops, rt=0.5)

        # ----- 6. ma trận tam giác -----
        self.sec("triangular", "Ma trận tam giác: det là tích đường chéo")
        a_v, d_v = 2.0, 1.5
        tb = ValueTracker(0.0)

        def rows_t():
            return np.array([a_v, 0.0]), np.array([tb.get_value(), d_v])
        paraT = always_redraw(lambda: Polygon(pl.P(0, 0), pl.P(rows_t()[0]), pl.P(rows_t()[0] + rows_t()[1]), pl.P(rows_t()[1]),
                                              color=ACC, fill_color=ACC, fill_opacity=0.28, stroke_width=2.5))
        t1 = always_redraw(lambda: arrow(pl.P(0, 0), pl.P(rows_t()[0]), MINT, 7, 0.18))
        t2 = always_redraw(lambda: arrow(pl.P(0, 0), pl.P(rows_t()[1]), SOFT, 7, 0.18))
        dT = live_text(lambda: f"[ {nf(a_v)}  0 ;  {nf(tb.get_value(), 1)}  {nf(d_v)} ]    det = {nf(a_v)} · {nf(d_v)} = {nf(a_v * d_v)}", READ_Y, 28, ACC)
        self.play(FadeIn(paraT), FadeIn(t1), FadeIn(t2), FadeIn(dT), run_time=0.8)
        self.note("hàng 1 nằm trên trục x, hàng 2 trượt ngang theo phần tử dưới đường chéo", 1, TXT, 23, 0.3)
        self.sweep(tb, 3.0, 3.5)
        self.sweep(tb, -2.0, 4.5)
        self.sweep(tb, 0.0, 2.5)
        self.note("trượt không đổi chiều cao: det chỉ phụ thuộc a₁₁ và a₂₂", 2, MINT, 25, 3.0)
        self.note("cấp 3: [2 5 −1; 0 3 4; 0 0 −1] có det = 2 · 3 · (−1) = −6", 3, ACC, 25, 3.0)
        for m in (paraT, t1, t2, dT):
            m.clear_updaters()
        self.clear(paraT, t1, t2, dT, *self.notes, rt=0.5)
        self.notes = []

        # ----- 7. tính bằng khử Gauss: ví dụ 3x3 -----
        self.sec("gauss", "Tính det bằng khử Gauss, theo dõi từng hệ số")
        Mm = Mat(M3, (0.0, 3.4), 36, 1.15, 0.7)
        self.show(Mm)
        ld = live_text(lambda: "", READ_Y, 30, ACC)
        self.note("det = ?", 0, ACC, 30, 1.0)
        self.clear_notes(0.2)
        self.note("rút nhân tử 3 ở hàng 1: det = 3 · det của ma trận mới", 0, ACC, 26, 0.3)
        self.play(*[Mm.set(0, c, S1[0, c], MINT) for c in range(3)], run_time=1.2)
        self.wait(1.5)
        self.note("R₂ − R₁, R₃ − 2R₁: det không đổi", 1, ACC, 26, 0.3)
        self.play(*[Mm.set(1, c, S2[1, c], MINT) for c in range(3)], *[Mm.set(2, c, S2[2, c], MINT) for c in range(3)], run_time=1.4)
        self.wait(1.6)
        self.note("R₃ − 1,5·R₂: det không đổi", 2, ACC, 26, 0.3)
        self.play(*[Mm.set(2, c, S3[2, c], MINT) for c in range(3)], run_time=1.2)
        self.wait(1.5)
        self.note("tam giác trên: det = 3 · (1 · (−2) · (−3,5)) = 3 · 7 = 21", 3, MINT, 26, 3.5)
        self.clear(Mm.all(), ld, *self.notes, rt=0.5)
        self.notes = []

        # ----- 8. det = 0 và khả nghịch: quay hàng 2 -----
        self.sec("singular", "det = 0: hai hàng cùng phương, A không khả nghịch")
        th = ValueTracker(0.0)

        def rowsR():
            ang = th.get_value()
            return np.array([2.0, 0.0]), 2.0 * np.array([np.cos(ang), np.sin(ang)])
        paraR = always_redraw(lambda: Polygon(pl.P(0, 0), pl.P(rowsR()[0]), pl.P(rowsR()[0] + rowsR()[1]), pl.P(rowsR()[1]),
                                              color=(ACC if cross(*rowsR()) >= 0 else ROSE), fill_color=(ACC if cross(*rowsR()) >= 0 else ROSE),
                                              fill_opacity=0.28, stroke_width=2.5))
        q1 = always_redraw(lambda: arrow(pl.P(0, 0), pl.P(rowsR()[0]), MINT, 7, 0.18))
        q2 = always_redraw(lambda: arrow(pl.P(0, 0), pl.P(rowsR()[1]), SOFT, 7, 0.18))
        dR = live_text(lambda: f"góc giữa hai hàng = {int(round(np.degrees(th.get_value())))}°    det = {nf(cross(*rowsR()))}", READ_Y, 30, ACC)
        self.play(FadeIn(paraR), FadeIn(q1), FadeIn(q2), FadeIn(dR), run_time=0.8)
        self.sweep(th, np.pi / 2, 3.0)
        self.wait(0.8)
        self.sweep(th, np.pi, 3.5)
        self.note("hai hàng ngược hướng: bẹp thành đoạn thẳng, det = 0", 1, WARN, 26, 2.0)
        self.sweep(th, 1.5 * np.pi, 3.0)
        self.sweep(th, 2 * np.pi - 0.0001, 3.0)
        self.note("mỗi lần hai hàng thẳng hàng, det đi qua 0 và đổi dấu", 2, TXT, 26, 2.0)
        self.note("det ≠ 0 ⇔ các hàng độc lập ⇔ A khả nghịch", 3, MINT, 28, 3.0)
        for m in (paraR, q1, q2, dR):
            m.clear_updaters()
        self.clear(paraR, q1, q2, dR, gg, *self.notes, rt=0.6)
        self.notes = []

        # ----- 9. chi phí tính -----
        self.sec("cost", "Vì sao khử Gauss: n! số hạng so với n³/3 phép nhân")
        ox, oy, W, H = -3.3, 0.0, 6.6, 4.6
        axs = VGroup(Line([ox, oy, 0], [ox + W, oy, 0], color=TXT, stroke_width=2), Line([ox, oy, 0], [ox, oy + H, 0], color=TXT, stroke_width=2))
        tk = VGroup()
        for e_ in (0, 6, 12, 18):
            yy = oy + H * e_ / 19.0
            tk.add(Line([ox, yy, 0], [ox + 0.12, yy, 0], color=TXT, stroke_width=2))
            tk.add(T("10" + sup(e_) if e_ else "1", 20, SOFT).move_to([ox - 0.5, yy, 0]))
        for n_ in (5, 10, 15, 20):
            xx = ox + W * (n_ - 1) / 19.0
            tk.add(Line([xx, oy, 0], [xx, oy - 0.1, 0], color=TXT, stroke_width=2))
            tk.add(T(str(n_), 20, SOFT).move_to([xx, oy - 0.32, 0]))
        xl = T("cấp n", 22, SOFT).move_to([ox + W - 0.4, oy - 0.7, 0])
        self.play(FadeIn(axs), FadeIn(tk), FadeIn(xl), run_time=0.8)
        from math import factorial, log10

        def pf(n):
            return np.array([ox + W * (n - 1) / 19.0, oy + H * log10(max(float(factorial(int(round(n)))), 1.0)) / 19.0, 0])

        def pg(n):
            return np.array([ox + W * (n - 1) / 19.0, oy + H * max(log10(max(n ** 3 / 3.0, 1.0)), 0.0) / 19.0, 0])
        nt = ValueTracker(1.0)
        cf = always_redraw(lambda: VMobject().set_points_as_corners([pf(x) for x in np.linspace(1, max(nt.get_value(), 1.01), 30)]).set_stroke(WARN, 4))
        cg = always_redraw(lambda: VMobject().set_points_as_corners([pg(x) for x in np.linspace(1, max(nt.get_value(), 1.01), 30)]).set_stroke(MINT, 4))
        df = always_redraw(lambda: glow_dot(pf(nt.get_value()), WARN))
        dg = always_redraw(lambda: glow_dot(pg(nt.get_value()), MINT))
        self.add(cf, cg, df, dg)
        l1 = live_text(lambda: f"n = {int(round(nt.get_value()))}:   công thức hoán vị có n! = {sci_i(factorial(int(round(nt.get_value()))))} số hạng", READ_Y, 24, WARN)
        l2 = live_text(lambda: f"khử Gauss:  khoảng n³/3 = {sci_i(int(round(nt.get_value()) ** 3 / 3))} phép nhân", READ2_Y, 26, MINT)
        self.play(FadeIn(l1), FadeIn(l2), run_time=0.5)
        self.sweep(nt, 20.0, 9.0, linear)
        self.wait(1.0)
        for m in (cf, cg, df, dg, l1, l2):
            m.clear_updaters()
        assert factorial(10) == 3628800
        self.note("n = 20: hơn 2·10¹⁸ số hạng so với khoảng 2700 phép nhân", 2, ACC, 25, 3.0)
        self.clear(axs, tk, xl, cf, cg, df, dg, l1, l2, *self.notes, rt=0.6)
        self.notes = []

        # ----- câu đố -----
        pl2 = Plane2D((0, 2.3, 0), 0.8, 4.0)
        gg2 = pl2.static_grid(1.0, 0.12)
        sh = ValueTracker(0.0)

        # hình tượng trưng: hình bình hành 3 chiều cao 5 phóng và lật
        sc = ValueTracker(1.0)
        pq = always_redraw(lambda: Polygon(pl2.P(0, 0), pl2.P(np.array([2.0 * sc.get_value(), 0])), pl2.P(np.array([2.0 * sc.get_value() + 1.0, 2.0])),
                                           pl2.P(np.array([1.0, 2.0])), color=(ACC if sc.get_value() > 0 else ROSE),
                                           fill_color=(ACC if sc.get_value() > 0 else ROSE), fill_opacity=0.28, stroke_width=2.5))
        self.play(FadeIn(gg2), FadeIn(pq), run_time=0.6)
        q = self.puzzle("Biết det A = 5, A cấp 3.\nTính det(2A) và det(−A).\nĐổi chỗ hàng 1 và hàng 3 thì det bằng bao nhiêu?", y=-2.5)
        for _ in range(2):
            self.sweep(sc, 2.0, 3.0)
            self.sweep(sc, -1.0, 4.0)
            self.sweep(sc, 1.0, 3.0)
        self.wait(2.0)
        pq.clear_updaters()
        self.end()
