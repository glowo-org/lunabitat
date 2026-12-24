## Phần còn lại vuông góc với $q_1$

![Trái: bước 2 tách $a_2$ của bạn thành hình chiếu lên $q_1$ (tím) và phần còn lại $u_2$ (xanh lục). Nếu $a_1$ dài, nó chạy ra ngoài mép hình. Phải: $q_1$ và $q_2$ trên đường tròn bán kính 1, phóng to nhiều lần.](figure:plane_steps)

$a_1$ của bạn dài ${{ k1.t11 }}$, và $q_1 \cdot a_2 = {{ k1.dots }} = {{ k1.t12 }}$. Phần còn lại của $a_2$ dài ${{ k1.t22 }}$. Vậy ba bước cho

$$
q_1 = {{ k1.q1 | tex }} \qquad u_2 = a_2 {{ k1.less }} = {{ k1.u2 | tex }} \qquad q_2 = {{ k1.q2 | tex }}
$$

Vì sao $u_2$ vuông góc với $q_1$? Hãy tính tích vô hướng (dot product):

$$
q_1 \cdot u_2 = q_1 \cdot a_2 - (q_1 \cdot a_2)\,(q_1 \cdot q_1) = 0
$$

Được như vậy là nhờ $q_1 \cdot q_1 = 1$, và đó là lý do phải làm bước 1 trước. Khi $q_1$ đã dài 1, hình chiếu lên nó chỉ là $(q_1 \cdot a_2)\,q_1$, không phải chia cho gì cả.

Lỗi hay gặp là dùng $a_1$ ở bước 2 mà vẫn không chia. Với các số của bạn, làm thế là bỏ đi ${{ k1.a1a2 }}\,a_1 = {{ k1.too_much }}$. Như vậy là gấp ${{ k1.n1 }}$ lần mức cần bỏ, và phần còn lại không vuông góc với $a_1$.

Hai mũi tên không có vai trò như nhau: mũi tên thứ nhất giữ nguyên hướng, còn mũi tên thứ hai bị bẻ sang hướng khác. Nếu bắt đầu từ $a_2$, bạn sẽ được một khung khác. Vì thế hãy đặt trước mũi tên mà bạn tin hơn.

## Tiếp theo

Ba bước này cũng dùng được trong không gian. Tiếp theo, bạn thực hiện chúng với sáu con số của một mạng ước lượng tư thế (pose network).
