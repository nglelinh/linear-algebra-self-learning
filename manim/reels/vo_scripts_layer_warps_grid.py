"""Lời dẫn tiếng Việt cho reel layer-warps-grid (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/layer-warps-grid_beats.json (1080x1920, 30 fps, dài 80.4 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "layer-warps-grid"
VIDEO = "public/videos/reels/layer-warps-grid.mp4"
DURATION = 80.4

SEGMENTS = [
    (0.0, 'hook', 'Bài XOR: hai điểm xanh nhạt nhãn không, hai điểm vàng nhãn một. Không đường thẳng nào tách được hai nhãn.'),
    (10.07, 'affine', 'Bước một, phần afin: x qua W x cộng b, với W bằng một một một một, b bằng không trừ một. Lưới bị ép dẹp về một đường vì W có hạng một.'),
    (22.67, 'relu', 'Bước hai, ReLU bằng max của t và không, áp dụng trên từng toạ độ: gập phần âm về không. Không gian bị gập lại.'),
    (32.8, 'separate', 'Trong không gian ẩn h, đường thẳng h một trừ hai h hai bằng một phần hai tách được hai nhãn.'),
    (40.33, 'norelu', 'Bỏ ReLU thì chỉ còn phép afin, lưới vẫn thẳng. Chồng nhiều lớp afin vẫn chỉ là một phép afin, không tách được XOR.'),
    (53.4, 'formulas', 'Tóm tắt: ánh xạ afin rồi phi tuyến. Chính ReLU tạo ra chỗ gấp, nên lớp nơ-ron mới tách được XOR.'),
    (64.6, 'puzzle', 'Câu đố: với lớp trên, điểm x bằng hai, trừ một được đưa tới h nào? Vì sao bỏ ReLU thì không tách được XOR? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
