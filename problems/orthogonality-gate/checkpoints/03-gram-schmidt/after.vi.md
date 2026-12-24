## Những gì $R$ bỏ đi, $T$ giữ lại

![Trái: $a_2$ của bạn được tách ra. Thanh tím là phần dọc theo $q_1$, và mũi tên xanh lục $u_2$ là phần còn lại. Phải: ba cột của $R$, phóng to nhiều lần, nhìn từ cùng một phía.](figure:frame_made)

$a_1$ của bạn dài ${{ k3.t11 }}$. Chia nó cho độ dài đó thì được $q_1$. Tiếp theo, $q_1 \cdot a_2 = {{ k3.dots }} = {{ k3.t12 }}$ cho biết trong $a_2$ có bao nhiêu lần $q_1$, và $u_2$ là phần còn lại khi bỏ phần đó đi:

$$
q_1 = {{ k3.q1 | tex }} \qquad u_2 = a_2 {{ k3.less }} = {{ k3.u2 | tex }}
$$

$u_2$ dài ${{ k3.t22 }}$. Chia nó cho độ dài đó thì được $q_2$, còn tích có hướng (cross product) cho cột thứ ba:

$$
R = \begin{bmatrix} q_1 & q_2 & q_1 \times q_2 \end{bmatrix} = {{ k3.R | tex }}
$$

$R$ là một phép quay chính xác, dù hai vectơ có nhiễu đến đâu. Những gì quy trình bỏ đi đều nằm trong $T$, chính là ba con số bạn gặp trên đường đi:

$$
T = \begin{bmatrix} \lVert a_1 \rVert & q_1 \cdot a_2 \\ 0 & \lVert u_2 \rVert \end{bmatrix} = {{ k3.T | tex }}
$$

Vậy $T$ cho biết hai vectơ của bạn lệch khỏi một hình vuông bao nhiêu. Với một hình vuông hoàn hảo, hai độ dài trên đường chéo bằng nhau, và số nằm phía trên đường chéo bằng 0.

Lỗi hay gặp ở đây là viết $a_1 \cdot a_2 = {{ k3.a12 }}$ vào chỗ phía trên đường chéo. Số đó vẫn còn mang theo độ dài của $a_1$. Muốn đo phần của $a_2$ dọc theo cạnh thứ nhất, phải dùng $q_1$, vectơ có độ dài 1.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Six Numbers, One Rotation*.

## Tiếp theo

Phép quay cho biết tấm đánh dấu (marker) xoay thế nào. Thêm một vectơ nữa, nó còn cho biết máy ảnh đứng ở đâu.
