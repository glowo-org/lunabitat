---
title: "Ma trận trực giao: máy ảnh đứng ở đâu"
label_origin: "{% if pose.mode == 'into' %}Vị trí của máy ảnh trong toạ độ tấm đánh dấu, với tư thế $X_c = R\,X_m + t$ có $R = \tfrac{1}{ {{ k4.den }} } {{ k4.N | tex }}$ và $t = ({{ pose.v | join(', ') }})${% else %}Đỉnh $o$ của tấm đánh dấu trong toạ độ máy ảnh, với tư thế $X_c = R\,(X_m - C)$ có $R = \tfrac{1}{ {{ k4.den }} } {{ k4.N | tex }}$ và $C = ({{ pose.v | join(', ') }})${% endif %}: ba phần tử của nó từ trên xuống dưới"
label_point: "Toạ độ tấm đánh dấu của điểm $P$ có toạ độ máy ảnh $({{ pose.P | join(', ') }})$: ba phần tử của nó từ trên xuống dưới"
---
Phép quay mà bạn đã tìm ra:

$$
R = \frac{1}{ {{ k4.den }} } {{ k4.N | tex }}
$$

Các cột của nó là ba trục của tấm đánh dấu (marker), viết trong toạ độ máy ảnh: cạnh thứ nhất, cạnh thứ hai, và pháp tuyến (normal) của mặt tấm đánh dấu.

## Hai hệ toạ độ

Bây giờ một điểm của không gian có hai bộ toạ độ.

- **Toạ độ tấm đánh dấu** $X_m$ bắt đầu ở đỉnh $o$ của tấm đánh dấu và đếm dọc theo ba trục đó. Một đơn vị là cạnh của tấm đánh dấu.
- **Toạ độ máy ảnh** $X_c$ bắt đầu ở máy ảnh: $x$ sang phải, $y$ xuống dưới, $z$ về phía trước. Chúng dùng cùng đơn vị đó.

{% if pose.mode == "into" -%}
Chương trình lưu **tư thế (pose)** của tấm đánh dấu thành phép quay $R$ và một phép tịnh tiến (translation) $t$. Chúng dẫn từ toạ độ tấm đánh dấu vào toạ độ máy ảnh:

$$
X_c = R\,X_m + t \qquad t = {{ pose.v | tex }}
$$

Một cảm biến độ sâu (depth sensor) trên máy ảnh đã đo thêm một điểm nữa, đầu của một dụng cụ được giơ phía trên tờ giấy. Trong toạ độ máy ảnh, nó là

$$
P = {{ pose.P | tex }}
$$

![Cảnh của bạn trong toạ độ máy ảnh. Máy ảnh ở gốc và nhìn dọc theo $z_c$; tam giác nhỏ đánh dấu cạnh trên của ảnh. Mũi tên nét đứt $t$ dẫn tới đỉnh $o$ của tấm đánh dấu. Các mũi tên màu ở đó là ba trục của tấm đánh dấu, chính là các cột của $R$. Hình vuông sẫm là tấm đánh dấu, trên một mảnh của tờ giấy. Điểm xanh lục là $P$.](figure:your_scene)

## Cần nộp

- Vị trí của máy ảnh trong toạ độ tấm đánh dấu: ba phần tử của nó từ trên xuống dưới.
- Toạ độ tấm đánh dấu của $P$: ba phần tử của nó từ trên xuống dưới.
{%- else -%}
Chương trình lưu **tư thế (pose)** thành phép quay $R$ và vị trí $C$ của máy ảnh, cho trong toạ độ tấm đánh dấu. Chúng dẫn từ toạ độ tấm đánh dấu vào toạ độ máy ảnh:

$$
X_c = R\,(X_m - C) \qquad C = {{ pose.v | tex }}
$$

Một cảm biến độ sâu (depth sensor) trên máy ảnh đã đo thêm một điểm nữa, đầu của một dụng cụ được giơ phía trên tờ giấy. Trong toạ độ máy ảnh, nó là

$$
P = {{ pose.P | tex }}
$$

![Trái: cảnh của bạn trong toạ độ tấm đánh dấu. Hình vuông sẫm là tấm đánh dấu, trên một mảnh của tờ giấy, với đỉnh $o$ ở gốc và ba trục của nó được tô màu. Mũi tên nét đứt $C$ dẫn tới máy ảnh, máy ảnh nhìn dọc theo $z_c$; tam giác nhỏ đánh dấu cạnh trên của ảnh. Phải: điểm $P$ như máy ảnh đo được, trong toạ độ máy ảnh.](figure:your_scene)

## Cần nộp

- Đỉnh $o$ của tấm đánh dấu trong toạ độ máy ảnh: ba phần tử của nó từ trên xuống dưới.
- Toạ độ tấm đánh dấu của $P$: ba phần tử của nó từ trên xuống dưới.
{%- endif %}

Cả sáu phần tử đều là số nguyên.
