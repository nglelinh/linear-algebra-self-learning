"""Lời dẫn tiếng Việt cho reel composition-grid (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/composition-grid_beats.json (1080x1920, 30 fps, dài 186.9 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "composition-grid"
VIDEO = "public/videos/reels/composition-grid.mp4"
DURATION = 186.9

SEGMENTS = [
    (0.0, 'hook', 'Làm A rồi làm B: kết quả có phải một ma trận?'),
    (4.2, 'apply_A', 'Bước một: A trượt mặt phẳng sang ngang. Cột của A là ảnh của e một và e hai.'),
    (13.4, 'apply_B', 'Bước hai: B quay tất cả thêm chín mươi độ. Theo dõi e một và e hai qua hai bước.'),
    (23.4, 'single', 'Giờ làm lại từ đầu, nhưng chỉ một bước, bằng ma trận B nhân A. Lá cờ rơi trùng khít vào chỗ cũ: B A nhân x bằng B của A x.'),
    (37.2, 'reverse', 'Đổi thứ tự thì sao? Quay trước, trượt sau. Lá cờ nằm ở chỗ khác hẳn: A B khác B A. Thứ tự trong phép nhân ma trận là quan trọng.'),
    (55.1, 'columns', 'Cột của B A tính thế nào? Lấy từng cột của A, rồi cho B tác động lên nó.'),
    (68.7, 'power', 'Lặp lại B A nhiều lần. Sau ba lần, lá cờ lộn ngược qua gốc: B A mũ ba bằng trừ I. Sau sáu lần, nó về đúng chỗ cũ.'),
    (91.2, 'formulas', 'Tóm lại: tích là hợp hai phép biến đổi, cột của tích là B nhân cột của A, và A B thường khác B A.'),
    (99.9, 'entries', 'Tính BA bằng tay: mỗi phần tử là một hàng của B nhân một cột của A. Ra không, trừ một, một, một: khớp với hai cột ta vừa thấy trên lưới.'),
    (118.7, 'rotadd', 'Quay ba mươi độ rồi quay bốn mươi lăm độ là quay bảy mươi lăm độ. Với phép quay, thứ tự không quan trọng. Và công thức cộng góc lượng giác chính là phép nhân hai ma trận quay.'),
    (132.9, 'tworef', 'Phản xạ qua trục x, rồi phản xạ qua đường ba mươi độ. Lật hai lần thì không còn lật nữa: kết quả là phép quay sáu mươi độ, gấp đôi góc giữa hai gương. Định thức âm một nhân âm một bằng một.'),
    (148.9, 'commute', 'Khi nào thứ tự không quan trọng? Hai phép co giãn theo trục: làm theo thứ tự nào cũng ra cùng chỗ, vì ma trận đường chéo luôn giao hoán. Còn trượt và quay thì không.'),
    (168.1, 'puzzle', 'Câu đố: quay chín mươi độ rồi lật qua trục hoành, hay lật trước rồi mới quay. Lá cờ có về cùng một chỗ không? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
