# Khung Khám phá Tương tác (`/explore/`)

Mọi khóa học tạo từ `course-self-learning-template` đã có sẵn bộ khung **Course Explorer hai khung song ngữ VI/EN** tích hợp trực tiếp với thư viện 56 Block SVG tại `public/blocks/`.

## Cấu trúc thư mục `explore/`

- `index.html` — Bố cục 2 khung chuẩn (topbar, breadcrumb, chipbar, stage SVG `960×620`, khung giải thích 5 mục, hộp thoại Bản đồ tổng quan).
- `explore.css` — Giao diện sáng/tối thống nhất cho toàn bộ hệ sinh thái khóa học.
- `explore-engine.js` — Engine điều hướng dùng chung (`window.CourseExplorer.init(...)`) + bộ hàm dựng cảnh (`window.ExploreKit`: `initStage`, `header`, `card`, `block`, `connector`, `stepController`).
- `data.js` — Dữ liệu các chương (`EXPLORE_CHAPTERS`) và cây chủ đề đa cấp (`EXPLORE_NODES`).
- `scenes.js` — Định nghĩa từng cảnh vẽ (`EXPLORE_SCENES`) và khởi chạy `CourseExplorer.init(...)`.

## 3 bước tùy biến cho khóa học mới

1. **Cập nhật `explore/data.js`**: điền danh sách chương của khóa học vào `EXPLORE_CHAPTERS` và cây chủ đề vào `EXPLORE_NODES` (giữ đủ các trường `vi` / `en`).
2. **Dựng cảnh trong `explore/scenes.js`**: dùng `ExploreKit.block(svg, "<id>", x, y, w, h, { label, targetId, go })` để ghép nhanh các block từ `../public/blocks/index.html`, nối dây bằng `ExploreKit.connector(...)`, và thêm mô phỏng từng bước bằng `ExploreKit.stepController(...)`.
3. **Đổi cấu hình `CourseExplorer.init(...)`** ở cuối `explore/scenes.js` (`storagePrefix`, `rootId`, `brand`, `pageTitle`).
