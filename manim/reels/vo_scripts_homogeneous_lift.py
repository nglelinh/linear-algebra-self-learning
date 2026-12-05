"""Lời dẫn tiếng Việt cho reel homogeneous-lift (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/homogeneous-lift_beats.json (1080x1920, 30 fps, dài 184.9 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "homogeneous-lift"
VIDEO = "public/videos/reels/homogeneous-lift.mp4"
DURATION = 184.9

SEGMENTS = [
    (0.0, 'hook', 'Dời hình sang phải ba đơn vị: gốc toạ độ cũng bị dời đi. Vì thế phép tịnh tiến không thể là phép nhân với một ma trận hai nhân hai.'),
    (9.8, 'lift', 'Thêm một chiều W, và đặt mặt phẳng ảnh ở W bằng một. Điểm x, y trở thành x, y, một.'),
    (19.9, 'shear', 'Trượt không gian ba chiều: mỗi độ cao bị dời tỉ lệ với W. Trên W bằng một, đó là phép dời ba đơn vị.'),
    (30.7, 'about', 'Muốn quay chín mươi độ quanh điểm c bằng hai, một: dời c về gốc, quay quanh gốc, rồi dời lại. Ba ma trận nhân lại cho một ma trận ba nhân ba.'),
    (45.6, 'order', 'Thứ tự có quan trọng không? Bên trái: quay rồi dời, điểm một, không tới ba, một. Bên phải: dời rồi quay, nó tới không, bốn. T R khác R T: nhân ma trận không giao hoán.'),
    (62.6, 'formulas', 'Tóm lại: toạ độ thuần nhất biến tịnh tiến thành phép tuyến tính. Mọi phép affine x thành M x cộng t ứng với ma trận khối M t, không một.'),
    (73.8, 'scale', 'Co giãn gấp đôi quanh điểm một, một: dời điểm đó về gốc, co giãn, rồi dời lại. Điểm một, một đứng yên.'),
    (95.9, 'pointvec', 'Điểm có thành phần cuối bằng một, vectơ có thành phần cuối bằng không. Tịnh tiến dời điểm nhưng giữ nguyên vectơ. Phép quay quay cả hai.'),
    (112.9, 'inverse', 'Nghịch đảo của ma trận affine: M nghịch đảo, và trừ M nghịch đảo t. Quay âm chín mươi độ quanh c đưa ngôi nhà về chỗ cũ.'),
    (126.9, 'reflect', 'Phản xạ qua đường y bằng x cộng một: dời đường về qua gốc, đổi chỗ x và y, rồi dời lại.'),
    (143.7, 'arm', 'Cánh tay robot hai khớp: đầu tay là tích của các ma trận quay và dời theo chuỗi. Quay khớp vai kéo theo cả khúc dưới.'),
    (169.1, 'puzzle', 'Câu đố: viết ma trận ba nhân ba của phép quay chín mươi độ quanh điểm một, một. Điểm hai, một đi tới đâu? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
