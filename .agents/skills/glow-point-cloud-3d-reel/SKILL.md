---
name: glow-point-cloud-3d-reel
description: Dùng khi tạo reel toán học 3D tông tối với đám mây điểm phát sáng, một quỹ đạo màu cam và camera điện ảnh, cho bất kỳ khóa toán nào.
---

# Glow point cloud 3D reel

![Giữa video](assets/example-mid.webp)
![Cuối video](assets/example-final.webp)

## Khi nào dùng

Dùng cho địa hình hoặc tập dữ liệu lớn: đồ thị hàm hai biến, hàm mất mát và đường hạ gradient, mật độ xác suất, mặt Riemann, trường vector hoặc phân bố điểm. Cần có một đại lượng toán học rõ ràng gắn với chuyển động. Nếu cần trình bày nhẹ nhàng và xem trọn một vật thể, dùng `soft-3d-math-reel`.

Ví dụ trong `scripts/render.py` là mặt môđun của hàm f(z) = (z² − 1)/(z² + 1), với không điểm z = ±1 và cực z = ±i.

## Phong cách

- Nền ngoài màu đen có lưới vuông mờ. Cảnh 3D nằm trong dải ngang ở giữa, nền xanh navy đậm.
- Địa hình gồm rất nhiều điểm nhỏ, sắc, tô màu theo chiều cao. Các điểm chồng nhau hòa sáng bằng phép cộng (additive blending).
- Sàn bên dưới là lưới điểm và các đường lưới màu xanh. Địa hình lớn, phủ gần hết chiều ngang của dải hình.
- Một điểm sáng lớn hoặc chiếc tàu cách điệu ghép từ khối đơn giản bay trên mặt cong, để lại đường cam dày có lõi sáng và quầng sáng.
- Các điểm xuất hiện dần theo một đường quét phát sáng. Chỉ hiện nhãn khi đường quét đi tới đặc trưng tương ứng.

## Bảng màu

| Thành phần | Màu |
|---|---|
| Nền ngoài / lưới nền | `#000000` / `#222222` |
| Nền cảnh | Xanh navy đậm, RGB chuẩn hóa `0.004, 0.012, 0.045` |
| Màu theo độ cao, thấp đến cao | `#0a2a8c` → `#1256d8` → `#12b8ee` → `#2ff0d8` → `#8cf25a` → `#ffc23a` → `#ff4a2a` |
| Sàn / lưới sàn | `#2a86ff` / `#2a6fd0` |
| Quỹ đạo / lõi quỹ đạo | `#ff7a1a` / `#ffd08a` |
| Vật di chuyển | Thân `#e8fbff`, cánh `#38d8f0`, đuôi `#ff9a3a` |
| Tiêu đề và công thức | Cyan `#6eecf6`, `#78ecf6` |
| Nhãn dọc tên khóa học | Magenta `#ec408c` |

Giữ màu bão hòa và tương phản cao. Phần lớn cảnh mang sắc xanh đậm và cyan; xanh lá, vàng và đỏ cam dành cho các vùng cao. Dùng nhất quán một thang màu trong cùng video.

## Bố cục

Canvas 9:16, `1080 × 1920`, 30 fps; ví dụ dài 12 giây.

- Dải cảnh từ `y = 448` đến `y = 1470` (`BAND_TOP`, `BAND_BOT`). Lưới nền ngoài cách nhau 57 px.
- Tiêu đề cảnh được đánh số, 38 px, căn giữa ngay phía trên dải cảnh để hình không che chữ. Ví dụ: `01 / QUÉT ĐÁM MÂY ĐIỂM`.
- Tên khóa học viết dọc màu magenta ở mép trái.
- Nhãn trong cảnh khoảng 36 px, có bóng đen. Công thức đơn cách 46 px và chú thích 36 px nằm trên tấm nền tối bo góc ở cuối dải cảnh.
- Chỉ dùng tiếng Việt hoặc ngôn ngữ của khóa học và ký hiệu toán ngắn. Nếu hàm không bị chặn, cắt độ cao và ghi rõ điều đó trong chú thích.

## Chuyển động

- Đường quét đi từ trái sang phải. Ví dụ bắt đầu khi đã hiện 55% điểm và quét xong lúc 2,6 giây, để khung mở đầu không trống.
- Dùng 2–3 cảnh camera khác nhau: cảnh rộng giới thiệu địa hình, cảnh gần theo vật di chuyển, cảnh cao kết luận. Trong ví dụ, chuyển cảnh ở 4,0 và 8,2 giây.
- Trong từng cảnh, camera quay quanh hoặc bám theo mượt mà. Chỉ cắt cảnh khi đổi ý.
- Quỹ đạo dài dần theo vật. Nếu là đường cong kín, điểm cuối phải trùng điểm đầu. Giữ lại khoảnh khắc cuối để người xem đọc kết quả.

## Các bước

