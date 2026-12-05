"""Reel markov-stationary (Chương 13, bài 13-02): chuỗi Markov hội tụ về phân phối dừng.
Thời tiết: P = [0,8 0,4; 0,2 0,6] (ngẫu nhiên theo cột): nắng→nắng 0,8, nắng→mưa 0,2; mưa→nắng 0,4, mưa→mưa 0,6.
Phân phối dừng π = (2/3; 1/3). Trị riêng 1 và 0,4: sai số co lại 0,4 lần mỗi ngày.
Hai điểm xuất phát (1; 0) và (0; 1) cùng tiến về π.
Render: manim -qh --fps 30 --disable_caching markov_stationary.py MarkovStationary"""
from la_theme import *

P = np.array([[0.8, 0.4], [0.2, 0.6]])
PI = np.array([2 / 3, 1 / 3])
assert np.allclose(P @ PI, PI) and np.allclose(np.linalg.eigvals(P).real[[0, 1]].min(), 0.4)
SUN, RAIN = ACC, SOFT


def nf(x, d=3):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


def seq(x0, n):
    out = [np.array(x0, float)]
    for _ in range(n):
        out.append(P @ out[-1])
    return out


class MarkovStationary(Scene):
    def construct(self):
        Bt = Beats(self, "markov-stationary")
        self.add(background())
        ttl = title("Chuỗi Markov hội tụ về phân phối dừng", 46)

        # ----- hook: sơ đồ hai trạng thái -----
        Bt.mark("hook")
        cap = caption("Thời tiết mỗi ngày: nắng hay mưa. Ngày mai phụ thuộc hôm nay")
        self.play(FadeIn(ttl), FadeIn(cap), run_time=1.0)
        cS, cR = np.array([-2.3, 2.4, 0]), np.array([2.3, 2.4, 0])
        nS = Circle(radius=0.75, color=SUN, stroke_width=4, fill_color=SUN, fill_opacity=0.15).move_to(cS)
        nR = Circle(radius=0.75, color=RAIN, stroke_width=4, fill_color=RAIN, fill_opacity=0.15).move_to(cR)
        tS = Text("nắng", font=FONT, font_size=30, color=SUN).move_to(cS)
        tR = Text("mưa", font=FONT, font_size=30, color=RAIN).move_to(cR)
        a_sr = arrow(cS + RIGHT * 0.8 + UP * 0.3, cR + LEFT * 0.8 + UP * 0.3, TXT, 3, 0.15)
        a_rs = arrow(cR + LEFT * 0.8 + DOWN * 0.3, cS + RIGHT * 0.8 + DOWN * 0.3, TXT, 3, 0.15)
        l_sr = Text("0,2", font=FONT, font_size=26, color=TXT).move_to((cS + cR) / 2 + UP * 0.6)
        l_rs = Text("0,4", font=FONT, font_size=26, color=TXT).move_to((cS + cR) / 2 + DOWN * 0.6)
        l_ss = Text("ở lại: 0,8", font=FONT, font_size=24, color=SUN).next_to(nS, UP, 0.15)
        l_rr = Text("ở lại: 0,6", font=FONT, font_size=24, color=RAIN).next_to(nR, UP, 0.15)
        self.play(FadeIn(nS), FadeIn(nR), FadeIn(tS), FadeIn(tR), run_time=1.0)
        self.play(Create(a_sr), FadeIn(l_sr), FadeIn(l_ss), run_time=1.0)
        self.play(Create(a_rs), FadeIn(l_rs), FadeIn(l_rr), run_time=1.0)
        pm = readout("P = [0,8 0,4; 0,2 0,6]:  cột 1 = từ nắng, cột 2 = từ mưa; mỗi cột tổng bằng 1", -3.4, 24, TXT)
        self.play(FadeIn(pm), run_time=0.6)
        self.wait(4.0)

        # ----- cột xác suất theo ngày, bắt đầu nắng -----
        Bt.mark("bars")
        self.play(ReplacementTransform(cap, cap := caption("Hôm nay chắc chắn nắng: x₀ = (1; 0). Tính xác suất các ngày sau")),
                  run_time=0.6)
        DIAG = VGroup(nS, nR, tS, tR, a_sr, a_rs, l_sr, l_rs, l_ss, l_rr)
        self.play(DIAG.animate.scale(0.55).move_to([0, 4.6, 0]), FadeOut(pm), run_time=1.0)
        N = 8
        XA = seq([1, 0], N)
        BX0, BW, GAP = -3.6, 0.62, 0.95
        BASE = -1.6
        H = 4.2

        def bar_pair(k, x, color_edge=None):
            cx = BX0 + k * GAP
            hs, hr = x[0] * H, x[1] * H
            bs = Rectangle(width=BW * 0.8, height=max(hs, 1e-3), color=SUN, fill_color=SUN, fill_opacity=0.8,
                           stroke_width=0).move_to([cx - BW * 0.45, BASE + hs / 2, 0])
            br = Rectangle(width=BW * 0.8, height=max(hr, 1e-3), color=RAIN, fill_color=RAIN, fill_opacity=0.8,
                           stroke_width=0).move_to([cx + BW * 0.45, BASE + hr / 2, 0])
            return VGroup(bs, br)
        baseline = Line([BX0 - 0.6, BASE, 0], [BX0 + N * GAP + 0.6, BASE, 0], color=SOFT, stroke_width=1.5,
                        stroke_opacity=0.5)
        piline = DashedLine([BX0 - 0.6, BASE + 2 / 3 * H, 0], [BX0 + N * GAP + 0.6, BASE + 2 / 3 * H, 0], color=MINT,
                            stroke_width=2, dash_length=0.1)
        pilab = Text("2/3", font=FONT, font_size=22, color=MINT).next_to([BX0 - 0.6, BASE + 2 / 3 * H, 0], LEFT, 0.08)
        self.play(Create(baseline), run_time=0.6)
        barsA = []
        klab = []
        for k in range(N + 1):
            b = bar_pair(k, XA[k])
            barsA.append(b)
            klab.append(Text(str(k), font=FONT, font_size=20, color=SOFT).move_to([BX0 + k * GAP, BASE - 0.3, 0]))
        self.play(FadeIn(barsA[0]), FadeIn(klab[0]), run_time=0.6)
        vlive = readout("", -3.0, 28, TXT)
        for k in range(1, N + 1):
            self.play(FadeIn(barsA[k], shift=UP * 0.2), FadeIn(klab[k]), run_time=0.7)
        vl = readout("xₖ = (xác suất nắng; xác suất mưa) ngày thứ k,  xₖ₊₁ = P xₖ", -3.0, 26, TXT)
        self.play(FadeIn(vl), run_time=0.5)
        self.wait(2.5)
        self.play(Create(piline), FadeIn(pilab), run_time=1.0)
        v2 = readout("cột nắng tiến về 2/3: phân phối dừng π = (2/3; 1/3)", -3.7, 27, MINT)
        self.play(FadeIn(v2), run_time=0.5)
        self.wait(3.5)

        # ----- hai điểm xuất phát -----
        Bt.mark("two")
        self.play(ReplacementTransform(cap, cap := caption("Bắt đầu từ mưa chắc chắn: vẫn tiến về cùng π")),
                  run_time=0.6)
        XB = seq([0, 1], N)
        # thu nhỏ biểu đồ trên, vẽ biểu đồ dưới cho chuỗi B bằng đường nối các giá trị
        top = VGroup(*barsA, *klab, baseline, piline, pilab)
        self.play(top.animate.scale(0.62, about_point=[0, BASE, 0]).shift(UP * 3.1), FadeOut(vl), FadeOut(v2),
                  run_time=1.0)
        # đồ thị xác suất nắng theo k cho hai chuỗi
        GX0, GX1, GY0, GY1 = -3.5, 3.7, -5.6, -1.9

        def gp(k, v):
            return np.array([GX0 + (GX1 - GX0) * k / N, GY0 + (GY1 - GY0) * v, 0.0])
        gax = VGroup(arrow(gp(0, 0), gp(N, 0) + RIGHT * 0.3, SOFT, 2, 0.12),
                     arrow(gp(0, 0), gp(0, 1) + UP * 0.25, SOFT, 2, 0.12))
        gtk = VGroup()
        for k in range(0, N + 1, 2):
            gtk.add(Text(str(k), font=FONT, font_size=18, color=SOFT).next_to(gp(k, 0), DOWN, 0.08))
        for v in (0, 0.5, 1):
            gtk.add(Text(nf(v, 1), font=FONT, font_size=18, color=SOFT).next_to(gp(0, v), LEFT, 0.08))
        gyl = Text("xác suất nắng", font=FONT, font_size=20, color=SOFT).next_to(gp(0, 1), RIGHT, 0.15).shift(UP * 0.1)
        gpi = DashedLine(gp(0, 2 / 3), gp(N, 2 / 3), color=MINT, stroke_width=2, dash_length=0.1)
        self.play(FadeIn(gax), FadeIn(gtk), FadeIn(gyl), Create(gpi), run_time=1.0)
        lineA = VMobject(color=SUN, stroke_width=3).set_points_as_corners([gp(k, XA[k][0]) for k in range(N + 1)])
        lineB = VMobject(color=ROSE, stroke_width=3).set_points_as_corners([gp(k, XB[k][0]) for k in range(N + 1)])
        dA = VGroup(*[glow_dot(gp(k, XA[k][0]), SUN, radius=0.03) for k in range(N + 1)])
        dB = VGroup(*[glow_dot(gp(k, XB[k][0]), ROSE, radius=0.03) for k in range(N + 1)])
        lgA = Text("bắt đầu nắng", font=FONT, font_size=20, color=SUN).move_to(gp(6.2, 0.9))
        lgB = Text("bắt đầu mưa", font=FONT, font_size=20, color=ROSE).move_to(gp(6.2, 0.15))
        self.play(Create(lineA), FadeIn(dA), FadeIn(lgA), run_time=1.5)
        self.play(Create(lineB), FadeIn(dB), FadeIn(lgB), run_time=2.0)
        numA, numB = VGroup(), VGroup()
        for k in range(1, 4):
            numA.add(Text(nf(XA[k][0]), font=FONT, font_size=17, color=SUN).next_to(gp(k, XA[k][0]), UP, 0.1))
            numB.add(Text(nf(XB[k][0]), font=FONT, font_size=17, color=ROSE).next_to(gp(k, XB[k][0]), DOWN, 0.1))
        self.play(LaggedStart(*[FadeIn(m) for m in numA], lag_ratio=0.3),
                  LaggedStart(*[FadeIn(m) for m in numB], lag_ratio=0.3), run_time=1.5)
        self.wait(3.0)

        # ----- sai số co 0,4 lần -----
        Bt.mark("error")
        self.play(ReplacementTransform(cap, cap := caption("Sai số so với π co lại 0,4 lần mỗi ngày: trị riêng thứ hai")),
                  run_time=0.6)
        e1 = readout("xₖ − π = 0,4ᵏ (x₀ − π):  0,4ᵏ → 0 nên xₖ → π", -6.6, 27, TXT)
        self.play(FadeIn(e1), run_time=0.6)
        self.wait(5.0)

        # ----- điểm cố định -----
        Bt.mark("fixed")
        self.play(ReplacementTransform(cap, cap := caption("π là điểm cố định: P π = π, vectơ riêng ứng với trị riêng 1")),
                  FadeOut(e1), run_time=0.6)
        e2 = readout("P [2/3; 1/3] = [0,8·2/3 + 0,4·1/3;  0,2·2/3 + 0,6·1/3] = [2/3; 1/3]", -6.5, 23, MINT)
        e3 = readout("tổng quát P = [1−a  b; a  1−b]:  π = (b/(a+b); a/(a+b))", -7.2, 24, TXT)
        self.play(FadeIn(e2), run_time=0.6)
        self.wait(3.5)
        self.play(FadeIn(e3), run_time=0.6)
        self.wait(4.0)

        # ----- mô phỏng một chuỗi ngày -----
        Bt.mark("simulate")
        self.play(ReplacementTransform(cap, cap := caption("Mô phỏng một chuỗi ngày: tỷ lệ ngày nắng tiến về 2/3")),
                  FadeOut(top), FadeOut(e2), FadeOut(e3), run_time=0.6)
        rng = np.random.default_rng(16)
        ND = 60
        state = 0
        states = [state]
        for _ in range(ND):
            # cột state của P: xác suất chuyển sang mưa
            state = 0 if rng.random() < P[0, state] else 1
            states.append(state)
        frac = [sum(1 for v in states[:k + 1] if v == 0) / (k + 1) for k in range(ND + 1)]
        # dải ô ngày
        CW = 7.6 / ND
        cells = VGroup()
        for k in range(ND):
            col = SUN if states[k + 1] == 0 else RAIN
            cells.add(Rectangle(width=CW * 0.85, height=0.7, color=col, fill_color=col, fill_opacity=0.85,
                                stroke_width=0).move_to([-3.8 + CW * (k + 0.5), 2.4, 0]))
        dlab = Text("mỗi ô = một ngày:  vàng = nắng,  xanh = mưa", font=FONT, font_size=20, color=SOFT).move_to([0, 3.0, 0])
        # đồ thị tỷ lệ nắng luỹ kế (dùng lại hệ trục đồ thị dưới)
        # đổi thang trục ngang: k từ 0..ND, dùng toạ độ gp với k/N*N
        def gp2(k, v):
            return np.array([GX0 + (GX1 - GX0) * k / ND, GY0 + (GY1 - GY0) * v, 0.0])
        run_curve = VMobject(color=ACC, stroke_width=3).set_points_as_corners([gp2(k, frac[k]) for k in range(ND + 1)])
        gpi2 = DashedLine(gp2(0, 2 / 3), gp2(ND, 2 / 3), color=MINT, stroke_width=2, dash_length=0.1)
        newticks = VGroup()
        for k in (0, 15, 30, 45, 60):
            newticks.add(Text(str(k), font=FONT, font_size=18, color=SOFT).next_to(gp2(k, 0), DOWN, 0.08))
        self.play(FadeOut(lineA), FadeOut(lineB), FadeOut(dA), FadeOut(dB), FadeOut(lgA), FadeOut(lgB),
                  FadeOut(numA), FadeOut(numB), FadeOut(gtk), FadeIn(newticks), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.05), FadeIn(dlab), Create(run_curve),
                  run_time=6.0)
        rl = readout(f"sau {ND} ngày:  tỷ lệ ngày nắng = {nf(frac[ND], 2)}   (π₁ = 2/3 ≈ 0,67)", -6.6, 27, ACC)
        self.play(FadeIn(rl), run_time=0.6)
        self.wait(4.0)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        allg = VGroup(DIAG, cells, dlab, run_curve, newticks, rl, gax, gtk, gyl, gpi, lineA, lineB, dA, dB, lgA, lgB, numA, numB, e2, e3)
        f1 = Text("phân phối dừng: π ≥ 0, tổng bằng 1,  P π = π", font=FONT, font_size=28, color=TXT)
        f2 = Text("trị riêng 1 có vectơ riêng là π;  trị riêng khác có |λ| ≤ 1", font=FONT, font_size=27, color=MINT)
        f3 = Text("ở đây λ₂ = 0,4: mọi điểm xuất phát đều dẫn tới π = (2/3; 1/3)", font=FONT, font_size=27, color=TXT)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.4), 7.6).move_to([0, -3.9, 0])
        boxc = SurroundingRectangle(card, buff=0.35, corner_radius=0.2, color=SOFT, stroke_width=2,
                                    fill_color="#0b1330", fill_opacity=0.95)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeOut(allg), FadeIn(boxc), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(f) for f in card], lag_ratio=0.6), run_time=2.4)
        self.wait(8.0)

        # ----- câu đố -----
        # ================= PHẦN MỞ RỘNG (≥ 3 phút) =================
        # ----- hình học: trị riêng 1 và 0,4 -----
        Bt.mark("eigen")
        self.play(ReplacementTransform(cap, cap := caption("Hình học: phân phối nằm trên đoạn x₁ + x₂ = 1")),
                  FadeOut(boxc), FadeOut(card), run_time=0.8)
        OG = np.array([-2.6, 0.0, 0.0])
        UU = 4.6

        def Gp(x1, x2):
            return OG + UU * np.array([x1, x2, 0.0])
        axg = VGroup(arrow(Gp(0, 0), Gp(1.2, 0), TXT, 2, 0.12), arrow(Gp(0, 0), Gp(0, 1.15), TXT, 2, 0.12),
                     Text("x₁ (nắng)", font=FONT, font_size=22, color=TXT).move_to(Gp(1.2, 0) + DOWN * 0.35 + LEFT * 0.3),
                     Text("x₂ (mưa)", font=FONT, font_size=22, color=TXT).move_to(Gp(0, 1.15) + RIGHT * 0.85))
        seg = Line(Gp(1, 0), Gp(0, 1), color=SOFT, stroke_width=3, stroke_opacity=0.7)
        pidot = glow_dot(Gp(*PI), MINT, 0.07, 0.25)
        pil = Text("π = (2/3; 1/3)", font=FONT, font_size=24, color=MINT).move_to(Gp(*PI) + RIGHT * 1.3 + UP * 0.25)
        self.play(FadeIn(axg), Create(seg), run_time=1.0)
        self.play(FadeIn(pidot), FadeIn(pil), run_time=0.6)
        ev = arrow(Gp(*PI), Gp(*(PI + 0.28 * np.array([1, -1]))), ROSE, 5, 0.15)
        evl = Text("(1; −1): λ₂ = 0,4", font=FONT, font_size=22, color=ROSE).move_to(Gp(0.95, 0.22) + RIGHT * 1.0)
        self.play(Create(ev), FadeIn(evl), run_time=0.8)
        r_e1 = readout("P π = π (λ = 1);   P (1; −1) = 0,4 · (1; −1)", -2.4, 26, TXT)
        self.play(FadeIn(r_e1), run_time=0.5)
        self.wait(3.0)
        r_e2 = readout("xₖ = π + c · 0,4ᵏ · (1; −1);  bắt đầu (1; 0): c = 1/3", -3.1, 25, ACC)
        self.play(FadeIn(r_e2), run_time=0.5)
        self.wait(2.5)
        x = np.array([1.0, 0.0])
        wd = glow_dot(Gp(*x), ACC, 0.07, 0.25)
        self.play(FadeIn(wd), run_time=0.4)
        trail_d = VGroup()
        for k in range(1, 7):
            xn = P @ x
            trail_d.add(Dot(Gp(*x), radius=0.05, color=ACC, fill_opacity=0.6))
            self.add(trail_d[-1])
            lab_k = readout(f"x{str(k).translate(str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉'))} = ({nf(xn[0])}; {nf(xn[1])})   khoảng cách tới π × 0,4",
                            -3.8, 25, TXT)
            if k == 1:
                cur_l = lab_k
                self.play(wd.animate.move_to(Gp(*xn)), FadeIn(lab_k), run_time=0.9)
            else:
                self.play(wd.animate.move_to(Gp(*xn)), ReplacementTransform(cur_l, lab_k), run_time=0.9)
                cur_l = lab_k
            x = xn
        self.wait(1.5)
        r_e3 = readout("mỗi ngày, độ lệch so với π co lại 0,4 lần: hội tụ rất nhanh", -4.5, 25, MINT)
        self.play(FadeIn(r_e3), run_time=0.5)
        self.wait(3.0)
        self.play(FadeOut(VGroup(axg, seg, pidot, pil, ev, evl, r_e1, r_e2, r_e3, wd, trail_d, cur_l)), run_time=0.6)

        # ----- luỹ thừa Pᵏ -----
        Bt.mark("power")
        self.play(ReplacementTransform(cap, cap := caption("Pᵏ → π 1ᵀ: mọi cột của Pᵏ tiến về π")), run_time=0.6)
        SUBK = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
        mats = []
        for j, k in enumerate([1, 2, 3, 5, 10]):
            Pk = np.linalg.matrix_power(P, k)
            t_ = Text(f"P{str(k).translate(SUBK)} = [{nf(Pk[0, 0])}  {nf(Pk[0, 1])};  {nf(Pk[1, 0])}  {nf(Pk[1, 1])}]",
                      font=FONT, font_size=30, color=spectral_n(j, 5)).move_to([0, 4.4 - 1.0 * j, 0])
            mats.append(t_)
            self.play(FadeIn(t_, shift=DOWN * 0.2), run_time=0.7)
            self.wait(1.5)
        r_w1 = readout("cột 1: xuất phát trời nắng;  cột 2: xuất phát trời mưa", -1.4, 25, TXT)
        r_w2 = readout("sau 10 ngày, hai cột như nhau: thời tiết hôm nay không còn ảnh hưởng", -2.1, 24, MINT)
        self.play(FadeIn(r_w1), run_time=0.5)
        self.wait(3.0)
        self.play(FadeIn(r_w2), run_time=0.5)
        self.wait(3.5)
        self.play(FadeOut(VGroup(*mats, r_w1, r_w2)), run_time=0.6)

        # ----- công thức tổng quát -----
        Bt.mark("general")
        self.play(ReplacementTransform(cap, cap := caption("Chuỗi hai trạng thái: P = [1 − a  b; a  1 − b]  ⇒  π = (b; a)/(a + b)")),
                  run_time=0.6)
        aa = ValueTracker(0.2)
        bb = ValueTracker(0.4)
        BY0 = 0.2
        BH2 = 4.5

        def gbars():
            a_, b_ = aa.get_value(), bb.get_value()
            p1 = b_ / (a_ + b_)
            g = VGroup()
            for i, (v, col, nm) in enumerate([(p1, ACC, "nắng"), (1 - p1, SOFT, "mưa")]):
                xx = -1.4 + 2.8 * i
                g.add(Rectangle(width=1.6, height=max(BH2 * v, 0.01), stroke_width=0, fill_color=col,
                                fill_opacity=0.85).move_to([xx, BY0 + BH2 * v / 2, 0]))
                g.add(Text(nm, font=FONT, font_size=24, color=col).move_to([xx, BY0 - 0.35, 0]))
                g.add(Text(nf(v, 2), font=FONT, font_size=24, color=TXT).move_to([xx, BY0 + BH2 * v + 0.3, 0]))
            return g
        gb = always_redraw(gbars)
        lv = live_text(lambda: f"a = {nf(aa.get_value(), 2)}  (nắng → mưa),   b = {nf(bb.get_value(), 2)}  (mưa → nắng)",
                       -1.0, 25, TXT)
        self.play(FadeIn(gb), FadeIn(lv), run_time=0.6)
        self.wait(1.5)
        self.play(aa.animate.set_value(0.6), run_time=3.0)
        self.wait(1.0)
        self.play(bb.animate.set_value(0.9), run_time=3.0)
        self.wait(1.0)
        self.play(aa.animate.set_value(0.1), bb.animate.set_value(0.1), run_time=3.0)
        r_g1 = readout("a = b: π = (1/2; 1/2) dù a, b nhỏ hay lớn", -1.8, 25, MINT)
        self.play(FadeIn(r_g1), run_time=0.5)
        self.wait(2.5)
        self.play(aa.animate.set_value(0.2), bb.animate.set_value(0.4), run_time=2.0)
        r_g2 = readout("a = 0,2, b = 0,4: π = (0,4; 0,2)/0,6 = (2/3; 1/3)", -2.5, 25, ACC)
        self.play(FadeIn(r_g2), run_time=0.5)
        self.wait(3.0)
        gb.clear_updaters()
        lv.clear_updaters()
        self.play(FadeOut(VGroup(gb, lv, r_g1, r_g2)), run_time=0.6)

        # ----- phản ví dụ: không hội tụ -----
        Bt.mark("periodic")
        self.play(ReplacementTransform(cap, cap := caption("Phản ví dụ: P = [0 1; 1 0] đổi trạng thái mỗi ngày")), run_time=0.6)
        Q2 = np.array([[0.0, 1.0], [1.0, 0.0]])
        xs = [np.array([1.0, 0.0])]
        for _ in range(8):
            xs.append(Q2 @ xs[-1])
        kk = ValueTracker(0)

        def pbars():
            v = xs[int(round(kk.get_value()))]
            g = VGroup()
            for i, (val, col, nm) in enumerate([(v[0], ACC, "trạng thái 1"), (v[1], SOFT, "trạng thái 2")]):
                xx = -1.4 + 2.8 * i
                g.add(Rectangle(width=1.6, height=max(BH2 * val, 0.01), stroke_width=0, fill_color=col,
                                fill_opacity=0.85).move_to([xx, BY0 + BH2 * val / 2, 0]))
                g.add(Text(nm, font=FONT, font_size=22, color=col).move_to([xx, BY0 - 0.35, 0]))
            g.add(Text(f"ngày {int(round(kk.get_value()))}", font=FONT, font_size=26, color=TXT).move_to([0, 5.3, 0]))
            return g
        pb = always_redraw(pbars)
        half = DashedLine([-2.6, BY0 + BH2 / 2, 0], [2.6, BY0 + BH2 / 2, 0], color=MINT, stroke_width=2, dash_length=0.1)
        self.play(FadeIn(pb), FadeIn(half), run_time=0.5)
        for k in range(1, 9):
            self.play(kk.animate.set_value(k), run_time=0.6, rate_func=lambda t: 1.0 if t > 0.5 else 0.0)
        pb.clear_updaters()
        r_p1 = readout("π = (1/2; 1/2) là phân phối dừng duy nhất, nhưng xₖ dao động mãi", -1.2, 24, TXT)
        r_p2 = readout("lý do: trị riêng −1 cũng có |λ| = 1;  P không chính quy", -1.9, 25, WARN)
        r_p3 = readout("Perron–Frobenius: P chính quy ⇒ |λ₂| < 1 ⇒ luôn hội tụ về π", -2.6, 24, MINT)
        for r_ in (r_p1, r_p2, r_p3):
            self.play(FadeIn(r_), run_time=0.5)
            self.wait(2.8)
        self.play(FadeOut(VGroup(pb, half, r_p1, r_p2, r_p3)), run_time=0.6)

        # ----- bước ngẫu nhiên trên đồ thị 1 − 2 − 3 -----
        Bt.mark("walk")
        self.play(ReplacementTransform(cap, cap := caption("Bước ngẫu nhiên trên đường 1 − 2 − 3:  πᵢ = deg(i) / 2|E|")),
                  run_time=0.6)
        NP = {0: np.array([-3.0, 4.2, 0]), 1: np.array([0.0, 4.2, 0]), 2: np.array([3.0, 4.2, 0])}
        nodes = VGroup()
        for i in range(3):
            nodes.add(Circle(radius=0.5, color=spectral_n(i, 3), stroke_width=3, fill_color="#0d1733",
                             fill_opacity=1).move_to(NP[i]))
            nodes.add(Text(str(i + 1), font=FONT, font_size=30, color=spectral_n(i, 3)).move_to(NP[i]))
        edges_w = VGroup(Line(NP[0] + RIGHT * 0.5, NP[1] + LEFT * 0.5, color=TXT, stroke_width=3),
                         Line(NP[1] + RIGHT * 0.5, NP[2] + LEFT * 0.5, color=TXT, stroke_width=3))
        degl = VGroup(*[Text(f"deg = {d}", font=FONT, font_size=22, color=SOFT).move_to(NP[i] + DOWN * 0.85)
                        for i, d in enumerate([1, 2, 1])])
        self.play(FadeIn(edges_w), FadeIn(nodes), FadeIn(degl), run_time=0.8)
        rngw = np.random.default_rng(3)
        nb = {0: [1], 1: [0, 2], 2: [1]}
        NW = 300
        path = [1]
        for _ in range(NW):
            path.append(int(rngw.choice(nb[path[-1]])))
        cnt = np.zeros(3)
        hist = []
        for s_ in path:
            cnt[s_] += 1
            hist.append(cnt / cnt.sum())
        wk = ValueTracker(0.0)
        walker = glow_dot(NP[path[0]], WHITE, 0.07, 0.25)
        BYW, BHW = -0.6, 4.0

        def wbars():
            h = hist[int(round(wk.get_value()))]
            g = VGroup()
            for i in range(3):
                xx = -3.0 + 3.0 * i
                g.add(Rectangle(width=1.4, height=max(BHW * h[i], 0.01), stroke_width=0, fill_color=spectral_n(i, 3),
                                fill_opacity=0.85).move_to([xx, BYW + BHW * h[i] / 2, 0]))
                g.add(Text(nf(h[i], 2), font=FONT, font_size=22, color=TXT).move_to([xx, BYW + BHW * h[i] + 0.3, 0]))
            return g
        wb = always_redraw(wbars)
        tg = VGroup(*[DashedLine([-3.0 + 3.0 * i - 0.9, BYW + BHW * v, 0], [-3.0 + 3.0 * i + 0.9, BYW + BHW * v, 0],
                                 color=TXT, stroke_width=2, dash_length=0.08) for i, v in enumerate([0.25, 0.5, 0.25])])
        self.play(FadeIn(walker), FadeIn(wb), run_time=0.5)
        for k in range(1, 9):
            self.play(walker.animate.move_to(NP[path[k]]), wk.animate.set_value(k), run_time=0.45)
        self.play(FadeIn(tg), run_time=0.4)
        r_w1 = readout("vạch đứt: π = (1/4; 1/2; 1/4) — đỉnh 2 có bậc gấp đôi", -1.5, 24, MINT)
        self.play(FadeIn(r_w1), run_time=0.4)
        self.play(wk.animate.set_value(NW), run_time=6.0, rate_func=linear)
        wb.clear_updaters()
        r_w2 = readout(f"sau {NW} bước, tần suất ghé thăm ≈ ({nf(hist[-1][0], 2)}; {nf(hist[-1][1], 2)}; {nf(hist[-1][2], 2)})",
                       -2.2, 24, TXT)
        self.play(FadeIn(r_w2), run_time=0.4)
        self.wait(2.5)
        r_w3 = readout("chuỗi này có chu kỳ 2 (trị riêng −1) nên xₖ không hội tụ, nhưng tần suất vẫn → π", -2.9, 22, ROSE)
        self.play(FadeIn(r_w3), run_time=0.4)
        self.wait(3.5)
        self.play(FadeOut(VGroup(nodes, edges_w, degl, walker, wb, tg, r_w1, r_w2, r_w3)), run_time=0.6)

        Bt.mark("puzzle")
        q = fit(Text("Câu hỏi: P = [0,5 0,3; 0,5 0,7].\nPhân phối dừng là gì? Trị riêng thứ hai bằng bao nhiêu?",
                     font=FONT, font_size=28, color=TXT, line_spacing=1.25), 8.2).move_to([0, -3.9, 0])
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        self.wait(15.0)
        Bt.save()
