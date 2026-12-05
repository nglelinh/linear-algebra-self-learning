"""Lời dẫn tiếng Việt cho reel layer-warps-grid (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/layer-warps-grid_beats.json (1080x1920, 30 fps, dài 182.17 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "layer-warps-grid"
VIDEO = "public/videos/reels/layer-warps-grid.mp4"
DURATION = 182.17

SEGMENTS = [
    (0.0, 'hook', 'Bài XOR: hai điểm xanh nhạt nhãn không, hai điểm vàng nhãn một. Không đường thẳng nào tách được hai nhãn.'),
    (10.1, 'affine', 'Bước một, phần afin: x qua W x cộng b, với W bằng một một một một, b bằng không trừ một. Lưới bị ép dẹp về một đường vì W có hạng một.'),
    (22.7, 'relu', 'Bước hai, ReLU bằng max của t và không, áp dụng trên từng toạ độ: gập phần âm về không. Không gian bị gập lại.'),
    (32.8, 'separate', 'Trong không gian ẩn h, đường thẳng h một trừ hai h hai bằng một phần hai tách được hai nhãn.'),
    (40.3, 'norelu', 'Bỏ ReLU thì chỉ còn phép afin, lưới vẫn thẳng. Chồng nhiều lớp afin vẫn chỉ là một phép afin, không tách được XOR.'),
    (53.4, 'formulas', 'Tóm tắt: ánh xạ afin rồi phi tuyến. Chính ReLU tạo ra chỗ gấp, nên lớp nơ-ron mới tách được XOR.'),
    (64.6, 'table', 'Tính từng bước cho bốn điểm. Phần afin đưa không, không tới không, trừ một. ReLU gập về không, không. Hai điểm vàng cùng tới một, không. Cột y mũ cho không, một, một, không: khớp nhãn.'),
    (87.8, 'batch', 'Dạng theo lô: xếp bốn mẫu thành ma trận X. Z bằng X nhân W chuyển vị cộng b. Rồi H bằng ReLU của Z, và y mũ bằng H nhân w. Một phép nhân ma trận cho mọi mẫu.'),
    (103.97, 'norelu2', 'Bỏ ReLU thì y mũ bằng hai trừ x một trừ x hai, cho hai, một, một, không. Sai ở điểm không, không. Đó là một hàm afin, biên quyết định là đường thẳng.'),
    (120.27, 'grad', 'Khi huấn luyện, gradient theo W là tích ngoài delta nhân x chuyển vị: một ma trận hạng một. Lan truyền ngược qua lớp là nhân với W chuyển vị.'),
    (140.27, 'fold', 'Một lớp khác, W khả nghịch: lưới vuông thành lưới hình bình hành. ReLU gập vùng âm lên các trục, cả mặt phẳng dồn vào góc phần tư dương. Chồng nhiều lớp, gập đi gập lại.'),
    (166.37, 'puzzle', 'Câu đố: với lớp trên, điểm x bằng hai, trừ một được đưa tới h nào? Vì sao bỏ ReLU thì không tách được XOR? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
