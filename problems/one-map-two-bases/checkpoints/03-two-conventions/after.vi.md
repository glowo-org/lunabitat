{%- set sh = pose.show -%}
## Phép quay được chuyển ở cả hai phía

Trục $x$ mới hướng {{ dst_axes[0] }}, trục $y$ mới hướng {{ dst_axes[1] }} và trục $z$ mới hướng {{ dst_axes[2] }}. Vậy toạ độ mới được đọc từ toạ độ cũ bằng

$$
X' = S X \qquad S = {{ sh.S | tex }}
$$

Bạn biết chuyển động trong các trục cũ. Vì vậy một điểm có toạ độ mới $X'$ phải sang các trục cũ, di chuyển ở đó, rồi trở về:

$$
X' \ \longmapsto\ S^{-1} X' \ \longmapsto\ R\,S^{-1} X' + t \ \longmapsto\ S R S^{-1}\,X' + S t
$$

So với $R'X' + t'$:

$$
R' = S R S^{-1} = \frac{1}{ {{ pose.den }} } {{ sh.N2 | tex }} \qquad t' = S t = {{ sh.t2 | tex }}
$$

Các điểm đi vào phép quay rồi đi ra khỏi nó, nên nó được chuyển ở cả hai phía. Phép tịnh tiến chỉ được cộng vào ở cuối, nên nó chỉ được chuyển một lần.

![$S$ ở bên trái dời các hàng của $R$, và $S^{-1}$ ở bên phải dời các cột. Mỗi hàng giữ nguyên màu khi dời đi. Số màu đỏ là số đã đổi dấu.](figure:entries_move)

## Một phía, hay cả hai?

Lỗi hay gặp là chỉ chuyển một phía. $SR$ cho kết quả trong các trục mới, nhưng nó vẫn nhận các điểm viết theo các trục cũ, mà chương trình của bạn không có điểm nào như vậy.

Đôi khi chỉ chuyển một phía mới đúng. Tư thế (pose) của một máy ảnh, $X_{\text{cam}} = R\,X_{\text{world}} + t$, nhận toạ độ thế giới và cho ra toạ độ máy ảnh. Khi đọc một tư thế vào mà chỉ đổi các trục của máy ảnh, chẳng hạn từ OpenCV sang OpenGL, thì tư thế mới là $SR$ và $St$.

Vậy trước khi chuyển một ma trận, hãy hỏi các vectơ đi vào được viết theo bộ trục nào, và các vectơ đi ra được viết theo bộ trục nào. Phía nào đổi trục thì phía đó cần một ma trận chuyển.

## Tiếp theo

Cuối cùng, ta trở lại hình mở đầu: một ánh xạ của mặt phẳng, và một cơ sở hợp với nó.
