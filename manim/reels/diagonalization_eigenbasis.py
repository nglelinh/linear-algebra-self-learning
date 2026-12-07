"""Reel diagonalization-eigenbasis (Chương 09, bài 09-04): chéo hoá A = P D P⁻¹, khi nào được, vì sao luỹ thừa dễ.
Render: manim -qh --fps 30 --disable_caching diagonalization_eigenbasis.py DiagonalizationEigenbasis"""
from rkit import *

A = np.array([[4.0, 1.0], [2.0, 3.0]])
V1, V2 = np.array([1.0, 1.0]), np.array([1.0, -2.0])
assert np.allclose(A @ V1, 5 * V1) and np.allclose(A @ V2, 2 * V2)
P = np.column_stack([V1, V2])
D = np.diag([5.0, 2.0])
assert np.allclose(P @ D @ np.linalg.inv(P), A)
X0 = np.array([1.0, 0.0])
CO = np.linalg.solve(P, X0)
assert np.allclose(CO, [2 / 3, 1 / 3])
XS = [X0]
for _ in range(6):
    XS.append(A @ XS[-1])
assert np.allclose(XS[2], [18, 14]) and np.allclose(XS[4], [422, 406])
for k in range(7):
    assert np.allclose(XS[k], CO[0] * 5 ** k * V1 + CO[1] * 2 ** k * V2)
SHEAR = np.array([[2.0, 1.0], [0.0, 2.0]])
ROT = np.array([[0.0, -1.0], [1.0, 0.0]])
# đáp án câu đố nằm trong bài; chỉ dùng để kiểm tra
PQ = np.array([[1.0, 1.0], [1.0, 2.0]])
DQ = np.diag([2.0, -1.0])
AQ = PQ @ DQ @ np.linalg.inv(PQ)
assert np.allclose(AQ, [[5, -3], [6, -4]])


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def sinang(M, th):
    u = np.array([np.cos(th), np.sin(th)])
    w = M @ u
    return cross(u, w) / (np.linalg.norm(u) * np.linalg.norm(w))


