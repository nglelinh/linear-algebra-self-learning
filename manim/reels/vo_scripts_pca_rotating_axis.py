"""Lời dẫn tiếng Việt cho reel pca-rotating-axis (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/pca-rotating-axis_beats.json (1080x1920, 30 fps, dài 185.0 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "pca-rotating-axis"
VIDEO = "public/videos/reels/pca-rotating-axis.mp4"
DURATION = 185.0

SEGMENTS = [
    (0.0, 'hook', 'Bốn điểm dữ liệu. Nếu chỉ giữ một số cho mỗi điểm, nên chọn hướng nào?'),
    (7.0, 'center', 'Trừ trung bình một, một để đưa tâm dữ liệu về gốc.'),
    (16.6, 'rotate', 'Quay một trục thử và chiếu các điểm lên trục. Đo độ trải của các hình chiếu bằng phương sai. Đồ thị bên dưới vẽ phương sai theo góc của trục.'),
    (41.0, 'principal', 'Lớn nhất bằng sáu ở bốn mươi lăm độ: thành phần chính v một. Nó giải thích chín mươi phần trăm phương sai.'),
    (50.4, 'scores', 'Giữ một số cho mỗi điểm: toạ độ hình chiếu lên v một. Điểm số là ba, ba, trừ ba, trừ ba, chia căn hai. Đường này cũng là đường khớp tốt nhất theo khoảng cách vuông góc.'),
    (63.8, 'formulas', 'Tóm lại: trừ trung bình, lập hiệp phương sai C, lấy vectơ riêng của C. Thành phần chính là hướng có phương sai lớn nhất.'),
    (75.0, 'matrix', 'Tính C từng bước. Bốn điểm đã trừ trung bình. Tổng x bình phương là mười, y bình phương là mười, tích xy là tám. Chia cho ba. Trị riêng là sáu và hai phần ba: trục chính giữ chín mươi phần trăm.'),
    (98.3, 'cloud', 'Một trăm sáu mươi điểm. Quay trục thử và đo phương sai của hình chiếu. Lớn nhất ở hướng v một. Elip hiệp phương sai có nửa trục căn lambda theo hai trục chính.'),
    (117.2, 'compress', 'Nén hai chiều về một: chiếu mỗi điểm lên v một, mỗi điểm chỉ còn một số. Sai số bình phương trung bình đúng bằng lambda hai, phần phương sai bị bỏ.'),
    (129.2, 'pca3d', 'Ba chiều: một trăm hai mươi điểm như chiếc bánh dẹt. Ba thành phần chính; v ba rất ngắn. Giữ v một và v hai, nén ba số còn hai mà gần như không mất gì.'),
    (153.3, 'recon', 'Quay lại bốn điểm ban đầu. Mỗi điểm chỉ giữ một số z, rồi dựng lại bằng z nhân v một. Mỗi sai số có bình phương độ dài không phẩy năm. Tổng là hai, chia ba được hai phần ba, đúng bằng lambda hai.'),
    (169.2, 'puzzle', 'Câu đố: ba điểm đã trừ trung bình, không, trừ một; trừ một, không; một, một. Thành phần chính thứ nhất theo hướng nào? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
