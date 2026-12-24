---
title: Ba điểm ảnh
label_d: "$d$, thành phần $z$ của $(B - A) \times (C - A)$, với các điểm ảnh $A = ({{ pix_a | join(', ') }})$, $B = ({{ pix_b | join(', ') }})$ và $C = ({{ pix_c | join(', ') }})$"
label_area: "Diện tích có dấu của tam giác $ABC$ như màn hình hiển thị: diện tích của nó, mang dấu cộng nếu $C$ nằm bên trái khi đi từ $A$ tới $B$ trên màn hình, và dấu trừ nếu $C$ nằm bên phải"
---
## Tích có hướng trong mặt phẳng

Lấy hai mũi tên $u$ và $v$ của mặt phẳng và đặt chúng nằm phẳng trong không gian: thêm cho mỗi mũi tên một thành phần thứ ba bằng 0. Tích có hướng của chúng vuông góc với mặt phẳng, nên chỉ còn lại thành phần $z$:

$$
\begin{bmatrix} u_x \\ u_y \\ 0 \end{bmatrix} \times \begin{bmatrix} v_x \\ v_y \\ 0 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ u_x v_y - u_y v_x \end{bmatrix}
$$

Số $u_x v_y - u_y v_x$ gọi là **tích có hướng 2D (2D cross product)**. Độ lớn của nó là diện tích hình bình hành của $u$ và $v$. Dấu của nó cho biết bên trái hay bên phải: trên giấy kẻ ô, với $x$ sang phải và $y$ hướng lên, nó dương khi quay từ $u$ sang $v$ là ngược chiều kim đồng hồ, tức là khi $v$ chỉ về bên trái của $u$.

![Hai mũi tên $u = (3, 1)$ và $v = (1, 2)$ trên giấy kẻ ô, $y$ hướng lên. Quay từ $u$ sang $v$ là ngược chiều kim đồng hồ, và $3 \cdot 2 - 1 \cdot 1 = 5$ là số dương.](figure:paper_left)

Với ba điểm $A$, $B$, $C$, lấy $u = B - A$ và $v = C - A$, và gọi tích có hướng 2D của chúng là $d$. Trên giấy kẻ ô, $d > 0$ nghĩa là $C$ nằm bên trái của người đi từ $A$ tới $B$, còn $d < 0$ nghĩa là $C$ nằm bên phải. Khi đó một nửa của $d$ là **diện tích có dấu (signed area)** của tam giác $ABC$.

## Các điểm ảnh của bạn

$$
A = ({{ pix_a | join(', ') }}) \qquad B = ({{ pix_b | join(', ') }}) \qquad C = ({{ pix_c | join(', ') }})
$$

Đây là các điểm ảnh $(x, y)$ của một bức ảnh: cột $x$, hàng $y$, và hàng được đếm từ trên xuống. Vì thế trên màn hình, $y$ hướng **xuống**. Công thức của $d$ chỉ thấy các con số. Còn trên màn hình, dấu của $d$ ứng với bên trái hay bên phải thì bạn phải tự tìm ra.

![Ba điểm ảnh của bạn trên màn hình, $y$ hướng xuống. Xanh lam: $B - A$. Cam: $C - A$.](figure:your_pixels)

## Cần nộp

- $d$, thành phần $z$ của $(B - A) \times (C - A)$, với hai thừa số đúng theo thứ tự này: một số nguyên.
- Diện tích có dấu của tam giác $ABC$ như bạn thấy trên màn hình: một số, kèm dấu của nó. Hãy nhìn bức ảnh trên màn hình và đi từ $A$ tới $B$. Diện tích mang **dấu cộng nếu $C$ nằm bên trái bạn** (khi đó $A$, $B$, $C$ đi vòng ngược chiều kim đồng hồ trên màn hình), và mang dấu trừ nếu $C$ nằm bên phải bạn.

## Ghi chú

Quy tắc về dấu rất dễ bị nhớ ngược. Lấy ba điểm ảnh dễ hình dung, chẳng hạn $(0, 0)$, $(1, 0)$ và $(0, 1)$, bạn kiểm tra được ngay trong vài giây.
