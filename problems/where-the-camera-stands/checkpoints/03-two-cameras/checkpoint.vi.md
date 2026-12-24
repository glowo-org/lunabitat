---
title: Hai máy ảnh
label_R12: "Phép quay $R_{12}$ với $X_2 = R_{12}\,X_1 + t_{12}$ cho mọi điểm, cho hai máy ảnh $X_1 = R_1 X + t_1$ và $X_2 = R_2 X + t_2$ có $R_1 = {{ k3.R1_small }}$ và $R_2 = {{ k3.R2_small }}$: từng phần tử ở đúng chỗ như khi bạn viết ra giấy, một phân số gõ như 2/{{ pair.den }}"
label_X2: "Toạ độ $X_2$ trong máy ảnh 2 của điểm có $X_1 = ({{ pair.X1 | join(', ') }})$ trong máy ảnh 1, với $t_1 = ({{ pair.t1 | join(', ') }})$ và $t_2 = ({{ pair.t2 | join(', ') }})$: ba phần tử của nó từ trên xuống dưới"
---
Một robot mang hai máy ảnh. Robot có hệ toạ độ riêng, gọi là toạ độ **thân (body)**, và mỗi máy ảnh có một tư thế (pose) dẫn từ thân vào máy ảnh đó:

$$
X_1 = R_1\,X + t_1 \qquad X_2 = R_2\,X + t_2
$$

Ở đây $X$ là toạ độ thân của một điểm, $X_1$ là toạ độ của nó trong máy ảnh 1, và $X_2$ là toạ độ của nó trong máy ảnh 2.

Để đo độ sâu bằng hai máy ảnh, code stereo cần tư thế dẫn thẳng từ máy ảnh 1 vào máy ảnh 2, không còn thân robot ở giữa:

$$
X_2 = R_{12}\,X_1 + t_{12}
$$

## Hai máy ảnh của bạn

$$
R_1 = {{ k3.R1 }} \qquad t_1 = {{ pair.t1 | tex }}
$$

$$
R_2 = {{ k3.R2 }} \qquad t_2 = {{ pair.t2 | tex }}
$$

Máy ảnh 1 báo một điểm $P$ của cảnh, trong toạ độ của chính nó:

$$
X_1 = {{ pair.X1 | tex }}
$$

![Hai máy ảnh của bạn và điểm $P$ trong toạ độ thân; các đường nét đứt màu xám đi thẳng xuống cùng một mức. Mỗi máy ảnh nhìn từ đỉnh hình chóp của nó về phía đáy, và tam giác nhỏ đánh dấu cạnh trên của ảnh.](figure:two_cameras)

## Nhiệm vụ

1. Tìm $R_{12}$, phép quay của tư thế dẫn từ máy ảnh 1 vào máy ảnh 2.
2. Tìm $X_2$, toạ độ của $P$ trong máy ảnh 2.

## Cần nộp

- $R_{12}$: ba hàng, mỗi hàng ba ô, từng phần tử ở đúng chỗ như khi bạn viết ra giấy. Gõ phân số như `2/{{ pair.den }}`.
- $X_2$: ba phần tử từ trên xuống dưới. Chúng là số nguyên.

Cả hai phải chính xác.

## Ghi chú

Trên đường từ máy ảnh 1 sang máy ảnh 2, điểm đi qua toạ độ thân. Với các số của bạn, toạ độ thân là số nguyên, nên đó là chỗ thích hợp để dừng lại kiểm tra.
