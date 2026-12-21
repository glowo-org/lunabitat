---
title: "QR: một khung hình đi qua các nhân tử"
label_c: "Các lượng $c_1$ và $c_2$ của các cột của $Q = {{ k3.Q | tex }}$ trong phần khớp $p = c_1\,q_1 + c_2\,q_2$ của $b = {{ k3.b | tex }}$: $c_1$ ở ô trên, $c_2$ ở ô dưới"
label_flow: "Luồng bình phương tối thiểu $f = (u, v)$ của khung hình 3, với cửa sổ $A = Q\,R$ có $R = {{ k3.R | tex }}$: $u$ ở ô trên, $v$ ở ô dưới"
label_left: "Tổng bình phương các phần dư của luồng đó"
---
Một bộ theo dõi (tracker) không giải lại hệ phương trình chuẩn (normal equations) cho mỗi khung hình. Khi cửa sổ được tạo ra, nó phân tích ma trận gradient một lần, $A = Q\,R$, bằng quá trình Gram–Schmidt trên các cột của $A$, cột thứ nhất trước. $Q$ có các cột trực chuẩn (orthonormal) $q_1$ và $q_2$, và $R$ là ma trận tam giác trên. Với cửa sổ của bạn:

$$
Q = {{ k3.Q | tex }} \qquad R = {{ k3.R | tex }}
$$

Từ đó trở đi nó làm việc với hai nhân tử này. Ở khung hình 3, ba điểm ảnh cho $I_t = ({{ k3.it_list }})$, nên

$$
b = {{ k3.b | tex }}
$$

![Các đường thẳng của ba điểm ảnh ở khung hình 3, mỗi đường mang số của điểm ảnh của nó.](figure:third_frame)

## Cần nộp

- Phần khớp của $b$ là một tổ hợp của hai cột của $Q$, $p = c_1\,q_1 + c_2\,q_2$. Hãy cho biết hai **lượng** của tổ hợp này: $c_1$ ở ô trên, $c_2$ ở ô dưới.
- **Luồng bình phương tối thiểu** (least-squares flow) $f = (u, v)$ của khung hình 3: $u$ ở ô trên, $v$ ở ô dưới.
- **Tổng bình phương các phần dư** (leftover) của luồng đó: một số.

Cả ba phải chính xác. Checkpoint được chấp nhận khi cả ba đều đúng.
