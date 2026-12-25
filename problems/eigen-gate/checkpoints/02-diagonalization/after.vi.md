## Mỗi phần có hệ số của riêng nó

Đặt $v_1$ và $v_2$ vào các cột của một ma trận $V$. Khi đó $x_0 = V c$, nên

$$
c = V^{-1} x_0 = {{ sh.Vinv | tex }} {{ x0 | tex }} = {{ sh.c | tex }}
$$

Vậy $x_0 = {{ sh.mix }}$: một phần dọc theo $v_1$ và một phần dọc theo $v_2$. Mỗi khung hình nhân phần thứ nhất với $\mu_1 = {{ sh.m1 }}$ và phần thứ hai với $\mu_2 = {{ sh.m2 }}$, ngoài ra không làm gì khác với chúng.

![Trái: từ gốc toạ độ tới $x_0$, trước hết là phần dọc theo $v_1$ (xanh dương), rồi phần dọc theo $v_2$ (cam). Hai đường mảnh là đường thẳng của $v_1$ và của $v_2$. Phải: một khung hình sau, phần xanh dương đã được nhân với ${{ sh.m1 }}$ và phần cam với ${{ sh.m2 }}$.](figure:split_corner)

Khung hình kế tiếp lại làm đúng như vậy. Sau {{ n }} khung hình, mỗi phần đã được nhân {{ n }} lần với trị riêng (eigenvalue) của nó:

$$
x_{ {{ n }} } = c_1 \mu_1^{ {{ n }} }\, v_1 + c_2 \mu_2^{ {{ n }} }\, v_2 = {{ sh.c1_br }} \cdot {{ sh.p1 }} {{ sh.v1 | tex }} + {{ sh.c2_br }} \cdot {{ sh.p2_br }} {{ sh.v2 | tex }} = {{ sh.ahead | tex }}
$$

Bạn không hề cần đến bốn con số của $U$: các vectơ riêng (eigenvector) và trị riêng của nó đã nói hết những gì nó làm.

Phần dọc theo $v_1$ đã được nhân với ${{ sh.p1 }}$. {% if sh.p2 == 1 %}Phần còn lại không hề thay đổi{% elif sh.p2 == -1 %}Phần còn lại chỉ đổi dấu{% else %}Phần còn lại chỉ được nhân với ${{ sh.p2 }}${% endif %}. Vậy cứ thêm một khung hình, phần dọc theo $v_1$ lại càng lấn át phần kia, và về lâu dài, hướng của góc mảnh ảnh tiến gần bao nhiêu cũng được tới đường thẳng của $v_1$, vectơ riêng có trị riêng với giá trị tuyệt đối lớn nhất.

Lỗi hay gặp ở đây là tính các toạ độ bằng tích vô hướng (dot product): $x_0 \cdot v_1 = {{ sh.by_dot[0] }}$ và $x_0 \cdot v_2 = {{ sh.by_dot[1] }}$. Cách đó chỉ đúng với một cơ sở (basis) gồm các vectơ đơn vị vuông góc với nhau. Hai vectơ của bạn không vuông góc, vì $v_1 \cdot v_2 = {{ sh.v1v2 }}$ chứ không phải 0, nên muốn có toạ độ thì cần $V^{-1}$.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Again and Again*.

## Tiếp theo

Phép biến dạng (warp) cho biết mảnh ảnh (patch) thay đổi thế nào. Còn bộ theo dõi (tracker) có bám theo được nó hay không thì tuỳ vào hình ảnh bên trong.
