## Kết quả cho thấy gì

Các cột của $Q$ là trực chuẩn (orthonormal), nên $Q^\top Q = I$. Thay $A = Q\,R$ vào hệ phương trình chuẩn (normal equations), và hệ rút lại còn $R\,f = Q^\top b$. Phần khớp là $p = A\,f = Q\,(R\,f)$, nên các lượng của $q_1$ và $q_2$ trong nó là $c = R\,f = Q^\top b$. Hai tích vô hướng (dot product) cho ra chúng:

$$
c = Q^\top b = \begin{bmatrix} q_1 \cdot b \\ q_2 \cdot b \end{bmatrix} = \begin{bmatrix} {{ k3.c1_work }} \\[0.35em] {{ k3.c2_work }} \end{bmatrix} = {{ k3.c | tex }}
$$

![Khung hình 3 viết thành hai hệ có cùng nghiệm. Trái: hệ phương trình chuẩn, cần một phép khử. Phải: $R\,f = c$, với số 0 (xám) cho phép bạn bắt đầu từ hàng dưới.](figure:third_systems)

Giải $R\,f = c$ từ dưới lên. Hàng dưới nói ${{ k3.row2 }}$, nên $v = {{ k3.v }}$. Hàng trên nói ${{ k3.row1 }}$, nên $u = {{ k3.u }}$:

$$
f = {{ k3.flow | tex }}
$$

Không cần lập $A^\top A$, và không cần khử gì.

## Phần dư, không cần phép khớp

![Vectơ $b$ của khung hình 3 của bạn (đen), phần khớp $p$ của nó trong mặt phẳng của các cột (xanh lá) và phần dư $e$ (tím). Ba mũi tên tạo thành một tam giác có góc vuông ở đầu mút của $p$.](figure:third_split)

Hãy nhìn tam giác trong hình. $b$ là phần khớp $p$ cộng phần dư (leftover) $e$, và hai vectơ này vuông góc với nhau. Phần khớp là $p = Q\,c$, và $Q$ giữ nguyên độ dài, nên $p$ dài bằng $c$. Theo Pythagoras:

$$
\lVert e \rVert^2 = \lVert b \rVert^2 - \lVert c \rVert^2 = ({{ k3.bb_work }}) - ({{ k3.cc_work }}) = {{ k3.bb }} - {{ k3.cc }} = {{ k3.left }}
$$

Hãy kiểm tra bằng cách dài. Các phần dư của luồng (flow) của bạn là $b - A\,f = {{ k3.e_pair }}$, và bình phương của chúng cộng lại bằng ${{ k3.e_work }} = {{ k3.left }}$. Vậy bộ theo dõi (tracker) biết một khung hình khớp tốt đến đâu ngay khi có $c$, trước khi giải để tìm luồng.

Với số nguyên, hệ phương trình chuẩn cho cùng một luồng. Máy tính làm tròn mọi con số, và khi đó hai cách cho kết quả khác nhau: lập $A^\top A$ làm mất chữ số khi các cột của $A$ gần song song, còn $R\,f = Q^\top b$ không bao giờ lập tích đó.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *What a Fit Can Reach*, bài có checkpoint thứ ba dựng $Q$ và $R$. Bài *A Fit That Must Not Square* cho thấy trong code điều gì hỏng khi không có chúng.

## Tiếp theo

Cho tới giờ mọi điểm ảnh đều được tính như nhau, và phép khớp chỉ nhìn một khung hình. Một bộ theo dõi thật thay đổi cả hai điều đó.
