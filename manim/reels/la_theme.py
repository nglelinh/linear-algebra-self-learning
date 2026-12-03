"""la_theme.py - bố cục và hiệu ứng chung cho reel Đại số tuyến tính (1080x1920, khung 9x16 đơn vị).

Bố cục cố định: tiêu đề serif ở y=7.2, chú thích một dòng ở y=6.35, hình chính ở giữa (mặt phẳng toạ độ
tâm C, đơn vị U), dòng số liệu ở y=-2.3 / -3.0. Một phần ba dưới cùng (y < -2.7) gần như để trống.
Nền xanh navy dạng gradient tròn + vignette. Mọi chữ dùng Text (không MathTex).
"""
import json
import os
import numpy as np
from manim import *
from common import FONT  # noqa: F401  (cũng đặt config 1080x1920, 9x16)
from fx_glow import glow_dot, comet_trail, spectral, spectral_n, smooth, TimedPulse, flash  # noqa: F401

# Sửa lỗi "lưới nhảy cóc": khi animate một ValueTracker có updater, Manim tạm dừng updater của nó, còn bản sao
# đích (target) vẫn chạy updater với giá trị cuối, nên mọi thứ phụ thuộc nhảy ngay về trạng thái cuối.
# Không tạm dừng updater của ValueTracker: updater của cảnh chạy sau cùng, đọc đúng giá trị đang nội suy.
_anim_init = Animation.__init__


def _anim_init_vt(self, mobject=None, *args, suspend_mobject_updating=True, **kwargs):
    if isinstance(mobject, ValueTracker):
        suspend_mobject_updating = False
    _anim_init(self, mobject, *args, suspend_mobject_updating=suspend_mobject_updating, **kwargs)


Animation.__init__ = _anim_init_vt
_anim_update_mobjects = Animation.update_mobjects
_anim_interpolate = Animation.interpolate


def _anim_update_mobjects_vt(self, dt):
    # bản sao đầu/đích của tracker không được chạy updater (chúng ghi giá trị sai vào trạng thái chung)
    if isinstance(self.mobject, ValueTracker):
        return
    _anim_update_mobjects(self, dt)


def _anim_interpolate_vt(self, alpha):
    _anim_interpolate(self, alpha)
    if isinstance(self.mobject, ValueTracker):
        self.mobject.update(0)  # đẩy giá trị vừa nội suy trước khi các updater khác của cảnh đọc nó


Animation.update_mobjects = _anim_update_mobjects_vt
Animation.interpolate = _anim_interpolate_vt

SERIF = os.environ.get("REEL_SERIF", "Liberation Serif")
ACC = "#f5c542"      # vàng: màu chính
SOFT = "#8fc4ff"     # xanh nhạt: màu phụ
MINT = "#8dffbd"
ROSE = "#ec738f"
WARN = "#ff6b6b"     # đỏ: chỉ dùng cho cảnh báo / phản ví dụ
TXT = "#e8ecf6"
TITLE_Y, CAP_Y, READ_Y, READ2_Y = 7.2, 6.35, -2.3, -3.0


def background():
    h, w = 960, 540
    yy, xx = np.mgrid[0:h, 0:w]
    cx, cy = w / 2, h * 0.42
    r = np.sqrt(((xx - cx) / w) ** 2 + ((yy - cy) / h * 1.2) ** 2)
    t = np.clip(r / 0.75, 0, 1)
    c0, c1 = np.array([24, 36, 78]), np.array([5, 8, 22])
    img = c0[None, None, :] * (1 - t[..., None]) + c1[None, None, :] * t[..., None]
    vig = 1 - 0.55 * np.clip((np.abs(xx - w / 2) / (w / 2)) ** 3 + (np.abs(yy - h / 2) / (h / 2)) ** 3, 0, 1)
    img = (img * vig[..., None]).astype(np.uint8)
    rgba = np.dstack([img, np.full((h, w), 255, np.uint8)])
    m = ImageMobject(rgba)
    m.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear"])
    m.height = config.frame_height
    m.width = config.frame_width
    return m


def fit(m, w=8.2):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def title(text, size=50):
    return fit(Text(text, font=SERIF, font_size=size, weight=BOLD, color=TXT)).move_to([0, TITLE_Y, 0])


