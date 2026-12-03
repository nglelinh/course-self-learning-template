"""Reel mẫu (khoảng 20 giây): tổng các số lẻ = n², kiểu glow-pen.

    manim -qh --disable_caching sample_reel.py SampleReel
Dùng common.py (khung 9:16, phụ đề) và fx_glow.py (chấm sáng, vệt sao chổi, chớp đồng bộ).
Reel thật kiểu glow-pen: một ValueTracker t (giây) điều khiển mọi chuyển động, xem đầu fx_glow.py.
Lời dẫn nằm ở vo_scripts_sample_reel.py (không dùng khi render).
"""
from common import *
from fx_glow import glow_dot, spectral_n

N = 5
S = 1.1           # cạnh một ô
# Kiểm tra số liệu trước khi dựng
assert sum(2 * k - 1 for k in range(1, N + 1)) == N * N


class SampleReel(Scene):
    def construct(self):
        title = cap("1 + 3 + 5 + … = ?")
        self.play(FadeIn(title), run_time=0.6)

        origin = np.array([-(N * S) / 2, -(N * S) / 2 + 0.5, 0])
        layers, sums = [], []
        for k in range(1, N + 1):
            col = spectral_n(k - 1, N)
            cells = VGroup()
            for r in range(k):
                for c in range(k):
                    if max(r, c) == k - 1:
                        sq = Square(S * 0.92, stroke_width=0, fill_color=col, fill_opacity=0.85)
                        sq.move_to(origin + np.array([(c + 0.5) * S, (r + 0.5) * S, 0]))
                        cells.add(sq)
            layers.append(cells)
            sums.append(" + ".join(str(2 * j - 1) for j in range(1, k + 1)) + f" = {k * k}")

        line = para(sums[0], size=34, y=-5.2)
        self.add(line)
        for k, cells in enumerate(layers, start=1):
            corner = origin + np.array([k * S, k * S, 0])
            dot = glow_dot(corner, color=spectral_n(k - 1, N))
            self.play(LaggedStart(*[GrowFromCenter(c) for c in cells], lag_ratio=0.08),
                      FadeIn(dot), run_time=1.4)
            new_line = para(sums[k - 1], size=34, y=-5.2)
            self.play(Transform(line, new_line), FadeOut(dot), run_time=0.6)

        swap_cap(self, title, cap(f"Tổng {N} số lẻ đầu tiên = {N}²", color=GOLD))
        self.wait(2)
