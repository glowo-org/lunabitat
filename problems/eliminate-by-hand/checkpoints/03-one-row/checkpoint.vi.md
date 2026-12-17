---
title: Một hàng của ánh xạ
label_z: "Vế phải $z$ sau phép khử: $x' = {{ xs | tex }}$ đi qua ba phép biến đổi hàng, phần tử đầu ở ô trên cùng"
label_abc: "Hàng thứ nhất của ánh xạ: $a$ ở ô trên cùng, $b$ ở giữa, $c$ ở dưới cùng"
---
Hệ phương trình cho hàng thứ nhất của ánh xạ là

$$
M \begin{bmatrix} a \\ b \\ c \end{bmatrix} = x' \qquad M = {{ M | tex }} \qquad x' = {{ xs | tex }}
$$

Ở đây $x'$ liệt kê toạ độ $x$ của ba điểm rơi. Tới giờ bạn chỉ làm việc với $M$, và bạn đã tìm được

$$
U = {{ show.U | tex }} \qquad \ell_{21} = {{ show.l21 }} \qquad \ell_{31} = {{ show.l31 }} \qquad \ell_{32} = {{ show.l32 }}
$$

## Vế phải đi cùng

Mỗi hàng của $M$ là vế trái của một phương trình, và phần tử của $x'$ đứng cạnh nó là vế phải (right-hand side). Khi bạn trừ một bội của một phương trình khỏi một phương trình khác, bạn trừ ở cả hai vế. Vì vậy vế phải đi qua đúng ba bước như ma trận, theo cùng thứ tự và với cùng các hệ số nhân (multiplier):

$$
\text{hàng 2} - \ell_{21} \cdot \text{hàng 1} \qquad \text{hàng 3} - \ell_{31} \cdot \text{hàng 1} \qquad \text{hàng 3} - \ell_{32} \cdot \text{hàng 2}
$$

Ở đây mỗi hàng của vế phải chỉ là một con số. Gọi kết quả là $z$.

![Trái: $M$ với $x'$ bên cạnh (xanh lục). Phải: sau cùng ba bước đó, $U$ với $z$ bên cạnh. Tìm ba số của $z$ là việc đầu tiên của bạn.](figure:rhs_goes_along)

Hệ

$$
U \begin{bmatrix} a \\ b \\ c \end{bmatrix} = z
$$

có cùng nghiệm với hệ bạn bắt đầu.

## Thế ngược

Một hệ tam giác được giải từng ẩn một. Quay lại ví dụ ở checkpoint đầu. Bước $\text{hàng 2} - 6 \cdot \text{hàng 1}$ đưa vế phải của nó từ $(7, 45)$ thành $(7,\ 45 - 6 \cdot 7) = (7, 3)$, và để lại hệ

$$
2a + b = 7 \qquad b = 3
$$

Phương trình cuối chỉ chứa một ẩn, và nó nói $b = 3$. Thay giá trị đó vào phương trình phía trên, và phương trình ấy cũng chỉ còn một ẩn: $2a = 7 - 3$, nên $a = 2$. Đây là **thế ngược (back substitution)**: giải phương trình cuối, mang giá trị lên phương trình phía trên, giải nó, và cứ thế lên tới đỉnh. Mỗi phương trình kết thúc bằng một phép chia cho phần tử trụ (pivot) của nó.

![Thế ngược trên $U$ của bạn, từng hàng một. Hàng được tô chỉ còn một ẩn: phần tử trụ của hàng (xanh dương) nhân với ẩn đó. Các phần tử khác của hàng màu xám: số không, hoặc các số nhân với những ẩn bạn đã biết.](figure:back_order)

## Nhiệm vụ

Đưa $x'$ qua phép khử để được $z$. Sau đó giải hệ có ma trận $U$ và vế phải $z$ bằng thế ngược.

## Cần nộp

- $z$, phần tử đầu ở ô trên cùng.
- Hàng thứ nhất của ánh xạ: $a$ ở ô trên cùng, $b$ ở giữa, $c$ ở dưới cùng.
