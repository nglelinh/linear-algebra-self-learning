"""Lời dẫn tiếng Việt cho reel similar-matrices (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/similar-matrices_beats.json (1080x1920, 30 fps, dài 192.5 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "similar-matrices"
VIDEO = "public/videos/reels/similar-matrices.mp4"
DURATION = 192.5

SEGMENTS = [
    (0.0, 'hook', 'Ma trận A bằng hai, một; một, hai. Thử hai vectơ đặc biệt: A nhân một, một ra ba, ba; A nhân một, trừ một ra chính nó. Vậy A giãn gấp ba theo đường y bằng x, giữ nguyên đường y bằng trừ x. Khung dưới tính theo cơ sở B: ở đó chỉ còn giãn ba lần theo trục một.'),
    (19.7, 'formula', 'Công thức: ma trận theo cơ sở B bằng P nghịch đảo nhân A nhân P, đọc từ phải sang trái. P có hai cột là b một và b hai. Muốn biết A làm gì, đi đường vòng qua toạ độ B. Bước một, P nghịch đảo đổi toạ độ chuẩn sang toạ độ B. Bước hai, đường chéo ba, một giãn theo hai trục B. Bước ba, P đưa về toạ độ chuẩn. Ba bước nối nhau cho đúng A.'),
    (48.6, 'invariant', 'Hai ma trận đồng dạng cùng ghi một phép biến đổi nên giữ nguyên định thức, vết và hạng. Định thức bốn trừ một bằng ba, bằng ba nhân một. Vết hai cộng hai bằng ba cộng một bằng bốn.'),
    (61.8, 'project', 'Phép chiếu lên đường y bằng hai x. b một nằm trên đường thì giữ nguyên, b hai vuông góc thì về không. Ma trận theo B là đường chéo một, không; A bằng một phần năm của một, hai; hai, bốn. Định thức không, vết một.'),
    (78.5, 'reflect', 'Phản xạ qua cùng đường: giữ b một, đổi dấu b hai, nên ma trận theo B là đường chéo một, trừ một. A bằng một phần năm của trừ ba, bốn; bốn, ba. Định thức trừ một vì lật hướng, vết bằng không.'),
    (95.3, 'power', 'Luỹ thừa. Trong cơ sở B, nhân thêm một lần A chỉ là nhân thêm đường chéo ba, một. Vẽ A chia ba mũ k cho vừa khung: phần theo b hai co dần, cờ bị ép xuống đường y bằng x. A mũ mười có hai mươi chín nghìn năm trăm hai mươi lăm trên đường chéo. Chỉ cần luỹ thừa hai số trên đường chéo, rồi đổi lại toạ độ.'),
    (128.0, 'anybasis', 'Chọn cơ sở khác thì ma trận khác, nhưng vẫn đồng dạng. Quay b hai từ một, trừ một sang một, không: các phần tử đổi, nhưng vết luôn bằng bốn và định thức luôn bằng ba. Chỉ khi b hai là một, trừ một ta mới có đường chéo.'),
    (144.4, 'trace', 'Vì sao vết không đổi? X là P nghịch đảo, Y là A P. X nhân Y là đường chéo ba, một, vết bốn. Y nhân X bằng A, vết cũng bốn. Đổi thứ tự thì tích khác, vết vẫn bằng nhau.'),
    (157.1, 'stress', 'Ứng dụng: trục chính của ứng suất trong tấm thép. Ma trận ứng suất năm, hai; hai, hai. Quay trục một góc theta, ứng suất đổi. Tại hai mươi sáu phẩy năm mươi bảy độ, ứng suất cắt bằng không, còn sáu và một, chính là trị riêng. Vết và định thức giữ nguyên.'),
    (177.7, 'puzzle', 'Câu đố: A bằng bốn, một; hai, ba, và cơ sở B gồm một, một và một, trừ hai. Tính ma trận theo cơ sở B bằng P nghịch đảo A P. Đối chiếu vết và định thức của hai ma trận. Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
