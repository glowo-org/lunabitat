---
title: Đường thẳng
label_line: "Đường thẳng bình phương tối thiểu $y = m\,x + q$ qua bốn điểm của bạn: $m$ ở ô trên, $q$ ở ô dưới"
label_sse: "Tổng bình phương các phần dư $e_i = y_i - (m\,x_i + q)$ của đường thẳng đó"
---
Bốn điểm cạnh của bạn là {% for q in pts %}$({{ q[0] }}, {{ q[1] }})${{ ", " if not loop.last else "." }}{% endfor %} Hệ phương trình chuẩn (normal equations) của chúng, lấy từ checkpoint 2, là một hệ bình thường, và phép khử (elimination) giải được nó:

$$
\begin{aligned} {{ line.system | join(' \\\\ ') }} \end{aligned}
$$

## Phép khớp tốt đến đâu?

Ở cột $x_i$, đường thẳng nằm tại hàng $m\,x_i + q$, gọi là giá trị **khớp (fitted)**. Phần dư (leftover) là hàng đo được trừ đi hàng khớp:

$$
e_i = y_i - (m\,x_i + q)
$$

Phần dư được đo **dọc theo cột**, vì bộ dò cạnh đã chọn trước cột và chỉ đo hàng. Tổng bình phương các phần dư cho biết phép khớp tốt đến đâu, và mọi đường thẳng khác đều có tổng lớn hơn.

![Một điểm và một đường thẳng. Phần dư (tím) nằm dọc theo cột của điểm. Nó không phải là khoảng cách tới đường thẳng (xám, nét đứt), vốn vuông góc với đường thẳng.](figure:two_distances)

## Cần nộp

- Đường thẳng bình phương tối thiểu (least squares): $m$ ở ô trên, $q$ ở ô dưới.
- Tổng bình phương bốn phần dư của nó: một số.
