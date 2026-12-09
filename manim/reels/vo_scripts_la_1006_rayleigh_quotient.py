"""Lời dẫn tiếng Việt cho reel la_1006_rayleigh_quotient.py: Thương Rayleigh và cực trị có ràng buộc."""

SEGMENTS = [
    (0.40, "Trên đường tròn đơn vị, hướng nào khiến một dạng toàn phương vươn cao nhất và thấp nhất? Thương Rayleigh gắn kết trực tiếp tối ưu hóa với trị riêng!"),
    (4.60, "Phần một: quét véc tơ đơn vị x quanh đường tròn và đo giá trị thương Rayleigh."),
    (10.00, "Với ma trận năm, hai và hai, hai có trị riêng sáu và một, khi ta xoay x quanh đường tròn đơn vị, giá trị R x luôn dao động nằm gọn giữa trị riêng nhỏ nhất một và lớn nhất sáu."),
    (24.00, "Nó chạm đỉnh sáu đúng lúc x trùng hướng riêng q một, và chạm đáy một khi đi qua hướng riêng vuông góc q hai."),
    (43.00, "Phần hai: tại sao lại có giới hạn đẹp như vậy?"),
    (48.50, "Khi biểu diễn x trong cơ sở trực chuẩn các véc tơ riêng, x chuyển vị A x biến thành tổng lam đa i nhân y i bình. Vì tổng các y i bình luôn bằng một, thương Rayleigh thực chất là trung bình có trọng số của các trị riêng!"),
    (64.00, "Muốn đạt cực đại, ta dồn toàn bộ một trăm phần trăm trọng số vào trị riêng lớn nhất. Muốn đạt cực tiểu, ta dồn toàn bộ vào trị riêng nhỏ nhất."),
    (80.50, "Phần ba: ràng buộc trực giao và định lý cho các trị riêng tiếp theo."),
    (86.50, "Trong không gian ba chiều, nếu cấm không cho x đi theo hướng q một bằng ràng buộc x vuông góc q một, thì véc tơ x buộc phải nằm trên mặt phẳng xích đạo."),
    (101.00, "Lúc này trọng số y một bị khóa bằng không, nên giá trị lớn nhất mới trên xích đạo rơi xuống đúng bằng trị riêng lớn thứ hai lam đa hai!"),
    (118.00, "Phần bốn: nền tảng của PCA và phép hội tụ bậc hai kỳ diệu."),
    (124.00, "Trong phân tích thành phần chính PCA, trục đầu tiên tối đa hóa phương sai u chuyển vị C u chính là véc tơ riêng lớn nhất; trục thứ hai vuông góc với nó là trị riêng thứ hai."),
    (138.50, "Đặc biệt, nếu véc tơ x chỉ xấp xỉ véc tơ riêng với sai số epsilon, thì thương Rayleigh chính xác tới bậc hai epsilon bình phương — sai số một phần trăm cho độ chính xác một phần vạn!"),
    (155.00, "Phần năm: cảnh báo quan trọng khi ma trận không đối xứng."),
    (162.00, "Xét ma trận không, bốn và không, không có cả hai trị riêng đều bằng không. Nhưng tại hướng một phần căn hai, một phần căn hai, thương Rayleigh lại bằng hai, lớn hơn hẳn trị riêng! Đó là vì giả thiết đối xứng là bắt buộc; thực chất R x luôn đo trị riêng của phần đối xứng A cộng A chuyển vị chia hai."),
]
