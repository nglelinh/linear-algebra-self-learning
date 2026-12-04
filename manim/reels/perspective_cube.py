"""Reel perspective-cube (Chương 12, bài 12-03): camera lỗ kim nhìn khối lập phương.
Camera tại gốc, nhìn theo +z; màn ảnh z = f = 2. Khối hộp: mặt trước (±1, ±1, 4), mặt sau (±1, ±1, 6).
Ảnh: mặt trước (±1/2, ±1/2), mặt sau (±1/3, ±1/3). Bốn cạnh song song trục z tụ về điểm tụ (0; 0).
Ví dụ pixel: f = 800, tâm (640; 360), P = (0,5; −0,2; 4) → (740; 320); z = 8 → (690; 340).
Render: manim -qh --fps 30 --disable_caching perspective_cube.py PerspectiveCube"""
from la_theme import *

F = 2.0
ZF, ZB = 4.0, 6.0
assert abs(F * 1 / ZF - 0.5) < 1e-12 and abs(F * 1 / ZB - 1 / 3) < 1e-12

# Hình bên: trục z nằm ngang, trục x thẳng đứng (cắt qua y = 0)
SZ0 = np.array([-3.3, 2.6, 0.0])
SU = 0.95


def S(z, x):
    return SZ0 + SU * np.array([z, x, 0.0])


# Khung ảnh (nhìn thẳng vào màn ảnh) ở bên dưới
IC = np.array([0.0, -0.9, 0.0])
IU = 2.5


def I(xp, yp):
    return IC + IU * np.array([xp, yp, 0.0])


def nf(x, d=2):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


