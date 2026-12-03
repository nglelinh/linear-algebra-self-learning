"""Lời dẫn tiếng Việt cho reel basis-images-columns (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/basis-images-columns_beats.json (1080x1920, 30 fps, dài 113.5 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "basis-images-columns"
VIDEO = "public/videos/reels/basis-images-columns.mp4"
DURATION = 113.5

SEGMENTS = [
    (0.0, 'hook', 'Biết e một, e hai đi đâu là biết cả phép biến đổi.'),
    (4.2, 'drag1', 'Kéo ảnh của e một đi. Cột một của ma trận đổi theo, đúng bằng toạ độ của điểm vàng.'),
    (14.6, 'drag2', 'Kéo ảnh của e hai: cột hai đổi theo, và cả lưới đi cùng. Điểm một, một đi tới cột một cộng cột hai.'),
    (30.0, 'rotate', 'Phép quay ba mươi độ: e một tới cos, sin ba mươi độ. Hai vectơ đó là hai cột.'),
    (43.3, 'reflect', 'Phản xạ qua đường y bằng x: e một và e hai đổi chỗ cho nhau, lá cờ bị lật.'),
    (56.6, 'shear', 'Phép trượt ngang: e một đứng yên, e hai tới một, một.'),
    (69.9, 'project', 'Phép chiếu lên trục x: e hai bị ép về gốc. Cả trục y đỏ là hạt nhân, bị ép về không, còn ảnh chỉ là trục x.'),
    (87.0, 'formulas', 'Tóm lại: cột của ma trận là ảnh của e một và e hai.'),
    (95.7, 'puzzle', 'Câu đố: quay chín mươi độ rồi chiếu lên trục x. Viết ma trận chỉ bằng cách theo dõi e một, e hai. Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
