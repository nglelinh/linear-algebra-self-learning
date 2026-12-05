"""Lời dẫn tiếng Việt cho reel perspective-cube (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/perspective-cube_beats.json (1080x1920, 30 fps, dài 188.6 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "perspective-cube"
VIDEO = "public/videos/reels/perspective-cube.mp4"
DURATION = 188.6

SEGMENTS = [
    (0.0, 'hook', 'Tia sáng từ vật đi qua lỗ kim của camera. Ta đặt một màn ảnh ảo phía trước lỗ kim.'),
    (8.8, 'screen', 'Màn ảnh ảo ở z bằng f bằng hai. Tam giác đồng dạng cho x phẩy bằng f nhân x chia z.'),
    (16.3, 'cube', 'Khối hộp: mặt trước z bằng bốn, mặt sau z bằng sáu. Ảnh mặt trước một phần hai, mặt sau một phần ba.'),
    (24.2, 'image', 'Nhìn thẳng vào màn ảnh: hai hình vuông, mặt sau nhỏ hơn, nối nhau bằng bốn cạnh.'),
    (32.3, 'vanish', 'Kéo dài bốn cạnh nối hai mặt: chúng gặp nhau tại một điểm, gọi là điểm tụ.'),
    (40.3, 'farther', 'Dời khối hộp ra xa: ảnh nhỏ dần và co về phía điểm tụ.'),
    (53.4, 'pixel', 'Đổi sang pixel: nhân tiêu cự tám trăm, cộng tâm ảnh. Điểm ở z bằng bốn cho bảy trăm bốn mươi, ba trăm hai mươi. Ở z bằng tám, gần tâm hơn.'),
    (63.5, 'formulas', 'Tóm lại: chia cho z là bước phi tuyến duy nhất. Trong toạ độ thuần nhất, chỉ cần chia cho W ở cuối.'),
    (74.7, 'orbit', 'Xoay khối lập phương trước camera. Mỗi đỉnh chia cho z: cạnh gần to hơn cạnh xa, và các cạnh song song hội tụ.'),
    (92.9, 'dolly', 'Dolly zoom: lùi camera và tăng tiêu cự để mặt trước giữ nguyên cỡ. Mặt sau phình to dần: ảnh phẳng hơn.'),
    (110.4, 'rails', 'Đường ray: hai ray song song tụ về điểm tụ. Tàu chạy tới, tà vẹt lớn dần, nhưng điểm tụ đứng yên.'),
    (130.8, 'twopt', 'Xoay khối bốn lăm độ: hai họ cạnh nằm ngang tụ về hai điểm trên đường chân trời, tại tang và trừ cotang của góc xoay. Xoay khối, hai điểm tụ trượt theo.'),
    (150.2, 'kmat', 'Ma trận camera K: nhân K với P rồi chia cho thành phần cuối, được bảy trăm bốn mươi, ba trăm hai mươi. Khoảng cách gấp đôi thì ảnh nhỏ một nửa.'),
    (172.8, 'puzzle', 'Câu đố: cùng camera f bằng hai, điểm P bằng một, một, năm. Ảnh của P ở đâu? Nếu dời P ra z bằng mười thì sao? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
