"""Reel gram-schmidt-steps (Chương 07, bài 07-05): Gram–Schmidt từng bước.
a₁ = (1; 1; 0), a₂ = (1; 0; 1), a₃ = (0; 1; 1) -> q₁, q₂, q₃ trực chuẩn; A = QR.
Cảnh 3D vẽ bằng phép chiếu tự tính trong Scene 2D. Render:
manim -qh --fps 30 --disable_caching gram_schmidt_steps.py GramSchmidtSteps"""
from la_theme import *

A = np.array([[1.0, 1.0, 0.0], [1.0, 0.0, 1.0], [0.0, 1.0, 1.0]])
a1, a2, a3 = A[:, 0], A[:, 1], A[:, 2]
q1 = a1 / np.linalg.norm(a1)
r12, r13 = q1 @ a2, q1 @ a3
v2 = a2 - r12 * q1
q2 = v2 / np.linalg.norm(v2)
r23 = q2 @ a3
v3 = a3 - r13 * q1 - r23 * q2
q3 = v3 / np.linalg.norm(v3)
Q = np.column_stack([q1, q2, q3])
R = np.array([[np.linalg.norm(a1), r12, r13], [0, np.linalg.norm(v2), r23], [0, 0, np.linalg.norm(v3)]])
assert np.allclose(Q.T @ Q, np.eye(3)) and np.allclose(Q @ R, A)
assert np.allclose(v2, [0.5, -0.5, 1]) and np.allclose(v3, [-2 / 3, 2 / 3, 2 / 3])
assert np.allclose(R, [[2 ** .5, 2 ** -.5, 2 ** -.5], [0, 1.5 ** .5, 6 ** -.5], [0, 0, 2 / 3 ** .5]])
C0 = np.array([0.0, 1.0, 0.0])
U = 2.5
VIEW = {"az": np.radians(-35), "el": np.radians(20)}
CA = [ACC, SOFT, ROSE]


def proj(v):
    x, y, z = np.asarray(v, float)
    th, el = VIEW["az"], VIEW["el"]
    x1 = np.cos(th) * x - np.sin(th) * y
    y1 = np.sin(th) * x + np.cos(th) * y
    return C0 + U * np.array([x1, z * np.cos(el) + y1 * np.sin(el), 0.0])


def nf(x, d=2):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


def vec(v):
    return "(" + "; ".join(nf(c) for c in v) + ")"


def ra_mark(p, u, w, s=0.13):
    u, w = u / np.linalg.norm(u), w / np.linalg.norm(w)
    return VMobject().set_points_as_corners([proj(p + s * u), proj(p + s * u + s * w), proj(p + s * w)]) \
        .set_stroke(TXT, 2.5, 0.9)


