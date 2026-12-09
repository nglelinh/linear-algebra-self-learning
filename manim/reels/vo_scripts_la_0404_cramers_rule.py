"""Lời dẫn tiếng Việt cho reel la_0404_cramers_rule.py: Quy tắc Cramer."""

# (start_sec, narration)
SEGMENTS = [
    (0.40, "Tại sao nghiệm của hệ phương trình tuyến tính lại có thể viết gọn thành tỉ số của hai định thức?"),
    (4.90, "Phần một: trực giác hình học bằng diện tích trong mặt phẳng hai chiều."),
    (11.60, "Xét hình bình hành dựng trên hai cột a một và a hai của ma trận A. Diện tích có dấu của nó chính là định thức của A."),
    (18.60, "Bây giờ ta kéo dài véc tơ a một thành x một lần a một. Khi đó diện tích hình bình hành cũng được nhân lên đúng x một lần."),
    (26.60, "Tiếp theo, ta trượt đầu mút thêm x hai lần a hai theo phương song song với a hai để tạo thành vế phải b. Phép trượt không làm thay đổi diện tích."),
    (35.80, "Do đó diện tích hình bình hành dựng trên b và a hai đúng bằng x một lần định thức A, suy ra ngay x một bằng định thức A một của b chia định thức A."),
    (44.90, "Phần hai: quan sát hoạt ảnh thay cột bằng quy tắc Cramer cho hệ ba phương trình ba ẩn."),
    (51.60, "Ma trận hệ số A có định thức bằng sáu khác không, và cột vế phải b là bảy, năm, bốn."),
    (55.30, "Thay cột một của A bằng vế phải b, ta tính được định thức A một bằng sáu, nên x một bằng sáu chia sáu bằng một."),
    (63.90, "Thay cột hai của A bằng vế phải b, định thức A hai bằng mười hai, suy ra x hai bằng mười hai chia sáu bằng hai."),
    (72.50, "Thay cột ba của A bằng vế phải b, định thức A ba bằng mười tám, suy ra x ba bằng mười tám chia sáu bằng ba."),
    (81.10, "Vậy nghiệm duy nhất là một, hai, ba. Thay ngược lại vào hệ ba phương trình đều khớp hoàn toàn."),
    (88.60, "Phần ba: biện luận hệ phương trình có tham số m bằng quy tắc Cramer."),
    (96.00, "Khi m khác cộng trừ một thì định thức A bằng m bình trừ một khác không, hệ có nghiệm duy nhất x bằng y bằng một trên m cộng một."),
    (105.10, "Khi m bằng âm một, định thức A bằng không nhưng D x bằng âm hai khác không. Hệ dẫn đến không bằng âm hai vô lý, nên hệ vô nghiệm."),
    (114.20, "Còn khi m bằng một, mọi định thức đều bằng không. Quy tắc Cramer không đủ kết luận, ta phải khử Gauss và thấy hai phương trình trùng nhau, có vô số nghiệm."),
    (123.90, "Phần bốn: khi nào nên dùng và khi nào cần tránh quy tắc Cramer."),
    (131.30, "Trong kinh tế học và mạch điện, công thức tường minh giúp đọc thẳng đạo hàm độ nhạy của nghiệm theo từng biến ngoại sinh như thuế hay điện áp."),
    (140.20, "Ngoài ra, khi định thức A rất gần không, chẳng hạn không phẩy không một, một nhiễu cực nhỏ ở vế phải cũng làm nghiệm nhảy vọt rất mạnh."),
    (149.10, "Tuyệt đối không dùng Cramer để giải hệ lớn vì phải tính n cộng một định thức, tốn bậc n mũ bốn, chậm hơn và kém ổn định số hơn nhiều so với khử Gauss."),
    (158.60, "Phần năm: câu hỏi tự kiểm nhanh."),
    (165.50, "Một hệ A x bằng b cỡ ba nhân ba có định thức A bằng không nhưng định thức A một của b bằng năm khác không. Hệ này có nghiệm duy nhất, vô số nghiệm hay vô nghiệm?"),
    (176.90, "Hệ chắc chắn vô nghiệm. Bởi vì nếu tồn tại nghiệm thì x một nhân định thức A phải bằng định thức A một, tức là không bằng năm, điều này vô lý."),
]
