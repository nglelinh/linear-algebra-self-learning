"""Lời dẫn tiếng Việt cho reel basis-images-columns (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/basis-images-columns_beats.json (1080x1920, 30 fps, dài 186.8 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "basis-images-columns"
VIDEO = "public/videos/reels/basis-images-columns.mp4"
DURATION = 186.8

SEGMENTS = [
    (0.0, 'hook', 'Biết e một, e hai đi đâu là biết cả phép biến đổi.'),
    (4.2, 'drag1', 'Kéo ảnh của e một đi. Cột một của ma trận đổi theo, đúng bằng toạ độ của điểm vàng.'),
    (14.6, 'drag2', 'Kéo ảnh của e hai: cột hai đổi theo, và cả lưới đi cùng. Điểm một, một đi tới cột một cộng cột hai.'),
    (30.0, 'rotate', 'Phép quay ba mươi độ: e một tới cos, sin ba mươi độ. Hai vectơ đó là hai cột.'),
    (43.3, 'reflect', 'Phản xạ qua đường y bằng x: e một và e hai đổi chỗ cho nhau, lá cờ bị lật.'),
    (56.6, 'shear', 'Phép trượt ngang: e một đứng yên, e hai tới một, một.'),
    (69.9, 'project', 'Phép chiếu lên trục x: e hai bị ép về gốc. Cả trục y đỏ là hạt nhân, bị ép về không, còn ảnh chỉ là trục x.'),
    (87.0, 'formulas', 'Tóm lại: cột của ma trận là ảnh của e một và e hai.'),
    (95.7, 'scale', 'Co giãn không đều: e một dài gấp rưỡi, e hai co còn không phẩy sáu. Ma trận đường chéo, lá cờ bẹt và rộng ra.'),
    (106.3, 'readm', 'Ngược lại, cho một ma trận, đọc hai cột là biết hình. e một đi tới một, hai; e hai đi tới trừ một, không phẩy năm. Vectơ một phẩy năm, một đi một phẩy năm lần cột một, cộng một lần cột hai.'),
    (120.3, 'rotany', 'Quay một góc theta bất kỳ: cột một là cos theta, sin theta, cột hai là trừ sin theta, cos theta. Hai cột luôn dài một và vuông góc, nên lá cờ không méo.'),
    (132.0, 'compose', 'Trượt rồi quay ba mươi độ. Cột của ma trận tích là phép quay áp lên từng cột của phép trượt. Mỗi cột của tích bằng ma trận bên trái nhân cột bên phải.'),
    (148.2, 'area', 'Hai cột dựng một hình bình hành. Diện tích của nó là định thức: một phẩy hai lăm. Với phép phản xạ, định thức trừ một: diện tích giữ nguyên, nhưng lá cờ bị lật mặt. Khi cột hai gấp đôi cột một, hình bình hành dẹt thành đoạn thẳng, định thức bằng không.'),
    (169.0, 'puzzle', 'Câu đố: quay chín mươi độ rồi chiếu lên trục x. Viết ma trận chỉ bằng cách theo dõi e một, e hai. Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
