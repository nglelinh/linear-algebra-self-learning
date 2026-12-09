"""Lời dẫn tiếng Việt cho reel la_0305_transpose_symmetric_block.py: Chuyển vị, đối xứng và ma trận khối."""

# (start_sec, narration)
SEGMENTS = [
    (0.50, "Điều gì xảy ra khi ta lật một ma trận qua đường chéo chính của nó?"),
    (4.90, "Phần một: ba cấu trúc ma trận đặc biệt gắn liền với phép chuyển vị."),
    (12.60, "Ma trận đối xứng có S chuyển vị bằng chính S. Mọi ma trận A T A trong thống kê và PCA đều luôn đối xứng."),
    (22.00, "Ma trận phản đối xứng có K chuyển vị bằng trừ K, đường chéo chính bằng không và mọi tích x T K x luôn bằng không."),
    (31.40, "Ma trận khối cho phép cắt ma trận lớn thành các khối con rồi nhân như phần tử thường, tiết kiệm rất nhiều phép tính."),
    (41.60, "Phần hai: hoạt ảnh lật qua đường chéo và tách một ma trận bất kỳ thành tổng đối xứng cộng phản đối xứng."),
    (48.30, "Lấy ma trận A gồm một, bốn, hai, ba. Đường chéo chính giữ nguyên là một và ba."),
    (52.20, "Đổi chỗ hai phần tử bốn và hai qua đường chéo, ta thu được ma trận chuyển vị A T."),
    (58.50, "Bây giờ lấy trung bình cộng của A và A T được ma trận đối xứng S gồm một, ba, ba, ba."),
    (64.50, "Lấy một nửa hiệu của A trừ A T được ma trận phản đối xứng K gồm không, một, trừ một, không. Cộng S và K lại ra đúng A ban đầu."),
    (73.20, "Phần ba: nhân và nghịch đảo theo khối cho ma trận bốn nhân bốn."),
    (80.40, "Chia A và B thành các khối hai nhân hai chứa ma trận không và ma trận đơn vị I."),
    (89.80, "Nhân theo khối chỉ cần tính A một một cộng C và hai lần C, thay vì sáu mươi bốn phép nhân số thông thường."),
    (99.20, "Với ma trận khối chéo, nghịch đảo của cả ma trận lớn chính là ghép các nghịch đảo của từng khối con trên đường chéo."),
    (109.40, "Phần bốn: tại sao ma trận đối xứng lại là vua trong học máy và vật lý?"),
    (116.60, "Với mọi bảng dữ liệu A, tích A T A luôn vuông và đối xứng, đảm bảo trị riêng luôn thực."),
    (126.00, "Trong dạng toàn phương x T A x, phần phản đối xứng triệt tiêu hoàn toàn, chỉ còn phần đối xứng quyết định hình học."),
    (135.40, "Trên GPU hiện đại, phép nhân ma trận được chia thành từng khối nhỏ để vừa khít bộ nhớ siêu nhanh trên chip."),
    (145.60, "Phần năm: câu hỏi tự kiểm nhanh."),
    (152.30, "Cho ma trận A cỡ bốn nhân bảy bất kỳ. Tích A T A có kích thước bao nhiêu và có luôn đối xứng không?"),
    (164.20, "A chuyển vị cỡ bảy nhân bốn nhân A cỡ bốn nhân bảy cho kết quả cỡ bảy nhân bảy, và luôn luôn đối xứng."),
]
