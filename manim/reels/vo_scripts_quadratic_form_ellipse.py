"""Lời dẫn tiếng Việt cho reel quadratic-form-ellipse (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/quadratic-form-ellipse_beats.json (1080x1920, 30 fps, dài 196.93 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "quadratic-form-ellipse"
VIDEO = "public/videos/reels/quadratic-form-ellipse.mp4"
DURATION = 196.93

SEGMENTS = [
    (0.0, 'hook', 'Đường này là một elip nằm trên các trục. Nếu thêm số hạng x y thì sao?'),
    (7.6, 'cross', 'Thêm bốn x y. Elip dần bị xoay nghiêng. Trục của nó không còn trùng với trục toạ độ nữa.'),
    (17.7, 'matrix', 'Viết gọn: q bằng x chuyển vị A x, A đối xứng năm, hai, hai, hai.'),
    (23.9, 'principal', 'Trục của elip chính là vectơ riêng của A. Hướng hai, một có trị riêng sáu, nửa trục ngắn một chia căn sáu. Hướng một, trừ hai có trị riêng một, nửa trục dài bằng một. Trị riêng lớn ứng với trục ngắn.'),
    (41.1, 'rotate', 'Xoay cả hình cho trục chính trùng trục toạ độ. Trong hệ toạ độ mới, không còn số hạng chéo: q bằng sáu y một bình phương cộng y hai bình phương.'),
    (51.3, 'levels', 'Các đường mức khác cùng hình dạng, chỉ to nhỏ khác nhau, vì các nửa trục cùng nhân với căn c.'),
    (61.0, 'hyperbola', 'Giờ đổi dấu một trị riêng. Elip bị kéo dài ra, tách thành hai nhánh: một hyperbol. Đỉnh nằm trên trục ứng với trị riêng dương.'),
    (78.5, 'formulas', 'Tóm lại: chéo hoá trực giao A cho các trục chính. Cùng dấu thì elip, trái dấu thì hyperbol.'),
    (89.7, 'rayleigh', 'Cho u chạy trên đường tròn đơn vị và đo q của u. Giá trị lớn nhất là sáu, tại hướng hai, một; nhỏ nhất là một, tại hướng một, trừ hai. Cực đại và cực tiểu chính là hai trị riêng.'),
    (107.6, 'worked', 'Ví dụ: x bình phương cộng xy cộng y bình phương bằng một. Trị riêng ba phần hai và một phần hai, hướng một, một và một, trừ một. Nửa trục căn hai phần ba và căn hai.'),
    (126.0, 'degen', 'Giữ lambda một bằng sáu, cho lambda hai giảm dần. Elip dài ra, tới không thì thành hai đường thẳng song song, rồi âm thì thành hyperbol.'),
    (143.9, 'surface', 'Đồ thị z bằng q là một cái bát; cắt ở độ cao một được đúng elip. Khi một trị riêng âm, bát thành yên ngựa, và lát cắt là hyperbol.'),
    (163.7, 'descent', 'Gradient descent trên q: mỗi bước đi ngược gradient hai A x. Theo hướng trị riêng sáu, bước nhảy qua lại; theo hướng kia, bước co chậm. Elip càng dẹt, hội tụ càng chậm.'),
    (181.13, 'puzzle', 'Câu đố: ba x bình phương cộng hai x y cộng ba y bình phương bằng một. Trục chính theo hướng nào, nửa trục dài bao nhiêu? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
