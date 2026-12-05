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
        # ================= PHẦN MỞ RỘNG (≥ 3 phút) =================
        IC2 = np.array([0.0, 2.0, 0.0])
        IU2 = 3.0

        def J(xp, yp):
            return IC2 + IU2 * np.array([xp, yp, 0.0])

        def frame2():
            return Rectangle(width=IU2 * 2.6, height=IU2 * 2.6, color=SOFT, stroke_width=2,
                             stroke_opacity=0.6).move_to(IC2)

        def pj(p_, f_=F):
            return J(f_ * p_[0] / p_[2], f_ * p_[1] / p_[2])

        def clipJ(a, b):
            lo, hi = IC2 - IU2 * 1.3, IC2 + IU2 * 1.3
            d = b - a
            t0, t1 = 0.0, 1.0
            for k in range(2):
                if abs(d[k]) < 1e-12:
                    if a[k] < lo[k] or a[k] > hi[k]:
                        return None
                    continue
                u1, u2 = (lo[k] - a[k]) / d[k], (hi[k] - a[k]) / d[k]
                t0, t1 = max(t0, min(u1, u2)), min(t1, max(u1, u2))
            if t1 - t0 < 1e-9:
                return None
            return a + t0 * d, a + t1 * d

        CUBE = np.array([[x_, y_, z_] for x_ in (-1, 1) for y_ in (-1, 1) for z_ in (-1, 1)], float)
        EDGES = [(i, j) for i in range(8) for j in range(i + 1, 8) if np.sum(np.abs(CUBE[i] - CUBE[j])) == 2]

        def cube_lines(R, center, f_=F, col_front=ACC, col_back=SOFT):
            pts = (R @ CUBE.T).T + center
            g = VGroup()
            for i, j in EDGES:
                a, b = pj(pts[i], f_), pj(pts[j], f_)
                cl = clipJ(a, b)
                if cl is None:
                    continue
                zc = (pts[i][2] + pts[j][2]) / 2
                col = col_front if zc < center[2] else col_back
                g.add(Line(cl[0], cl[1], color=col, stroke_width=3.5))
            return g

        def Ry(a):
            c_, s_ = np.cos(a), np.sin(a)
            return np.array([[c_, 0, s_], [0, 1, 0], [-s_, 0, c_]])

        def Rx(a):
            c_, s_ = np.cos(a), np.sin(a)
            return np.array([[1, 0, 0], [0, c_, -s_], [0, s_, c_]])

        # ----- xoay khối lập phương -----
        Bt.mark("orbit")
        old_all = Group(*[m for m in self.mobjects if not isinstance(m, ImageMobject) and m is not ttl and m is not cap])
        self.play(ReplacementTransform(cap, cap := caption("Xoay khối lập phương trước camera: ảnh thay đổi theo phép chiếu")),
                  FadeOut(old_all), run_time=0.8)
        fr = frame2()
        self.play(Create(fr), run_time=0.6)
        ang = ValueTracker(0.0)
        cen = np.array([0.0, 0.0, 5.0])
        cb = always_redraw(lambda: cube_lines(Rx(0.35) @ Ry(ang.get_value()), cen))
        self.play(FadeIn(cb), run_time=0.6)
        r_o1 = readout("khối lập phương cạnh 2, tâm (0; 0; 5), xoay quanh trục dọc", -2.6, 24, TXT)
        self.play(FadeIn(r_o1), run_time=0.4)
        self.play(ang.animate.set_value(PI / 2), run_time=6.0, rate_func=linear)
        r_o2 = readout("mỗi đỉnh (x; y; z) → (2x/z; 2y/z): cạnh gần (vàng) to hơn cạnh xa (xanh)", -3.3, 23, ACC)
        self.play(FadeIn(r_o2), run_time=0.4)
        self.play(ang.animate.set_value(PI), run_time=6.0, rate_func=linear)
        r_o3 = readout("ảnh của các cạnh song song không còn song song: chúng hội tụ", -4.0, 24, MINT)
        self.play(FadeIn(r_o3), run_time=0.4)
        self.wait(2.5)
        cb.clear_updaters()
        self.play(FadeOut(cb), FadeOut(r_o1), FadeOut(r_o2), FadeOut(r_o3), run_time=0.5)

        # ----- dolly zoom -----
        Bt.mark("dolly")
        self.play(ReplacementTransform(cap, cap := caption("Dolly zoom: lùi camera đồng thời tăng f, mặt trước giữ nguyên cỡ")),
                  run_time=0.6)
        dd = ValueTracker(0.0)

        def dolly():
            d = dd.get_value()
            f_ = F * (4 + d) / 4
            return cube_lines(np.eye(3), np.array([0.0, 0.0, 5.0 + d]), f_)
        cbd = always_redraw(dolly)
        def dl_txt():
            d = dd.get_value()
            f_ = F * (4 + d) / 4
            return f"lùi {nf(d, 1)}:  f = {nf(f_, 2)},  nửa cạnh ảnh: trước 0,5, sau {nf(f_ / (6 + d), 2)}"
        live = live_text(dl_txt, -2.6, 25, TXT)
        self.play(FadeIn(cbd), FadeIn(live), run_time=0.6)
        self.play(dd.animate.set_value(12.0), run_time=6.0, rate_func=smooth)
        r_d1 = readout("mặt trước: f·1/z = 1/2 không đổi;  mặt sau phình to dần về gần 1/2", -3.3, 23, ACC)
        self.play(FadeIn(r_d1), run_time=0.4)
        self.wait(2.0)
        self.play(dd.animate.set_value(0.0), run_time=4.0, rate_func=smooth)
        r_d2 = readout("camera càng xa, ảnh càng “phẳng”: gần phép chiếu trực giao", -4.0, 24, MINT)
        self.play(FadeIn(r_d2), run_time=0.4)
        self.wait(3.0)
        cbd.clear_updaters()
        live.clear_updaters()
        self.play(FadeOut(cbd), FadeOut(live), FadeOut(r_d1), FadeOut(r_d2), run_time=0.5)

        # ----- đường ray: điểm tụ -----
        Bt.mark("rails")
        self.play(ReplacementTransform(cap, cap := caption("Đường ray: hai ray song song tụ về một điểm tụ")), run_time=0.6)
        cz = ValueTracker(0.0)

        def rails():
            z0 = cz.get_value()
            g = VGroup()
            for xr in (-1.0, 1.0):
                a, b = pj(np.array([xr, -1.0, 1.2])), pj(np.array([xr, -1.0, 400.0]))
                cl = clipJ(a, b)
                if cl is not None:
                    g.add(Line(cl[0], cl[1], color=ACC, stroke_width=3.5))
            k0 = int(np.ceil(z0 / 2.0))
            for k in range(k0, k0 + 30):
                zs = 2.0 * k - z0
                if zs < 1.2:
                    continue
                a, b = pj(np.array([-1.3, -1.0, zs])), pj(np.array([1.3, -1.0, zs]))
                cl = clipJ(a, b)
                if cl is not None:
                    g.add(Line(cl[0], cl[1], color=SOFT, stroke_width=max(4.0 * 4 / zs, 0.6), stroke_opacity=0.8))
                # cột điện bên phải
                if k % 3 == 0:
                    a, b = pj(np.array([2.2, -1.0, zs])), pj(np.array([2.2, 1.5, zs]))
                    cl = clipJ(a, b)
                    if cl is not None:
                        g.add(Line(cl[0], cl[1], color=ROSE, stroke_width=max(5.0 * 4 / zs, 0.6)))
            return g
        rl_ = always_redraw(rails)
        vp = glow_dot(J(0, 0), MINT, 0.06, 0.25)
        vpl = Text("điểm tụ (0; 0)", font=FONT, font_size=22, color=MINT).move_to(J(0, 0) + UP * 0.4)
        self.play(FadeIn(rl_), run_time=0.6)
        self.play(FadeIn(vp), FadeIn(vpl), run_time=0.5)
        r_r1 = readout("ray x = ±1, y = −1, hướng d = (0; 0; 1): ảnh (±2/z; −2/z) → (0; 0) khi z → ∞", -2.6, 22, TXT)
        self.play(FadeIn(r_r1), run_time=0.4)
        self.play(cz.animate.set_value(12.0), run_time=8.0, rate_func=linear)
        r_r2 = readout("tàu chạy tới: tà vẹt và cột điện lớn dần rồi trượt ra khỏi khung", -3.3, 23, SOFT)
        self.play(FadeIn(r_r2), run_time=0.4)
        self.play(cz.animate.set_value(24.0), run_time=6.0, rate_func=linear)
        r_r3 = readout("điểm tụ đứng yên: nó chỉ phụ thuộc hướng d, không phụ thuộc vị trí", -4.0, 23, MINT)
        self.play(FadeIn(r_r3), run_time=0.4)
        self.wait(3.0)
        rl_.clear_updaters()
        self.play(FadeOut(VGroup(rl_, vp, vpl, r_r1, r_r2, r_r3)), run_time=0.5)

        # ----- phối cảnh hai điểm tụ -----
        Bt.mark("twopt")
        self.play(ReplacementTransform(cap, cap := caption("Xoay khối 45°: hai họ cạnh nằm ngang, hai điểm tụ trên đường chân trời")),
                  run_time=0.6)
        az2 = ValueTracker(PI / 4)
        F1 = 1.0
        cen2 = np.array([0.0, -0.6, 4.0])

        def twopt():
            R = Ry(az2.get_value())
            pts = (R @ CUBE.T).T + cen2
            g = VGroup()
            hz = clipJ(J(-3, 0), J(3, 0))
            g.add(Line(hz[0], hz[1], color=MINT, stroke_width=1.5, stroke_opacity=0.6))
            for i, j in EDGES:
                a, b = pj(pts[i], F1), pj(pts[j], F1)
                cl = clipJ(a, b)
                if cl is not None:
                    g.add(Line(cl[0], cl[1], color=ACC, stroke_width=3.5))
                d = pts[j] - pts[i]
                if abs(d[1]) < 1e-9 and abs(d[2]) > 1e-6:
                    vp_ = J(F1 * d[0] / d[2], 0)
                    near = a if pts[i][2] < pts[j][2] else b
                    cl2 = clipJ(near, vp_)
                    if cl2 is not None:
                        g.add(DashedLine(cl2[0], cl2[1], color=ROSE if d[0] / d[2] > 0 else SOFT, stroke_width=1.3,
                                         dash_length=0.08, stroke_opacity=0.7))
            for col, xv in [(ROSE, F1 * np.tan(az2.get_value())), (SOFT, -F1 / np.tan(az2.get_value()))]:
                if abs(xv) <= 1.28:
                    g.add(glow_dot(J(xv, 0), col, 0.06, 0.22))
            return g
        tp = always_redraw(twopt)
        self.play(FadeIn(tp), run_time=0.6)
        r_t1 = readout("f = 1, cạnh hướng (1; 0; ±1): điểm tụ (f·dₓ/d_z; 0) = (1; 0) và (−1; 0)", -2.6, 23, TXT)
        self.play(FadeIn(r_t1), run_time=0.4)
        self.wait(3.0)
        r_t2 = readout("đường chân trời y′ = 0: ảnh của mọi hướng nằm ngang (d_y = 0)", -3.3, 23, MINT)
        self.play(FadeIn(r_t2), run_time=0.4)
        self.wait(2.0)
        live2 = live_text(lambda: f"góc xoay {int(round(np.degrees(az2.get_value())))}°:  điểm tụ x′ = tan = {nf(np.tan(az2.get_value()), 2)}  và  −cot = {nf(-1 / np.tan(az2.get_value()), 2)}",
                          -4.0, 22, ACC)
        self.play(FadeIn(live2), run_time=0.4)
        self.play(az2.animate.set_value(np.radians(20)), run_time=5.0, rate_func=smooth)
        self.wait(1.0)
        self.play(az2.animate.set_value(np.radians(60)), run_time=4.0, rate_func=smooth)
        self.wait(1.5)
        tp.clear_updaters()
        live2.clear_updaters()
        self.play(FadeOut(VGroup(tp, live2, r_t1, r_t2)), run_time=0.5)

        # ----- ma trận camera K -----
        Bt.mark("kmat")
        self.play(ReplacementTransform(cap, cap := caption("Ma trận camera: K = [f 0 cₓ; 0 f c_y; 0 0 1]")),
                  FadeOut(fr), run_time=0.6)
        lines = [("f = 800,  tâm ảnh (cₓ; c_y) = (640; 360),  P = (0,5; −0,2; 4)", TXT),
                 ("K P = (800·0,5 + 640·4;  800·(−0,2) + 360·4;  4)", SOFT),
                 ("    = (2960;  1280;  4)", ACC),
                 ("chia cho W = 4:  (u; v) = (740; 320)  (pixel)", MINT),
                 ("một phép nhân ma trận 3 × 3 rồi một phép chia: cả GPU dùng cách này", TXT)]
        objs = []
        for k, (t_, c_) in enumerate(lines):
            o = readout(t_, 4.6 - 1.0 * k, 26, c_)
            objs.append(o)
            self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(2.6)
        assert np.allclose(np.array([[800, 0, 640], [0, 800, 360], [0, 0, 1]]) @ [0.5, -0.2, 4], [2960, 1280, 4])
        # đồ thị kích thước ảnh theo z
        GX0, GX1, GY0 = -3.6, 3.6, -6.6

        def gq(z, h):
            return np.array([GX0 + (GX1 - GX0) * (z - 1) / 11, GY0 + 3.0 * h, 0.0])
        gax = VGroup(Line(gq(1, 0), gq(12, 0), color=SOFT, stroke_width=1.5, stroke_opacity=0.5),
                     Line(gq(1, 0), gq(1, 1.05), color=SOFT, stroke_width=1.5, stroke_opacity=0.5))
        for z in (2, 4, 6, 8, 10, 12):
            gax.add(Text(str(z), font=FONT, font_size=19, color=SOFT).move_to(gq(z, 0) + DOWN * 0.28))
        gax.add(Text("z", font=SERIF, font_size=22, color=SOFT).move_to(gq(12, 0) + RIGHT * 0.3))
        curve = VMobject(color=ROSE, stroke_width=4).set_points_as_corners([gq(z, 2.0 / z) for z in np.linspace(2, 12, 80)])
        glab = Text("cỡ ảnh của đoạn dài 1:  f/z = 2/z", font=FONT, font_size=23, color=ROSE).move_to(gq(7, 0.95))
        self.play(FadeIn(gax), FadeIn(glab), Create(curve), run_time=2.5)
        r_k = readout("z gấp đôi ⇒ ảnh nhỏ một nửa:  z = 4 → 0,5;  z = 8 → 0,25", -7.4, 23, TXT)
        self.play(FadeIn(r_k), run_time=0.4)
        self.wait(3.0)
        self.play(FadeOut(VGroup(*objs, gax, curve, glab, r_k)), run_time=0.6)

        Bt.mark("puzzle")
        q = fit(Text("Câu hỏi: cùng camera f = 2, điểm P = (1; 1; 5).\nẢnh của P trên màn ảnh ở đâu? Nếu dời P ra z = 10 thì sao?",
                     font=FONT, font_size=28, color=TXT, line_spacing=1.25), 8.2).move_to([0, -5.0, 0])
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        self.wait(15.0)
        Bt.save()
