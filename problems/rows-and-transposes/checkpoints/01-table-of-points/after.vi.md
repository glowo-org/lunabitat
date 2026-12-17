## Một tích cho cả bảng

Hãy nhìn xem các điểm của bạn đã đi đâu. Mỗi điểm tự di chuyển, và tam giác do chúng tạo thành di chuyển theo.

![Rỗng: các điểm $p_1, p_2, p_3$ của bạn. Đặc: nơi ánh xạ đưa chúng tới. Mỗi hàng của $Q$ có màu của điểm của nó.](figure:table_moved)

$$
Q = {{ Q | tex }}
$$

Lấy điểm đầu tiên của bạn, $p_1 = ({{ first_point | join(", ") }})$. Tính theo hàng, $M p_1$ là một tích vô hướng cho mỗi hàng của $M$:

$$
M p_1 = \begin{bmatrix} {{ first_by_rows[0] }} \\ {{ first_by_rows[1] }} \end{bmatrix} = {{ first_image | tex }}
$$

Trong bảng, điểm này nằm ngang, và ảnh của nó cũng vậy. Nên hàng đầu tiên của $Q$ là $p_1^\top$ nhân vô hướng với hàng 1 của $M$, rồi $p_1^\top$ nhân vô hướng với hàng 2 của $M$.

Giờ hãy nhớ lại lưới của một tích: một hàng của thừa số bên trái gặp các **cột** của thừa số bên phải. Để hàng $p_1^\top$ gặp được các hàng của $M$, các hàng đó phải dựng đứng lên thành cột. Vậy thừa số bên phải là $M^\top$:

![$P\,M^\top = Q$ trên lưới. Hàng 1 của $P$ (xanh lam) gặp cột 1 của $M^\top$ (cam), chính là hàng 1 của $M$.](figure:one_product)

$$
Q = P\,M^\top = {{ P | tex }} {{ Mt | tex }} = {{ Q | tex }}
$$

Trong numpy đây là dòng `Q = P @ M.T`, trong đó `@` là tích của hai ma trận và `.T` là phép chuyển vị (transpose). Với một điểm duy nhất, nó nói rằng

$$
(M p)^\top = p^\top M^\top
$$

Đặt cột $Mp$ nằm ngang, và ma trận chuyển sang phía bên kia của điểm, ở dạng chuyển vị.

## Một tích trông cũng đúng y như vậy

$P$ có hai cột và $M$ có hai hàng, nên $P M$ cũng tồn tại, và nó có cùng kích thước với $Q$:

$$
P\,M = {{ PM | tex }}
$$

Không lỗi, không cảnh báo, sáu con số trông rất hợp lý. Nhưng ở đây mỗi hàng của $P$ gặp các cột của $M$. Với điểm đầu tiên của bạn,

$$
p_1^\top M = \begin{bmatrix} {{ first_by_columns[0] }} & {{ first_by_columns[1] }} \end{bmatrix} = \begin{bmatrix} {{ first_slip | join(" & ") }} \end{bmatrix}
$$

và đó là điểm $M^\top p_1$, nằm ngang. Vậy `P @ M` đưa cả bảng qua ánh xạ chuyển vị, một ánh xạ khác hẳn.

![Đặc: bảng đúng $P\,M^\top$. Rỗng, nét đứt đỏ: bảng $P\,M$. Màu cho biết mỗi điểm đến từ hàng nào.](figure:slip)

Lại là lỗi của *Where the Basis Lands*. Lần này kích thước không ngăn được nó, vì $M$ là ma trận vuông.

## Tiếp theo

Điểm dạng cột nhận ánh xạ ở bên trái. Điểm dạng hàng nhận nó ở bên phải, ở dạng chuyển vị. Câu hỏi tiếp theo: điều đó làm gì với hai ánh xạ, cái này nối tiếp cái kia?
