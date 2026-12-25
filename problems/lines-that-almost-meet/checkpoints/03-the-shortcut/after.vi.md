## Câu hỏi khác, đáp án khác

Khi thành phần cuối được cố định bằng 1, các ẩn là $x$ và $y$, và hệ phương trình chuẩn (normal equations) lấy khối trên bên trái của $G$ cùng cột cuối của nó:

$$
{{ a_M | tex }} \begin{bmatrix} x \\ y \end{bmatrix} = {{ a_m | tex }}, \qquad (x, y) = {{ a_fixed_tex }}
$$

Vectơ đơn vị cho ${{ a_vp_tex }}$. Hai điểm ảnh cách nhau khoảng ${{ a_shift_by }}$.

![Bốn đường thẳng của bạn, vẽ lớn hơn nữa: một hình vuông 2 nhân 2. Xanh lá: điểm ảnh của vectơ đơn vị, ${{ a_vp_tex }}$. Xám: điểm ảnh của lối tắt, ${{ a_fixed_tex }}$.](figure:two_answers)

Cả hai đều làm cho $\lVert Ap \rVert$ nhỏ, nhưng chúng chọn trong những tập vectơ khác nhau. Vectơ đơn vị là $p$ tốt nhất trong mọi $p$ có độ dài 1. Lối tắt lấy $p$ tốt nhất trong mọi $p$ kết thúc bằng 1, và các vectơ đó có độ dài khác nhau: $(x, y, 1)$ dài hơn khi điểm ảnh ở xa $(0, 0)$, và trên cùng một hướng, $p$ dài hơn thì $Ap$ dài hơn. Vì vậy lối tắt nghiêng về phía điểm ảnh $(0, 0)$.

## Khi thành phần cuối phải bằng 0

Với $B$, vectơ đơn vị là nghiệm của $(B^\top B - {{ b_lam_I }})\,p = 0$:

$$
B^\top B - {{ b_lam_I }} = {{ b_shift | tex }}, \qquad p = {{ b_unit_tex }}
$$

Thành phần cuối của nó bằng 0, nên không có gì để chia: $p$ này không phải là điểm ảnh. Trong toạ độ thuần nhất (homogeneous coordinates), nó là một **hướng**, ${{ b_d }}$. Bốn đường thẳng của máy ảnh thứ hai chạy gần như dọc theo hướng đó. Vài cặp trong số chúng cắt nhau ở phía này của hình, những cặp khác cắt nhau ở phía kia, nên cả bốn không cùng chạy về một điểm ảnh. *Normals, Areas and Lines Through Points* gọi một vectơ như vậy là **điểm ở vô cực (point at infinity)**.

![Bốn đường thẳng của máy ảnh thứ hai. Xanh lá: hướng ${{ b_d }}$ mà vectơ đơn vị cho, có mũi nhọn ở cả hai đầu, vì $p$ và $-p$ là cùng một hướng. Xám: điểm ảnh mà lối tắt trả về.](figure:far_point)

Lối tắt không thể cho đáp án này, vì ẩn của nó đã kết thúc bằng 1 từ trước khi đọc đường thẳng nào. Với $B$, nó trả về điểm ảnh ở khoảng ${{ b_fixed }}$: một điểm ảnh nằm giữa bốn đường thẳng. Nó trông như mọi đáp án khác, và không có gì báo cho bạn biết rằng các đường thẳng không gặp nhau ở đó. Một homography được giải với thành phần cuối đặt bằng 1 cũng hỏng theo đúng cách này, khi thành phần đó phải bằng 0.

## Luyện gì tiếp theo

Trong $Ap = 0$, mọi vế phải đều bằng 0. Khi bạn giải $Ax = b$ với $b$ là số đo, sai số trong $b$ đi vào $x$. Nó có thể làm $x$ dời đi bao xa? Các trị kỳ dị (singular value) cũng cho biết điều đó: *How Much an Error Grows*.
