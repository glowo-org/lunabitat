---
title: "Ma trận trực giao: máy ảnh đứng ở đâu"
label_origin: "{% if pose.mode == 'into' %}Vị trí của máy ảnh trong toạ độ tấm đánh dấu, với tư thế $X_c = R\,X_m + t$ có $R = \tfrac{1}{ {{ k4.den }} } {{ k4.N | tex }}$ và $t = ({{ pose.v | join(', ') }})${% else %}Đỉnh $o$ của tấm đánh dấu trong toạ độ máy ảnh, với tư thế $X_c = R\,(X_m - C)$ có $R = \tfrac{1}{ {{ k4.den }} } {{ k4.N | tex }}$ và $C = ({{ pose.v | join(', ') }})${% endif %}: ba phần tử của nó từ trên xuống dưới"
label_point: "Toạ độ tấm đánh dấu của điểm $P$ có toạ độ máy ảnh $({{ pose.P | join(', ') }})$: ba phần tử của nó từ trên xuống dưới"
---
Phép quay mà bạn đã tìm ra:

$$
R = \frac{1}{ {{ k4.den }} } {{ k4.N | tex }}
$$

Các cột của nó là ba trục của tấm đánh dấu (marker), viết trong toạ độ máy ảnh: cạnh thứ nhất, cạnh thứ hai, và pháp tuyến (normal) của mặt tấm đánh dấu. Bây giờ mỗi điểm trong không gian có hai bộ toạ độ:

- **Toạ độ tấm đánh dấu** $X_m$ tính từ đỉnh $o$ của tấm đánh dấu và đếm dọc theo ba trục đó. Một đơn vị là một cạnh của tấm đánh dấu.
- **Toạ độ máy ảnh** $X_c$ tính từ máy ảnh và đếm dọc theo các trục của máy ảnh, với cùng đơn vị.

{% if pose.mode == "into" -%}
Chương trình lưu **tư thế** (pose) của tấm đánh dấu bằng phép quay $R$ và một phép tịnh tiến (translation) $t$. Chúng dẫn từ toạ độ tấm đánh dấu sang toạ độ máy ảnh:

$$
X_c = R\,X_m + t \qquad t = {{ pose.v | tex }}
$$

Một cảm biến độ sâu (depth sensor) trên máy ảnh đo thêm được một điểm $P$ nữa: đầu của một dụng cụ đang được giơ phía trên tờ giấy. Trong toạ độ máy ảnh, nó là

$$
P = {{ pose.P | tex }}
$$

![Cảnh của bạn trong toạ độ máy ảnh: máy ảnh (tam giác nhỏ đánh dấu cạnh trên của ảnh), mũi tên nét đứt $t$ tới đỉnh $o$, và $P$ màu xanh lục. Các mũi tên màu là các trục của tấm đánh dấu, còn hình vuông sẫm là tấm đánh dấu trên một mảnh của tờ giấy.](figure:your_scene)

## Cần nộp

- Vị trí của máy ảnh trong toạ độ tấm đánh dấu: ba phần tử từ trên xuống dưới.
- Toạ độ tấm đánh dấu của $P$: ba phần tử từ trên xuống dưới.
{%- else -%}
Chương trình lưu **tư thế** (pose) bằng phép quay $R$ và vị trí $C$ của máy ảnh trong toạ độ tấm đánh dấu. Chúng dẫn từ toạ độ tấm đánh dấu sang toạ độ máy ảnh:

$$
X_c = R\,(X_m - C) \qquad C = {{ pose.v | tex }}
$$

Một cảm biến độ sâu (depth sensor) trên máy ảnh đo thêm được một điểm $P$ nữa: đầu của một dụng cụ đang được giơ phía trên tờ giấy. Trong toạ độ máy ảnh, nó là

$$
P = {{ pose.P | tex }}
$$

![Trái: cảnh của bạn trong toạ độ tấm đánh dấu, với mũi tên nét đứt $C$ tới máy ảnh (tam giác nhỏ đánh dấu cạnh trên của ảnh). Các mũi tên màu là các trục của tấm đánh dấu, còn hình vuông sẫm là tấm đánh dấu trên một mảnh của tờ giấy. Phải: điểm $P$ như máy ảnh đo được.](figure:your_scene)

## Cần nộp

- Đỉnh $o$ của tấm đánh dấu trong toạ độ máy ảnh: ba phần tử từ trên xuống dưới.
- Toạ độ tấm đánh dấu của $P$: ba phần tử từ trên xuống dưới.
{%- endif %}

Cả sáu phần tử đều là số nguyên.
