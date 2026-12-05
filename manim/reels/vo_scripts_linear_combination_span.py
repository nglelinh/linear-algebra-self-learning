"""Lời dẫn tiếng Việt cho reel linear-combination-span (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/linear-combination-span_beats.json (1080x1920, 30 fps, dài 182.7 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "linear-combination-span"
VIDEO = "public/videos/reels/linear-combination-span.mp4"
DURATION = 182.7

SEGMENTS = [
    (0.0, 'hook', 'Ta chỉ có hai mũi tên, a và b. Liệu có đi tới được ngôi sao kia không?'),
    (6.5, 'scale_a', 'Trước hết, nhân a với một số c. Mũi tên dài ra, ngắn lại, rồi đảo chiều khi c âm. Nhưng nó chỉ chạy trên một đường thẳng.'),
    (18.1, 'add_b', 'Giờ nối thêm d lần b vào đầu mũi tên đó.'),
    (22.0, 'wander', 'Cho c và d thay đổi liên tục. Đầu mũi tên c a cộng d b đi khắp nơi, không còn bị nhốt trên một đường thẳng nữa.'),
    (43.2, 'lattice', 'Lấy c và d là số nguyên, ta được một lưới mới, nghiêng theo a và b.'),
    (53.8, 'target', 'Ngôi sao nằm ở toạ độ một phẩy hai, một phẩy sáu trong lưới này. Điểm thứ hai cần hệ số âm: trừ một phẩy năm a cộng một b.'),
    (68.5, 'fill', 'Thực ra mọi điểm đều đạt được. Tập các tổ hợp tuyến tính, gọi là span, phủ kín cả mặt phẳng.'),
    (77.9, 'collapse', 'Nhưng nếu kéo b dần về cùng phương với a, ô lưới dẹt lại, diện tích mỗi ô giảm dần.'),
    (88.0, 'collapse_end', 'Đến khi cùng phương, cả lưới sụp thành một đường thẳng.'),
    (93.0, 'formulas', 'Vậy span của a và b là cả mặt phẳng khi và chỉ khi a, b không cùng phương, tức định thức khác không.'),
    (101.2, 'solve2', 'Tìm c và d bằng tay cho điểm trừ một, hai phẩy năm. Hai phương trình, nhân phương trình đầu với ba rồi trừ: c bằng trừ một, d bằng hai. Vì định thức khác không, nghiệm luôn có và duy nhất.'),
    (119.6, 'three', 'Thêm vectơ thứ ba w bằng a cộng b. Span không lớn thêm, chỉ có thêm cách đi tới cùng một điểm. Ba vectơ này phụ thuộc tuyến tính.'),
    (134.3, 'regions', 'Giới hạn c và d: c cộng d bằng một là đường thẳng qua hai đầu mũi tên; c, d không âm là một góc; thêm c cộng d không quá một là tam giác; c, d từ không tới một là hình bình hành.'),
    (148.9, 'sweep', 'Cho b quay một vòng quanh gốc. Định thức đổi dấu mỗi khi b đi qua phương của a, và đúng lúc đó lưới dẹt thành một đường thẳng.'),
    (165.7, 'puzzle', 'Câu đố: a bằng một, hai; b bằng hai, bốn. Điểm ba, năm có nằm trong span không? Bình luận đáp án của bạn nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