def caption(text, size=30, color=SOFT):
    return fit(Text(text, font=FONT, font_size=size, color=color), 8.3).move_to([0, CAP_Y, 0])


def readout(text, y=READ_Y, size=34, color=ACC):
    return fit(Text(text, font=FONT, font_size=size, color=color), 8.3).move_to([0, y, 0])


def live_text(fn, y=READ_Y, size=34, color=ACC):
    """Text cập nhật theo fn(); giữ nguyên một đối tượng (become) để renderer không lưu ảnh cũ."""
    st = {"s": fn()}
    holder = readout(st["s"] or " ", y, size, color)

    def upd(m):
        s = fn()
        if s != st["s"]:
            st["s"] = s
            m.become(readout(s or " ", y, size, color))
    holder.add_updater(upd)
    return holder


SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def sup(n):
    return str(n).translate(SUP)


class Plane2D:
    """Mặt phẳng toạ độ tâm C, đơn vị U (đơn vị cảnh trên 1 đơn vị toán)."""

    def __init__(self, C=(0, 2.0, 0), U=0.8, R=4.5):
        self.C, self.U, self.R = np.array(C, float), U, R

    def P(self, x, y=None):
        if y is None:
            if isinstance(x, complex) or np.iscomplexobj(x):
                x, y = complex(x).real, complex(x).imag
            else:
                x, y = x[0], x[1]
        return self.C + self.U * np.array([x, y, 0.0])

    def static_grid(self, step=1.0, opacity=0.22):
        g = VGroup()
        R = self.R
        k = np.arange(-np.floor(R / step), np.floor(R / step) + 1) * step
        for v in k:
            if abs(v) < 1e-9:
                continue
            g.add(Line(self.P(v, -R), self.P(v, R), stroke_width=1.2, color=SOFT, stroke_opacity=opacity))
            g.add(Line(self.P(-R, v), self.P(R, v), stroke_width=1.2, color=SOFT, stroke_opacity=opacity))
        g.add(Line(self.P(-R, 0), self.P(R, 0), stroke_width=2, color=TXT, stroke_opacity=0.55))
        g.add(Line(self.P(0, -R), self.P(0, R), stroke_width=2, color=TXT, stroke_opacity=0.55))
        return g


class MovingGrid(VGroup):
    """Lưới của hình vuông [-E,E]^2 (n ô mỗi chiều) chịu ma trận 2x2 M(): đường thẳng -> đường thẳng,
    nên mỗi khung chỉ đặt lại 2 đầu mút. M là hàm không đối số trả về np.array 2x2."""

    def __init__(self, plane, M, E=2.0, n=8, width=2.2, opacity=0.85, extra=()):
        super().__init__()
        self.plane, self.M = plane, M
        self.segs = []
        vals = np.linspace(-E, E, n + 1)
        for i, v in enumerate(vals):
            col = spectral_n(i, len(vals))
            for a, b in (((v, -E), (v, E)), ((-E, v), (E, v))):
                ln = Line(ORIGIN, RIGHT, stroke_width=width * (1.6 if abs(v) < 1e-9 else 1), color=col,
                          stroke_opacity=opacity)
                self.segs.append((ln, np.array(a), np.array(b)))
                self.add(ln)
        self.add_updater(lambda m: m.refresh())
        self.refresh()

    def refresh(self):
        M = self.M()
        for ln, a, b in self.segs:
            ln.put_start_and_end_on(self.plane.P(M @ a), self.plane.P(M @ b))
        return self


def cmat(w):
    w = complex(w)
    return np.array([[w.real, -w.imag], [w.imag, w.real]])


