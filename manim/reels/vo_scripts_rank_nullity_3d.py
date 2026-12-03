"""Lời dẫn tiếng Việt cho reel rank-nullity-3d (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/rank-nullity-3d_beats.json (1080x1920, 30 fps, dài 105.9 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "rank-nullity-3d"
VIDEO = "public/videos/reels/rank-nullity-3d.mp4"
DURATION = 105.9

SEGMENTS = [
    (0.0, 'hook', 'T đưa không gian ba chiều xuống mặt phẳng: đẩy mỗi điểm dọc hướng một, một, một xuống mặt sàn.'),
    (9.5, 'kernel', 'Hạt nhân là những điểm bị ép về gốc: cả đường thẳng t nhân một, một, một. Hạt nhân có một chiều.'),
    (25.5, 'parallel', 'Mỗi đường thẳng song song với hạt nhân cũng bị ép, nhưng thành đúng một điểm của mặt phẳng, điểm nơi nó cắt mặt sàn.'),
    (42.8, 'squash', 'Giờ ép cả khối lập phương. Khối ba chiều trở thành một hình lục giác phẳng. Ảnh của T là cả mặt phẳng, hai chiều.'),
    (70.0, 'count', 'Đếm chiều: mất một, còn hai, tổng là ba, đúng bằng số chiều của không gian nguồn.'),
    (79.9, 'formulas', 'Đó là định lý hạng, số khuyết: số chiều hạt nhân cộng số chiều ảnh bằng n.'),
    (90.1, 'puzzle', 'Câu đố: T của x, y, z bằng x cộng y, y cộng z. Hạt nhân là đường thẳng nào, và ảnh có mấy chiều? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
