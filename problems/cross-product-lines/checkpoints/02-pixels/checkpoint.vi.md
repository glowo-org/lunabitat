---
title: Ba điểm ảnh
label_d: "$d$, thành phần $z$ của $(B - A) \times (C - A)$, với các điểm ảnh $A = ({{ pix_a | join(', ') }})$, $B = ({{ pix_b | join(', ') }})$ và $C = ({{ pix_c | join(', ') }})$"
label_area: "Diện tích có dấu của tam giác $ABC$ như màn hình hiển thị: diện tích của nó, mang dấu cộng nếu $C$ nằm bên trái khi đi từ $A$ tới $B$ trên màn hình, và dấu trừ nếu $C$ nằm bên phải"
---
## Tích có hướng trong mặt phẳng

Lấy hai mũi tên của mặt phẳng, $u$ và $v$, và đặt chúng nằm phẳng trong không gian: thêm cho mỗi mũi tên một thành phần thứ ba bằng 0. Giờ chúng nằm trên sàn, $z = 0$. Tích có hướng của chúng phải vuông góc với sàn, nên nó chỉ thẳng lên hoặc thẳng xuống, dọc theo trục $z$. Hai thành phần của nó bằng 0:

$$
\begin{bmatrix} u_x \\ u_y \\ 0 \end{bmatrix} \times \begin{bmatrix} v_x \\ v_y \\ 0 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ u_x v_y - u_y v_x \end{bmatrix}
$$

![Hai mũi tên $u = (3, 1)$ và $v = (1, 2)$ nằm trên sàn. Tích có hướng của chúng dựng thẳng lên, và chiều cao của nó, $3 \cdot 2 - 1 \cdot 1 = 5$, là diện tích hình bình hành của chúng.](figure:flat_cross)

Con số duy nhất còn lại, $u_x v_y - u_y v_x$, là **tích có hướng 2D** (2D cross product). Nó giữ lại hai ý nghĩa từ checkpoint 1.

- **Độ lớn** của nó là diện tích hình bình hành tạo bởi $u$ và $v$.
- **Dấu** của nó cho biết một phía. Trên giấy kẻ ô, với $x$ hướng sang phải và $y$ hướng lên, nó dương khi vòng quay từ $u$ sang $v$ ngược chiều kim đồng hồ, tức là khi $v$ chỉ về bên trái của $u$.

![Cũng hai mũi tên đó trên giấy kẻ ô, $y$ hướng lên. Vòng quay từ $u$ sang $v$ ngược chiều kim đồng hồ, $v$ chỉ về bên trái của $u$, và tích có hướng 2D, bằng 5, là số dương.](figure:paper_left)

Với ba điểm $A$, $B$, $C$, lấy $u = B - A$ và $v = C - A$:

$$
d = (b_x - a_x)(c_y - a_y) - (b_y - a_y)(c_x - a_x)
$$

Trên giấy kẻ ô, $d > 0$ nghĩa là $C$ nằm bên trái người đi từ $A$ tới $B$; $d < 0$ nghĩa là nó nằm bên phải; còn $d = 0$ nghĩa là ba điểm thẳng hàng. Một nửa của $d$, $\tfrac{d}{2}$, là **diện tích có dấu** (signed area) của tam giác $ABC$.

## Trên màn hình

Một bức ảnh không có các trục như giấy kẻ ô. Điểm ảnh $(x, y)$ nằm ở cột $x$ và hàng $y$, và các hàng được đếm từ trên xuống. Vì thế trên màn hình, $y$ hướng **xuống**.

Công thức tính $d$ chỉ thấy các con số. Nó không biết chúng sẽ được vẽ theo chiều nào. Dấu của nó nghĩa là trái hay phải trên màn hình thì bạn phải tự suy ra.

## Các điểm ảnh của bạn

Ba điểm ảnh của một bức ảnh, dạng $(x, y)$ với $x$ hướng sang phải và $y$ hướng xuống:

$$
A = ({{ pix_a | join(', ') }}) \qquad B = ({{ pix_b | join(', ') }}) \qquad C = ({{ pix_c | join(', ') }})
$$

![Ba điểm ảnh của bạn trên màn hình, $y$ hướng xuống. Xanh lam: $B - A$. Cam: $C - A$.](figure:your_pixels)

## Nhiệm vụ

1. Tính $d$, thành phần $z$ của $(B - A) \times (C - A)$, với hai thừa số đúng theo thứ tự này.
2. Tìm diện tích có dấu của tam giác $ABC$ như màn hình hiển thị. Nhìn bức ảnh trên màn hình và đi từ $A$ tới $B$. Diện tích có dấu là diện tích tam giác mang **dấu cộng nếu $C$ nằm bên trái bạn** (khi đó $A$, $B$, $C$ đi vòng ngược chiều kim đồng hồ trên màn hình), và mang dấu trừ nếu $C$ nằm bên phải bạn.

## Cần nộp

- $d$: một số nguyên.
- Diện tích có dấu như màn hình hiển thị: một con số, kèm dấu của nó.

## Ghi chú

Quy tắc về dấu rất dễ bị nhớ ngược. Ba điểm ảnh bạn hình dung được, chẳng hạn $(0, 0)$, $(1, 0)$ và $(0, 1)$, giúp bạn chốt lại trong vài giây.
