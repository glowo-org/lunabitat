---
title: Đường thẳng tốt nhất tại một mức xám
label_line: "Tiếp tuyến của $f(x) = {{ show.f_tex }}$ tại mức xám ${{ x1 }}$, viết dưới dạng $m\,x + b$: độ tương phản $m$ ở ô trên, độ sáng $b$ ở ô dưới"
---
Một số chương trình không có đường cong, chỉ có hai thanh trượt: **độ tương phản (contrast)**, $m$, và **độ sáng (brightness)**, $b$. Ở những chương trình đơn giản nhất, hai thanh trượt này tạo thành một đường thẳng:

$$
\text{mức xám trên màn hình} = m\,x + b
$$

Không đường thẳng nào làm được với cả bức ảnh những gì đường cong của bạn làm:

$$
f(x) = {{ show.f_tex }}
$$

Nhưng với các mức xám ở gần một mức xám cho trước, một đường thẳng có thể làm rất giống. Lấy mức xám $x_1 = {{ x1 }}$. Đường thẳng tốt nhất ở đó khớp với đường cong ở hai điều:

- nó biến $x_1$ thành cùng một mức xám như đường cong, $f(x_1)$;
- nó có độ dốc (slope) của đường cong tại $x_1$, tức là $f'(x_1)$.

Đường thẳng này gọi là **tiếp tuyến (tangent)** của đường cong tại $x_1$.

![Đường cong của bạn, và điểm mà tiếp tuyến chạm vào nó.](figure:your_point)

## Cần nộp

Tiếp tuyến tại $x_1 = {{ x1 }}$: $m$ của nó ở ô trên, $b$ của nó ở ô dưới. $b$ có thể âm.

<!-- hints -->
Đường thẳng biến $x_1$ thành gì, viết theo hai cách?
<!-- /hints -->
