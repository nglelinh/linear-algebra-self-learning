"""Lời dẫn tiếng Việt cho reel diagonalization-eigenbasis (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/diagonalization-eigenbasis_beats.json (1080x1920, 30 fps, dài 189.8 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "diagonalization-eigenbasis"
VIDEO = "public/videos/reels/diagonalization-eigenbasis.mp4"
DURATION = 189.8

SEGMENTS = [
    (0.0, 'hook', 'Ma trận đường chéo thì dễ. D bằng đường chéo năm, hai kéo trục x gấp năm, trục y gấp hai, và D mũ một trăm chỉ là luỹ thừa từng số. Ma trận thường thì rối: A bằng bốn, một; hai, ba làm lưới xiên và lệch, khó đoán A mũ một trăm. Câu hỏi: có hệ trục nào khiến A đơn giản như D không?'),
    (23.1, 'eigen', 'Tìm vectơ v mà A v cùng phương với v. A v một bằng năm lần v một, A v hai bằng hai lần v hai. Trị riêng năm và hai, hai vectơ riêng độc lập.'),
    (36.0, 'eigengrid', 'Các đường song song với v một và v hai làm thành lưới xiên. Áp dụng A, mỗi ô bị kéo dọc v một gấp năm và dọc v hai gấp hai. Trong toạ độ này A chính là đường chéo năm, hai: A bằng P D P nghịch đảo.'),
    (56.2, 'power', 'Lặp x thành A x. Điểm đầu x không bằng một, không, bằng hai phần ba v một cộng một phần ba v hai. Phần v một tăng nhanh hơn nhiều, nên hướng của mũi tên vàng dần tới bốn mươi lăm độ, đúng hướng v một.'),
    (76.9, 'decouple', 'Đổi sang toạ độ riêng y bằng P nghịch đảo x thì hai dãy số độc lập. Trên thang logarit, y một tăng gấp năm mỗi bước, y hai chỉ gấp hai. Hai biến không ảnh hưởng nhau, mỗi biến là một dãy nhân đều.'),
    (94.6, 'count', 'Đếm hướng riêng bằng cách quay vectơ u nửa vòng và vẽ sin góc giữa u và A u. Mỗi lần chạm không là một hướng riêng. Với A có hai lần chạm không: hai hướng riêng độc lập. Phép trượt hai, một; không, hai chỉ chạm một lần, thiếu hướng riêng thứ hai nên không chéo hoá được. Phép quay chín mươi độ không bao giờ chạm, không có hướng riêng thực. Cần đủ n vectơ riêng độc lập thì mới chéo hoá được.'),
    (126.9, 'three', 'Ma trận ba nhân ba toàn hai và một có trị riêng một bội hai, bốn bội một. Mặt phẳng riêng hai chiều và đường một, một, một cho ba vectơ riêng: vẫn chéo hoá được.'),
    (140.0, 'flow', 'Ứng dụng: hệ phương trình vi phân x phẩy bằng A x. Hai phương trình dính nhau. Đổi sang toạ độ riêng thì y một phẩy bằng năm y một, y hai phẩy bằng hai y hai: tách rời, nghiệm là e mũ năm t và e mũ hai t. Vòng tròn điểm đầu bị kéo thành elip, quỹ đạo uốn dần rồi chạy song song với v một. Giải hệ dính nhau khó, giải hệ tách rời dễ: cùng một ý tưởng chéo hoá.'),
    (169.4, 'puzzle', 'Câu đố: P gồm một, một; một, hai và D bằng đường chéo hai, trừ một. Tính A bằng P D P nghịch đảo. Giá trị định thức và vết của A là bao nhiêu? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
