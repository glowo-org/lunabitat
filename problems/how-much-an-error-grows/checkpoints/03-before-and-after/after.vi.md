## Từ ${{ k3.raw }}$ về 1

Khi còn thô, ma trận có các cột $({{ xs | join(',\\ ') }})$ và $(1, 1, 1)$:

$$
A^\top A = \begin{bmatrix} {{ k3.square }} & {{ k3.total }} \\ {{ k3.total }} & 3 \end{bmatrix}
$$

Hai trị riêng (eigenvalue) của nó cộng lại bằng vết (trace), ${{ k3.trace }}$, và nhân với nhau bằng định thức (determinant), ${{ k3.det }}$. Vậy một trị riêng gần bằng cả vết, còn trị riêng kia rất nhỏ, khoảng ${{ k3.det }} / {{ k3.trace }}$:

$$
\kappa = \sqrt{\frac{\lambda_1}{\lambda_2}} = \frac{\lambda_1}{\sqrt{\lambda_1 \lambda_2}} \approx \frac{ {{ k3.trace }} }{\sqrt{ {{ k3.det }} }} \approx {{ k3.raw }}
$$

Công thức quen thuộc cho $\lambda_2$ trừ hai số gần bằng nhau, nên ở đó máy tính cầm tay [hết chữ số](concept:float-precision). Định thức thì không gặp chuyện này: ở đây nó là một số nguyên chính xác.

Khi đã dời tâm (centre), với $t = {{ k3.t }}$, cột thứ nhất là $({{ k3.d | join(',\\ ') }})$. Tổng của nó bằng 0, và tổng đó chính là tích vô hướng (dot product) của nó với $(1, 1, 1)$: hai cột vuông góc với nhau.

$$
A^\top A = \begin{bmatrix} {{ k3.dd }} & 0 \\ 0 & 3 \end{bmatrix}, \qquad \kappa = \sqrt{ {{ k3.over3 }} } \approx {{ k3.centred_plain }}
$$

Khi co giãn (scale) thêm nữa, với $s = {{ k3.centred }}$, cả hai cột có độ dài $\sqrt3$, $A^\top A$ bằng 3 lần ma trận đơn vị (identity matrix), và $\kappa = 1$:

$$
x' = \frac{1}{s} {{ k3.d | tex }} \approx {{ k3.xn | tex }}
$$

Các điểm không dời đi, và đường thẳng qua chúng vẫn là đường thẳng đó. Chỉ những con số mô tả chúng là thay đổi. Số điều kiện (condition number) gắn với cách viết một bài toán.

## Hai thứ làm nó lớn

Hãy nhìn hai cột của $A$ như hai mũi tên. $\kappa$ lớn khi một mũi tên dài hơn mũi tên kia nhiều, hoặc khi chúng gần như song song. Hai cột thô của bạn mắc cả hai: cột này dài gấp ${{ k3.longer }}$ lần cột kia, và góc giữa chúng chỉ là ${{ k3.angle }}°$.

Nếu chỉ co giãn thì chỉ sửa được độ dài: chia các $x_i$ thô cho ${{ k3.t }}$ mà không dời tâm, thì $\kappa$ vẫn khoảng ${{ k3.scaled }}$. Dời tâm làm hai mũi tên vuông góc với nhau. Sau đó, co giãn theo tỉ số hai độ dài của chúng đưa $\kappa$ về 1.

![Tím: đường thẳng mà bình phương tối thiểu (least squares) khớp với các điểm của bạn (đen, ở $x = {{ k3.t }}$). Nét đứt: đường thẳng sau khi $P_{{ k3.k }}$ bị đọc thấp xuống một điểm ảnh. Đỏ: khoảng cách giữa hai đường thẳng ở $x = 0$.](figure:two_lines)

Khi còn thô, $q$ là độ cao của đường thẳng ở $x = 0$, cách các điểm của bạn ${{ k3.t }}$ điểm ảnh. Chỉ cần đọc một điểm thấp xuống một điểm ảnh, đường thẳng ở đó đã lệch ${{ k3.dq }}$ điểm ảnh. Khi đã dời tâm, $q$ là độ cao của đường thẳng ở giữa các điểm của bạn, và nó chỉ thay đổi một phần ba điểm ảnh.

*Homography from Point Matches* và *Fundamental Matrix from Point Matches* cũng làm như vậy trước khi dựng ma trận: chúng dời tâm các điểm của mỗi ảnh, rồi chia $x$ và $y$ cho cùng một số. Đó là phép chuẩn hoá Hartley (Hartley's normalisation).

## Luyện gì tiếp theo

Giờ bạn nói được một ma trận để cho sai số lớn lên bao nhiêu, điều đó đến từ đâu, và khi nào thì sửa được. Đó là kỹ năng cuối cùng của khối này. Tiếp theo là bài kiểm tra của khối, *One Window, Factored*.
