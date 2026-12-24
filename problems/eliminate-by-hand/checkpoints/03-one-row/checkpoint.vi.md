---
title: Một hàng của ánh xạ
label_z: "Vế phải $z$ sau phép khử: $x' = {{ xs | tex }}$ đi qua ba phép biến đổi hàng, phần tử đầu ở ô trên cùng"
label_abc: "Hàng thứ nhất của ánh xạ: $a$ ở ô trên cùng, $b$ ở giữa, $c$ ở dưới cùng"
---
Hệ phương trình cho hàng thứ nhất của ánh xạ có vế phải là toạ độ $x$ của ba điểm rơi:

$$
M \begin{bmatrix} a \\ b \\ c \end{bmatrix} = x' = {{ xs | tex }}
$$

Tới giờ bạn chỉ làm việc với $M$. Nhưng khi lấy một phương trình trừ đi một phương trình khác, bạn trừ ở cả hai vế. Vậy vế phải (right-hand side) cũng đi qua đúng ba bước đó, theo cùng thứ tự và với cùng các hệ số nhân (multiplier):

$$
\text{hàng 2} - \ell_{21} \cdot \text{hàng 1} \qquad \text{hàng 3} - \ell_{31} \cdot \text{hàng 1} \qquad \text{hàng 3} - \ell_{32} \cdot \text{hàng 2}
$$

$$
\ell_{21} = {{ show.l21 }} \qquad \ell_{31} = {{ show.l31 }} \qquad \ell_{32} = {{ show.l32 }}
$$

Ở đây mỗi hàng chỉ là một con số. Gọi kết quả là $z$.

![Trái: $M$ với $x'$ bên cạnh (xanh lục). Phải: sau ba bước, $U$ với $z$ bên cạnh. Hệ này có cùng nghiệm.](figure:rhs_goes_along)

## Thế ngược

Ví dụ ở checkpoint 1 kết thúc với

$$
2a + b = 7 \qquad b = 3
$$

Phương trình cuối cho ${b = 3}$. Thay vào phương trình phía trên, và nó cũng chỉ còn một ẩn: ${2a = 7 - 3}$, nên ${a = 2}$. Cách giải này gọi là **thế ngược (back substitution)**: giải phương trình cuối, thay giá trị vừa tìm được vào phương trình phía trên, giải tiếp, và cứ thế lên tới phương trình đầu.

## Cần nộp

- $z$, phần tử đầu ở ô trên cùng.
- Hàng thứ nhất của ánh xạ, tìm từ $U$ và $z$ bằng thế ngược: $a$ ở ô trên cùng, $b$ ở giữa, $c$ ở dưới cùng.
