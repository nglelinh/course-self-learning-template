---
name: soft-3d-math-reel
description: Dùng khi tạo reel toán học 3D tông sáng, mềm mại, với bề mặt mờ, bóng đổ nhẹ và một vật di chuyển để minh họa một khái niệm trong bất kỳ khóa toán nào.
---

# Soft 3D math reel

![Giữa video](assets/example-mid.webp)
![Cuối video](assets/example-final.webp)

## Khi nào dùng

Dùng cho bài giảng cần nhìn rõ một đối tượng hình học và theo dõi một quá trình: mặt tham số, ánh xạ giữa hai không gian, phép biến đổi tuyến tính, quỹ đạo, tiếp tuyến hoặc bước tối ưu. Cho mỗi video một ý chính. Nếu cần cảnh tối và camera điện ảnh, dùng `glow-point-cloud-3d-reel`.

Ví dụ trong `scripts/render.py` là logarit phức dưới dạng dốc xoắn ba vòng. Đây chỉ là cảnh mẫu.

## Phong cách

- Nền trắng, khung bo tròn màu xám ấm nhạt chứa cảnh 3D, chừa nhiều khoảng trống.
- Bề mặt mờ, có thể hơi trong suốt; ánh sáng khuếch tán, không có phản chiếu gắt. Thêm bóng đổ nhẹ xuống mặt đáy và các đường tọa độ thưa vừa phải để thấy độ cong.
- Vật di chuyển phải dễ nhận ra trên màn hình điện thoại. Có thể dùng con kiến có thân, đầu và sáu chân như ví dụ, hoặc một quả cầu, vector, khối đơn giản.
- Tiêu đề sans-serif rất đậm (font mẫu hỗ trợ trọng số 900), căn giữa. Chú thích ngắn, mỗi nhịp một câu.

## Bảng màu

| Thành phần | Màu |
|---|---|
| Nền / khung cảnh / mặt đáy | `#ffffff` / `#f3f3ee` / `#f7f7f4` |
| Bề mặt chính | `#6f97df`, alpha khoảng 0,74 |
| Đường lưới trên bề mặt / viền | `#4a6fb8`, `#5b80c6` / `#b9bcc4` |
| Trục và đường cơ sở | `#1b2233`, `#1a1c22` |
| Vật di chuyển, quỹ đạo, giá trị nhấn mạnh | `#d45613` |
| Điểm bắt đầu hoặc đối tượng phụ | `#3f6fd0` |
| Tiêu đề / chữ phụ | `#0a0a0a` / `#1c1e19` |

## Bố cục

Canvas 4:5, `1080 × 1350`, 30 fps; ví dụ dài 11 giây.

- Tiêu đề 66 px ở `y = 76`, chú thích 40 px ở `y = 172`. Giữ chú thích vừa chiều ngang; rút ngắn câu nếu tràn.
- Khung 3D từ `(40, 236)` đến `(1040, 1122)`, bán kính góc 26 px, trong `compose()`.
- Phía dưới là hai cột số liệu, mỗi cột có tên nhỏ màu xám và giá trị lớn. Cột trái màu đen, cột phải màu cam.
- Toàn bộ đối tượng, kể cả phần cao nhất, nằm trong khung và còn lề rõ. Lùi camera hoặc chỉnh điểm nhìn để lấy đủ hình.
- Đặt nhãn ngoài đối tượng, nối bằng đường gạch dẫn ngắn; không để nhãn đè lên mép hình.

## Chuyển động

- Camera nhìn chéo từ trên xuống, góc nâng khoảng 25–30°. Giữ gần như cố định hoặc chỉ trôi rất chậm.
- Một vật chính dẫn dắt câu chuyện; vệt màu cam được vẽ dần theo vị trí của nó. Có thể vẽ đồng thời hình chiếu của vật đó lên mặt phẳng cơ sở.
- Dùng chuyển động liên tục, có làm mềm ở đầu và cuối. Mỗi nhịp khoảng 2–4 giây; nhãn xuất hiện khi đại lượng tương ứng có ý nghĩa.
- Giữ khung cuối khoảng 1–2 giây. Hình học, vị trí vật, vệt và số đọc phải tính từ cùng một trạng thái toán học.

## Các bước

