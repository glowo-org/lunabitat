---
title: "Số điều kiện: nhiễu làm luồng dời đi bao xa"
label_kB: "Số điều kiện $\kappa(B)$ của $B = {{ B | tex }}$. Gõ căn bậc hai như `sqrt(19)`"
label_k4: "Số điều kiện $\kappa(B_4)$ của cửa sổ có bốn điểm ảnh, $B_4 = {{ k5.B4 | tex }}$"
label_worst: "Độ dài lớn nhất mà độ thay đổi $\delta f$ của luồng bình phương tối thiểu có thể có, khi nhiễu làm các số đọc thay đổi một vectơ có độ dài 1: với $B$ ở ô trên, với $B_4$ ở ô dưới. Bạn có thể gõ căn bậc hai và phân số"
---
Bộ theo dõi (tracker) cho cửa sổ thứ hai thêm một điểm ảnh, có gradient $({{ g | join(', ') }})$:

$$
B = {{ B | tex }} \qquad B_4 = {{ k5.B4 | tex }}
$$

![Cửa sổ có bốn điểm ảnh. Điểm ảnh 4, có khung đậm, là điểm ảnh mới.](figure:four_pixels)

**Số điều kiện (condition number)** của một ma trận có các cột độc lập tuyến tính là trị kỳ dị (singular value) lớn nhất của nó chia cho trị kỳ dị nhỏ nhất:

$$
\kappa = \frac{\sigma_{\max}}{\sigma_{\min}}
$$

Trong một khung hình, nhiễu (noise) làm các số đọc (reading) của cửa sổ thay đổi một vectơ $\delta b$ có độ dài 1, theo một hướng không ai biết. Khi đó luồng bình phương tối thiểu (least-squares flow) của cửa sổ thay đổi một lượng $\delta f$.

## Cần nộp

- $\kappa(B)$, với ba điểm ảnh.
- $\kappa(B_4)$, với bốn điểm ảnh.
- Độ dài lớn nhất mà $\delta f$ có thể có: với $B$ ở ô trên, với $B_4$ ở ô dưới.
