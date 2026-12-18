---
title: Đường thẳng
label_line: "Đường thẳng bình phương tối thiểu $y = m\,x + q$ qua bốn điểm của bạn: $m$ ở ô trên, $q$ ở ô dưới"
label_sse: "Tổng bình phương các phần dư $e_i = y_i - (m\,x_i + q)$ của đường thẳng đó"
---
## Giải hệ phương trình chuẩn

Bốn điểm cạnh của bạn là {% for q in pts %}$({{ q[0] }}, {{ q[1] }})${{ ", " if not loop.last else "." }}{% endfor %} Hệ phương trình chuẩn (normal equations) của chúng, từ checkpoint 2:

$$
\begin{aligned} {{ line.system | join(' \\\\ ') }} \end{aligned}
$$

![Lại là bốn điểm cạnh của bạn. Đường thẳng là thứ bạn cần tìm.](figure:edge_points)

Đây là một hệ hai phương trình bình thường, và phép khử (elimination) giải nó như trong bài *Three Matches, One Affine Map*. Ví dụ của checkpoint 2 có

$$
\begin{aligned} 5m + 3q &= 9 \\ 3m + 3q &= 6 \end{aligned}
$$

Lấy phương trình thứ nhất trừ phương trình thứ hai: $2m = 3$, nên $m = \tfrac{3}{2}$. Thay vào phương trình thứ hai: $3q = 6 - \tfrac{9}{2} = \tfrac{3}{2}$, nên $q = \tfrac{1}{2}$. Đường thẳng tốt nhất qua $(0, 1)$, $(1, 1)$ và $(2, 4)$ là $y = \tfrac{3}{2}x + \tfrac{1}{2}$.

Bạn có thể khử theo thứ tự nào cũng được. Hãy chọn thứ tự giữ cho các số của bạn nhỏ.

## Phép khớp tốt đến đâu?

Ở mỗi cột, đường thẳng có một hàng, $m\,x_i + q$. Đó là giá trị **khớp (fitted)**. Phần dư (leftover) là hàng đo được trừ đi hàng khớp. Với ví dụ:

- ở cột 0, đường thẳng ở $\tfrac{1}{2}$ và điểm ở 1: phần dư là $\tfrac{1}{2}$;
- ở cột 1, đường thẳng ở 2 và điểm ở 1: phần dư là $-1$;
- ở cột 2, đường thẳng ở $\tfrac{7}{2}$ và điểm ở 4: phần dư là $\tfrac{1}{2}$.

Tổng bình phương các phần dư là $\tfrac{1}{4} + 1 + \tfrac{1}{4} = \tfrac{3}{2}$. Đây là con số mà bình phương tối thiểu (least squares) làm cho nhỏ. Mọi đường thẳng khác đều để lại cho ba điểm này một tổng lớn hơn.

Một phần dư được đo **thẳng dọc theo cột**: chỉ theo $y$. Nó không phải là khoảng cách từ điểm tới đường thẳng. Khoảng cách đó được đo vuông góc với đường thẳng, và nó ngắn hơn.

![Một điểm và một đường thẳng. Phần dư (tím) chạy dọc theo cột của điểm, từ đường thẳng tới điểm. Khoảng cách tới đường thẳng (xám, nét đứt) gặp đường thẳng theo một góc vuông.](figure:two_distances)

Điều này hợp với cách các điểm được tạo ra. Bộ dò chọn cột và đo hàng, nên sai số nằm ở $y$.

## Nhiệm vụ

1. Giải hệ phương trình chuẩn của bạn để tìm $m$ và $q$.
2. Tính bốn phần dư $e_i = y_i - (m\,x_i + q)$ của đường thẳng, bình phương chúng, rồi cộng lại.

## Cần nộp

- Đường thẳng: $m$ ở ô trên, $q$ ở ô dưới.
- Tổng bình phương các phần dư: một số.

Checkpoint được chấp nhận khi cả hai đều đúng.
