---
title: Một bước theo đường thẳng
label_line: "Giá trị xám tại điểm đến của bước, ở $t = {{ t1 }}$"
label_miss: "Phần lệch tại $t = {{ t1 }}$: giá trị xám trên đường cong trừ giá trị xám tại điểm đến của bước, kèm dấu"
---
Đây là điểm ảnh của bạn. Khi mức nhiễu (noise level) $t$ giảm, giá trị xám của nó đi theo đường cong

$$
x(t) = {{ show.curve }}
$$

Mức nhiễu cho biết nhiễu còn mạnh đến đâu. Tại $t = 0$, bức ảnh sạch nhiễu.

Bộ lấy mẫu (sampler) đứng tại $t = {{ t0 }}$. Nó biết giá trị xám và độ dốc (slope) ở đó, và nó đi thẳng tới $t = {{ t1 }}$: nó đi dọc theo tiếp tuyến (tangent) của đường cong tại $t = {{ t0 }}$.

![Đường cong của điểm ảnh của bạn. Bộ lấy mẫu xuất phát từ điểm màu cam.](figure:your_curve)

Một bộ lấy mẫu thật không bao giờ thấy cả đường cong. Ở đây bạn biết đường cong, nên bạn thấy được bước này lệch bao nhiêu.

## Cần nộp

- Giá trị xám tại điểm đến của bước, ở $t = {{ t1 }}$.
- **Phần lệch (miss)**: giá trị xám của đường cong tại $t = {{ t1 }}$, trừ giá trị xám tại điểm đến của bước. Ghi kèm dấu.

Đừng làm tròn thành số nguyên: cả hai đều là số thập phân ngắn, và biểu mẫu cần đủ mọi chữ số của chúng.

<!-- hints -->
Trong bước này, thay đổi của $t$ mang dấu gì?
<!-- /hints -->
