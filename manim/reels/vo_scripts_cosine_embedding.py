"""Lời dẫn tiếng Việt cho reel cosine-embedding (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/cosine-embedding_beats.json (1080x1920, 30 fps, dài 72.5 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "cosine-embedding"
VIDEO = "public/videos/reels/cosine-embedding.mp4"
DURATION = 72.5

SEGMENTS = [
    (0.0, 'hook', 'Bốn văn bản, mô tả bằng số lần xuất hiện của ba từ. Văn bản b chính là a viết dài gấp đôi.'),
    (9.8, 'euclid', 'So bằng khoảng cách Euclid: a đến b là căn năm, a đến c là căn ba. Vậy c gần a hơn b, trái với trực giác.'),
    (19.4, 'normalize', 'Chuẩn hoá: kéo mỗi vectơ về độ dài một, chỉ giữ hướng. a và b trùng nhau trên mặt cầu.'),
    (28.6, 'angle', 'Cosin là cosin của góc giữa hai vectơ: a b bằng một, a c khoảng không phẩy sáu ba, a d khoảng không phẩy bốn hai.'),
    (36.2, 'formula', 'Công thức: cos bằng tích vô hướng chia tích hai độ dài. Nhân một vectơ với số dương không đổi cosin.'),
    (45.5, 'formulas', 'Tóm lại: cosin bằng một khi cùng hướng, bằng không khi vuông góc. Nó không phụ thuộc độ dài.'),
    (56.7, 'puzzle', 'Câu đố: x bằng một, một, không; y bằng không, một, một. cos x y bằng bao nhiêu? Còn cos x, ba x? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
