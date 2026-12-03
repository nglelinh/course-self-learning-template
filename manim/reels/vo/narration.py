"""Lời dẫn của các reel trong khoá: REELS[tên] = (file.py, Scene, video.mp4, [(giây bắt đầu, lời dẫn), ...]).

Mốc giây = lúc phụ đề tương ứng xuất hiện (chạy `python vo/reel_vo.py probe <tên>` để lấy mốc).
Viết lời theo cách đọc: số viết bằng chữ, chữ cái đơn viết thành tên chữ ("en", "ca").
6–10 đoạn cho một reel khoảng 3 phút. Khoá trống thì để REELS = {}.
"""
REELS = {}

# Ví dụ (bỏ dấu # để dùng):
# REELS['sample-reel'] = ('sample_reel.py', 'SampleReel', 'sample-reel.mp4', [
#     (0.4, 'Cộng các số lẻ liên tiếp: một, ba, năm, bảy. Mỗi lần cộng, hình vuông lớn thêm một lớp.'),
#     (9.0, 'Tổng en số lẻ đầu tiên luôn là en bình phương.'),
# ])
