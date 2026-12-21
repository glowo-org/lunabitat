## Kết quả cho thấy gì

**Đưa $a_1$ về độ dài 1.** Độ dài của nó là $\sqrt{ {{ k3.sq1 }} } = \sqrt{ {{ k3.n1 }} } = {{ k3.t11 }}$, nên

$$
q_1 = {{ k3.q1 | tex }}
$$

**Bỏ khỏi $a_2$ phần của nó dọc theo $q_1$.** Tích vô hướng (dot product) là $q_1 \cdot a_2 = {{ k3.dots }} = {{ k3.t12 }}$, và phần còn lại là

$$
u_2 = a_2 {{ k3.less }} = {{ k3.u2 | tex }}
$$

**Đưa phần còn lại về độ dài 1.** Độ dài của nó là $\sqrt{ {{ k3.sq2 }} } = \sqrt{ {{ k3.n2 }} } = {{ k3.t22 }}$, nên

$$
q_2 = {{ k3.q2 | tex }}
$$

![Trái: $a_2$ của bạn được tách ra. Thanh tím trên đường thẳng của $a_1$ là phần của nó dọc theo $q_1$, và mũi tên xanh lục $u_2$ là phần còn lại. Phải: ba cột của phép quay của bạn, phóng to nhiều lần, nhìn từ cùng một phía.](figure:frame_made)

**Cột thứ ba** là tích có hướng (cross product) của hai cột đầu, theo đúng thứ tự này:

$$
q_1 \times q_2 = {{ k3.q3 | tex }} \qquad R = {{ k3.R | tex }}
$$

Hãy nhìn phần tử cuối của cột thứ ba đó, ${{ k3.q3[2] }}$. Cột thứ ba là pháp tuyến (normal) của mặt tấm đánh dấu (marker), trong toạ độ máy ảnh, và máy ảnh nhìn dọc theo $+z$. Phần tử $z$ âm nghĩa là mặt đó quay về phía máy ảnh. Với một tấm đánh dấu ở gần giữa ảnh, nó phải âm, nếu không thì máy ảnh sẽ nhìn thấy mặt sau của tờ giấy.

## $T$ đã giữ lại điều gì

Quá trình này gặp ba con số trên đường đi, và chúng là các phần tử của $T$:

![$A = QT$ với các số của bạn.](figure:factor_found)

$T$ cho thấy nhiễu đã làm gì với hình vuông. Trên đường chéo của nó là hai độ dài: ${{ k3.t11 }}$ của cạnh thứ nhất, và ${{ k3.t22 }}$ của phần còn lại của cạnh thứ hai. Với một hình vuông hoàn hảo, hai số này bằng nhau. Phía trên đường chéo là ${{ k3.t12 }}$, phần của cạnh thứ hai chạy dọc theo cạnh thứ nhất. Với một hình vuông hoàn hảo, số này bằng 0.

$R$ không giữ lại gì trong số đó. Nó là một phép quay chính xác, dù hai vectơ thô có thế nào. Nhưng hai vectơ không được đối xử như nhau: $a_1$ giữ hướng của nó, còn $a_2$ bị bẻ hướng.

Còn một điều nữa nối checkpoint này với hai checkpoint đầu. Hai phần tử đầu của $a_1$ và của $a_2$ là $({{ k3.seen[0] | join(", ") }})$ và $({{ k3.seen[1] | join(", ") }})$: phần của mỗi cạnh mà máy ảnh nhìn thấy, không có độ sâu. Hãy so sánh chúng với $e_1 = ({{ e1 | join(", ") }})$ và $e_2 = ({{ e2 | join(", ") }})$ của ảnh. Chúng có hướng gần giống nhau. Chỉ gần giống thôi: phép so sánh này chỉ tốt với một tấm đánh dấu ở xa và ở gần giữa ảnh, và hai vectơ của bạn thì có nhiễu.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Six Numbers, One Rotation*.

## Tiếp theo

Phép quay cho biết tấm đánh dấu được xoay thế nào. Thêm một vectơ nữa, nó còn cho biết máy ảnh đứng ở đâu.
