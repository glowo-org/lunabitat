---
title: Ma trận hiệu chỉnh màu
label_out: "Màu sau hiệu chỉnh của điểm ảnh thô $({{ pure | join(', ') }})$, {{ colour_name }} thuần, qua $M = {{ M | tex }}$: đỏ ở ô trên, xanh lục ở ô giữa, xanh lam ở ô dưới"
label_weights: "Trọng số của đỏ thô, xanh lục thô và xanh lam thô, từ trái sang phải, trong giá trị kênh {{ channel_name }} sau hiệu chỉnh"
label_value: "Giá trị kênh {{ channel_name }} sau hiệu chỉnh của điểm ảnh thô $({{ raw | join(', ') }})$"
---
Các điểm ảnh đỏ, xanh lục và xanh lam của cảm biến máy ảnh, mỗi loại phản ứng với một dải ánh sáng rộng, và ba dải này chồng lên nhau: dưới ánh sáng đỏ, các điểm ảnh xanh lục cũng phản ứng một chút. Vì vậy màu thô (raw) trông nhợt nhạt. Để hiệu chỉnh, máy ảnh nhân mỗi điểm ảnh với một **ma trận hiệu chỉnh màu (colour-correction matrix)** $M$:

$$
\text{màu sau hiệu chỉnh} = M \cdot \text{màu thô}
$$

Một màu là một cột với đỏ ở trên cùng, xanh lục ở giữa và xanh lam ở dưới cùng. Có ba phần tử thay vì hai thì cũng không khác gì: với một màu thô $x$, $Mx$ vẫn là một tổ hợp của các cột, giờ là ba cột $m_1$, $m_2$ và $m_3$:

$$
M x = x_1\,m_1 + x_2\,m_2 + x_3\,m_3
$$

## Máy ảnh của bạn

$$
M = {{ M | tex }}
$$

![Hai điểm ảnh thô của nhiệm vụ. Ô màu là màu của điểm ảnh, hiển thị ở độ sáng tối đa, còn các thanh là ba con số của nó.](figure:your_pixels)

## Nhiệm vụ

Giá trị kênh {{ channel_name }} sau hiệu chỉnh của một điểm ảnh bất kỳ là tổng có trọng số (weighted sum) của ba giá trị thô của nó:

$$
\text{kênh {{ channel_name }} sau hiệu chỉnh} = w_R \cdot \text{đỏ thô} + w_G \cdot \text{xanh lục thô} + w_B \cdot \text{xanh lam thô}
$$

1. Điểm ảnh thứ nhất là {{ colour_name }} thuần: $x = ({{ pure | join(", ") }})$. Màu sau hiệu chỉnh của nó là gì?
2. Các trọng số $w_R$, $w_G$ và $w_B$ trong tổng trên là bao nhiêu?
3. Điểm ảnh thứ hai là $({{ raw | join(", ") }})$. Giá trị kênh {{ channel_name }} sau hiệu chỉnh của nó là bao nhiêu?

## Cần nộp

- Màu sau hiệu chỉnh của {{ colour_name }} thuần: đỏ ở ô trên, xanh lục ở ô giữa, xanh lam ở ô dưới.
- Ba trọng số trong một hàng ô: $w_R$, $w_G$, $w_B$ từ trái sang phải.
- Giá trị kênh {{ channel_name }} sau hiệu chỉnh của $({{ raw | join(", ") }})$: một con số.

Hãy ghi mỗi con số đúng như ma trận cho ra, kể cả khi nó âm.

## Ghi chú

Câu 1 không cần tính gì: hãy nhìn kỹ điểm ảnh thô. Với câu 2, hãy viết ra phần tử {{ channel_name }} của $x_1\,m_1 + x_2\,m_2 + x_3\,m_3$, rồi xem ba con số trong đó nằm ở đâu trong $M$.
