# -*- coding: utf-8 -*-
"""Voiceover segments for la_0508_jpeg_dct (no chapter/lesson numbers)."""

SEGMENTS = [
    (
        "s01",
        "Một bức ảnh chụp bằng điện thoại kích thước một nghìn bốn trăm bốn mươi nhân một nghìn bốn trăm sáu mươi tám điểm ảnh ở dạng thô tốn hơn sáu phẩy ba bốn mê-ga-bai. Nhưng khi lưu thành file Gi-péc, dung lượng chỉ còn khoảng bốn trăm sáu mươi bảy ki-lô-bai, tức chỉ bảy phần trăm ban đầu, mà mắt thường khó nhận ra khác biệt.",
        "Ảnh thô 1440×1468 ≈ 6,34 MB, nhưng JPEG chỉ còn ~467 KB (7%) mà mắt thường khó phân biệt.",
    ),
    (
        "s02",
        "Bí mật của Gi-péc nằm ở hai phép đổi cơ sở liên tiếp: một phép trong không gian ba chiều để tách độ sáng khỏi màu sắc, và một phép trong không gian tám chiều để gom năng lượng tín hiệu về các tần số thấp.",
        "Bí mật JPEG: hai phép đổi cơ sở liên tiếp trong ℝ³ (màu) và ℝ⁸ (tần số khối 8×8).",
    ),
    (
        "s03",
        "Trong hệ màu Đỏ, Lục, Lam, ba kênh thay đổi mạnh cùng nhau. Nhưng mắt người nhạy với độ sáng gấp nhiều lần so với sắc độ. Vì vậy, ta đổi sang cơ sở Y, C b, C r với công thức Y bằng không phẩy hai chín chín R cộng không phẩy năm tám bảy G cộng không phẩy một một bốn B.",
        "Đổi cơ sở RGB → YCbCr: Y = 0,299R + 0,587G + 0,114B (mắt nhạy độ sáng Y hơn sắc độ).",
    ),
    (
        "s04",
        "Ví dụ với màu đỏ thuần hai năm lăm, không, không, tọa độ mới xấp xỉ bảy mươi sáu phẩy hai lăm, âm bốn mươi ba phẩy không ba, và một trăm hai mươi bảy phẩy năm. Còn màu trắng hai năm lăm, hai năm lăm, hai năm lăm biến thành hai năm lăm, không, không vì nó nằm đúng trên trục độ sáng v một.",
        "Đỏ (255, 0, 0) → (76,25; -43,03; 127,50). Trắng (255, 255, 255) → (255, 0, 0).",
    ),
    (
        "s05",
        "Tiếp theo, ảnh được chia thành các khối vuông tám nhân tám. Ta dùng cơ sở Biến đổi Cô-sin rời rạc gồm tám véc-tơ dao động từ chậm đến nhanh. Điều kỳ diệu là tám véc-tơ này đôi một trực giao, và ma trận tích P chuyển vị nhân P là ma trận đường chéo tám, bốn, bốn, bốn, bốn, bốn, bốn, bốn.",
        "Cơ sở DCT trên ℝ⁸ đôi một trực giao: PᵀP = diag(8, 4, 4, 4, 4, 4, 4, 4).",
    ),
    (
        "s06",
        "Nhờ tính trực giao, ta không cần khử Gau để tìm ma trận nghịch đảo mà chỉ cần nhân chuyển vị rồi chia tám cho hệ số đầu tiên và chia bốn cho bảy hệ số còn lại. Hệ số F không chính là trung bình cộng của tám giá trị độ sáng.",
        "Nghịch đảo siêu nhanh: P⁻¹ = D⁻¹Pᵀ. Hệ số DC F₀ bằng đúng trung bình cộng 8 điểm.",
    ),
    (
        "s07",
        "Thử trên bốn điểm độ sáng biến thiên nhẹ một trăm, một trăm linh hai, chín mươi tám, một trăm: ta thu được F không bằng một trăm, F một xấp xỉ không phẩy bảy bảy, F hai bằng không và F ba xấp xỉ âm một phẩy tám lăm. Khi giữ chỉ hai hệ số đầu, sai số tối đa chưa tới hai đơn vị.",
        "Với x = (100, 102, 98, 100): F₀ = 100, F₁ ≈ 0,77, F₂ = 0, F₃ ≈ -1,85.",
    ),
    (
        "s08",
        "Trên một cột tám điểm ảnh thực tế có trung bình một trăm năm mươi mốt phẩy sáu hai lăm, sáu hệ số đầu đã chứa gần như toàn bộ thông tin. Làm tròn về số nguyên và gán F sáu, F bảy bằng không rồi tái tạo lại, sai số trên thang hai năm lăm chỉ từ âm một phẩy sáu tám đến không phẩy bốn ba.",
        "Cột thực 8 điểm: gán F₆ = F₇ = 0, sai số tái tạo chỉ trong [-1,68; +0,43] trên thang 255.",
    ),
    (
        "s09",
        "Trên cả khối tám nhân tám, ta áp dụng biến đổi hai chiều F bằng P nghịch đảo nhân X nhân P nghịch đảo chuyển vị rồi lượng tử hóa. Với ngưỡng bằng hai, chỉ còn mười hai trên sáu mươi tư hệ số khác không, tức mười tám phẩy bảy lăm phần trăm. Tăng ngưỡng lên bốn, chỉ giữ lại năm hệ số, khoảng bảy phẩy tám phần trăm, nhưng nếu nén quá mạnh sẽ lộ viền ô vuông.",
        "DCT 2D: τ = 2 giữ 12/64 (18,75%) hệ số; τ = 4 giữ 5/64 (7,81%), dễ lộ viền ô 8×8.",
    ),
    (
        "s10",
        "So với nén ảnh bằng phân rã giá trị kỳ dị ét-vê-đê vốn dùng cơ sở thích nghi theo từng ảnh và phải lưu cả cơ sở đó, Gi-péc dùng cơ sở cô-sin cố định nên bên giải mã biết sẵn và xử lý từng khối cực nhanh. Đổi đúng cơ sở chính là cách đại số tuyến tính biến ảnh nặng thành nhẹ.",
        "JPEG dùng cơ sở cố định siêu nhanh trên khối 8×8; SVD dùng cơ sở thích nghi tối ưu toàn cục.",
    ),
]
