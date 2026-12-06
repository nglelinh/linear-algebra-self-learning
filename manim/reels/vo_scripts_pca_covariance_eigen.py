"""Lời dẫn tiếng Việt cho reel pca-covariance-eigen (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/pca-covariance-eigen_beats.json (1080x1920, 30 fps, dài 229.6 s).
Mỗi đoạn ứng với một thay đổi hình; phải đọc xong trước mốc kế tiếp, nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "pca-covariance-eigen"
VIDEO = "public/videos/reels/pca-covariance-eigen.mp4"
DURATION = 229.6

SEGMENTS = [
    (0.0, 'hook', 'Hai trăm điểm dữ liệu. Nếu chỉ giữ một số cho mỗi điểm thì sao?'),
    (5.2, 'hook_axis', 'Quay một trục qua tâm. Bóng của các điểm trên trục lúc dài, lúc ngắn.'),
    (15.8, 'hook_q', 'Vậy hướng nào giữ được nhiều thông tin nhất?'),
    (21.6, 'cov_x', 'Đám mây đã có tâm ở gốc. Độ trải theo x là mười, theo y là năm.'),
    (27.1, 'cov_xy', 'Hiệp phương sai bằng sáu. Phần lớn điểm nằm ở góc phần tư một và ba: x lớn thì y cũng thường lớn.'),
    (36.2, 'cov_mat', 'Ghép ba số đó lại, ta được ma trận hiệp phương sai Sigma.'),
    (40.3, 'cov_trace', 'Tổng đường chéo là mười lăm, chính là tổng độ trải của dữ liệu.'),
    (45.3, 'sweep', 'Giờ chiếu mọi điểm lên một trục thử, rồi đo phương sai của hình chiếu. Nó bằng u chuyển vị Sigma u.'),
    (51.4, 'sweep_curve', 'Vẽ phương sai đó theo góc của trục.'),
    (54.2, 'sweep_max', 'Lớn nhất bằng mười bốn, ở góc ba mươi ba phẩy bảy độ.'),
    (62.1, 'sweep_min', 'Nhỏ nhất bằng một, ở hướng vuông góc. Quay hết một vòng, ta được đường cong hình hạt đậu.'),
    (74.3, 'eig_fan', 'Bây giờ cho Sigma tác động lên các vectơ đơn vị.'),
    (78.2, 'eig_ellipse', 'Đường tròn biến thành elip. Gần như mọi mũi tên đều bị lệch hướng.'),
    (84.8, 'eig_two', 'Chỉ có hai hướng giữ nguyên. Hướng ba, hai giãn mười bốn lần. Hướng hai, trừ ba giữ nguyên độ dài.'),
    (90.5, 'eig_def', 'Đó là các vectơ riêng: Sigma v bằng lambda v.'),
    (95.2, 'eig_rayleigh', 'Quay vectơ u và nhìn góc giữa u với Sigma u. Góc này bằng không đúng ở hai hướng riêng.'),
    (108.7, 'eig_why', 'Ở đỉnh phương sai, Sigma u phải cùng hướng với u. Nên hướng phương sai lớn nhất luôn là một vectơ riêng.'),
    (116.1, 'char', 'Tìm lambda: định thức của Sigma trừ lambda I bằng không. Ta được lambda bình phương trừ mười lăm lambda cộng mười bốn.'),
    (124.5, 'char_roots', 'Đường cong cắt trục tại một và mười bốn.'),
    (128.5, 'char_vieta', 'Tổng hai nghiệm là mười lăm, bằng vết. Tích là mười bốn, bằng định thức.'),
    (132.5, 'char_share', 'Hướng chính giữ mười bốn phần mười lăm, khoảng chín mươi ba phần trăm phương sai.'),
    (139.7, 'proj', 'Chiếu mọi điểm xuống trục chính. Mỗi điểm từ hai số còn một số.'),
    (145.8, 'proj_loss', 'Phần bỏ đi là các đoạn vuông góc. Trung bình bình phương của chúng đúng bằng lambda hai, tức là một.'),
    (152.9, 'reg_yx', 'So với hồi quy y theo x. Đường này đo sai số theo chiều dọc, hệ số góc không phẩy sáu.'),
    (159.5, 'reg_xy', 'Hồi quy x theo y đo theo chiều ngang, hệ số góc năm phần sáu.'),
    (166.1, 'reg_pc', 'Trục chính nằm giữa, hệ số góc hai phần ba. Nó đo khoảng cách vuông góc, như Pearson đề xuất năm một chín không một.'),
    (173.4, 'scale', 'Cẩn thận với đơn vị đo. Nếu đổi y sang đơn vị nhỏ hơn mười lần, số đo y nhân mười.'),
    (180.8, 'scale_warn', 'Trục chính gần như dựng đứng, giữ chín mươi chín phẩy năm phần trăm. Do đơn vị, không do dữ liệu.'),
    (185.9, 'scale_std', 'Vì vậy hãy chuẩn hoá: chia mỗi cột cho độ lệch chuẩn của nó. Trục chính về bốn mươi lăm độ, giữ khoảng chín mươi hai phần trăm.'),
    (196.8, 'summary', 'Tóm lại: trừ trung bình, lập ma trận hiệp phương sai, tìm vectơ riêng, rồi chiếu lên vài hướng đầu.'),
    (203.8, 'summary_thm', 'Hướng phương sai lớn nhất là vectơ riêng của lambda lớn nhất. Phần giữ lại là lambda một chia tổng.'),
    (208.8, 'history', 'Ý tưởng có từ Pearson, năm một chín không một. Tên gọi do Hotelling, năm một chín ba ba.'),
    (213.4, 'puzzle', 'Câu đố: Sigma bằng bốn, hai, hai, một. Thành phần chính thứ nhất giữ bao nhiêu phần trăm? Đám mây trông thế nào? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ  ({len(s.split()) / (nxt - t):.1f} từ/giây)")
