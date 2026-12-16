---
title: Ma trận hiệu chỉnh màu
label_out: "Màu sau hiệu chỉnh của điểm ảnh thô $({{ pure | join(', ') }})$, {{ colour_name }} thuần, qua $M = {{ M | tex }}$: đỏ ở ô trên, xanh lục ở ô giữa, xanh lam ở ô dưới"
label_weights: "Trọng số của đỏ thô, xanh lục thô và xanh lam thô, từ trái sang phải, trong giá trị kênh {{ channel_name }} sau hiệu chỉnh"
label_value: "Giá trị kênh {{ channel_name }} sau hiệu chỉnh của điểm ảnh thô $({{ raw | join(', ') }})$"
---
Cảm biến máy ảnh không nhìn màu theo cách màn hình hiển thị nó. Các điểm ảnh đỏ, xanh lục và xanh lam của nó, mỗi loại phản ứng với một dải ánh sáng rộng, và ba dải này chồng lên nhau. Vì vậy khi ánh sáng đỏ chiếu vào cảm biến, các điểm ảnh xanh lục cũng phản ứng một chút.

![Mỗi loại điểm ảnh phản ứng mạnh yếu ra sao dọc theo quang phổ (hình phác hoạ, không phải số liệu đo). Ở đường nét đứt, ánh sáng có màu đỏ: các điểm ảnh đỏ phản ứng mạnh, còn các điểm ảnh xanh lục phản ứng yếu.](figure:sensor_bands)

Do sự chồng lấn này, màu thô (raw) trông nhợt nhạt. Để sửa điều đó, máy ảnh cho mỗi điểm ảnh đi qua một **ma trận hiệu chỉnh màu (colour-correction matrix)** $M$ có ba hàng và ba cột:

$$
\text{màu sau hiệu chỉnh} = M \cdot \text{màu thô}
$$

Một màu là một cột với đỏ ở trên cùng, xanh lục ở giữa và xanh lam ở dưới cùng, như trong *Mixing Two Colours*. Ba phần tử thay vì hai không thay đổi gì: $Mx$ vẫn là một đường đi dọc theo các cột, giờ là ba cột. Gọi các cột là $m_1$, $m_2$ và $m_3$:

$$
M x = x_1\,m_1 + x_2\,m_2 + x_3\,m_3
$$

## Máy ảnh của bạn

$$
M = {{ M | tex }}
$$

Ma trận của một máy ảnh thật có những phần tử như $1.62$ và $-0.41$. Ma trận của bạn toàn số nguyên, nên nó hiệu chỉnh mạnh tay hơn máy thật. Bạn đọc nó theo đúng cách như vậy.

## Nhiệm vụ

Hai điểm ảnh thô đi qua máy ảnh của bạn:

![Hai điểm ảnh thô của nhiệm vụ. Ô màu là màu của điểm ảnh, hiển thị ở độ sáng tối đa, còn các thanh là ba con số của nó.](figure:your_pixels)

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

Hãy ghi mỗi con số đúng như ma trận cho ra, kể cả khi nó âm. Máy ảnh chỉ giới hạn màu vào khoảng màn hình hiển thị được ở một bước sau.

## Ghi chú

Câu 1 không cần tính gì: hãy nhìn kỹ điểm ảnh thô. Với câu 2, hãy viết ra phần tử {{ channel_name }} của $x_1\,m_1 + x_2\,m_2 + x_3\,m_3$ và xem ba con số của nó nằm ở đâu trong $M$.
