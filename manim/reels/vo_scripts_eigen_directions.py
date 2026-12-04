"""Lời dẫn tiếng Việt cho reel eigen-directions (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/eigen-directions_beats.json (1080x1920, 30 fps, dài 112.5 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "eigen-directions"
VIDEO = "public/videos/reels/eigen-directions.mp4"
DURATION = 112.5

SEGMENTS = [
    (0.0, 'hook', 'Hai mươi tư vectơ đơn vị, mỗi màu một hướng. Áp ma trận A lên tất cả cùng lúc: hầu hết đều bị xoay đi. Có hướng nào không bị xoay không?'),
    (10.8, 'hunt', 'Dò từng hướng. Vectơ vàng là v, vectơ đỏ là A v. Thường thì chúng lệch nhau một góc. Nhưng ở bốn mươi lăm độ, góc lệch về không. Ở một trăm ba mươi lăm độ cũng vậy.'),
    (30.3, 'charpoly', 'Tìm bằng phương trình: A trừ lam đa I nhân v bằng không. Vậy định thức bằng không. Khai triển được lam đa bình phương trừ bốn lam đa cộng ba, nên lam đa bằng ba hoặc một.'),
    (43.3, 'found', 'Đó là hai đường riêng của A. Dọc đường một, một, vectơ chỉ giãn ra ba lần: trị riêng ba. Dọc đường một, trừ một, nó đứng yên: trị riêng một.'),
    (57.1, 'shear', 'Đổi sang phép trượt. Lần này chỉ còn một hướng không bị xoay: trục ngang. Trị riêng một, lặp hai lần, nhưng chỉ có một hướng.'),
    (71.5, 'rotation', 'Còn phép quay sáu mươi độ thì xoay mọi hướng. Không có hướng riêng thực nào. Trị riêng thành số phức.'),
    (86.5, 'formulas', 'Tóm lại: A v bằng lam đa v, tìm lam đa từ định thức của A trừ lam đa I bằng không.'),
    (96.7, 'puzzle', 'Câu đố: A bằng bốn, một, hai, ba. Hai hướng nào không bị xoay, và trị riêng bằng bao nhiêu? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
