"""Lời dẫn tiếng Việt cho reel change-of-basis (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/change-of-basis_beats.json (1080x1920, 30 fps, dài 111.3 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "change-of-basis"
VIDEO = "public/videos/reels/change-of-basis.mp4"
DURATION = 111.3

SEGMENTS = [
    (0.0, 'hook', 'Điểm x nằm yên trên mặt phẳng. Toạ độ của nó là gì?'),
    (5.2, 'std', 'Theo hai vectơ chuẩn e một, e hai: đi ba bước ngang, ba bước dọc. Toạ độ là ba, ba.'),
    (17.9, 'new_basis', 'Giờ dựng một lưới khác từ hai vectơ b một và b hai. Điểm x vẫn đứng yên.'),
    (25.7, 'walk_B', 'Theo lưới mới: đi hai bước b một, rồi một bước b hai, ta tới đúng x. Toạ độ mới là hai, một.'),
    (38.1, 'drag', 'Kéo b hai đi chỗ khác. Điểm không hề di chuyển, nhưng toạ độ của nó theo b thay đổi liên tục. Kéo b một cũng vậy. Toạ độ phụ thuộc vào cơ sở, còn điểm thì không.'),
    (70.9, 'matrix', 'Ghép b một, b hai thành cột của B. B nhân hai, một cho lại ba, ba.'),
    (78.1, 'inverse', 'Chiều ngược lại: toạ độ mới bằng B nghịch đảo nhân x.'),
    (86.5, 'formulas', 'Tóm lại: x bằng B nhân toạ độ mới, toạ độ mới bằng B nghịch đảo nhân x.'),
    (95.7, 'puzzle', 'Câu đố: cơ sở b một bằng một, một, b hai bằng một, trừ một. Điểm bốn, hai có toạ độ bao nhiêu theo cơ sở này? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
