"""Reel lu-factorization (Chương 03, bài 03-04): khử một lần, ghi lại hệ số nhân, dùng cho nhiều vế phải.
Render: manim -qh --fps 30 --disable_caching lu_factorization.py LuFactorization"""
from rkit import *

A3 = np.array([[2, 1, 1], [4, -6, 0], [-2, 7, 2]], float)
B3 = np.array([5, -2, 9], float)
L3 = np.array([[1, 0, 0], [2, 1, 0], [-1, -1, 1]], float)
U3 = np.array([[2, 1, 1], [0, -8, -2], [0, 0, 1]], float)
assert np.allclose(L3 @ U3, A3)
Y3 = np.linalg.solve(L3, B3)
X3 = np.linalg.solve(U3, Y3)
assert np.allclose(Y3, [5, -12, 2]) and np.allclose(X3, [1, 1, 2]) and np.allclose(A3 @ X3, B3)
# ví dụ hình học 2x2
L2 = np.array([[1, 0], [1, 1]], float)
U2 = np.array([[1, 1], [0, 1]], float)
A2 = L2 @ U2
assert np.allclose(A2, [[1, 1], [1, 2]])
# ví dụ đổi hàng
AP = np.array([[1, 2, 1], [2, 4, 3], [1, 3, 2]], float)
PM = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], float)
LP = np.array([[1, 0, 0], [1, 1, 0], [2, 0, 1]], float)
UPm = np.array([[1, 2, 1], [0, 1, 1], [0, 0, 1]], float)
assert np.allclose(PM @ AP, LP @ UPm)
# chi phí
N = 1000
FACT = N ** 3 / 3
SOLVE = N ** 2
assert abs(50 * FACT / (FACT + 50 * SOLVE) - 43.5) < 0.1
# câu đố
AQ = np.array([[2, 1], [6, 7]], float)


def sci(x):
    m, e = f"{x:.1e}".split("e")
    return m.replace(".", ",") + "·10" + sup(int(e))


def qfmt(v):
    return "?" if np.isnan(v) else nf(v)


