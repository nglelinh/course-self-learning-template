# Course Self-Learning Template

Khung Jekyll song ngữ (Việt/Anh) cho các khoá tự học của Nguyễn Lê Linh. Giao diện và quy ước theo chuẩn học thuật thống nhất:
bố cục kiểu giáo trình, khối định nghĩa/định lý/bổ đề/chứng minh (∎), đánh số mục tự động, menu chương gập mở
với bài sắp theo `order`, Minh hoạ nhúng bằng iframe, reel Manim 9:16.

Chương `00` là chương mẫu. Bài 0.1 (`contents/vi/chapter00/_posts/`, `contents/en/chapter00/_posts/`) dùng đủ mọi loại khối: mở file nguồn để chép cú pháp.

## Bắt đầu một khoá mới

1. **Tạo repo** từ template này (GitHub: *Use this template*), đặt tên kiểu `<môn>-self-learning`. Clone vào `~/teaching/`.
2. **Tên và đường dẫn** trong `_config.yml` (các dòng ghi `CHANGE ME`):
   - `title`, `description`, `t.vi.title`, `t.vi.description`, `t.en.title`, `t.en.description`
   - `baseurl: '/<tên-repo>'`, `imgurl`, `repository: nglelinh/<tên-repo>`
   - `author` nếu người viết khác
3. **Kế hoạch**: viết `PLAN.md` (mục tiêu, kiến thức cần có, danh sách chương và bài, danh sách reel, Minh hoạ dùng lại).
4. **Chương**: với mỗi chương `CC` (hai chữ số), tạo `contents/vi/chapterCC/index.html` và `contents/en/chapterCC/index.html`:
   ```yaml
   ---
   layout: page
   lang: vi            # en cho bản tiếng Anh
   title: "Tên chương"
   chapter: "CC"
   summary: "Một đoạn giới thiệu chương (tuỳ chọn)."
   ---
   ```
   Muốn nhóm chương thành các phần trên menu thì điền `_data/course_parts.yml`.
5. **Bài học**: `contents/{vi,en}/chapterCC/_posts/YYYY-MM-DD-CC_LL_Ten_Bai.md`, front matter:
   ```yaml
   ---
   layout: post
   title: "Tên bài"
   chapter: 'CC'
   order: LL             # thứ tự trong chương: menu, mục lục chương, bài trước/sau
   lang: vi
   categories:
   - chapterCC
   lesson_type: required # hoặc optional
   excerpt: "Một câu tóm tắt (hiện trong mục lục chương)."
   ---
   ```
   Bản vi và en của cùng một bài phải có cùng `chapter` và `order` để nút chuyển ngôn ngữ tìm được nhau.
6. **Xoá phần mẫu**: chương `00` mẫu (hoặc viết lại thành chương chuẩn bị), `interactives/chapter00/`, `manim/reels/sample_reel.py`, `vo_scripts_sample_reel.py`; sửa `home/_posts/` và `AUTHORS.md`.
7. **Quy ước riêng của khoá**: thêm một file trong `.cursor/rules/` (ví dụ `<môn>-lessons.mdc`) và mục "Course conventions" trong `AGENTS.md`.
8. **Cloudflare Pages + đăng nhập Mezon**: làm theo checklist trong [`MEZON_LOGIN.md`](MEZON_LOGIN.md) (tạo project Pages, đặt secret, đăng ký callback Mezon). Mỗi lần push lên `main` thì workflow `.github/workflows/cloudflare-pages.yml` build và deploy. Không dùng GitHub Pages nữa.

## Chạy thử

```bash
bundle install
bundle exec jekyll build -d /tmp/<tên-repo>-site      # chỉ build
bundle exec jekyll serve --port 4002                  # xem thử; cổng 4000/4001 để dành cho việc khác
```

## Cấu trúc

```
_config.yml              tên khoá, baseurl, chuỗi giao diện vi/en (`{% t key %}`)
_data/course_parts.yml   (tuỳ chọn) nhóm chương thành phần trên menu
_includes/               head (MathJax), sidebar + sidebar-chapter, reel.html, interactive-frame.html
_layouts/                default, page (trang chương), post (bài học kiểu giáo trình)
_plugins/                multilang (chuyển ngôn ngữ), redirect_generator
contents/{vi,en}/chapterCC/   index.html + _posts/
interactives/chapterCC/  trang Minh hoạ HTML tự chứa
public/css/              textbook.css, content-boxes.css, course.css, course-theme.css, ...
public/js/               mathjax-config.js, textbook.js, script.js, multilang.js
public/videos/reels/     reel mp4 đã nén
manim/reels/             mã nguồn reel, common.py, fx_glow.py, vo/ (lồng tiếng)
```

## Viết bài: tóm tắt

- Công thức: `$...$` inline, `$$...$$` hiển thị. Macro chung (`\R`, `\abs{}`, `\norm{}`...) ở `public/js/mathjax-config.js`.
- Khối: `<div class="textbook-definition|textbook-theorem|textbook-lemma|textbook-proof" markdown="1">`. Chứng minh tự kết thúc bằng ∎.
- Giả thuyết, bài toán mở: `<div class="textbook-statement" markdown="1">` với nhãn in đậm như `**Giả thuyết Riemann.**`. Không có nhãn thì tự hiện "Phát biểu" (EN: "Statement"), hoặc đặt nhãn bằng `data-title="Giả thuyết"`. Khối này cũng dùng cho nguyên lý, quy tắc và ý cần ghi nhớ. Kết quả đã chứng minh thì dùng `textbook-theorem`.
- Khác: `textbook-objectives`, `textbook-example`, `textbook-equation` (đánh số tự động), `content-box insight-box|warning-box|summary-box|note-box textbook-block`, `<details><summary>Đáp án</summary>`.
- Tiêu đề `##`/`###` được đánh số tự động 1., 1.1 (không kèm số bài). Không gõ số tay.
- Minh hoạ: `{% include interactive-frame.html path="interactives/chapterCC/ten.html" title="Minh hoạ: ..." %}`.
- Reel: `{% include reel.html src="ten-reel.mp4" caption="..." %}`. Xem `manim/reels/README.md`.

## Dữ liệu riêng tư

Không bao giờ commit điểm, điểm danh, mã số hay danh sách sinh viên. Để chúng trong thư mục năm (`2026/`) hoặc
`private/`: cả hai đã có trong `.gitignore` và `exclude` của Jekyll. `media/` (bản ghi, render thô) cũng không commit.

## Giấy phép

MIT, xem `LICENSE.md`. Bố cục gốc dựa trên Lanyon/Poole và site của nhóm convex-optimization-for-all.