class GramSchmidtSteps(Scene):
    def construct(self):
        Bt = Beats(self, "gram-schmidt-steps")
        self.add(background())
        spin = Mobject()
        SP = {"r": 0.06}
        spin.add_updater(lambda m, dt: VIEW.__setitem__("az", VIEW["az"] + SP["r"] * dt))
        self.add(spin)
        ttl = title("Gram–Schmidt từng bước", 48)

        def axes():
            g = VGroup()
            for e, t in zip(np.eye(3), "xyz"):
                g.add(Line(proj(-1.4 * e), proj(1.4 * e), color=TXT, stroke_width=2, stroke_opacity=0.4))
                g.add(Text(t, font=FONT, font_size=24, color=TXT).set_opacity(0.6).move_to(proj(1.58 * e)))
            return g
        ax = always_redraw(axes)

        # mỗi vectơ: hàm trả toạ độ 3D đầu mút
        tips = {"a1": lambda: a1, "a2": lambda: a2, "a3": lambda: a3}

        OP = {}

        def varrow(key, color, width=7):
            OP.setdefault(key, ValueTracker(1.0))
            return always_redraw(lambda: arrow(proj([0, 0, 0]), proj(tips[key]()), color, width)
                                 .set_opacity(OP[key].get_value()))

        def vlabel(key, txt, color, d=UR):
            return always_redraw(lambda: Text(txt, font=FONT, font_size=28, color=color)
                                 .next_to(proj(tips[key]()), d, 0.06))

        # ----- hook -----
        Bt.mark("hook")
        cap = caption("Làm sao cho ba vectơ vuông góc từng đôi?")
        A1, A2, A3 = varrow("a1", CA[0]), varrow("a2", CA[1]), varrow("a3", CA[2])
        L1, L2, L3 = vlabel("a1", "a₁", CA[0]), vlabel("a2", "a₂", CA[1], UL), vlabel("a3", "a₃", CA[2])
        self.play(FadeIn(ttl), FadeIn(cap), FadeIn(ax), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(m) for m in (A1, A2, A3)], lag_ratio=0.4),
                  FadeIn(VGroup(L1, L2, L3)), run_time=1.6)
        r0 = readout("a₁ = (1; 1; 0)    a₂ = (1; 0; 1)    a₃ = (0; 1; 1)", READ_Y, 28, TXT)
        self.play(FadeIn(r0), run_time=0.6)
        self.wait(4.5)

        # ----- bước 1 -----
        Bt.mark("step1")
        self.play(ReplacementTransform(cap, cap := caption("Bước 1: co a₁ về độ dài 1, được q₁")), run_time=0.6)
        s1 = ValueTracker(0.0)
        tips["q1"] = lambda: a1 * (1 - s1.get_value()) + q1 * s1.get_value()
        Q1 = varrow("q1", MINT, 8)
        LQ1 = vlabel("q1", "q₁", MINT, DR)
        r1 = readout(f"|a₁| = √2 ≈ {nf(R[0, 0])}", READ2_Y, 28, ACC)
        self.play(FadeIn(r1), run_time=0.6)
        self.add(Q1)
        self.play(s1.animate.set_value(1.0), OP["a1"].animate.set_value(0.35), FadeOut(L1), run_time=3.0)
        self.play(FadeIn(LQ1), run_time=0.5)
        r1b = readout(f"q₁ = a₁ / √2 = {vec(q1)}", READ2_Y - 0.6, 28, MINT)
        self.play(FadeIn(r1b), run_time=0.6)
        self.wait(5.0)

        # ----- bước 2 -----
        Bt.mark("step2")
        self.play(ReplacementTransform(cap, cap := caption("Bước 2: bỏ khỏi a₂ phần nằm dọc q₁")),
                  FadeOut(r1), FadeOut(r1b), run_time=0.6)
        foot2 = r12 * q1
        drop = DashedLine(proj(a2), proj(foot2), color=SOFT, stroke_width=2.5)
        drop.add_updater(lambda m: m.put_start_and_end_on(proj(a2), proj(foot2)))
        shadow = always_redraw(lambda: Line(proj([0, 0, 0]), proj(foot2), color=WARN, stroke_width=10,
                                            stroke_opacity=0.85))
        self.play(Create(drop), run_time=1.0)
        self.play(FadeIn(shadow), flash(proj(foot2), WARN), run_time=0.8)
        r2 = readout(f"a₂ · q₁ = {nf(r12)}: phần dọc q₁ là {nf(r12)}·q₁ = {vec(foot2)}", READ2_Y, 28, WARN)
        self.play(FadeIn(r2), run_time=0.6)
        self.wait(3.0)
        s2 = ValueTracker(0.0)
        tips["v2"] = lambda: a2 - s2.get_value() * foot2
        V2 = varrow("v2", SOFT, 8)
        beam = always_redraw(lambda: Line(proj(a2), proj(tips["v2"]()), color=WARN, stroke_width=6,
                                          stroke_opacity=0.8 * (1 - 0.6 * s2.get_value())))
        self.add(beam, V2)
        self.play(s2.animate.set_value(1.0), OP["a2"].animate.set_value(0.3), FadeOut(L2), run_time=4.0,
                  rate_func=linear)
        ra2 = always_redraw(lambda: ra_mark(np.zeros(3), q1, v2))
        self.play(FadeIn(ra2), FadeOut(drop), run_time=0.6)
        r2b = readout(f"phần dư v₂ = {vec(v2)} ⊥ q₁, dài {nf(R[1, 1])}", READ2_Y - 0.6, 28, SOFT)
        self.play(FadeIn(r2b), run_time=0.6)
        self.wait(3.0)
        s2n = ValueTracker(0.0)
        tips["q2"] = lambda: v2 * (1 - s2n.get_value()) + q2 * s2n.get_value()
        Q2 = varrow("q2", MINT, 8)
        LQ2 = vlabel("q2", "q₂", MINT, UL)
        self.remove(V2)
        self.add(Q2)
        self.play(s2n.animate.set_value(1.0), FadeOut(beam), FadeOut(shadow), run_time=2.5)
        self.play(FadeIn(LQ2), run_time=0.5)
        self.wait(3.5)

        # ----- bước 3 -----
        Bt.mark("step3")
        self.play(ReplacementTransform(cap, cap := caption("Bước 3: bỏ khỏi a₃ phần dọc q₁ và phần dọc q₂")),
                  FadeOut(r2), FadeOut(r2b), FadeOut(ra2), run_time=0.6)
        Lp = 0.85
        pl = always_redraw(lambda: Polygon(*[proj(u * q1 + v * q2) for u, v in ((-Lp, -Lp), (Lp, -Lp), (Lp, Lp),
                                                                                (-Lp, Lp))],
                                           stroke_width=1.5, stroke_color=MINT, stroke_opacity=0.5,
                                           fill_color=MINT, fill_opacity=0.12))
        self.play(FadeIn(pl), run_time=0.8)
        st = ValueTracker(0.0)
        p31, p32 = r13 * q1, r23 * q2
        tips["v3"] = lambda: a3 - min(st.get_value(), 1) * p31 - max(0.0, st.get_value() - 1) * p32
        V3 = varrow("v3", ROSE, 8)
        beam3 = always_redraw(lambda: Line(proj(a3), proj(tips["v3"]()), color=WARN, stroke_width=6,
                                           stroke_opacity=0.7))
        r3 = readout(f"a₃ · q₁ = {nf(r13)}", READ2_Y, 28, WARN)
        self.play(FadeIn(r3), run_time=0.6)
        self.add(beam3, V3)
        self.play(st.animate.set_value(1.0), OP["a3"].animate.set_value(0.3), FadeOut(L3), run_time=3.5,
                  rate_func=linear)
        self.wait(1.5)
        self.play(ReplacementTransform(r3, r3 := readout(f"a₃ · q₁ = {nf(r13)}      a₃ · q₂ = {nf(r23)}",
                                                          READ2_Y, 28, WARN)), run_time=0.6)
        self.play(st.animate.set_value(2.0), run_time=3.5, rate_func=linear)
        ra3a = always_redraw(lambda: ra_mark(np.zeros(3), q1, v3))
        ra3b = always_redraw(lambda: ra_mark(np.zeros(3), q2, v3))
        self.play(FadeIn(ra3a), FadeIn(ra3b), run_time=0.6)
        r3b = readout(f"phần dư v₃ = {vec(v3)} ⊥ mặt phẳng, dài {nf(R[2, 2])}", READ2_Y - 0.6, 28, ROSE)
        self.play(FadeIn(r3b), run_time=0.6)
        self.wait(3.5)
        s3n = ValueTracker(0.0)
        tips["q3"] = lambda: v3 * (1 - s3n.get_value()) + q3 * s3n.get_value()
        Q3 = varrow("q3", MINT, 8)
        LQ3 = vlabel("q3", "q₃", MINT, UL)
        self.remove(V3)
        self.add(Q3)
        self.play(s3n.animate.set_value(1.0), FadeOut(beam3), run_time=2.5)
        self.play(FadeIn(LQ3), run_time=0.5)
        self.wait(3.0)

        # ----- kiểm tra trực chuẩn -----
        Bt.mark("check")
        self.play(ReplacementTransform(cap, cap := caption("q₁, q₂, q₃ vuông góc từng đôi, mỗi vectơ dài 1")),
                  FadeOut(r3), FadeOut(r3b), FadeOut(ra3a), FadeOut(ra3b), FadeOut(pl),
                  FadeOut(VGroup(A1, A2, A3)), run_time=0.8)
        marks = always_redraw(lambda: VGroup(ra_mark(np.zeros(3), q1, q2), ra_mark(np.zeros(3), q1, q3),
                                             ra_mark(np.zeros(3), q2, q3)))
        self.play(FadeIn(marks), run_time=0.6)
        r4 = readout("q₁·q₂ = q₁·q₃ = q₂·q₃ = 0", READ2_Y, 30, MINT)
        self.play(FadeIn(r4), run_time=0.6)
        SP["r"] = 0.35
        self.wait(8.0)
        SP["r"] = 0.06

        # ----- A = QR -----
        Bt.mark("qr")
        self.play(ReplacementTransform(cap, cap := caption("Các số vừa trừ xếp thành R: A = QR")),
                  FadeOut(marks), FadeOut(r4), FadeOut(r0), run_time=0.6)
        cells = VGroup(*[Text(nf(R[i, j]), font=FONT, font_size=30,
                              color=(MINT if i == j else (WARN if j > i else TXT)))
                         for i in range(3) for j in range(3)]).arrange_in_grid(3, 3, buff=(0.55, 0.22))
        br = VGroup(Text("[", font=FONT, font_size=90, color=TXT).stretch_to_fit_height(cells.height + 0.3)
                    .next_to(cells, LEFT, 0.15),
                    Text("]", font=FONT, font_size=90, color=TXT).stretch_to_fit_height(cells.height + 0.3)
                    .next_to(cells, RIGHT, 0.15))
        rl = Text("R =", font=FONT, font_size=32, color=TXT)
        rg = VGroup(cells, br)
        rl.next_to(br[0], LEFT, 0.2)
        rg = VGroup(rl, cells, br).move_to([0, -2.45, 0])
        rows = [cells[0:3], cells[3:6]]
        self.play(FadeIn(rg), run_time=0.8)
        n1 = VGroup(readout("đường chéo: độ dài các phần dư", -3.55, 26, MINT),
                    readout("phía trên đường chéo: các hệ số chiếu qᵢ · aⱼ", -4.05, 26, WARN))
        self.play(FadeIn(n1), run_time=0.6)
        self.play(Indicate(VGroup(cells[0], cells[4], cells[8]), color=MINT), run_time=1.2)
        self.play(Indicate(VGroup(cells[1], cells[2], cells[5]), color=WARN), run_time=1.2)
        self.wait(6.0)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        f1 = Text("vⱼ = aⱼ − Σ (qᵢ · aⱼ) qᵢ   (i < j)", font=FONT, font_size=32, color=TXT)
        f2 = Text("qⱼ = vⱼ / |vⱼ|", font=FONT, font_size=32, color=MINT)
        f3 = Text("A = QR, Q trực chuẩn, R tam giác trên", font=FONT, font_size=30, color=TXT)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.45), 7.6).move_to([0, -3.1, 0])
        box = SurroundingRectangle(card, buff=0.4, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.94)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeOut(rg), FadeOut(n1), FadeIn(box),
                  run_time=0.8)
        self.play(LaggedStart(*[FadeIn(f) for f in card], lag_ratio=0.6), run_time=2.4)
        self.wait(7.0)

        # ================= PHẦN MỞ RỘNG (≥ 3 phút) =================
        def seg(p_, q_, color, width=6):
            return always_redraw(lambda: arrow(proj(p_), proj(q_), color, width, 0.16))

        # ----- dựng lại a₃ từ cột của R -----
        Bt.mark("rebuild")
        self.play(ReplacementTransform(cap, cap := caption("Đọc ngược cột 3 của R: a₃ = 0,71·q₁ + 0,41·q₂ + 1,15·q₃")),
                  FadeOut(box), FadeOut(card), run_time=0.8)
        c1, c2, c3 = R[0, 2] * q1, R[0, 2] * q1 + R[1, 2] * q2, a3
        assert np.allclose(c3, R[0, 2] * q1 + R[1, 2] * q2 + R[2, 2] * q3)
        k1 = seg(np.zeros(3), c1, ACC)
        k2 = seg(c1, c2, SOFT)
        k3 = seg(c2, c3, ROSE)
        rr1 = readout(f"bước 1:  {nf(R[0, 2])}·q₁ = {vec(c1)}", READ_Y, 26, ACC)
        self.play(FadeIn(k1), FadeIn(rr1), run_time=1.0)
        self.wait(2.0)
        rr2 = readout(f"+ {nf(R[1, 2])}·q₂  →  {vec(c2)}   (vẫn trong mặt phẳng q₁, q₂)", READ2_Y, 26, SOFT)
        self.play(FadeIn(k2), FadeIn(rr2), run_time=1.0)
        self.wait(2.0)
        rr3 = readout(f"+ {nf(R[2, 2])}·q₃  →  {vec(c3)} = a₃  ✓", READ2_Y - 0.6, 26, ROSE)
        self.play(FadeIn(k3), FadeIn(rr3), run_time=1.0)
        tips["a3b"] = lambda: a3
        A3b = varrow("a3b", TXT, 4)
        self.play(FadeIn(A3b), run_time=0.6)
        rr4 = readout("R tam giác trên vì aⱼ chỉ dùng q₁ … qⱼ", READ2_Y - 1.2, 26, MINT)
        self.play(FadeIn(rr4), run_time=0.4)
        self.wait(3.0)
        for m in (k1, k2, k3, A3b):
            m.clear_updaters()
        self.play(FadeOut(VGroup(k1, k2, k3, A3b, rr1, rr2, rr3, rr4)), run_time=0.6)

        # ----- vectơ phụ thuộc -----
        Bt.mark("dependent")
        d3 = a1 + a2
        self.play(ReplacementTransform(cap, cap := caption("Nếu a₃ = a₁ + a₂ = (2; 1; 1) thì sao?")),
                  FadeOut(Q3), FadeOut(LQ3), run_time=0.6)
        pl2 = always_redraw(lambda: Polygon(*[proj(u * q1 + v * q2) for u, v in ((-1.6, -1.1), (1.6, -1.1), (1.6, 1.1),
                                                                                 (-1.6, 1.1))],
                                            stroke_width=1.5, stroke_color=MINT, stroke_opacity=0.5,
                                            fill_color=MINT, fill_opacity=0.12))
        sd = ValueTracker(0.0)
        e1_, e2_ = q1 @ d3, q2 @ d3
        assert np.allclose(d3 - e1_ * q1 - e2_ * q2, 0)
        tips["d3"] = lambda: d3 - min(sd.get_value(), 1) * e1_ * q1 - max(0.0, sd.get_value() - 1) * e2_ * q2
        D3 = varrow("d3", ROSE, 8)
        self.play(FadeIn(pl2), FadeIn(D3), run_time=0.8)
        rd1 = readout(f"a₃ · q₁ = {nf(e1_)},   a₃ · q₂ = {nf(e2_)}", READ_Y, 27, WARN)
        self.play(FadeIn(rd1), run_time=0.4)
        self.play(sd.animate.set_value(2.0), run_time=5.0, rate_func=linear)
        rd2 = readout("phần dư v₃ = 0: a₃ đã nằm sẵn trong mặt phẳng của q₁, q₂", READ2_Y, 26, ROSE)
        self.play(FadeIn(rd2), flash(proj([0, 0, 0]), ROSE), run_time=0.8)
        self.wait(2.0)
        rd3 = readout("không chia được cho |v₃| = 0  ⇒  các cột phụ thuộc, hạng A = 2", READ2_Y - 0.6, 26, TXT)
        rd4 = readout("R có số 0 trên đường chéo: Gram–Schmidt phát hiện cột thừa", READ2_Y - 1.2, 26, MINT)
        self.play(FadeIn(rd3), run_time=0.4)
        self.wait(2.0)
        self.play(FadeIn(rd4), run_time=0.4)
        self.wait(3.0)
        D3.clear_updaters()
        self.play(FadeOut(VGroup(D3, rd1, rd2, rd3, rd4)), run_time=0.6)

        # ----- bình phương tối thiểu bằng QR -----
        Bt.mark("lstsq")
        bb = np.array([0.5, 1.0, 1.5])
        A2c = A[:, :2]
        xs = np.linalg.lstsq(A2c, bb, rcond=None)[0]
        pp = A2c @ xs
        assert np.allclose(xs, [1 / 3, 5 / 6]) and np.allclose(bb - pp, v3)
        self.play(ReplacementTransform(cap, cap := caption("Giải Ax ≈ b bằng QR: A = [a₁ a₂], b = (0,5; 1; 1,5)")),
                  run_time=0.6)
        tips["bb"] = lambda: bb
        tips["pp"] = lambda: pp
        BB = varrow("bb", ACC, 7)
        LB = vlabel("bb", "b", ACC, UR)
        self.play(FadeIn(BB), FadeIn(LB), run_time=0.8)
        qb1, qb2 = q1 @ bb, q2 @ bb
        rl1 = readout(f"Qᵀb:  q₁·b = {nf(qb1)},   q₂·b = {nf(qb2)}", READ_Y, 26, TXT)
        self.play(FadeIn(rl1), run_time=0.4)
        self.wait(2.0)
        PPa = varrow("pp", MINT, 7)
        dropb = always_redraw(lambda: DashedLine(proj(bb), proj(pp), color=ROSE, stroke_width=3))
        self.play(FadeIn(PPa), Create(dropb), run_time=1.2)
        rl2 = readout(f"hình chiếu p = (q₁·b) q₁ + (q₂·b) q₂ = {vec(pp)}", READ2_Y, 25, MINT)
        self.play(FadeIn(rl2), run_time=0.4)
        self.wait(2.5)
        rl3 = readout(f"Rx = Qᵀb:  {nf(R[1, 1])}·x₂ = {nf(qb2)} ⇒ x₂ = 5/6;   {nf(R[0, 0])}·x₁ + {nf(R[0, 1])}·x₂ = {nf(qb1)} ⇒ x₁ = 1/3",
                      READ2_Y - 0.6, 21, ACC)
        self.play(FadeIn(rl3), run_time=0.4)
        self.wait(3.0)
        rl4 = readout(f"phần dư b − p = {vec(bb - pp)} = v₃: vuông góc mặt phẳng", READ2_Y - 1.2, 25, ROSE)
        self.play(FadeIn(rl4), run_time=0.4)
        SP["r"] = 0.3
        self.wait(4.0)
        SP["r"] = 0.06
        for m in (BB, LB, PPa, dropb, pl2):
            m.clear_updaters()
        self.play(FadeOut(VGroup(BB, LB, PPa, dropb, pl2, rl1, rl2, rl3, rl4)), run_time=0.6)

        # ----- Gram–Schmidt cho hàm: đa thức Legendre -----
        Bt.mark("legendre")
        old3 = Group(*[m for m in self.mobjects if not isinstance(m, ImageMobject) and m is not ttl and m is not cap and m is not spin])
        for m in old3:
            m.clear_updaters()
        self.play(ReplacementTransform(cap, cap := caption("Cùng thuật toán cho hàm: 1, x, x², x³ trên [−1; 1]")),
                  FadeOut(old3), run_time=0.8)
        GC, GU, GV = np.array([0.0, 2.0, 0.0]), 3.4, 2.4

        def G(x_, y_):
            return GC + np.array([GU * x_, GV * y_, 0.0])
        gax = VGroup(Line(G(-1.1, 0), G(1.1, 0), color=TXT, stroke_width=1.5, stroke_opacity=0.4),
                     Line(G(0, -1.1), G(0, 1.2), color=TXT, stroke_width=1.5, stroke_opacity=0.4))
        for v in (-1, 1):
            gax.add(Text(str(v).replace("-", "−"), font=FONT, font_size=19, color=TXT).set_opacity(0.5)
                    .next_to(G(v, 0), DOWN, 0.08))
            gax.add(Text(str(v).replace("-", "−"), font=FONT, font_size=19, color=TXT).set_opacity(0.5)
                    .next_to(G(0, v), LEFT, 0.08))
        self.play(FadeIn(gax), run_time=0.5)
        r_l0 = readout("tích vô hướng của hai hàm:  ⟨f, g⟩ = ∫ f(x) g(x) dx  từ −1 tới 1", READ_Y, 25, TXT)
        self.play(FadeIn(r_l0), run_time=0.4)
        xs_ = np.linspace(-1, 1, 81)

        def curve(fn, col, w=4):
            return VMobject(stroke_color=col, stroke_width=w).set_points_smoothly([G(x_, fn(x_)) for x_ in xs_])
        c0 = curve(lambda x_: 1.0, ACC)
        c1 = curve(lambda x_: x_, SOFT)
        l0 = Text("p₀ = 1", font=FONT, font_size=23, color=ACC).move_to(G(-0.75, 1.12))
        l1 = Text("p₁ = x", font=FONT, font_size=23, color=SOFT).move_to(G(0.78, 0.6))
        self.play(Create(c0), FadeIn(l0), run_time=1.0)
        self.play(Create(c1), FadeIn(l1), run_time=1.0)
        r_l1 = readout("⟨x, 1⟩ = ∫ x dx = 0: x đã vuông góc với 1, giữ nguyên", READ2_Y, 25, SOFT)
        self.play(FadeIn(r_l1), run_time=0.4)
        self.wait(2.0)
        sh = ValueTracker(0.0)
        c2 = always_redraw(lambda: curve(lambda x_: x_ ** 2 - sh.get_value() / 3, ROSE, 5))

        def area():
            s_ = sh.get_value() / 3
            g = VGroup()
            for lo, hi in ((-1, -np.sqrt(s_)), (-np.sqrt(s_), np.sqrt(s_)), (np.sqrt(s_), 1)):
                if hi - lo < 1e-3:
                    continue
                xx = np.linspace(lo, hi, 30)
                pts = [G(x_, 0) for x_ in (lo, hi)][::-1] + [G(x_, x_ ** 2 - s_) for x_ in xx]
                mid = (lo + hi) / 2
                col = MINT if mid ** 2 - s_ >= 0 else WARN
                g.add(Polygon(*pts, stroke_width=0, fill_color=col, fill_opacity=0.25))
            return g
        ar = always_redraw(area)
        self.play(FadeIn(c2), FadeIn(ar), run_time=0.8)
        r_l2 = readout("⟨x², 1⟩ = 2/3,  ⟨1, 1⟩ = 2  ⇒  trừ (2/3)/2 · 1 = 1/3;   ⟨x², x⟩ = 0", READ2_Y - 0.6, 24, ROSE)
        self.play(FadeIn(r_l2), run_time=0.4)
        self.play(sh.animate.set_value(1.0), run_time=3.0, rate_func=smooth)
        r_l3 = readout("p₂ = x² − 1/3: diện tích xanh và đỏ bù nhau, ∫ p₂·1 dx = 0", READ2_Y - 1.2, 24, MINT)
        self.play(FadeIn(r_l3), run_time=0.4)
        self.wait(3.0)
        c2.clear_updaters()
        ar.clear_updaters()
        self.play(FadeOut(ar), run_time=0.4)
        s3 = ValueTracker(0.0)
        c3c = always_redraw(lambda: curve(lambda x_: x_ ** 3 - s3.get_value() * 0.6 * x_, MINT, 5))
        self.play(FadeIn(c3c), FadeOut(r_l1), FadeOut(r_l2), FadeOut(r_l3), run_time=0.6)
        r_l4 = readout("⟨x³, x⟩ = 2/5,  ⟨x, x⟩ = 2/3  ⇒  trừ (3/5)·x:   p₃ = x³ − 3x/5", READ2_Y, 24, MINT)
        self.play(FadeIn(r_l4), run_time=0.4)
        self.play(s3.animate.set_value(1.0), run_time=3.0, rate_func=smooth)
        r_l5 = readout("đây là các đa thức Legendre (sai khác hằng số): cơ sở trực giao của hàm", READ2_Y - 0.6, 23, ACC)
        self.play(FadeIn(r_l5), run_time=0.4)
        self.wait(3.5)
        c3c.clear_updaters()
        self.play(FadeOut(VGroup(gax, c0, c1, c2, c3c, l0, l1, r_l0, r_l4, r_l5)), run_time=0.6)

        # ----- xấp xỉ |x| bằng chiếu lên p₀, p₂ -----
        Bt.mark("approx")
        self.play(ReplacementTransform(cap, cap := caption("Dùng cơ sở trực giao: xấp xỉ |x| tốt nhất bằng bậc 2")),
                  FadeIn(gax), run_time=0.6)
        fa = curve(lambda x_: abs(x_), WARN, 5)
        self.play(Create(fa), run_time=0.8)
        wa = ValueTracker(0.0)
        wb = ValueTracker(0.0)
        apx = always_redraw(lambda: curve(lambda x_: 0.5 * wa.get_value() + (15 / 16) * wb.get_value() * (x_ ** 2 - 1 / 3),
                                          MINT, 4))
        self.add(apx)
        ra1 = readout("hệ số = ⟨f, pₖ⟩ / ⟨pₖ, pₖ⟩:   ⟨|x|, 1⟩ / ⟨1, 1⟩ = 1/2", READ_Y, 24, ACC)
        self.play(FadeIn(ra1), wa.animate.set_value(1.0), run_time=1.5)
        self.wait(1.5)
        ra2 = readout("⟨|x|, x⟩ = 0, ⟨|x|, x³ − 3x/5⟩ = 0: |x| chẵn, bỏ p₁, p₃", READ2_Y, 24, SOFT)
        self.play(FadeIn(ra2), run_time=0.4)
        self.wait(1.5)
        ra3 = readout("⟨|x|, p₂⟩ = 1/6,  ⟨p₂, p₂⟩ = 8/45  ⇒  hệ số 15/16", READ2_Y - 0.6, 24, ROSE)
        self.play(FadeIn(ra3), wb.animate.set_value(1.0), run_time=2.0)
        ra4 = readout("|x| ≈ 1/2 + (15/16)(x² − 1/3) = (15x² + 3)/16", READ2_Y - 1.2, 25, MINT)
        self.play(FadeIn(ra4), run_time=0.4)
        self.wait(3.0)
        apx.clear_updaters()
        self.play(FadeOut(VGroup(gax, fa, apx, ra1, ra2, ra3, ra4)), run_time=0.6)

        # ----- câu đố -----
        Bt.mark("puzzle")
        q = fit(Text("Trong mặt phẳng: a₁ = (3; 4), a₂ = (1; 0).\nq₁, q₂ là gì? Ma trận R bằng bao nhiêu?",
                     font=FONT, font_size=30, color=TXT, line_spacing=1.25), 8.2).move_to([0, -3.0, 0])
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        self.wait(14.0)
        Bt.save()