class LuFactorization(ReelScene):
    SLUG = "lu-factorization"
    TITLE = "Phân rã LU: khử một lần, dùng nhiều lần"

    def construct(self):
        self.begin(44)

        # ----- 1. mở đầu: một A, năm mươi vế phải -----
        self.sec("hook", "Khung thép chịu 50 trường hợp tải")
        Am = Mat(A3, (0.6, 3.6), 36, 1.15, 0.7)
        lab = T("A =", 38, ACC).move_to([-2.9, 3.6, 0])
        self.show(Am)
        self.play(FadeIn(lab), run_time=0.4)
        chips = VGroup()
        for r in range(5):
            for c in range(10):
                rc = RoundedRectangle(width=0.62, height=0.3, corner_radius=0.06, stroke_width=1.6, color=SOFT,
                                      fill_color=SOFT, fill_opacity=0.12).move_to([-3.6 + 0.8 * c, 1.7 - 0.45 * r, 0])
                chips.add(rc)
        self.play(LaggedStart(*[FadeIn(c) for c in chips], lag_ratio=0.03), run_time=2.2)
        n1 = self.note("cùng một ma trận A, 50 vế phải b₁ … b₅₀ khác nhau", 0, TXT, 27, 2.5)
        cnt = ValueTracker(0)
        lv = live_text(lambda: f"khử Gauss lại từ đầu: lần thứ {int(cnt.get_value())}", READ_Y - 0.62, 28, WARN)
        self.play(FadeIn(lv), run_time=0.3)
        self.play(LaggedStart(*[c.animate.set_fill(WARN, 0.55).set_stroke(WARN) for c in chips], lag_ratio=0.1),
                  cnt.animate.set_value(50), run_time=7.0, rate_func=linear)
        lv.clear_updaters()
        n2 = self.note("phần tốn kém chỉ phụ thuộc A, mà ta làm đi làm lại", 2, WARN, 26, 2.5)
        self.play(*[c.animate.set_fill(MINT, 0.2).set_stroke(MINT) for c in chips], run_time=0.8)
        n3 = self.note("ý tưởng: khử A một lần, ghi lại các bước", 3, MINT, 28, 3.0)
        self.clear(Am.all(), lab, chips, n1, lv, n2, n3, rt=0.6)
        self.notes = []

        # ----- 2. khử Gauss ghi hệ số nhân vào L -----
        self.sec("elim", "Khử Gauss: mỗi hệ số nhân được ghi vào L")
        Lm0 = np.array([[1, 0, 0], [np.nan, 1, 0], [np.nan, np.nan, 1]])
        Lm = Mat(Lm0, (-2.35, 3.2), 32, 0.95, 0.7, fmt=qfmt)
        Um = Mat(A3, (2.35, 3.2), 32, 0.95, 0.7)
        tl, tu = T("L", 36, ACC).move_to([-2.35, 4.75, 0]), T("U (đang khử)", 30, SOFT).move_to([2.35, 4.75, 0])
        self.show(Lm, Um)
        self.play(FadeIn(tl), FadeIn(tu), run_time=0.4)
        cur = A3.copy()
        steps = [(1, 0, "ℓ₂₁ = 4 / 2 = 2", "R₂ ← R₂ − 2·R₁", 2.0),
                 (2, 0, "ℓ₃₁ = −2 / 2 = −1", "R₃ ← R₃ + 1·R₁", -1.0),
                 (2, 1, "ℓ₃₂ = 8 / (−8) = −1", "R₃ ← R₃ + 1·R₂", -1.0)]
        for (i, j, ltxt, op, lv_) in steps:
            r1, r2 = Um.box([j], None, MINT), Um.box([i], None, ROSE)
            self.play(Create(r1), Create(r2), run_time=0.6)
            na = self.note(ltxt + "     " + op, 0, ACC, 27, 1.2)
            cur[i] = cur[i] - lv_ * cur[j]
            assert abs(cur[i, j]) < 1e-12
            anims = [Um.set(i, c, cur[i, c], MINT) for c in range(3)]
            anims.append(Lm.set(i, j, lv_, ACC))
            self.play(*anims, FadeOut(r1), FadeOut(r2), run_time=1.4)
            self.wait(1.6)
            self.clear_notes(0.3)
        assert np.allclose(cur, U3)
        n4 = self.note("U tam giác trên; L tam giác dưới, chứa các hệ số nhân", 0, MINT, 26, 3.0)
        self.clear_notes()

        # ----- 3. kiểm tra L·U = A -----
        self.sec("check", "Kiểm tra: nhân L với U được lại A")
        bx = Lm.box([2], None, ACC)
        self.play(Create(bx), run_time=0.5)
        self.note("hàng 3 của L là (−1, −1, 1): lấy −1·hàng 1 của U", 0, ACC, 25, 1.8)
        self.note("−1·(2, 1, 1)  −  1·(0, −8, −2)  +  1·(0, 0, 1)", 1, TXT, 27, 2.0)
        self.note("= (−2, −1, −1) + (0, 8, 2) + (0, 0, 1) = (−2, 7, 2)", 2, MINT, 27, 2.0)
        v = L3[2] @ U3
        assert np.allclose(v, A3[2])
        Ar = Mat(A3, (0.0, 0.4), 30, 0.95, 0.65)
        ta = T("A =", 34, ACC).move_to([-2.5, 0.4, 0])
        self.show(Ar)
        self.play(FadeIn(ta), Create(Ar.box([2], None, MINT)), run_time=0.6)
        self.note("đúng hàng 3 của A: L·U = A", 3, MINT, 28, 2.5)
        self.clear(bx, Lm.all(), Um.all(), tl, tu, Ar.all(), ta, *self.notes, *[m for m in self.mobjects if isinstance(m, SurroundingRectangle)], rt=0.6)
        self.notes = []

        # ----- 4. ma trận sơ cấp -----
        self.sec("elem", "Mỗi bước khử là một ma trận sơ cấp")
        E1 = np.array([[1, 0, 0], [-2, 1, 0], [0, 0, 1]], float)
        Em = Mat(E1, (-2.5, 3.3), 32, 0.95, 0.7)
        Am2 = Mat(A3, (2.3, 3.3), 32, 0.95, 0.7)
        dot = T("·", 40, TXT).move_to([-0.1, 3.3, 0])
        self.show(Em, Am2)
        self.play(FadeIn(dot), run_time=0.3)
        self.note("E₂₁(−2): lấy I rồi trừ 2 lần hàng 1 khỏi hàng 2", 0, ACC, 26, 2.0)
        EA = E1 @ A3
        Pm = Mat(EA, (0.0, 0.6), 32, 0.95, 0.7)
        eq = T("=", 40, TXT).move_to([-2.4, 0.6, 0])
        self.play(FadeIn(eq), FadeIn(Pm.all()), run_time=0.8)
        self.play(Create(Pm.box([1], None, MINT)), run_time=0.6)
        self.note("nhân trái với E chính là làm phép biến đổi hàng lên A", 1, MINT, 26, 2.5)
        assert np.allclose(EA[1], [0, -8, -2])
        self.clear(Pm.all(), eq, Em.all(), Am2.all(), dot, *self.notes, *[m for m in self.mobjects if isinstance(m, SurroundingRectangle)], rt=0.5)
        self.notes = []
        # nghịch đảo: cộng lại
        Ea = Mat(np.array([[1, 0, 0], [2, 1, 0], [0, 0, 1]], float), (-2.5, 3.3), 30, 0.9, 0.66)
        Eb = Mat(E1, (2.4, 3.3), 30, 0.9, 0.66)
        d2 = T("·", 40, TXT).move_to([-0.05, 3.3, 0])
        self.show(Ea, Eb)
        self.play(FadeIn(d2), run_time=0.3)
        self.note("hoàn tác: nếu đã trừ 2 lần hàng 1 thì cộng lại 2 lần", 0, ACC, 25, 1.6)
        Ic = Mat(np.eye(3), (0.0, 0.8), 30, 0.9, 0.66)
        eq2 = T("=", 40, TXT).move_to([-2.2, 0.8, 0])
        self.play(FadeIn(eq2), FadeIn(Ic.all()), run_time=0.8)
        assert np.allclose(np.array([[1, 0, 0], [2, 1, 0], [0, 0, 1]]) @ E1, np.eye(3))
        self.note("E₂₁(2) · E₂₁(−2) = I: nghịch đảo của E là E của phép ngược", 1, MINT, 25, 2.5)
        self.clear(Ea.all(), Eb.all(), d2, Ic.all(), eq2, *self.notes, rt=0.5)
        self.notes = []
        # L là tích các nghịch đảo
        self.sec("buildL", "L là tích các nghịch đảo: hệ số nhân tự rơi vào chỗ")
        acc = np.eye(3)
        Lacc = Mat(acc, (2.4, 2.0), 32, 0.95, 0.7)
        tL = T("L", 34, ACC).move_to([2.4, 3.55, 0])
        ts = T("tích đang dựng:", 26, SOFT).move_to([2.4, 4.0, 0])
        self.show(Lacc)
        self.play(FadeIn(tL), run_time=0.3)
        facs = [((1, 0), 2.0), ((2, 0), -1.0), ((2, 1), -1.0)]
        for k, ((i, j), lv_) in enumerate(facs):
            Ef = np.eye(3)
            Ef[i, j] = lv_
            Fm = Mat(Ef, (-2.4, 2.0), 32, 0.95, 0.7)
            self.play(FadeIn(Fm.all()), run_time=0.6)
            acc = acc @ Ef
            self.note(f"nhân thêm E{sub(i + 1)}{sub(j + 1)}({nf(lv_)}):  chỉ thêm hệ số {nf(lv_)} vào ô ({i + 1}, {j + 1})", 0, ACC, 25, 1.0)
            self.play(Lacc.set(i, j, lv_, ACC), run_time=0.8)
            self.wait(1.4)
            self.play(FadeOut(Fm.all()), run_time=0.4)
            self.clear_notes(0.3)
        assert np.allclose(acc, L3)
        self.note("E₁⁻¹ E₂⁻¹ E₃⁻¹ = L: các hệ số nhân không bị trộn với nhau", 0, MINT, 25, 3.0)
        self.clear(Lacc.all(), tL, *self.notes, rt=0.5)
        self.notes = []

        # ----- 5. hình học 2x2: U rồi L -----
        self.sec("geo", "Hình học: A = L·U là hai phép biến đổi nối nhau")
        pl = Plane2D((0, 1.6, 0), 0.8, 4.0)
        gg = pl.static_grid(1.0, 0.12)
        s1, s2 = ValueTracker(0.0), ValueTracker(0.0)

        def Mnow():
            Um_ = (1 - s1.get_value()) * np.eye(2) + s1.get_value() * U2
            Lm_ = (1 - s2.get_value()) * np.eye(2) + s2.get_value() * L2
            return Lm_ @ Um_
        grid = MovingGrid(pl, Mnow, E=1.5, n=6, width=2.4)
        sq = always_redraw(lambda: Polygon(*[pl.P(Mnow() @ np.array(p)) for p in [(0, 0), (1, 0), (1, 1), (0, 1)]],
                                           color=ACC, fill_color=ACC, fill_opacity=0.3, stroke_width=2.5))
        e1 = always_redraw(lambda: arrow(pl.P(0, 0), pl.P(Mnow() @ np.array([1.0, 0])), MINT, 6, 0.16))
        e2 = always_redraw(lambda: arrow(pl.P(0, 0), pl.P(Mnow() @ np.array([0.0, 1])), ROSE, 6, 0.16))
        self.play(FadeIn(gg), FadeIn(grid), FadeIn(sq), FadeIn(e1), FadeIn(e2), run_time=1.0)
        lm = live_text(lambda: "M = [ " + nf(Mnow()[0, 0]) + "  " + nf(Mnow()[0, 1]) + " ; " + nf(Mnow()[1, 0]) + "  " + nf(Mnow()[1, 1]) + " ]",
                       READ_Y, 30, TXT)
        self.play(FadeIn(lm), run_time=0.4)
        self.note("U = [1 1; 0 1]: trượt ngang, y giữ nguyên", 1, MINT, 26, 0.5)
        self.sweep(s1, 1.0, 3.5)
        self.wait(1.5)
        self.clear_notes(0.3)
        self.note("L = [1 0; 1 1]: trượt dọc, x giữ nguyên, y += x", 1, ROSE, 26, 0.5)
        self.sweep(s2, 1.0, 3.5)
        self.wait(1.5)
        self.clear_notes(0.3)
        assert np.allclose(Mnow(), A2)
        self.note("tổng hợp: A = [1 1; 1 2], hai cột là nơi e₁, e₂ rơi xuống", 1, ACC, 26, 2.5)
        self.note("det L = 1, det U = 1 nên det A = 1: diện tích không đổi", 2, TXT, 26, 2.5)
        self.sweep(s2, 0.0, 2.0)
        self.sweep(s1, 0.0, 2.0)
        self.sweep(s1, 1.0, 1.5)
        self.sweep(s2, 1.0, 1.5)
        self.wait(1.0)
        for m in (grid, sq, e1, e2, lm):
            m.clear_updaters()
        self.clear(grid, sq, e1, e2, lm, gg, *self.notes, rt=0.5)
        self.notes = []

        # ----- 6. giải hệ bằng hai lần thế -----
        self.sec("solve", "Giải Ax = b: thế xuôi Ly = b, rồi thế ngược Ux = y")
        Ls = Mat(L3, (-2.6, 3.8), 26, 0.85, 0.62)
        yv = Mat(np.full((3, 1), np.nan), (-0.35, 3.8), 26, 0.85, 0.62, fmt=qfmt)
        bv = Mat(B3.reshape(3, 1), (2.0, 3.8), 26, 0.85, 0.62)
        eq3 = T("=", 30, TXT).move_to([0.8, 3.8, 0])
        self.show(Ls, yv, bv)
        self.play(FadeIn(eq3), run_time=0.3)
        tt = [T("y₁", 22, SOFT).move_to([3.5, 4.4, 0])]
        yvals = []
        txt_y = ["y₁ = 5", "2·5 + y₂ = −2  ⇒  y₂ = −12", "−5 − (−12) + y₃ = 9  ⇒  y₃ = 2"]
        for i in range(3):
            rb = Ls.box([i], None, ROSE)
            self.play(Create(rb), run_time=0.4)
            self.note(txt_y[i], 0, ACC, 27, 0.3)
            self.play(yv.set(i, 0, Y3[i], MINT), run_time=0.7)
            self.wait(1.4)
            self.play(FadeOut(rb), run_time=0.3)
            self.clear_notes(0.3)
        self.note("thế xuôi: từ trên xuống, mỗi hàng chỉ có thêm một ẩn mới", 0, MINT, 25, 2.5)
        self.clear_notes(0.3)
        Us = Mat(U3, (-2.6, 1.3), 26, 0.85, 0.62)
        xv = Mat(np.full((3, 1), np.nan), (-0.35, 1.3), 26, 0.85, 0.62, fmt=qfmt)
        yv2 = Mat(Y3.reshape(3, 1), (2.0, 1.3), 26, 0.85, 0.62, color=MINT)
        eq4 = T("=", 30, TXT).move_to([0.8, 1.3, 0])
        self.show(Us, xv, yv2)
        self.play(FadeIn(eq4), run_time=0.3)
        txt_x = {2: "x₃ = 2 / 1 = 2", 1: "−8x₂ − 2·2 = −12  ⇒  x₂ = 1", 0: "2x₁ + 1 + 2 = 5  ⇒  x₁ = 1"}
        for i in (2, 1, 0):
            rb = Us.box([i], None, ROSE)
            self.play(Create(rb), run_time=0.4)
            self.note(txt_x[i], 0, ACC, 27, 0.3)
            self.play(xv.set(i, 0, X3[i], ACC), run_time=0.7)
            self.wait(1.4)
            self.play(FadeOut(rb), run_time=0.3)
            self.clear_notes(0.3)
        self.note("thế ngược: từ dưới lên;  x = (1, 1, 2)", 0, ACC, 28, 1.6)
        self.note("kiểm tra: A·x = (2+1+2, 4−6+0, −2+7+4) = (5, −2, 9) = b", 1, MINT, 25, 3.0)
        self.clear(Ls.all(), yv.all(), bv.all(), eq3, Us.all(), xv.all(), yv2.all(), eq4, *self.notes, rt=0.6)
        self.notes = []

        # ----- 7. chi phí -----
        self.sec("cost", "Chi phí: n = 1000, k vế phải")
        ox, oy, W, H = -3.3, 0.2, 6.6, 4.4
        YM = 170.0
        ax = VGroup(Line([ox, oy, 0], [ox + W, oy, 0], color=TXT, stroke_width=2),
                    Line([ox, oy, 0], [ox, oy + H, 0], color=TXT, stroke_width=2))
        ticks = VGroup()
        for kk in (10, 20, 30, 40, 50):
            xx = ox + W * kk / 50
            ticks.add(Line([xx, oy, 0], [xx, oy - 0.1, 0], color=TXT, stroke_width=2))
            ticks.add(T(str(kk), 20, SOFT).move_to([xx, oy - 0.3, 0]))
        ylab = T("số phép nhân (đơn vị 10⁸)", 22, SOFT).move_to([ox + 1.9, oy + H + 0.3, 0])
        xlab = T("số vế phải k", 22, SOFT).move_to([ox + W - 0.9, oy - 0.7, 0])
        self.play(FadeIn(ax), FadeIn(ticks), FadeIn(ylab), FadeIn(xlab), run_time=0.8)

        def gp(k):
            return np.array([ox + W * k / 50, oy + H * (FACT * k / 1e8) / YM, 0])

        def lp(k):
            return np.array([ox + W * k / 50, oy + H * ((FACT + SOLVE * k) / 1e8) / YM, 0])
        kt = ValueTracker(0.0)
        lineG = always_redraw(lambda: Line(gp(0.0), gp(max(kt.get_value(), 0.01)), color=WARN, stroke_width=4))
        lineL = always_redraw(lambda: Line(lp(0.0), lp(max(kt.get_value(), 0.01)), color=MINT, stroke_width=4))
        dG = always_redraw(lambda: glow_dot(gp(kt.get_value()), WARN))
        dL = always_redraw(lambda: glow_dot(lp(kt.get_value()), MINT))
        self.add(lineG, lineL, dG, dL)
        lg = T("khử lại cho từng b", 24, WARN).move_to([ox + 2.4, oy + 3.5, 0])
        ll = T("LU một lần + k lần thế", 24, MINT).move_to([ox + 3.8, oy + 1.0, 0])
        self.play(FadeIn(lg), FadeIn(ll), run_time=0.4)
        rg = live_text(lambda: f"k = {int(round(kt.get_value()))}:  khử lại {sci(FACT * max(kt.get_value(), 0.0) + 0.0)} phép nhân", READ_Y, 27, WARN)
        rl = live_text(lambda: f"LU + thế:  {sci(FACT + SOLVE * kt.get_value())} phép nhân", READ2_Y + 0.0, 27, MINT)
        self.play(FadeIn(rg), FadeIn(rl), run_time=0.4)
        self.sweep(kt, 50.0, 9.0, linear)
        self.wait(1.0)
        for m in (lineG, lineL, dG, dL, rg, rl):
            m.clear_updaters()
        self.note("k = 50: 1,7·10¹⁰ so với 3,8·10⁸: nhanh hơn ≈ 43 lần", 2, ACC, 24, 3.0)
        self.note("vì thế thư viện giải hệ bằng LU, không tính A⁻¹", 3, TXT, 24, 3.0)
        self.clear(ax, ticks, ylab, xlab, lineG, lineL, dG, dL, lg, ll, rg, rl, *self.notes, rt=0.6)
        self.notes = []

        # ----- 8. cần đổi hàng: PA = LU -----
        self.sec("pivot", "Khi chốt bằng 0: đổi hàng, PA = LU")
        Ap = Mat(AP, (0.0, 3.5), 32, 0.95, 0.7)
        self.show(Ap)
        self.note("khử cột 1: hàng 2 − 2·hàng 1, hàng 3 − hàng 1", 0, ACC, 26, 0.3)
        r1 = AP.copy()
        r1[1] -= 2 * r1[0]
        r1[2] -= r1[0]
        self.play(*[Ap.set(1, c, r1[1, c], MINT) for c in range(3)], *[Ap.set(2, c, r1[2, c], MINT) for c in range(3)], run_time=1.2)
        self.wait(1.2)
        bp = Ap.box([1], [1], WARN)
        self.play(Create(bp), run_time=0.5)
        self.note("chốt ở ô (2,2) bằng 0: không chia được", 1, WARN, 27, 2.0)
        self.note("đổi hàng 2 và 3 (ma trận hoán vị P)", 2, ACC, 27, 0.3)
        self.play(FadeOut(bp), run_time=0.3)
        self.play(*[e.animate.shift(DOWN * 0.7) for e in Ap.e[1]], *[e.animate.shift(UP * 0.7) for e in Ap.e[2]], run_time=1.2)
        self.wait(1.2)
        self.clear(Ap.all(), *self.notes, rt=0.5)
        self.notes = []
        Pm_ = Mat(PM, (-2.7, 3.0), 26, 0.8, 0.62)
        Am_ = Mat(AP, (0.3, 3.0), 26, 0.8, 0.62)
        eqq = T("=", 28, TXT).move_to([-3.7, 1.2, 0])
        Lp_ = Mat(LP, (-1.7, 1.2), 26, 0.8, 0.62)
        Up_ = Mat(UPm, (1.4, 1.2), 26, 0.8, 0.62)
        tp = T("P", 26, ACC).move_to([-2.7, 4.3, 0])
        tpa = T("·", 30, TXT).move_to([-1.2, 3.0, 0])
        self.show(Pm_, Am_)
        self.play(FadeIn(tp), FadeIn(tpa), run_time=0.4)
        self.note("P·A: làm việc đổi hàng trước, rồi khử không cần đổi nữa", 0, ACC, 25, 2.0)
        self.play(FadeIn(eqq), run_time=0.3)
        self.show(Lp_, Up_)
        self.note("P·A = L·U với L = [1 0 0; 1 1 0; 2 0 1], U tam giác trên", 1, MINT, 25, 2.5)
        self.note("mọi ma trận khả nghịch đều có phân rã dạng này", 2, TXT, 25, 3.0)
        self.clear(Pm_.all(), Am_.all(), eqq, tp, tpa, Lp_.all(), Up_.all(), *self.notes, rt=0.6)
        self.notes = []

        # ----- câu đố -----
        pl2 = Plane2D((0, 1.8, 0), 0.5, 4.0)
        gg2 = pl2.static_grid(1.0, 0.12)
        s3 = ValueTracker(0.0)
        grid2 = MovingGrid(pl2, lambda: (1 - s3.get_value()) * np.eye(2) + s3.get_value() * AQ, E=1.0, n=4, width=2.4)
        sq2 = always_redraw(lambda: Polygon(*[pl2.P(((1 - s3.get_value()) * np.eye(2) + s3.get_value() * AQ) @ np.array(p))
                                              for p in [(0, 0), (1, 0), (1, 1), (0, 1)]],
                                            color=ACC, fill_color=ACC, fill_opacity=0.3, stroke_width=2.5))
        self.play(FadeIn(gg2), FadeIn(grid2), FadeIn(sq2), run_time=0.6)
        q = self.puzzle("A = [2 1; 6 7].\nTìm L và U: hệ số nhân ℓ₂₁ bằng bao nhiêu?\nTừ U suy ra det A bằng bao nhiêu?", y=-2.5)
        for _ in range(3):
            self.sweep(s3, 1.0, 3.0)
            self.wait(1.0)
            self.sweep(s3, 0.0, 2.5)
            self.wait(0.6)
        self.wait(2.0)
        self.end()


def sub(n):
    return str(n).translate(str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉"))
