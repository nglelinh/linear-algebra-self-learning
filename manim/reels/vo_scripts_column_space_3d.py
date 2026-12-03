"""Lời dẫn tiếng Việt cho reel column-space-3d (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/column-space-3d_beats.json (1080x1920, 30 fps, dài 111.7 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "column-space-3d"
VIDEO = "public/videos/reels/column-space-3d.mp4"
DURATION = 111.7

SEGMENTS = [
    (0.0, 'hook', 'Ma trận A có ba cột, mỗi cột là một vectơ trong không gian ba chiều: a một, a hai, a ba.'),
    (8.5, 'plane', 'Nhưng a ba bằng a một cộng a hai. Cả ba cột nằm trên cùng một mặt phẳng: z bằng x cộng y.'),
    (19.7, 'sweep', 'Cho x chạy khắp quả cầu. A x là tổ hợp các cột, nên dù x đi đâu, A x vẫn không rời mặt phẳng. Dòng kiểm tra bên dưới luôn bằng không.'),
    (46.9, 'b_in', 'Điểm b bằng hai, một, ba nằm trên mặt phẳng. Đi hai lần a một, rồi một lần a hai, ta tới b: hệ A x bằng b có nghiệm.'),
    (61.2, 'b_out', 'Còn b phẩy bằng một, một, không thì nằm ngoài mặt phẳng. Không tổ hợp nào của các cột tới được nó: hệ vô nghiệm.'),
    (71.9, 'rank', 'Hạng của A là hai: ảnh chỉ có hai chiều. Chiều bị mất là đường thẳng t nhân một, một, trừ một, bị A ép về gốc. Hạng hai cộng số khuyết một bằng ba cột.'),
    (82.7, 'formulas', 'Tóm lại: không gian cột là mọi tổ hợp của các cột, và A x bằng b có nghiệm khi và chỉ khi b nằm trong đó.'),
    (92.9, 'puzzle', 'Câu đố: k bằng bao nhiêu thì điểm một, hai, k nằm trong không gian cột? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
