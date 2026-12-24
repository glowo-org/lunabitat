## Hai mũi tên là đủ cho một phép quay

![Trái: bước 2 tách $a_2$ của bạn trong không gian, thành hình chiếu lên $q_1$ (tím) và phần còn lại $u_2$ (xanh lục). Phải: ba cột của phép quay của bạn, phóng to nhiều lần, nhìn từ cùng một phía.](figure:frame_made)

$a_1$ của bạn dài ${{ k2.t11 }}$, và $q_1 \cdot a_2 = {{ k2.dots }} = {{ k2.t12 }}$. Vậy

$$
q_1 = {{ k2.q1 | tex }} \qquad u_2 = a_2 {{ k2.less }} = {{ k2.u2 | tex }}
$$

$u_2$ dài ${{ k2.t22 }}$. Chia nó cho độ dài đó thì được $q_2$, còn tích có hướng (cross product) cho cột thứ ba:

$$
R = \begin{bmatrix} q_1 & q_2 & q_1 \times q_2 \end{bmatrix} = {{ k2.R | tex }}
$$

Hãy so sánh hai hình. $a_1$ giữ nguyên hướng, chỉ mất độ dài. $a_2$ bị bẻ sang hướng khác, nhưng không hề rời mặt phẳng của hai mũi tên, vì $u_2$ là $a_2$ trừ đi một bội của $q_1$. Cột thứ ba là pháp tuyến (normal) của mặt phẳng đó.

Vậy mạng có thể đưa ra hai mũi tên bất kỳ, miễn là chúng không nằm trên cùng một đường thẳng, và phép quay luôn chính xác. Hơn nữa, khi sáu con số thay đổi một chút thì phép quay cũng chỉ thay đổi một chút, nên mạng dễ học. Cách viết phép quay này được gọi là **biểu diễn 6D (6D representation)**.

Cũng các bước đó sửa được một ma trận chỉ gần đúng là phép quay: hãy áp dụng chúng cho hai cột đầu của nó.

## Tiếp theo

Trên đường đi, quy trình gặp ba con số rồi bỏ chúng lại:

$$
\lVert a_1 \rVert = {{ k2.t11 }} \qquad q_1 \cdot a_2 = {{ k2.t12 }} \qquad \lVert u_2 \rVert = {{ k2.t22 }}
$$

Chúng đáng được giữ lại. Checkpoint sau sẽ cho thấy vì sao.
