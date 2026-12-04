"""Lời dẫn tiếng Việt cho reel fibonacci-power (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/fibonacci-power_beats.json (1080x1920, 30 fps, dài 124.6 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "fibonacci-power"
VIDEO = "public/videos/reels/fibonacci-power.mp4"
DURATION = 124.6

SEGMENTS = [
    (0.0, 'hook', 'Không, một, một, hai, ba, năm, tám... Mỗi số bằng tổng hai số trước. Đó là dãy Fibonacci.'),
    (9.0, 'vector', 'Ghép hai số liên tiếp thành một vectơ. Bước tiếp theo chỉ là nhân với một ma trận A: một, một, một, không.'),
    (17.6, 'iterate', 'Nhân A lặp lại, mỗi lần nhảy sang điểm kế tiếp. Tính F một trăm chỉ là tính A mũ một trăm.'),
    (26.7, 'eigendir', 'Các điểm dồn dần về một đường thẳng. Đó là hướng riêng phi, một, của A.'),
    (34.4, 'zigzag', 'Nhìn kỹ: các điểm nằm xen kẽ hai bên đường riêng, và khoảng cách nhỏ dần.'),
    (45.2, 'ratio', 'Vì thế tỷ số hai số Fibonacci liên tiếp tiến về phi, khoảng một phẩy sáu một tám: tỷ lệ vàng.'),
    (54.3, 'charpoly', 'Vì sao là phi? Phương trình đặc trưng là lam đa bình phương trừ lam đa trừ một bằng không, có hai nghiệm phi và psi. Psi có độ lớn nhỏ hơn một.'),
    (65.6, 'power', 'Phép lặp luỹ thừa: nhân A rồi chuẩn hoá độ dài về một. Mũi tên lắc qua lại, rồi dừng ở hướng riêng trội.'),
    (83.8, 'binet', 'Chéo hoá A bằng P D P trừ một, nên A mũ k bằng P D mũ k P trừ một. Bỏ phần psi mũ k, được công thức Binet: F k là số nguyên gần phi mũ k chia căn năm nhất.'),
    (97.6, 'formulas', 'Tóm lại: dãy truy hồi là luỹ thừa ma trận, và trị riêng trội quyết định hành vi dài hạn.'),
    (108.8, 'puzzle', 'Câu đố: F hai mươi bằng sáu nghìn bảy trăm sáu mươi lăm. Hãy đoán F hai mươi mốt bằng tỷ lệ vàng. Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
