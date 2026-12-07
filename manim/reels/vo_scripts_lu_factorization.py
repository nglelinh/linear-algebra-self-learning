"""Lời dẫn tiếng Việt cho reel lu-factorization (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/lu-factorization_beats.json (1080x1920, 30 fps, dài 221.1 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "lu-factorization"
VIDEO = "public/videos/reels/lu-factorization.mp4"
DURATION = 221.1

SEGMENTS = [
    (0.0, 'hook', 'Một khung thép chịu năm mươi trường hợp tải. Cùng một ma trận A, năm mươi vế phải khác nhau. Khử Gauss lại từ đầu cho từng trường hợp là làm đi làm lại cùng một việc. Ý tưởng: khử A một lần, ghi lại các bước.'),
    (21.6, 'elim', 'Khử Gauss, và mỗi hệ số nhân được ghi vào L. Hàng hai trừ hai lần hàng một: hệ số hai. Hàng ba cộng hàng một: hệ số trừ một. Rồi hàng ba cộng hàng hai: lại trừ một. U là tam giác trên, L là tam giác dưới chứa các hệ số nhân.'),
    (43.4, 'check', 'Kiểm tra: hàng ba của L nhân với U. Trừ một lần hàng một, trừ một lần hàng hai, cộng hàng ba của U, ra đúng trừ hai, bảy, hai. L nhân U bằng A.'),
    (56.1, 'elem', 'Mỗi bước khử là một ma trận sơ cấp. Nhân trái với E hai một của trừ hai là trừ hai lần hàng một khỏi hàng hai. Nghịch đảo của nó cộng lại hai lần, và tích của hai ma trận đó là ma trận đơn vị.'),
    (71.8, 'buildL', 'L là tích các nghịch đảo. Nhân từng ma trận nghịch đảo, mỗi hệ số nhân rơi đúng vào một ô của L mà không trộn vào nhau.'),
    (91.8, 'geo', 'Về hình học, A bằng L nhân U là hai phép biến đổi nối nhau. U trượt ngang, rồi L trượt dọc. Hai phép trượt đều giữ diện tích, nên định thức của A bằng một.'),
    (120.4, 'solve', 'Giải A x bằng b qua hai lần thế. Thế xuôi L y bằng b, từ trên xuống: y một bằng năm, y hai bằng trừ mười hai, y ba bằng hai. Rồi thế ngược U x bằng y, từ dưới lên: x ba bằng hai, x hai bằng một, x một bằng một. Kiểm tra A nhân x ra đúng b.'),
    (154.7, 'cost', 'Với ma trận cấp một nghìn, mỗi lần khử tốn khoảng ba trăm ba mươi ba triệu phép nhân. Năm mươi vế phải: một phẩy bảy nhân mười mũ mười. LU khử một lần rồi thế năm mươi lần, nhanh hơn khoảng bốn mươi ba lần. Vì vậy thư viện giải hệ bằng LU.'),
    (174.2, 'pivot', 'Khi chốt bằng không, phải đổi hàng. Gom mọi phép đổi hàng vào ma trận hoán vị P, làm trước. Khi đó P A bằng L U, và mọi ma trận khả nghịch đều có phân rã dạng này.'),
    (197.0, 'puzzle', 'Câu đố: A bằng hai, một; sáu, bảy. Hệ số nhân bằng bao nhiêu? Tìm L và U, rồi từ U suy ra định thức. Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
