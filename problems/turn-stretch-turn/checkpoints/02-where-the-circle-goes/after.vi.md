## Trước vuông góc, sau vẫn vuông góc

$$
v_1 = {{ w_v1_tex }}, \quad v_2 = {{ w_v2_tex }} \qquad\qquad A v_1 = {{ w_a1_tex }}, \quad A v_2 = {{ w_a2_tex }}
$$

Bình phương của hệ số kéo giãn là dạng toàn phương (quadratic form) $x^\top G\,x$. Trên các vectơ đơn vị, nó lớn nhất dọc theo vectơ riêng (eigenvector) ứng với trị riêng (eigenvalue) lớn hơn của $G$, và nhỏ nhất dọc theo vectơ riêng còn lại. Vậy $v_1$ và $v_2$ là các vectơ riêng đơn vị của $G = A^\top A$, ứng với ${{ w_l1 }}$ và với ${{ w_l2 }}$. $G$ đối xứng, nên chúng vuông góc với nhau.

Giờ hãy lấy tích vô hướng (dot product) của hai bán trục (half-axis) của bạn: $\frac{1}{ {{ w_n }} } \left( {{ w_dot }} \right) = 0$. Chúng cũng vuông góc với nhau.

![Trái: $v_1$ (xanh lá) và $v_2$ (tím) trên đường tròn đơn vị. Phải: nơi $A$ đưa chúng tới, hai bán trục của hình elip. Hai phần không vẽ cùng tỉ lệ.](figure:axes_found)

Đó không phải là chuyện tình cờ. Hãy chuyển một ma trận $A$ sang bên kia của tích vô hướng:

$$
(A v_1) \cdot (A v_2) = v_1 \cdot (A^\top A\, v_2) = {{ w_l2 }}\,(v_1 \cdot v_2) = 0
$$

Góc vuông vẫn còn. Độ dài thì thay đổi: từ 1 thành $\sigma_1$, và từ 1 thành $\sigma_2$. Chia mỗi bán trục cho độ dài của nó, bạn được hai vectơ đơn vị, $u_1$ và $u_2$:

$$
A v_1 = \sigma_1 u_1, \qquad A v_2 = \sigma_2 u_2, \qquad u_1 = {{ w_u1_tex }}, \quad u_2 = {{ w_u2_tex }}
$$

## Đây là hình elip nào

Trong *Bowl, Trough or Saddle*, trục dài ứng với trị riêng **nhỏ**. Ở đó bạn đi cho tới khi dạng toàn phương đạt một giá trị cho trước, và dọc theo vectơ riêng của trị riêng lớn thì chỉ đi một đoạn ngắn là tới. Ở đây bước nào cũng có độ dài 1, và bạn xem nó rơi xuống đâu. Bước dọc theo $v_1$, vectơ riêng ứng với trị riêng **lớn** của $G$, rơi xuống xa nhất: cách tâm $\sigma_1 = \sqrt{ {{ w_l1 }} }$, và nằm dọc theo $u_1$, không phải dọc theo $v_1$.

## Các cột không phải là bán trục

Các cột của $A$ cũng kết thúc trên hình elip, vì chúng là $Ae_1$ và $Ae_2$. Nhưng $e_1$ và $e_2$ chỉ là hai bước đơn vị trong số tất cả các bước khác.

![Ma trận $A$ của bạn: đầu mũi tên xanh dương là $Ae_1$, đầu mũi tên cam là $Ae_2$, và đường cong tím là hình mà đường tròn đơn vị trở thành. Hãy kéo đầu xanh dương tới $(4, 2)$ và đầu cam tới $(-1, 2)$: hai cột vuông góc với nhau, và chỉ khi đó chúng mới là hai bán trục.](figure:drag_the_warp)

## Tiếp theo

Hai hướng đi vào, hai hệ số, hai hướng đi ra: bước tiếp theo dựng một phép biến dạng (warp) từ sáu thứ này.