class DiagonalizationEigenbasis(ReelScene):
    SLUG = "diagonalization-eigenbasis"
    TITLE = "Chéo hoá: chọn trục để A chỉ còn kéo giãn"

    def construct(self):
        self.begin(44)
        pl = Plane2D((0, 2.6, 0), 0.55, 4.5)
        gg = pl.static_grid(1.0, 0.1)
        tk = ValueTracker(0.0)
        st = {"M": np.eye(2)}

        def lerpM(M1):
            return (1 - tk.get_value()) * np.eye(2) + tk.get_value() * M1
        # ----- 1. mở đầu -----
        self.sec("hook", "Ma trận chéo thì dễ, ma trận thường thì rối")
        Mcur = {"M": D}
        grid = MovingGrid(pl, lambda: lerpM(Mcur["M"]), E=1.2, n=6, width=2.2)
        sq = always_redraw(lambda: Polygon(*[pl.P(lerpM(Mcur["M"]) @ np.array(p)) for p in [(0, 0), (1, 0), (1, 1), (0, 1)]],
                                          color=ACC, fill_color=ACC, fill_opacity=0.3, stroke_width=2.5))
        self.play(FadeIn(gg), FadeIn(grid), FadeIn(sq), run_time=0.8)
        ld = live_text(lambda: "", READ_Y, 28, ACC)
        self.note("D = diag(5, 2): kéo trục x gấp 5, trục y gấp 2", 0, MINT, 26, 0.3)
        self.sweep(tk, 1.0, 3.5)
        self.wait(1.0)
        self.note("D¹⁰⁰ = diag(5¹⁰⁰, 2¹⁰⁰): luỹ thừa chỉ là luỹ thừa từng số", 1, MINT, 26, 2.5)
        self.sweep(tk, 0.0, 2.0)
        self.clear_notes(0.3)
        Mcur["M"] = A
        self.note("A = [4 1; 2 3]: lưới bị xiên và lệch, khó đoán A¹⁰⁰", 0, WARN, 26, 0.3)
        self.sweep(tk, 1.0, 3.5)
        self.wait(1.5)
        self.note("câu hỏi: có hệ trục nào khiến A đơn giản như D không?", 1, ACC, 26, 3.0)
        self.clear_notes(0.3)
        self.sweep(tk, 0.0, 2.0)

        # ----- 2. hai hướng đặc biệt -----
        self.sec("eigen", "Hai hướng A chỉ kéo giãn: vectơ riêng")
        for m in (grid, sq):
            m.clear_updaters()
        self.clear(grid, sq, rt=0.4)
        ar1 = arrow(pl.P(0, 0), pl.P(V1), MINT, 6, 0.16)
        ar2 = arrow(pl.P(0, 0), pl.P(V2), ROSE, 6, 0.16)
        l1 = T("v₁ = (1, 1)", 24, MINT).move_to(pl.P(V1) + 0.35 * UP + 0.5 * LEFT)
        l2 = T("v₂ = (1, −2)", 24, ROSE).move_to(pl.P(V2) + 0.4 * DOWN + 0.2 * RIGHT)
        self.play(FadeIn(ar1), FadeIn(ar2), FadeIn(l1), FadeIn(l2), run_time=0.8)
        self.note("tìm vectơ v mà Av cùng phương với v", 0, TXT, 26, 1.5)
        s_ = ValueTracker(0.0)
        im1 = always_redraw(lambda: arrow(pl.P(0, 0), pl.P(V1 * (1 + 4 * s_.get_value())), SOFT, 4, 0.14))
        im2 = always_redraw(lambda: arrow(pl.P(0, 0), pl.P(V2 * (1 + 1 * s_.get_value())), SOFT, 4, 0.14))
        self.add(im1, im2)
        self.note("A v₁ = (5, 5) = 5 · v₁,   A v₂ = (2, −4) = 2 · v₂", 1, ACC, 26, 0.3)
        self.sweep(s_, 1.0, 3.0)
        self.wait(1.5)
        self.note("trị riêng 5 và 2; hai vectơ riêng độc lập tuyến tính", 2, MINT, 26, 3.0)
        im1.clear_updaters(); im2.clear_updaters()
        self.clear_notes(0.3)
        self.clear(ar1, ar2, l1, l2, im1, im2, rt=0.4)

        # ----- 3. lưới theo vectơ riêng -----
        self.sec("eigengrid", "Lưới dựng trên hai vectơ riêng chỉ bị giãn")
        sk = ValueTracker(0.0)

        def basis():
            a = (1 - sk.get_value()) * V1 + sk.get_value() * (A @ V1)
            b = (1 - sk.get_value()) * V2 + sk.get_value() * (A @ V2)
            return a, b
        sgrid = SkewGrid(pl, basis, K=3, width=2.2, R=4.5)
        paraE = always_redraw(lambda: Polygon(pl.P(0, 0), pl.P(basis()[0]), pl.P(basis()[0] + basis()[1]), pl.P(basis()[1]),
                                              color=ACC, fill_color=ACC, fill_opacity=0.3, stroke_width=2.5))
        self.play(FadeIn(sgrid), FadeIn(paraE), run_time=0.8)
        self.note("các đường song song với v₁ và v₂ làm thành một lưới xiên", 0, TXT, 26, 1.5)
        self.note("áp dụng A: mỗi ô bị kéo dọc v₁ gấp 5 và dọc v₂ gấp 2", 1, ACC, 26, 0.3)
        self.sweep(sk, 1.0, 4.5)
        self.wait(1.5)
        self.note("lưới vẫn là lưới theo hai hướng cũ: trong toạ độ này A = diag(5, 2)", 2, MINT, 25, 3.0)
        self.sweep(sk, 0.0, 2.5)
        self.clear_notes(0.3)
        self.note("P = [v₁ v₂] = [1 1; 1 −2]:  A = P · diag(5, 2) · P⁻¹", 0, ACC, 27, 3.0)
        self.clear_notes(0.3)
        for m in (sgrid, paraE):
            m.clear_updaters()
        self.clear(sgrid, paraE, rt=0.4)

        # ----- 4. luỹ thừa: hướng hội tụ về vectơ riêng trội -----
        self.sec("power", "Lặp x → A x: hướng quay dần về vectơ riêng trội")
        v1l = DashedLine(pl.P(-3 * V1), pl.P(3 * V1), color=MINT, stroke_width=2.5)
        v2l = DashedLine(pl.P(-2 * V2), pl.P(2 * V2), color=ROSE, stroke_width=2.5)
        self.play(Create(v1l), Create(v2l), run_time=0.8)
        kt = ValueTracker(0.0)

        def xk(kf):
            k0 = int(np.floor(kf)); fr = kf - k0
            k0 = min(k0, 6)
            comp = lambda k: CO[0] * 5 ** k * V1 + CO[1] * 2 ** k * V2
            # nội suy mượt theo hướng bằng cách chuẩn hoá hai bước kề nhau
            a, b = comp(k0), comp(min(k0 + 1, 6))
            a, b = a / np.linalg.norm(a), b / np.linalg.norm(b)
            w = (1 - fr) * a + fr * b
            return w / np.linalg.norm(w)
        dirw = always_redraw(lambda: arrow(pl.P(0, 0), pl.P(2.3 * xk(kt.get_value())), ACC, 7, 0.18))
        dd = always_redraw(lambda: glow_dot(pl.P(2.3 * xk(kt.get_value())), ACC))
        self.add(dirw, dd)
        self.note("x₀ = (1, 0) = ⅔ v₁ + ⅓ v₂;   mũi tên vàng: hướng của x_k", 0, TXT, 24, 0.3)
        tab = live_text(lambda: f"k = {int(round(kt.get_value()))}:  x_k = ({int(XS[int(round(kt.get_value()))][0])}; {int(XS[int(round(kt.get_value()))][1])})    góc {nf(np.degrees(np.arctan2(*(XS[int(round(kt.get_value()))][::-1]))), 1)}°", READ2_Y + 0.0, 27, ACC)
        self.play(FadeIn(tab), run_time=0.4)
        self.sweep(kt, 5.0, 10.0, linear)
        self.wait(1.0)
        for m in (dirw, dd, tab):
            m.clear_updaters()
        self.note("x_k = ⅔·5ᵏ·v₁ + ⅓·2ᵏ·v₂:  phần v₁ tăng nhanh hơn nhiều", 2, MINT, 25, 3.0)
        self.note("hướng của x_k dần tới 45°, đúng hướng v₁", 3, ACC, 26, 3.0)
        self.clear(v1l, v2l, dirw, dd, tab, *self.notes, rt=0.5)
        self.notes = []

        # ----- 5. tách rời các biến -----
        self.sec("decouple", "Tách rời: y = P⁻¹x, hai dãy số độc lập")
        ox, oy, W, H = -3.0, 0.2, 6.2, 4.4
        bars = VGroup()
        ys1 = [CO[0] * 5 ** k for k in range(6)]
        ys2 = [CO[1] * 2 ** k for k in range(6)]
        ymax = np.log10(max(ys1)) + 1.0
        def hh(v):
            return H * (np.log10(max(v, 1e-3)) + 1.0) / (ymax + 1.0)
        base = Line([ox, oy, 0], [ox + W, oy, 0], color=TXT, stroke_width=2)
        self.play(FadeIn(base), run_time=0.4)
        lab1 = T("y₁ = ⅔·5ᵏ", 24, MINT).move_to([ox + 1.0, oy + H + 0.4, 0])
        lab2 = T("y₂ = ⅓·2ᵏ", 24, ROSE).move_to([ox + 4.2, oy + H + 0.4, 0])
        self.play(FadeIn(lab1), FadeIn(lab2), run_time=0.4)
        for k in range(6):
            xk_ = ox + 0.5 + k * 1.0
            b1 = Rectangle(width=0.38, height=max(hh(ys1[k]), 0.02), stroke_width=0, fill_color=MINT, fill_opacity=0.8).move_to([xk_ - 0.22, oy + max(hh(ys1[k]), 0.02) / 2, 0])
            b2 = Rectangle(width=0.38, height=max(hh(ys2[k]), 0.02), stroke_width=0, fill_color=ROSE, fill_opacity=0.8).move_to([xk_ + 0.22, oy + max(hh(ys2[k]), 0.02) / 2, 0])
            kl = T(str(k), 22, SOFT).move_to([xk_, oy - 0.3, 0])
            self.play(FadeIn(b1, shift=UP * 0.1), FadeIn(b2, shift=UP * 0.1), FadeIn(kl), run_time=0.7)
            bars.add(b1, b2, kl)
            self.wait(0.9)
        self.note("thang log: y₁ tăng gấp 5 mỗi bước, y₂ chỉ gấp 2", 0, ACC, 26, 2.5)
        self.note("hai biến không ảnh hưởng nhau: mỗi biến là một dãy nhân đều", 1, MINT, 26, 3.0)
        self.clear(base, lab1, lab2, bars, *self.notes, rt=0.5)
        self.notes = []

        # ----- 6. khi nào chéo hoá được: góc giữa u và Au -----
        self.sec("count", "Đếm hướng riêng: góc giữa u và A u bằng 0")
        pu = Plane2D((0, 3.7, 0), 0.5, 3.2)
        ggu = pu.static_grid(1.0, 0.1)
        circ = Circle(radius=1.0 * pu.U, color=SOFT, stroke_width=2).move_to(pu.P(0, 0))
        self.play(FadeIn(ggu), Create(circ), run_time=0.6)
        ox, oy, W, H = -3.2, 0.3, 6.4, 2.2
        axc = VGroup(Line([ox, oy, 0], [ox + W, oy, 0], color=TXT, stroke_width=2),
                     Line([ox, oy - H / 2 - 0.2, 0], [ox, oy + H / 2 + 0.2, 0], color=TXT, stroke_width=2))
        axt = VGroup(T("0", 20, SOFT).move_to([ox, oy - H / 2 - 0.5, 0]), T("90°", 20, SOFT).move_to([ox + W / 2, oy - H / 2 - 0.5, 0]),
                     T("180°", 20, SOFT).move_to([ox + W, oy - H / 2 - 0.5, 0]), T("sin góc(u, Au)", 20, SOFT).move_to([ox + 1.5, oy + H / 2 + 0.4, 0]))
        self.play(FadeIn(axc), FadeIn(axt), run_time=0.5)

        def curve(M_):
            ths = np.linspace(0, np.pi, 90)
            pts = [np.array([ox + W * t / np.pi, oy + (H / 2) * sinang(M_, t), 0]) for t in ths]
            return VMobject().set_points_as_corners(pts).set_stroke(ACC, 3.5)
        tht = ValueTracker(0.0)
        cur_M = {"M": A}
        uarr = always_redraw(lambda: arrow(pu.P(0, 0), pu.P(np.array([np.cos(tht.get_value()), np.sin(tht.get_value())])), MINT, 5, 0.14))
        warr = always_redraw(lambda: arrow(pu.P(0, 0), pu.P(1.5 * (cur_M["M"] @ np.array([np.cos(tht.get_value()), np.sin(tht.get_value())])) / np.linalg.norm(cur_M["M"] @ np.array([np.cos(tht.get_value()), np.sin(tht.get_value())]))), ROSE, 5, 0.14))
        dotc = always_redraw(lambda: glow_dot(np.array([ox + W * tht.get_value() / np.pi, oy + (H / 2) * sinang(cur_M["M"], tht.get_value()), 0]), ACC))
        self.add(uarr, warr, dotc)

        def sweepM(M_, txt, col, k0):
            cur_M["M"] = M_
            cv = curve(M_)
            self.sweep(tht, 0.0, 0.01)
            n_ = self.note(txt, k0, col, 25, 0.1)
            self.play(Create(cv, run_time=0.01))
            self.sweep(tht, np.pi, 6.0, linear)
            self.wait(0.8)
            return cv, n_
        cvA, nA = sweepM(A, "A = [4 1; 2 3]: hai lần cắt trục: hai hướng riêng độc lập", MINT, 0)
        self.wait(1.0)
        self.clear_notes(0.3)
        self.play(FadeOut(cvA), run_time=0.3)
        cvS, nS = sweepM(SHEAR, "phép trượt [2 1; 0 2]: chỉ chạm trục một lần, một hướng riêng", WARN, 0)
        self.note("thiếu hướng riêng thứ hai: không chéo hoá được", 1, WARN, 25, 2.0)
        self.clear_notes(0.3)
        self.play(FadeOut(cvS), run_time=0.3)
        cvR, nR = sweepM(ROT, "phép quay 90°: không bao giờ cắt trục, không có hướng riêng thực", ROSE, 0)
        self.note("cần đủ n vectơ riêng độc lập thì mới chéo hoá được", 1, ACC, 25, 3.0)
        for m in (uarr, warr, dotc):
            m.clear_updaters()
        self.clear(cvR, uarr, warr, dotc, axc, axt, circ, ggu, *self.notes, rt=0.6)
        self.notes = []

        # ----- 7. ví dụ 3x3 bằng chữ -----
        self.sec("three", "Bội hình học đủ thì vẫn chéo hoá được")
        self.note("A = [2 1 1; 1 2 1; 1 1 2]: trị riêng 1 (bội 2) và 4 (bội 1)", 0, TXT, 26, 2.0)
        self.note("trị riêng 1 có mặt phẳng riêng hai chiều, trị riêng 4 có đường (1, 1, 1)", 1, MINT, 25, 2.5)
        self.note("hai + một = ba vectơ riêng độc lập: chéo hoá được dù trị riêng lặp", 2, ACC, 25, 3.0)
        self.note("kiểm tra: bội hình học bằng bội đại số ở từng trị riêng", 3, SOFT, 25, 3.0)
        self.clear_notes(0.5)

        # ----- 8. ứng dụng: hệ x' = Ax tách thành hai phương trình độc lập -----
        self.sec("flow", "Ứng dụng: x' = Ax tách thành hai phương trình riêng")
        plo = Plane2D((0, 3.4, 0), 0.4, 4.5)
        ggo = plo.static_grid(1.0, 0.1)
        tt = ValueTracker(0.0)
        Pinv_ = np.linalg.inv(P)
        TMAX = 0.5

        def Et(t_):
            return P @ np.diag([np.exp(5 * t_), np.exp(2 * t_)]) @ Pinv_
        assert np.allclose(Et(0.0), np.eye(2))
        h_ = 1e-6
        assert np.allclose((Et(h_) - Et(0.0)) / h_, A, atol=1e-3)
        ang0 = np.linspace(0, 2 * np.pi, 8, endpoint=False)
        ring0 = [0.5 * np.array([np.cos(a_), np.sin(a_)]) for a_ in np.linspace(0, 2 * np.pi, 60)]
        pts0 = [0.5 * np.array([np.cos(a_), np.sin(a_)]) for a_ in ang0]
        cols = [ACC, MINT, ROSE, SOFT, ACC, MINT, ROSE, SOFT]
        ringm = always_redraw(lambda: Polygon(*[plo.P(Et(tt.get_value()) @ p) for p in ring0], color=ACC, fill_color=ACC, fill_opacity=0.18, stroke_width=2.5))

        def trail_of(i):
            def f():
                n_ = max(2, int(40 * tt.get_value() / TMAX) + 2)
                ts_ = np.linspace(0, tt.get_value(), n_)
                return VMobject().set_points_as_corners([plo.P(Et(t_) @ pts0[i]) for t_ in ts_]).set_stroke(cols[i], 2.5, 0.9)
            return always_redraw(f)
        trails = [trail_of(i) for i in range(8)]
        dots = [always_redraw(lambda i=i: glow_dot(plo.P(Et(tt.get_value()) @ pts0[i]), cols[i])) for i in range(8)]
        l1 = Line(plo.P(-6 * V1 / 3), plo.P(6 * V1 / 3), color=MINT, stroke_width=2, stroke_opacity=0.6)
        l2 = Line(plo.P(-5 * V2 / 3), plo.P(5 * V2 / 3), color=ROSE, stroke_width=2, stroke_opacity=0.6)
        self.play(FadeIn(ggo), FadeIn(l1), FadeIn(l2), FadeIn(ringm), *[FadeIn(d_) for d_ in dots], run_time=1.0)
        self.add(*trails)
        self.note("hệ x' = A x:  x₁' = 4x₁ + x₂,  x₂' = 2x₁ + 3x₂: hai phương trình dính nhau", 0, TXT, 24, 2.5)
        self.note("đổi sang toạ độ riêng x = P y:  y₁' = 5y₁,  y₂' = 2y₂, tách rời", 1, MINT, 25, 2.5)
        self.note("nghiệm y₁ = c₁e⁵ᵗ, y₂ = c₂e²ᵗ: mỗi trục nở theo nhịp riêng", 2, ACC, 25, 0.3)
        lvo = live_text(lambda: f"t = {nf(tt.get_value())}:   y₁ × {nf(np.exp(5 * tt.get_value()))},   y₂ × {nf(np.exp(2 * tt.get_value()))}", -4.2, 27, ACC)
        self.play(FadeIn(lvo), run_time=0.4)
        self.sweep(tt, TMAX, 9.0, rf=linear)
        self.wait(1.0)
        self.clear_notes(0.3)
        self.note("gần gốc: nhịp 2 chậm hơn nhịp 5, nhưng về sau trục v₁ (nhịp 5) thắng", 0, ROSE, 24, 3.0)
        self.note("quỹ đạo uốn dần, cuối cùng chạy song song với v₁ = (1, 1)", 1, MINT, 25, 3.0)
        self.note("giải x' = Ax khó, giải y' = Dy dễ: cùng một ý tưởng chéo hoá", 2, ACC, 25, 3.0)
        for m in [ringm, lvo, *trails, *dots]:
            m.clear_updaters()
        self.clear(ggo, l1, l2, ringm, lvo, *trails, *dots, *self.notes, rt=0.5)
        self.notes = []

        # ----- câu đố -----
        self.bt.mark("puzzle")
        cap2 = caption("Câu đố cho bạn", color=ACC)
        bq = lambda: (PQ[:, 0], PQ[:, 1])
        sq_t = ValueTracker(0.0)

        def basisQ():
            a = (1 - sq_t.get_value()) * PQ[:, 0] + sq_t.get_value() * (AQ @ PQ[:, 0])
            b = (1 - sq_t.get_value()) * PQ[:, 1] + sq_t.get_value() * (AQ @ PQ[:, 1])
            return a, b
        sg2 = SkewGrid(pl, basisQ, K=3, width=2.2, R=4.5)
        paraQ = always_redraw(lambda: Polygon(pl.P(0, 0), pl.P(basisQ()[0]), pl.P(basisQ()[0] + basisQ()[1]), pl.P(basisQ()[1]),
                                              color=ACC, fill_color=ACC, fill_opacity=0.3, stroke_width=2.5))
        q = fit(Text("P = [1 1; 1 2] và D = diag(2, −1).\nTính A = P D P⁻¹.\nGiá trị det A và vết A là bao nhiêu?", font=FONT, font_size=30, color=TXT, line_spacing=1.25), 8.2).move_to([0, -2.5, 0])
        self.play(ReplacementTransform(self.cap, cap2), FadeIn(sg2), FadeIn(paraQ), FadeIn(q), run_time=0.8)
        self.cap = cap2
        for _ in range(2):
            self.sweep(sq_t, 1.0, 4.0)
            self.wait(1.0)
            self.sweep(sq_t, 0.0, 3.0)
            self.wait(0.8)
        self.wait(2.0)
        for m in (sg2, paraQ):
            m.clear_updaters()
        self.end()