1. Chọn một ý toán học, xác định công thức và chia thành các nhịp. Viết lời thuyết minh cùng mốc thời gian trước.
2. Chép `scripts/render.py` sang thư mục làm việc của khóa học và render một ảnh mẫu để kiểm tra môi trường.
3. Thay hình học: `helicoid_pt()`, `build_helicoid()`, `build_spokes()`. Dùng `Mesh`, `cylinder()`, `sphere()`, `disk()`, `ring()`, `tube()` và `merge()` để dựng hình mới.
4. Thay chuyển động trong `theta_at()` và vòng lặp `main()`. Cập nhật bóng đổ ở `main()` theo hình mới; nếu một vật bị đóng kín hoặc trong suốt, vẽ vật đục trước rồi vẽ vật trong suốt.
5. Sửa tiêu đề, nhãn và số đọc trong `compose()`, chú thích trong `subtitle_at()`. Xóa các nhãn và hằng số riêng của ví dụ cũ, như `TURNS`, `PITCH`.
6. Điều chỉnh `Camera`, `DIST`, `TZ`. Nếu đổi `DUR` hoặc nhịp thời gian, cập nhật tất cả mốc trong script và file thuyết minh.
7. Render ảnh ở đầu, giữa và cuối để kiểm tra, sau đó render MP4 và lưu lời thuyết minh đi kèm.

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

- `--output` bắt buộc: `.png` xuất một ảnh tĩnh (mặc định khung cuối), `.mp4` xuất video H.264 không có âm thanh. `--crf` mặc định là 20.
- macOS dùng ngữ cảnh OpenGL mặc định của hệ điều hành. Linux có màn hình dùng ngữ cảnh mặc định; Linux không có màn hình thử EGL rồi OSMesa. Có thể chọn thủ công bằng `--gl-backend default|egl|osmesa|x11` hoặc biến `REEL_GL_BACKEND`. Trên Linux không màn hình, cài `libegl1` và `libgl1-mesa-dri` (Debian/Ubuntu) nếu chưa có.
- Font được tìm qua `fc-list` và các thư mục font chuẩn của macOS, Linux: ưu tiên Inter, Be Vietnam Pro, Noto Sans, DejaVu Sans và Arial. Script kiểm tra đủ dấu tiếng Việt và các ký hiệu toán trong `MATH_GLYPHS`. Nếu thêm ký hiệu mới, thêm ký hiệu đó vào `MATH_GLYPHS`.
- Có thể chỉ định font bằng `--font /đường/dẫn/font.ttf` hoặc `REEL_FONT`. Khuyến nghị cài Inter và DejaVu để chữ đồng nhất giữa các máy.

## Kiểm tra

- Toàn bộ hình nằm trong khung ở mọi cảnh; nhãn không chạm mép hình hoặc chồng lên nhau.
- Tiêu đề đậm, vật di chuyển dễ nhận biết, bề mặt mềm; xem ảnh thu nhỏ để kiểm tra khả năng đọc trên điện thoại.
- Dấu tiếng Việt và ký hiệu toán hiển thị đầy đủ, không có ô vuông hoặc ký tự thay thế.
- Tính lại số liệu độc lập. Trong ví dụ, khung cuối là 3,00 vòng; nhãn các mức là 0, 2πi, 4πi, 6πi. Khi đi u vòng, độ cao tương ứng là 2πu.
- Dùng `ffprobe -show_entries stream=codec_type,codec_name,width,height,r_frame_rate:format=duration reel.mp4`: chỉ có luồng video, đúng kích thước và thời lượng; thời lượng khớp file thuyết minh.
- Xem lại toàn bộ video để phát hiện chuyển động giật, nhấp nháy hoặc lỗi chồng lớp trong suốt.

## Sản phẩm bàn giao

Reel khóa học mặc định không có tiếng. Lưu kèm `<tên>.narration.md` bên cạnh video hoặc trong thư mục nguồn của reel, gồm bảng thời điểm bắt đầu, kết thúc, lời thuyết minh và hình ảnh tương ứng. Chỉ thêm giọng đọc khi người dùng yêu cầu.

| Bắt đầu | Kết thúc | Lời thuyết minh | Hình ảnh |
|---|---|---|---|
| 00:00 | 00:04 | ... | ... |

Tạo hình ảnh và lời văn mới cho bài học; không dùng lại cảnh quay, logo hoặc watermark từ video tham khảo.
