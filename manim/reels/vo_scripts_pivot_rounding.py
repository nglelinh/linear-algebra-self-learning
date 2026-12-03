"""Lời dẫn tiếng Việt cho reel pivot-rounding (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/pivot-rounding_beats.json (1080x1920, 30 fps, dài 113.9 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "pivot-rounding"
VIDEO = "public/videos/reels/pivot-rounding.mp4"
DURATION = 113.9

SEGMENTS = [
    (0.0, 'hook', 'Một máy tính chỉ giữ được ba chữ số có nghĩa. Hệ này: không phẩy không không không một x cộng y bằng một, và x cộng y bằng hai. Nghiệm đúng gần bằng một và một. Máy tính có giải được không?'),
    (14.1, 'no_pivot', 'Khử ngay, dùng chốt không phẩy không không không một. Hệ số nhân là mười nghìn.'),
    (21.8, 'round', 'Làm tròn ba chữ số, phần đuôi rơi mất: y bằng một.'),
    (26.5, 'back_sub', 'Thế ngược vào hàng một: không phẩy không không không một x bằng một trừ y, bằng không. Vậy x bằng không, sai hẳn một đơn vị.'),
    (35.8, 'why', 'Vì sao? Chốt nhỏ khuếch đại sai số làm tròn lên mười nghìn lần.'),
    (40.8, 'sweep', 'Quét chốt epxilon nhỏ dần. Ban đầu máy tính vẫn đúng, nhưng chốt càng nhỏ, nghiệm x càng lệch, cho tới khi rơi hẳn về không.'),
    (59.7, 'pivot', 'Cách sửa: đổi hàng, chọn chốt có trị tuyệt đối lớn nhất trong cột. Hệ số nhân giờ rất nhỏ.'),
    (67.7, 'pivot_back', 'Vẫn làm tròn ba chữ số, ta được y bằng một, rồi thế vào x cộng y bằng hai: x bằng một. Đúng.'),
    (75.6, 'log_bars', 'Đặt hai hệ số nhân lên thang log: một bên mười mũ bốn, một bên mười mũ trừ bốn.'),
    (85.2, 'formulas', 'Tóm lại: chốt nhỏ thì hệ số nhân lớn, sai số bị khuếch đại. Đổi hàng để chốt lớn nhất, hệ số nhân không quá một.'),
    (94.9, 'puzzle', 'Câu đố: vẫn ba chữ số, không đổi hàng, nhưng chốt là không phẩy không một. Máy tính ra x bằng bao nhiêu, sai bao nhiêu phần trăm? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
