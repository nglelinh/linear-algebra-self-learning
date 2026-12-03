# Tự học Đại số tuyến tính / Linear Algebra Self-Learning

Khoá học Đại số tuyến tính song ngữ Việt – Anh cho sinh viên đại học (mức IUH), tác giả Nguyen Le Linh. Trang web dựng bằng Jekyll (theme Lanyon), triển khai lên GitHub Pages: https://nglelinh.github.io/linear-algebra-self-learning/

Kế hoạch chương, bài, reel và Minh hoạ nằm trong [`PLAN.md`](PLAN.md). Hiện kho chỉ có khung site và kế hoạch, chưa có nội dung bài giảng.

## Chạy cục bộ

```bash
bundle install
bundle exec jekyll serve --port 4002     # http://127.0.0.1:4002/linear-algebra-self-learning/
bundle exec jekyll build -d /tmp/la-site/linear-algebra-self-learning   # chỉ kiểm tra build
```

Cổng 4000 và 4001 dùng cho các khoá khác, tránh dùng.

## Cấu trúc

```
_config.yml, _includes/, _layouts/, _plugins/   cấu hình và giao diện (song ngữ)
contents/{vi,en}/chapterCC/                     trang chương (index.html) và bài (_posts/)
interactives/chapterCC/                         Minh hoạ (HTML) nhúng vào bài
manim/reels/                                    mã nguồn reel Manim (render trên máy Mac của giảng viên)
public/videos/reels/                            video reel đã nén
PLAN.md                                         kế hoạch khoá học
```