1. Chọn một khái niệm và một đường đi có ý nghĩa trên đối tượng. Viết lời thuyết minh cùng mốc thời gian.
2. Chép `scripts/render.py` sang thư mục làm việc của khóa học và render một ảnh mẫu.
3. Đổi miền `RX`, `RY`, hàm `fval()` và `height()`, cách tô màu trong `build_surface()`. Mỗi điểm gồm vị trí 3 chiều, màu RGB, alpha và thứ tự quét (8 giá trị float32). Ví dụ dùng 1,1 triệu điểm với seed cố định.
4. Đổi `contour()`, `progress()` và `marker_state()`; thay `craft_mesh()` nếu cần vật di chuyển khác.
5. Cập nhật `camera_at()` và các mốc chuyển cảnh. Xóa hoặc thay các đường cực được tạo trực tiếp trong `main()` khi bài mới không có cực.
6. Đổi `header_at()` và toàn bộ nhãn, tên khóa học, công thức trong `compose()`. Đồng bộ mọi mốc khi đổi `DUR`.
7. Render ảnh mỗi cảnh để kiểm tra, render MP4, kiểm tra dung lượng và lưu lời thuyết minh đi kèm.

## Cài đặt và chạy

Cần Python 3.9+, OpenGL 3.3+ và ffmpeg (có libx264) trong PATH. Cài thư viện trong môi trường ảo:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install moderngl numpy pillow
ffmpeg -version
```

Chép `scripts/render.py` vào thư mục dựng video của khóa học rồi chạy từ thư mục đó. Script độc lập, không cần file phụ trợ.

```bash
python render.py --output preview.png --time 6
python render.py --output final.png
python render.py --output reel.mp4
python render.py --help
```

- `--output` bắt buộc: `.png` xuất một ảnh tĩnh (mặc định khung cuối), `.mp4` xuất video H.264 không có âm thanh. `--crf` mặc định là 35.
- macOS dùng ngữ cảnh OpenGL mặc định của hệ điều hành. Linux có màn hình dùng ngữ cảnh mặc định; Linux không có màn hình thử EGL rồi OSMesa. Có thể chọn thủ công bằng `--gl-backend default|egl|osmesa|x11` hoặc biến `REEL_GL_BACKEND`. Trên Linux không màn hình, cài `libegl1` và `libgl1-mesa-dri` (Debian/Ubuntu) nếu chưa có.
- Font được tìm qua `fc-list` và các thư mục font chuẩn của macOS, Linux: ưu tiên Inter, Be Vietnam Pro, Noto Sans, DejaVu Sans và Arial. Script kiểm tra đủ dấu tiếng Việt và các ký hiệu toán trong `MATH_GLYPHS`. Nếu thêm ký hiệu mới, thêm ký hiệu đó vào `MATH_GLYPHS`.
- Có thể chỉ định font bằng `--font /đường/dẫn/font.ttf` hoặc `REEL_FONT`. Font đơn cách dùng `--mono-font` hoặc `REEL_MONO_FONT`. Khuyến nghị cài Inter và DejaVu để chữ đồng nhất giữa các máy.

## Kiểm tra

- Địa hình phủ phần lớn dải cảnh, điểm rõ, màu rực; không biến thành một khối xám hoặc chỉ có một vật nổi đơn lẻ.
- Có ít nhất hai cảnh camera khác nhau. Vật di chuyển và đường cam dễ theo dõi trong mọi cảnh.
- Đọc được nhãn khi thu nhỏ ảnh; dấu tiếng Việt và ký hiệu toán đầy đủ; nhãn không bị đỉnh núi hoặc tấm chú thích che.
- Kiểm tra lại toán học bằng tính toán độc lập. Ví dụ: đường γ là đường tròn bán kính 0,62 tâm i, đi ngược chiều kim đồng hồ một vòng nên n(γ, i) = 1; các cực được cắt ở độ cao giới hạn.
- Giữ video khoảng dưới 12 MB. Đám mây điểm nén kém: ví dụ 12 giây ở CRF 35 khoảng 9 MB, ở CRF 34 khoảng 12,3 MB. Tăng `--crf` từng nấc hoặc giảm số điểm nếu file quá lớn.
- Dùng `ffprobe -show_entries stream=codec_type,codec_name,width,height,r_frame_rate:format=duration reel.mp4`: chỉ có luồng video, đúng kích thước và thời lượng; thời lượng khớp file thuyết minh.
- Xem lại toàn bộ video để phát hiện nhấp nháy, cắt cảnh khó hiểu hoặc quỹ đạo đứt đoạn.

## Sản phẩm bàn giao

Reel khóa học mặc định không có tiếng. Lưu kèm `<tên>.narration.md` bên cạnh video hoặc trong thư mục nguồn của reel, gồm bảng thời điểm bắt đầu, kết thúc, lời thuyết minh và hình ảnh tương ứng. Chỉ thêm giọng đọc khi người dùng yêu cầu.

| Bắt đầu | Kết thúc | Lời thuyết minh | Hình ảnh |
|---|---|---|---|
| 00:00 | 00:04 | ... | ... |

Tạo hình ảnh và lời văn mới cho bài học; không dùng lại cảnh quay, logo hoặc watermark từ video tham khảo.
