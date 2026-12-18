---
title: Chiếu lên hai cột
label_P: "Ma trận $P$ chiếu lên mặt phẳng của các cột của $A = {{ two.A | tex }}$: ba hàng, mỗi hàng ba ô"
label_p: "Mảnh ảnh khớp $p = P\,b$ với $b = {{ two.b | tex }}$: điểm ảnh bên trái ở ô trên cùng"
label_e: "Phần dư $e = b - p$: điểm ảnh bên trái ở ô trên cùng"
---
## Hai mẫu cùng lúc

Giờ có hai mẫu (pattern), $a_1$ và $a_2$. Hãy nghĩ đến một độ sáng chung và quầng sáng của một ngọn đèn, hoặc hai khuôn mẫu (template) mà một mảnh ảnh có thể là tổ hợp của chúng. Đặt chúng cạnh nhau thành các cột của một ma trận $A$. Ma trận này có một hàng cho mỗi điểm ảnh và một cột cho mỗi mẫu, như trong bài *The Line Nobody Is On*: một hàng cho mỗi phép đo, một cột cho mỗi ẩn.

Một mảnh ảnh được tạo từ hai mẫu và không gì khác là

$$
w_1\,a_1 + w_2\,a_2 = A\,w
$$

Lấy mọi cặp lượng $w_1$, $w_2$. Các mảnh ảnh bạn nhận được lấp đầy một mặt phẳng đi qua gốc toạ độ, mặt phẳng của hai cột. Sách gọi nó là **không gian cột** (column space) của $A$. Dù $w$ là gì, phép khớp $A\,w$ vẫn nằm trong mặt phẳng này. Nó không với tới được gì khác.

![Hai mẫu $a_1$ (xanh dương) và $a_2$ (cam) của bạn thành các mũi tên trong không gian, và một mảnh của mặt phẳng chứa mọi tổ hợp của chúng (xám). Mảnh ảnh $b$ của bạn (đen) không nằm trong mặt phẳng đó. Các trục 1, 2 và 3 là ba điểm ảnh, và một đường nét đứt hạ từ mỗi đầu mút xuống mặt sàn.](figure:two_given)

Mảnh ảnh $b$ của bạn không nằm trong mặt phẳng, nên không tổ hợp nào của các mẫu bằng nó. Bình phương tối thiểu (least squares) lấy tổ hợp gần $b$ nhất. Gọi nó là $p$, **mảnh ảnh khớp** (fitted patch). Phần dư (leftover) là $e = b - p$.

<!-- page -->

## Từ hệ phương trình chuẩn đến một ma trận

Bạn biết cách tìm $w$ tốt nhất. Phần dư phải trực giao với cả hai cột, và điều đó cho ra hệ phương trình chuẩn (normal equations):

$$
A^\top A\,w = A^\top b
$$

Hai cột của bạn không nằm trên một đường thẳng, nên $A^\top A$ có nghịch đảo, và $w = (A^\top A)^{-1} A^\top b$. Mảnh ảnh khớp là $A$ nhân với $w$ này:

$$
p = A\,w = A\,(A^\top A)^{-1} A^\top\,b
$$

Một lần nữa, mọi thứ đứng trước $b$ chỉ được tạo từ các mẫu:

$$
P = A\,(A^\top A)^{-1} A^\top
$$

Đây là ma trận chiếu (projection matrix) lên mặt phẳng của các cột. Với chỉ một cột $a$, nó là ma trận của checkpoint trước: khi đó $A^\top A$ là số $a^\top a$, và nghịch đảo của nó là phép chia. Với hai cột, phép chia trở thành nghịch đảo của một ma trận $2 \times 2$, thứ bạn đã biết từ bài *Undoing a Warp*.

Đừng tách $(A^\top A)^{-1}$ thành $A^{-1}$ và $(A^\top)^{-1}$. $A$ không vuông, và nó không có nghịch đảo.

## Một ví dụ: một độ sáng và một dốc

Lấy mẫu hằng $a_1 = (1, 1, 1)$ và một dốc (ramp) $a_2 = (0, 1, 2)$, tăng đều từ trái sang phải. Một tổ hợp của hai mẫu này là một mảnh ảnh có ba điểm ảnh tăng hoặc giảm theo những bước đều nhau.

$$
A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix} \qquad A^\top A = \begin{bmatrix} 3 & 3 \\ 3 & 5 \end{bmatrix} \qquad (A^\top A)^{-1} = \frac{1}{6}\begin{bmatrix} 5 & -3 \\ -3 & 3 \end{bmatrix}
$$

Giữ $\tfrac{1}{6}$ ở bên ngoài, và nhân các ma trận số nguyên: trước hết $A$ nhân với ma trận ở giữa, rồi kết quả nhân với $A^\top$.

$$
A\begin{bmatrix} 5 & -3 \\ -3 & 3 \end{bmatrix} = \begin{bmatrix} 5 & -3 \\ 2 & 0 \\ -1 & 3 \end{bmatrix} \qquad P = \frac{1}{6}\begin{bmatrix} 5 & -3 \\ 2 & 0 \\ -1 & 3 \end{bmatrix}\begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 2 \end{bmatrix} = \frac{1}{6}\begin{bmatrix} 5 & 2 & -1 \\ 2 & 2 & 2 \\ -1 & 2 & 5 \end{bmatrix}
$$

Với mảnh ảnh $b = (1, 5, 3)$, điều này cho $p = P\,b = (2, 3, 4)$ và $e = b - p = (-1, 2, -1)$.

![Mảnh ảnh $(1, 5, 3)$ (đen), tổ hợp gần nhất của một độ sáng không đổi và một dốc (xanh lá), và phần còn lại (tím). Các thanh xanh lá tăng theo những bước đều nhau: đỉnh của chúng nằm trên một đường thẳng.](figure:ramp_example)

Phép chia để sau cùng, và nhờ vậy mọi phép tính đều là số nguyên. Hãy làm như vậy với các ma trận của bạn: nghịch đảo của một ma trận $2 \times 2$ là 1 chia cho định thức của nó, nhân với một ma trận số nguyên, và phần 1 chia cho định thức có thể đợi đến cuối.

## Nhiệm vụ

Hai mẫu của bạn là các cột của $A$, và $b$ là mảnh ảnh của bạn:

$$
A = {{ two.A | tex }} \qquad b = {{ two.b | tex }}
$$

1. Dựng ma trận $P$ chiếu lên mặt phẳng của các cột của $A$.
2. Tìm mảnh ảnh khớp $p = P\,b$.
3. Tìm phần dư $e = b - p$.

## Cần nộp

- $P$: ba hàng, mỗi hàng ba ô. Các phần tử của nó là phân số. Bạn có thể rút gọn hoặc không: biểu mẫu đọc `12/16` và `3/4` là cùng một số.
- $p$: điểm ảnh bên trái ở ô trên cùng.
- $e$: điểm ảnh bên trái ở ô trên cùng. Nó là $b$ trừ $p$.

Checkpoint được chấp nhận khi cả ba đều đúng. Hai cách kiểm tra trước khi gửi: $P$ đối xứng, và $P\,A$ phải cho lại $A$, vì mỗi mẫu đã nằm sẵn trong mặt phẳng.