class PerspectiveCube(Scene):
    def construct(self):
        Bt = Beats(self, "perspective-cube")
        self.add(background())
        ttl = title("Camera lỗ kim nhìn khối lập phương", 46)

        # ----- hook: hình bên -----
        Bt.mark("hook")
        cap = caption("Tia sáng từ vật đi qua lỗ kim của camera")
        self.play(FadeIn(ttl), FadeIn(cap), run_time=1.0)
        zax = arrow(S(-0.3, 0), S(8.0, 0), SOFT, 2, 0.12)
        zlab = Text("z", font=FONT, font_size=24, color=SOFT).next_to(S(8.6, 0), RIGHT, 0.08)
        cam = glow_dot(S(0, 0), ROSE)
        camlab = Text("lỗ kim", font=FONT, font_size=22, color=ROSE).next_to(S(0, 0), DL, 0.08)
        self.play(Create(zax), FadeIn(zlab), FadeIn(cam), FadeIn(camlab), run_time=1.0)
        # vật: đoạn thẳng đứng từ x = 0,6 đến 1,6 tại z = 6
        obj = Line(S(6, 0.6), S(6, 1.6), color=ACC, stroke_width=6)
        objtip = Polygon(S(6, 1.6), S(6, 1.6) + DOWN * 0.3 + LEFT * 0.12, S(6, 1.6) + DOWN * 0.3 + RIGHT * 0.12,
                         color=ACC, fill_color=ACC, fill_opacity=1, stroke_width=0)
        rays = VGroup(Line(S(6, 1.6), S(-1.2, -1.6 * 1.2 / 6), color=ACC, stroke_width=1.5, stroke_opacity=0.6),
                      Line(S(6, 0.6), S(-1.2, -0.6 * 1.2 / 6), color=ACC, stroke_width=1.5, stroke_opacity=0.6))
        rays = VGroup(Line(S(6, 1.6), S(0, 0), color=ACC, stroke_width=1.5, stroke_opacity=0.6),
                      Line(S(6, 0.6), S(0, 0), color=ACC, stroke_width=1.5, stroke_opacity=0.6))
        self.play(Create(obj), FadeIn(objtip), run_time=0.8)
        self.play(Create(rays), run_time=1.2)
        r0 = readout("qua lỗ kim, ảnh thật bị lộn ngược; ta đặt màn ảnh ảo phía trước lỗ kim", -4.6, 25, TXT)
        self.play(FadeIn(r0), run_time=0.8)
        self.wait(4.0)

        # màn ảnh ảo phía trước: z = f = 2
        Bt.mark("screen")
        self.play(ReplacementTransform(cap, cap := caption("Màn ảnh ảo đặt trước lỗ kim, tại z = f = 2")),
                  FadeOut(r0), run_time=0.6)
        plane = Line(S(F, -1.3), S(F, 2.6), color=MINT, stroke_width=3)
        plab = Text("màn ảnh z = f", font=FONT, font_size=22, color=MINT).next_to(S(F, 2.6), UP, 0.08)
        hit_top = S(F, 1.6 * F / 6)
        hit_bot = S(F, 0.6 * F / 6)
        img_front = Line(hit_bot, hit_top, color=ACC, stroke_width=6)
        self.play(Create(plane), FadeIn(plab), run_time=1.0)
        self.play(Create(img_front), run_time=0.8)
        r1 = readout("tam giác đồng dạng:  x′ = f·x / z,    y′ = f·y / z", -4.6, 30, MINT)
        self.play(FadeIn(r1), run_time=0.6)
        self.wait(4.5)

        # ----- khối hộp -----
        Bt.mark("cube")
        self.play(ReplacementTransform(cap, cap := caption("Khối hộp: mặt trước z = 4, mặt sau z = 6 (x = ±1)")),
                  FadeOut(obj), FadeOut(objtip), FadeOut(rays), FadeOut(img_front), run_time=0.6)
        dz = ValueTracker(0.0)   # dịch khối ra xa
        box = always_redraw(lambda: VGroup(
            Line(S(ZF + dz.get_value(), -1), S(ZF + dz.get_value(), 1), color=ACC, stroke_width=5),
            Line(S(ZB + dz.get_value(), -1), S(ZB + dz.get_value(), 1), color=ACC, stroke_width=5),
            Line(S(ZF + dz.get_value(), 1), S(ZB + dz.get_value(), 1), color=ACC, stroke_width=5),
            Line(S(ZF + dz.get_value(), -1), S(ZB + dz.get_value(), -1), color=ACC, stroke_width=5)))

        def side_rays():
            g = VGroup()
            d = dz.get_value()
            for z, x in [(ZF + d, 1), (ZF + d, -1), (ZB + d, 1), (ZB + d, -1)]:
                g.add(DashedLine(S(z, x), S(0, 0) + (S(0, 0) - S(z, x)) * 0.0, color=SOFT, stroke_width=1.2,
                                 dash_length=0.08, stroke_opacity=0.5))
            return g
        sray = always_redraw(lambda: VGroup(*[
            DashedLine(S(z + dz.get_value(), x), S(0, 0), color=SOFT, stroke_width=1.2, dash_length=0.08,
                       stroke_opacity=0.55) for z, x in [(ZF, 1), (ZF, -1), (ZB, 1), (ZB, -1)]]))

        def side_img():
            d = dz.get_value()
            g = VGroup()
            for z, col in [(ZF + d, MINT), (ZB + d, ROSE)]:
                h = F * 1.0 / z
                g.add(Line(S(F, -h), S(F, h), color=col, stroke_width=6))
            return g
        simg = always_redraw(side_img)
        fl = Text("mặt trước", font=FONT, font_size=20, color=MINT)
        bl = Text("mặt sau", font=FONT, font_size=20, color=ROSE)
        fl.add_updater(lambda m: m.next_to(S(ZF + dz.get_value(), 1), UL, 0.05).shift(LEFT * 0.1))
        bl.add_updater(lambda m: m.next_to(S(ZB + dz.get_value(), 1), UP, 0.12).shift(LEFT * 0.45))
        self.play(FadeIn(box), run_time=0.8)
        self.play(Create(sray), FadeIn(fl), FadeIn(bl), run_time=1.2)
        self.play(FadeIn(simg), run_time=0.8)
        r2 = readout("mặt trước: x′ = 2·1/4 = 1/2;    mặt sau: x′ = 2·1/6 = 1/3   (nhỏ hơn)", -4.6, 26, TXT)
        self.play(FadeOut(r1), FadeIn(r2), run_time=0.5)
        self.wait(4.0)

        # ----- ảnh trên màn ảnh -----
        Bt.mark("image")
        self.play(ReplacementTransform(cap, cap := caption("Nhìn thẳng vào màn ảnh: hai hình vuông, mặt sau nhỏ hơn")),
                  run_time=0.6)
        frame = Rectangle(width=IU * 1.5, height=IU * 1.5, color=SOFT, stroke_width=1.5, stroke_opacity=0.5).move_to(IC)
        iax = VGroup(Line(I(-0.75, 0), I(0.75, 0), color=SOFT, stroke_width=1, stroke_opacity=0.3),
                     Line(I(0, -0.75), I(0, 0.75), color=SOFT, stroke_width=1, stroke_opacity=0.3))

        def sq_front():
            h = F / (ZF + dz.get_value())
            return Polygon(*[I(a * h, b * h) for a, b in [(-1, -1), (1, -1), (1, 1), (-1, 1)]], color=MINT,
                           stroke_width=4)
        def sq_back():
            h = F / (ZB + dz.get_value())
            return Polygon(*[I(a * h, b * h) for a, b in [(-1, -1), (1, -1), (1, 1), (-1, 1)]], color=ROSE,
                           stroke_width=4)
        def edges():
            hf, hb = F / (ZF + dz.get_value()), F / (ZB + dz.get_value())
            return VGroup(*[Line(I(a * hf, b * hf), I(a * hb, b * hb), color=ACC, stroke_width=3)
                            for a, b in [(-1, -1), (1, -1), (1, 1), (-1, 1)]])
        qf = always_redraw(sq_front)
        qb = always_redraw(sq_back)
        qe = always_redraw(edges)
        self.play(Create(frame), FadeIn(iax), run_time=0.8)
        self.play(Create(qf), Create(qb), run_time=1.2)
        self.play(Create(qe), run_time=1.0)
        r3 = readout("mặt trước (±1/2; ±1/2),   mặt sau (±1/3; ±1/3)", -5.4, 26, TXT)
        self.play(FadeOut(r2), FadeIn(r3), run_time=0.5)
        self.wait(4.0)

        # ----- điểm tụ -----
        Bt.mark("vanish")
        self.play(ReplacementTransform(cap, cap := caption("Kéo dài bốn cạnh nối hai mặt: chúng gặp nhau tại điểm tụ")),
                  run_time=0.6)
        ext = VGroup(*[DashedLine(I(a * 0.5, b * 0.5), I(0, 0), color=ACC, stroke_width=2, dash_length=0.06,
                                  stroke_opacity=0.7) for a, b in [(-1, -1), (1, -1), (1, 1), (-1, 1)]])
        vp = glow_dot(I(0, 0), TXT, radius=0.03)
        vpl = Text("điểm tụ", font=FONT, font_size=20, color=TXT).next_to(I(0, 0), DR, 0.06)
        self.play(Create(ext), run_time=1.5)
        self.play(FadeIn(vp), FadeIn(vpl), flash(I(0, 0), TXT), run_time=0.9)
        r4 = readout("các đường song song trục z có điểm tụ (f·0/1; f·0/1) = (0; 0)", -5.4, 26, TXT)
        self.play(FadeOut(r3), FadeIn(r4), run_time=0.5)
        self.wait(4.5)

        # ----- dời ra xa -----
        Bt.mark("farther")
        self.play(ReplacementTransform(cap, cap := caption("Dời khối hộp ra xa: ảnh nhỏ dần và co về điểm tụ")),
                  FadeOut(r4), run_time=0.6)
        zlive = live_text(lambda: f"mặt trước z = {nf(ZF + dz.get_value(), 1)}:   nửa cạnh ảnh = f/z = {nf(F / (ZF + dz.get_value()))}",
                          -5.4, 26, MINT)
        self.play(FadeIn(zlive), run_time=0.5)
        self.play(dz.animate.set_value(1.6), run_time=6.0, rate_func=smooth)
        self.wait(1.5)
        self.play(dz.animate.set_value(0.0), run_time=3.0, rate_func=smooth)
        self.wait(1.5)

        # ----- pixel -----
        Bt.mark("pixel")
        self.play(ReplacementTransform(cap, cap := caption("Đổi sang pixel: nhân tiêu cự, cộng tâm ảnh")),
                  FadeOut(zlive), run_time=0.6)
        p1 = readout("f = 800 pixel, tâm ảnh (640; 360)", -4.2, 28, TXT)
        p2 = readout("P = (0,5; −0,2; 4):  u = 800·0,5/4 + 640 = 740,   v = 800·(−0,2)/4 + 360 = 320", -4.9, 23, MINT)
        p3 = readout("z = 8:  (u; v) = (690; 340), gần tâm ảnh hơn", -5.6, 25, ACC)
        self.play(FadeIn(p1), run_time=0.5)
        self.wait(2.0)
        self.play(FadeIn(p2), run_time=0.5)
        self.wait(3.0)
        self.play(FadeIn(p3), run_time=0.5)
        self.wait(3.0)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        f1 = Text("(x′; y′) = (f·x/z; f·y/z):  chia cho z là bước phi tuyến duy nhất", font=FONT, font_size=27, color=TXT)
        f2 = Text("toạ độ thuần nhất:  (X; Y; W) = (f·x; f·y; z),  rồi chia cho W", font=FONT, font_size=27, color=MINT)
        f3 = Text("đường song song hướng d → điểm tụ (f·dₓ/d_z; f·d_y/d_z)", font=FONT, font_size=27, color=TXT)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.4), 7.6).move_to([0, -5.0, 0])
        boxc = SurroundingRectangle(card, buff=0.35, corner_radius=0.2, color=SOFT, stroke_width=2,
                                    fill_color="#0b1330", fill_opacity=0.95)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeOut(p1), FadeOut(p2), FadeOut(p3),
                  FadeIn(boxc), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(f) for f in card], lag_ratio=0.6), run_time=2.4)
        self.wait(8.0)

        # ----- câu đố -----
        Bt.mark("puzzle")
        q = fit(Text("Câu hỏi: cùng camera f = 2, điểm P = (1; 1; 5).\nẢnh của P trên màn ảnh ở đâu? Nếu dời P ra z = 10 thì sao?",
                     font=FONT, font_size=28, color=TXT, line_spacing=1.25), 8.2).move_to([0, -5.0, 0])
        self.play(FadeOut(boxc), FadeOut(card), ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        self.wait(15.0)
        Bt.save()
