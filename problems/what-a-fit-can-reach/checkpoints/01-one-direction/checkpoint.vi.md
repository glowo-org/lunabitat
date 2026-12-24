---
title: Chiếu lên một hướng
label_P: "Ma trận $P$ chiếu lên đường thẳng của $a = {{ one.a | tex }}$: ba hàng, mỗi hàng ba ô, từng phần tử ở đúng chỗ như khi bạn viết ra giấy"
label_left: "Phần mà $P$ để lại từ mảnh ảnh $b = {{ one.b | tex }}$: phần dư $b - P\,b$, điểm ảnh bên trái ở ô trên cùng"
---
Một ngọn đèn ở bên cạnh thêm vào bức ảnh một quầng sáng, mạnh ở điểm ảnh này và yếu ở điểm ảnh kế tiếp. Trước khi so hai mảnh ảnh (patch), cần bỏ quầng sáng đó đi. Bạn biết **mẫu (pattern)** $a$ của nó: nó hiện ra mạnh đến đâu ở mỗi điểm ảnh. Bạn không biết một mảnh ảnh $b$ chứa bao nhiêu phần của mẫu.

$$
a = {{ one.a | tex }} \qquad b = {{ one.b | tex }}
$$

![Mẫu và mảnh ảnh của bạn. Mỗi thanh là một điểm ảnh, điểm ảnh bên trái đứng trước. Độ sáng được đo từ một màu xám ở giữa: thanh chĩa xuống là tối hơn màu đó.](figure:one_given)

Đây là một phép khớp (fit) với một ẩn, $g\,a \approx b$. Phần của mảnh ảnh mà mẫu giải thích được là hình chiếu của $b$ lên $a$, còn phần dư (leftover) chính là mảnh ảnh mà bạn đem đi so.

## Một ma trận cho mọi mảnh ảnh

Một bộ so khớp bỏ cùng một mẫu khỏi hàng nghìn mảnh ảnh. Vì vậy nó chỉ dựng một ma trận $P$, tạo từ riêng $a$, sao cho $P\,b$ là hình chiếu của $b$ lên $a$ **với mọi mảnh ảnh $b$**. Đó là **ma trận chiếu (projection matrix)** lên đường thẳng của $a$.

Với mẫu hằng $(1, 1, 1)$, ma trận này đặt trung bình của mảnh ảnh vào mọi điểm ảnh:

$$
\frac{1}{3}\begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix} \begin{bmatrix} 5 \\ 2 \\ 2 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \\ 3 \end{bmatrix}
$$

![Mảnh ảnh $(5, 2, 2)$ bằng trung bình của nó ở mọi điểm ảnh (xanh lá) cộng với phần dư (tím).](figure:mean_example)

Mẫu của bạn không phải mẫu hằng, nên $P$ của bạn là một ma trận khác.

## Cần nộp

- $P$, cho mẫu của bạn: ba hàng, mỗi hàng ba ô, từng phần tử ở đúng chỗ như khi bạn viết ra giấy.
- Phần dư $b - P\,b$: điểm ảnh bên trái ở ô trên cùng.

<!-- hints -->
$P$ làm gì với mảnh ảnh $(1, 0, 0)$?
<!-- /hints -->

## Ghi chú

Một cách kiểm tra trước khi gửi: $P\,a$ phải cho lại đúng $a$.
