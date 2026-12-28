# Template Style Manager

Ứng dụng web tĩnh (không cần đăng nhập, không cần bước build) để quản lý, xem trước trực tiếp và xuất CSS cho toàn bộ style element của `nglelinh/course-self-learning-template`.

## Phân loại theo 6 mục
1. **Màu sắc & Theme (`public/css/course-theme.css`)**: Chỉnh các biến `--course-*`, chọn preset nhanh và xem trước bố cục bài giảng.
2. **Kiểu chữ & Bố cục (`textbook.css` & `course-theme.css`)**: Chỉnh font Serif/Sans/Mono, cỡ chữ, giãn dòng, độ rộng cột đọc cùng công thức KaTeX.
3. **Hộp Sư phạm & Định lý (`public/css/content-boxes.css`)**: Quản lý 4 khối học thuật (`textbook-definition`, `textbook-theorem`, `textbook-lemma`, `textbook-proof`) và 8 hộp sư phạm (`insight-box`, `exercise-box`, `summary-box`, `warning-box`, `info-box`, `note-box`, `example-box`, `question-box`), sao chép nhanh mã Markdown.
4. **Giao diện Explorer (`explore/explore.css`)**: Chỉnh bảng màu Sáng/Tối và thử trực tiếp hiệu ứng hover `.clickable`, `.ek-active`/`.ek-dim` và dây nối `.ek-flow`.
5. **Thư viện 56 Block SVG (`public/blocks/`)**: Lọc theo 8 lĩnh vực IT & Toán, tìm nhanh và copy mã `ExploreKit.block(...)` hoặc `<img>`.
6. **Xuất CSS & Cloudflare**: Tự động lưu thay đổi vào `localStorage`, copy/tải file `.css` override và xuất/nhập JSON cấu hình.

## Deploy lên Cloudflare Pages
- **Cách 1 (App riêng)**: Trong Cloudflare Pages → chọn repo `course-self-learning-template` → để trống **Build command** → đặt **Build output directory** là `style-manager`.
- **Cách 2 (Đi kèm site khóa học)**: Dùng chung cấu hình build Jekyll của repo, sau đó mở trực tiếp tại `/style-manager/` (không bị chặn đăng nhập bởi `_routes.json`).
