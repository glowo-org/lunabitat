## Hai tích vô hướng, phần còn lại rất ngắn

Hai cột của $Q$ là trực chuẩn (orthonormal), nên mỗi hệ số chỉ là một tích vô hướng (dot product):

$$
c = Q^\top b = \begin{bmatrix} q_1 \cdot b \\ q_2 \cdot b \end{bmatrix} = \begin{bmatrix} {{ k3.c1_work }} \\[0.35em] {{ k3.c2_work }} \end{bmatrix} = {{ k3.c | tex }}
$$

**Luồng (flow).** Với $A = Q\,R$, hệ phương trình chuẩn (normal equations) rút gọn thành $R\,f = c$. Hàng dưới là ${{ k3.row2 }}$, nên $v = {{ k3.v }}$. Hàng trên là ${{ k3.row1 }}$, nên $u = {{ k3.u }}$.

**Các phần dư (leftover).** Bạn không cần tính từng phần dư, cũng không cần đến luồng. Hãy nhìn tam giác này:

![Vectơ $b$ của khung hình 3 (đen), phần khớp $p$ của nó trong mặt phẳng của các cột (xanh lá) và phần dư $e$ (tím). Tam giác có góc vuông ở đầu mũi tên $p$.](figure:third_split)

$Q$ giữ nguyên độ dài, nên $p = Q\,c$ dài bằng $c$. Theo định lý Pythagoras:

$$
\lVert e \rVert^2 = \lVert b \rVert^2 - \lVert c \rVert^2 = ({{ k3.bb_work }}) - ({{ k3.cc_work }}) = {{ k3.bb }} - {{ k3.cc }} = {{ k3.left }}
$$

Lỗi hay gặp ở đây là lấy luôn $c$ làm luồng. Cả hai cùng mô tả một $p$, nhưng $c$ chứa hệ số của $q_1$ và $q_2$, còn $f$ chứa hệ số của hai cột của $A$.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *What a Fit Can Reach*, với checkpoint thứ ba dựng $Q$ và $R$. *A Fit That Must Not Square* cho thấy bằng code điều gì sẽ hỏng khi không có chúng.

## Tiếp theo

Cho tới giờ, điểm ảnh nào cũng được tính như nhau, và phép khớp chỉ nhìn vào một khung hình. Một bộ theo dõi (tracker) thực tế thay đổi cả hai điều đó.
