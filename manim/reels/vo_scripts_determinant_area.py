"""Lời dẫn tiếng Việt cho reel determinant-area (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/determinant-area_beats.json (1080x1920, 30 fps, dài 115.0 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "determinant-area"
VIDEO = "public/videos/reels/determinant-area.mp4"
DURATION = 115.0

SEGMENTS = [
    (0.0, 'hook', 'Ma trận làm ô vuông đơn vị to ra bao nhiêu?'),
    (4.7, 'stretch', 'Kéo giãn: cột một dài hai, cột hai dài một phẩy năm. Diện tích thành ba, đúng bằng định thức.'),
    (13.4, 'shear', 'Trượt cột hai sang ngang. Hình bình hành có đáy hai, chiều cao một phẩy năm: diện tích vẫn là ba.'),
    (22.8, 'drag', 'Giờ quay cột hai. Diện tích luôn là đáy nhân chiều cao.'),
    (28.2, 'collinear', 'Khi hai cột thẳng hàng, hình bẹp lại thành một đoạn thẳng. Diện tích, và định thức, bằng không.'),
    (37.8, 'negative', 'Quay tiếp qua bên kia: hình lật mặt, mũi tên định hướng đổi chiều, và định thức mang dấu âm.'),
    (48.4, 'swap', 'Đổi chỗ hai cột cũng vậy: cùng một hình, nhưng định thức đổi dấu.'),
    (58.6, 'blob', 'Không chỉ ô vuông. Mọi hình, kể cả hình tròn, đều có diện tích nhân lên đúng bằng định thức.'),
    (72.9, 'product', 'Làm B, diện tích thành hai. Làm tiếp A, nhân thêm một phẩy năm, thành ba. Định thức của A B bằng định thức A nhân định thức B.'),
    (86.9, 'formulas', 'Tóm lại: định thức là a d trừ b c, hệ số co giãn diện tích có dấu, bằng không khi cột thẳng hàng.'),
    (95.8, 'puzzle', 'Câu đố: ma trận ba, một, hai, k. k bằng bao nhiêu thì diện tích bằng không, và k nào thì ô vuông bị lật? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
