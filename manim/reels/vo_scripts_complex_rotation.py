"""Lời dẫn tiếng Việt cho reel complex-rotation (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/complex-rotation_beats.json (1080x1920, 30 fps, dài 193.4 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "complex-rotation"
VIDEO = "public/videos/reels/complex-rotation.mp4"
DURATION = 193.4

SEGMENTS = [
    (0.0, 'hook', 'Số phức z bằng hai cộng i. Nhân với i, nó đi đâu?'),
    (5.4, 'times_i', 'Nó quay một góc vuông, sang trừ một cộng hai i.'),
    (9.1, 'full_turn', 'Nhân i thêm lần nữa, rồi lần nữa. Mỗi lần là một góc vuông. Sau bốn lần, điểm về đúng chỗ cũ, vì i mũ bốn bằng một.'),
    (23.4, 'plane_rotates', 'Nhưng phép nhân không chỉ tác động lên một điểm. Cả mặt phẳng cùng quay chín mươi độ, lưới, lá cờ, và hai vectơ một với i.'),
    (34.4, 'times_2', 'Nhân với số thực hai thì khác: không quay gì cả, mọi thứ chỉ to gấp đôi.'),
    (43.0, 'times_1pi', 'Nhân với một cộng i: mặt phẳng quay bốn lăm độ và giãn căn hai lần. Điểm màu xanh đi tới không phẩy năm cộng một phẩy năm i.'),
    (53.2, 'spiral', 'Giờ nhân lặp với số có độ dài không phẩy chín, góc ba mươi độ. Mỗi bước: quay ba mươi độ, co lại một chút.'),
    (64.8, 'spiral_half', 'Mười hai bước là đủ một vòng, bán kính chỉ còn khoảng một phẩy một. Cứ thế, nó xoáy dần vào gốc.'),
    (78.1, 'pentagon', 'Nếu độ dài đúng bằng một và góc là bảy mươi hai độ, điểm không co lại nữa. Năm bước, nó vẽ một ngũ giác đều rồi quay về chỗ cũ: w mũ năm bằng một.'),
    (95.6, 'rule', 'Quy tắc chung là gì?'),
    (97.8, 'rule_move', 'z dài hai, góc hai lăm độ. w dài một phẩy năm, góc năm mươi độ. Tích có độ dài ba, góc bảy lăm độ: độ dài nhân, góc cộng.'),
    (107.1, 'formulas', 'Mô đun nhân nhau, acgumen cộng nhau. Và nhân với a cộng b i chính là nhân với một ma trận hai nhân hai.'),
    (115.8, 'matrix', 'Nhân với một cộng i chính là nhân với ma trận một, trừ một; một, một. Cả hai cách đều đưa hai cộng i tới một cộng ba i. Cột một là ảnh của số một, cột hai là ảnh của i.'),
    (129.7, 'divide', 'Chia cho một cộng i là làm ngược lại: quay ngược bốn mươi lăm độ và co lại căn hai lần. Điểm một cộng ba i về đúng hai cộng i. Đó là ma trận nghịch đảo.'),
    (142.2, 'conj', 'Số phức liên hợp là phản xạ qua trục thực. z nhân z ngang bằng năm, bằng bình phương độ dài, vì hai góc triệt tiêu. Phản xạ đảo hướng nên không phải phép nhân số phức nào.'),
    (155.2, 'euler', 'Cos theta cộng i sin theta chạy trên đường tròn đơn vị, và ứng với ma trận quay. Quay ba mươi độ rồi bốn mươi lăm độ là quay bảy mươi lăm độ, nên công thức cộng góc của cos chính là phần thực của tích.'),
    (175.6, 'puzzle', 'Câu đố cho bạn: nhân với số w nào thì sau đúng sáu lần là quay về chỗ cũ? Có bao nhiêu số như vậy? Hãy để lại đáp án nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
