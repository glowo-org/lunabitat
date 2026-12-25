---
title: Làm mờ nhiều lần
label_xk: "Ba điểm ảnh sau {{ bl.k }} lượt của kernel $({{ bl.kernel | join(',\\ ') }})$ trên vòng, bắt đầu từ $x_0 = ({{ bl.x | join(', ') }})$: điểm ảnh 1 ở ô trên cùng, rồi đến điểm ảnh 2 và điểm ảnh 3; mỗi ô có thể là một biểu thức, chẳng hạn 5*(3/7)^4"
label_detail: "Số $f$ sao cho chi tiết của mọi điểm ảnh sau {{ bl.k }} lượt bằng $f$ lần chi tiết ban đầu của nó (chi tiết của một điểm ảnh là giá trị của nó trừ đi trung bình của ba điểm ảnh)"
---
Một lượt (pass) làm mờ (blur) nhẹ chỉ làm bức ảnh thay đổi một chút. Muốn mờ hơn, chương trình chạy lại đúng lượt đó nhiều lần. Mỗi lượt là cùng một ma trận, nên ở đây ta lại gặp luỹ thừa của một ma trận.

## Một vòng gồm ba điểm ảnh

Hãy lấy một bức ảnh rất nhỏ: ba điểm ảnh xếp thành vòng, nên mỗi điểm ảnh có hai điểm ảnh kia là hàng xóm. Mỗi lượt thay mỗi điểm ảnh bằng $1 - 2a$ lần chính nó cộng với $a$ lần mỗi hàng xóm. Đó là kernel $(a,\ 1 - 2a,\ a)$. Tác động lên cột $x$ gồm ba điểm ảnh, nó là ma trận

$$
B = \begin{bmatrix} 1 - 2a & a & a \\ a & 1 - 2a & a \\ a & a & 1 - 2a \end{bmatrix}
$$

## Bức ảnh của bạn

Kernel của bạn là $({{ bl.kernel | join(",\\ ") }})$, nên

$$
B = {{ bl.B | tex }} \qquad x_0 = {{ bl.x | tex }}
$$

![Ba điểm ảnh của $x_0$ với độ sáng của chúng. Trên vòng, điểm ảnh 1 và điểm ảnh 3 cũng là hàng xóm của nhau.](figure:three_pixels)

Làm mờ là làm mất chi tiết. **Chi tiết (detail)** của một điểm ảnh là giá trị của nó trừ đi trung bình của ba điểm ảnh: các điểm ảnh $(5, 2, 2)$ có trung bình là 3 và các chi tiết là $(2, -1, -1)$. Sau $k$ lượt làm mờ của bạn, chi tiết của mọi điểm ảnh đều bằng cùng một số $f$ nhân với chi tiết ban đầu của nó.

## Nhiệm vụ

1. Tìm các điểm ảnh $x_{ {{ bl.k }} } = B^{ {{ bl.k }} } x_0$ sau {{ bl.k }} lượt.
2. Tìm số $f$ ứng với {{ bl.k }} lượt đó.

## Cần nộp

- $x_{ {{ bl.k }} }$: điểm ảnh 1 ở ô trên cùng, rồi đến điểm ảnh 2 và điểm ảnh 3. Mỗi ô có thể là một biểu thức, chẳng hạn `5*(3/7)^4`.
- $f$: một số. Nó âm nếu các chi tiết đã đổi dấu.

Cả hai phải chính xác.

<!-- hints -->
Ba điểm ảnh bằng nhau qua một lượt thì thành gì?

<!-- hint -->
Còn riêng phần chi tiết, qua một lượt thì thành gì?
<!-- /hints -->