class Pen:
    """Bút sáng chạy theo fn(s) (s là giây cục bộ): chấm + vệt sao chổi + đường đã đi (lit)."""

    def __init__(self, fn, color=ACC, trail=0.6, lit=True, lit_width=3.0, lit_opacity=0.9, samples=40):
        self.fn, self.s = fn, ValueTracker(0.0)
        self.dot = glow_dot(fn(0.0), color)
        self.dot.add_updater(lambda m: m.move_to(fn(self.s.get_value())))
        self.trail = comet_trail(fn, self.s, color=color, length=trail)
        self.parts = [self.dot, self.trail]
        if lit:
            self.lit = VMobject().set_stroke(color, lit_width, lit_opacity)

            def upd(m):
                s = self.s.get_value()
                if s < 1e-3:
                    m.set_stroke(opacity=0)
                    return
                ss = np.linspace(0, s, max(2, int(s * samples)))
                m.set_points_as_corners([fn(x) for x in ss])
                m.set_stroke(color, lit_width, lit_opacity)
            self.lit.add_updater(upd)
            upd(self.lit)
            self.parts.insert(0, self.lit)

    def mobs(self):
        return self.parts

    def run(self, T, *anims, **kw):
        return [self.s.animate(rate_func=linear, run_time=T).set_value(self.s.get_value() + T), *anims]


class Beats:
    """Ghi thời điểm bắt đầu mỗi nhịp (khớp lời dẫn) vào _parts/<slug>_beats.json."""

    def __init__(self, scene, slug):
        self.scene, self.slug, self.items = scene, slug, []

    def mark(self, key):
        self.items.append((key, round(self.scene.renderer.time, 2)))

    def save(self):
        d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_parts")
        os.makedirs(d, exist_ok=True)
        self.items.append(("end", round(self.scene.renderer.time, 2)))
        with open(os.path.join(d, f"{self.slug}_beats.json"), "w") as f:
            json.dump(self.items, f, ensure_ascii=False, indent=1)


def clip_line(p0, d, R):
    """Giao đường thẳng p0 + t d với hình vuông [-R,R]^2; trả về (A, B) hoặc None."""
    lo, hi = -1e9, 1e9
    for k in range(2):
        if abs(d[k]) < 1e-9:
            if abs(p0[k]) > R:
                return None
            continue
        t1, t2 = (-R - p0[k]) / d[k], (R - p0[k]) / d[k]
        lo, hi = max(lo, min(t1, t2)), min(hi, max(t1, t2))
    if hi - lo < 1e-6:
        return None
    return p0 + lo * d, p0 + hi * d


class SkewGrid(VGroup):
    """Lưới sinh bởi hai vectơ cột basis() = (a, b): các đường c·a + t·b và t·a + d·b (c, d nguyên),
    cắt theo khung [-R,R]^2 của mặt phẳng. Khi a, b cùng phương thì mọi đường dồn về một đường thẳng."""

    def __init__(self, plane, basis, K=6, width=2.0, opacity=0.8, R=None):
        super().__init__()
        self.plane, self.basis, self.K, self.R = plane, basis, K, R or plane.R
        self.op = opacity
        self.lines = []
        for fam in range(2):
            for c in range(-K, K + 1):
                ln = Line(ORIGIN, RIGHT, stroke_width=width * (1.7 if c == 0 else 1),
                          color=(ACC if fam == 0 else SOFT) if c == 0 else spectral((c + K) / (2 * K)))
                self.lines.append((ln, fam, c))
                self.add(ln)
        self.add_updater(lambda m: m.refresh())
        self.refresh()

    def refresh(self):
        a, b = (np.asarray(v, float) for v in self.basis())
        for ln, fam, c in self.lines:
            p0, d = (c * a, b) if fam == 0 else (c * b, a)
            seg = clip_line(p0, d, self.R)
            if seg is None:
                ln.set_stroke(opacity=0)
                continue
            ln.put_start_and_end_on(self.plane.P(seg[0]), self.plane.P(seg[1]))
            ln.set_stroke(opacity=self.op)
        return self


def arrow(p, q, color, width=7, tip=0.2):
    p, q = np.asarray(p, float), np.asarray(q, float)
    if np.linalg.norm(q - p) < 1e-3:
        q = p + np.array([1e-3, 0, 0])
        return Line(p, q, stroke_opacity=0)
    return Arrow(p, q, buff=0, color=color, stroke_width=width,
                 max_tip_length_to_length_ratio=min(0.45, tip / max(np.linalg.norm(q - p), 1e-3) * 1.0 + 0.0),
                 max_stroke_width_to_length_ratio=20)
