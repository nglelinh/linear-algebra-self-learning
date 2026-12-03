"""Lời dẫn tiếng Việt cho reel projection-3d (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/projection-3d_beats.json (1080x1920, 30 fps, dài 107.3 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "projection-3d"
VIDEO = "public/videos/reels/projection-3d.mp4"
DURATION = 107.3

SEGMENTS = [
    (0.0, 'hook', 'Điểm b nằm ngoài mặt phẳng nghiêng này. Điểm nào trên mặt phẳng gần b nhất?'),
    (6.8, 'wander', 'Cho p chạy lung tung trên mặt phẳng và đo đoạn từ b tới p. Đoạn này lúc dài, lúc ngắn.'),
    (25.4, 'approach', 'Kéo p lại gần dần. Độ dài giảm, giảm, rồi chạm đáy ở căn hai, khi p bằng một, một, một.'),
    (40.4, 'right_angle', 'Ngay tại đó, đoạn b trừ p vuông góc với mặt phẳng. Hai ô vuông nhỏ: nó vuông góc với cả a một lẫn a hai.'),
    (49.4, 'edge_view', 'Xoay camera nhìn dọc theo mặt phẳng. Mặt phẳng thành một đường, và góc vuông hiện ra rõ.'),
    (66.4, 'normal_eq', 'Vuông góc với cả hai cột nghĩa là A chuyển vị nhân b trừ p bằng không. Giải ra x mũ bằng một, một: đi một bước a một, một bước a hai là tới p.'),
    (80.7, 'formulas', 'Tóm lại: hình chiếu là điểm gần nhất, và b trừ p vuông góc với mọi cột.'),
    (91.9, 'puzzle', 'Câu đố: vẫn mặt phẳng đó, b bằng hai, không, không. Hình chiếu là điểm nào, và khoảng cách bằng bao nhiêu? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
