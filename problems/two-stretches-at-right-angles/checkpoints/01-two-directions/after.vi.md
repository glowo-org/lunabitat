## Vuông góc với nhau

$$
\lambda_1 = {{ lam1 }}: \quad q_1 = {{ q1_tex }} \qquad\qquad \lambda_2 = {{ lam2 }}: \quad q_2 = {{ q2_tex }}
$$

Phần mở đầu đã nói rằng hai hướng này vuông góc với nhau. Với các số của bạn thì đúng là như vậy: $q_1 \cdot q_2 = 0$.

![Các gradient trong cửa sổ của bạn (xám), vẽ từ cùng một điểm, và hai hướng mà $M$ chỉ kéo giãn: $q_1$ (xanh dương) và $q_2$ (cam). Chúng vuông góc với nhau.](figure:two_directions)

**Hai vectơ riêng (eigenvector) của một ma trận đối xứng (symmetric matrix), ứng với hai trị riêng (eigenvalue) khác nhau, luôn vuông góc với nhau.** Điều này đúng với ma trận đối xứng có kích thước bất kỳ.

Vì sao? Muốn chuyển một ma trận sang bên kia của tích vô hướng (dot product) thì phải chuyển vị (transpose) nó, như bài *Points as Rows* đã cho thấy. Ma trận đối xứng bằng chuyển vị của chính nó, nên $M$ sang bên kia mà không thay đổi gì:

$$
(M q_1) \cdot q_2 = q_1 \cdot (M q_2)
$$

Vế trái là $\lambda_1\,(q_1 \cdot q_2)$, còn vế phải là $\lambda_2\,(q_1 \cdot q_2)$. Hai trị riêng khác nhau, nên hai vế chỉ bằng nhau được khi $q_1 \cdot q_2 = 0$.

Vậy hướng thứ hai không tốn công tính: chỉ cần quay hướng thứ nhất một góc vuông, $(x, y) \to (-y, x)$. Từ $({{ v1 | join(', ') }})$ bạn được $({{ turned | join(', ') }})$, và đó chính là $q_2$ của bạn, chỉ khác độ dài và có thể khác dấu.

Và ma trận đối xứng lúc nào cũng có đủ hai hướng. Với $\begin{bmatrix} a & b \\ b & c \end{bmatrix}$, các trị riêng là

$$
\lambda = \tfrac12\left(a + c \pm \sqrt{(a - c)^2 + 4b^2}\right)
$$

Biểu thức trong căn không bao giờ âm, nên cả hai đều là số thực. Các ma trận khác có thể không có hướng nào như vậy: phép quay mặt phẳng một góc 30° không giữ nguyên hướng nào cả.

## Lỗi hay gặp

Không gian null (null space) của $M - {{ lam1 }}\,I$ cho $({{ v1 | join(', ') }})$. Đó là một vectơ riêng, nhưng độ dài của nó là $\sqrt{ {{ n }} }$, không phải 1. Vectơ đơn vị có các phần tử là {{ q1_typed }}.

## Tiếp theo

Hai hướng và hai hệ số: biết chừng đó là biết hết về $M$. Ở bước tiếp theo, bạn dựng lại $M$ từ bốn thứ này, và ở đó độ dài 1 là cần thiết.
