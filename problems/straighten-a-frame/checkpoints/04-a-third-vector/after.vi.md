## Mũi tên thứ ba chọn phía

![Trái: $a_3$ của bạn được tách thành hình chiếu lên mặt phẳng của $q_1$ và $q_2$ (tím) và phần còn lại $u_3$ (xanh lục). Phải: khung, phóng to nhiều lần, nhìn từ cùng một phía, với $q_3$ của bạn và tích có hướng $q_1 \times q_2$ (nét đứt).](figure:third_steps)

Cột thứ ba của $T$ là $({{ k4.r13 }}, {{ k4.r23 }}, {{ k4.r33 }})$, trong đó ${{ k4.r33 }}$ là độ dài của

$$
u_3 = a_3 {{ k4.less }} = {{ k4.u3 | tex }}
$$

Bây giờ hãy so sánh $q_3$ của bạn với cột thứ ba của phép quay:

$$
q_3 = {{ k4.q3 | tex }} \qquad q_1 \times q_2 = {{ k4.cross | tex }}
$$

Chúng ngược hướng nhau. Chỉ có hai mũi tên này dài 1 và vuông góc với cả $q_1$ lẫn $q_2$, và Gram–Schmidt lấy mũi tên ở cùng phía với $a_3$: $a_3$ chỉ mất đi phần nằm trong mặt phẳng, nên phần còn lại vẫn ở phía của nó. $a_3$ của bạn nằm ở phía ngược với tích có hướng (cross product): $(q_1 \times q_2) \cdot a_3 = {{ k4.signed }}$ là số âm.

Vậy ba vectơ của bạn tạo thành ma trận

$$
Q = {{ k4.Q | tex }}
$$

Nó qua được phép thử $Q^\top Q = I$, nhưng nó không phải là một phép quay. Định thức (determinant) của nó là $-1$: nó là một phép quay kèm theo một phép lấy đối xứng gương. Nó biến bàn tay phải thành bàn tay trái, và không cái cốc nào xoay được như thế.

## Vì sao mạng chỉ cho hai mũi tên, không phải ba

Với chín con số tự do, $a_3$ có thể nằm ở phía nào của mặt phẳng cũng được. Với sáu con số thì không có mũi tên thứ ba nào để chọn phía, và tích có hướng luôn lấy đúng phía tạo nên một phép quay.

Bản thân các bước thì áp dụng được cho bao nhiêu vectơ cũng được, miễn là không vectơ nào là tổ hợp của các vectơ đứng trước nó. Vectơ mới nào cũng bỏ đi hình chiếu của nó lên những $q$ đã có. $Q$ giữ khung, còn $T$ ghi nhớ những gì đã bỏ đi.
