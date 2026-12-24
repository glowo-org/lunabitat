---
title: Một cửa sổ trên cạnh
label_normal: "Luồng pháp tuyến của cửa sổ trên cạnh của bạn, tức luồng ngắn nhất trong mọi luồng bình phương tối thiểu của nó: $u$ ở ô trên, $v$ ở ô dưới"
label_flow: "Luồng có hãm của cùng cửa sổ đó với $\lambda = {{ k2.lam }}$: $u$ ở ô trên, $v$ ở ô dưới"
---
Bộ theo dõi (tracker) chuyển sang một điểm nằm trên một cạnh (edge) thẳng. Ở bước này bạn xem bình phương tối thiểu (least squares) còn cho biết được gì về một cửa sổ như vậy, và vì sao chỉ cần thêm hai phương trình là nó có một đáp án duy nhất.

## Ba điểm ảnh nói cùng một điều

{% for q in k2.pixels -%}
- điểm ảnh {{ q.no }}: $I_x = {{ q.ix }}$, $I_y = {{ q.iy }}$, $I_t = {{ q.it }}$, nên ${{ q.eq }}${{ ";" if not loop.last else "." }}
{% endfor %}
Ở một cạnh, độ sáng thay đổi theo hướng vuông góc với cạnh chứ không thay đổi dọc theo cạnh. Vì vậy ba gradient của bạn là bội của cùng một hướng, và ba đường thẳng song song với nhau:

![Ba đường thẳng của cửa sổ trên cạnh của bạn trong mặt phẳng luồng: điểm ảnh 1 xanh dương, điểm ảnh 2 cam, điểm ảnh 3 xanh ngọc. Vì có nhiễu nên chúng không trùng nhau.](figure:edge_lines)

Các đường thẳng này chạy dọc theo cạnh. Cho một luồng (flow) trượt trên một đường, điểm ảnh của đường đó không nhận ra gì cả: không điểm ảnh nào của cửa sổ thấy được chuyển động dọc theo cạnh.

## Luồng ngắn nhất

Viết thành hệ, cửa sổ của bạn là

$$
A = {{ k2.A | tex }} \qquad b = {{ k2.b | tex }}
$$

Bạn sẽ thấy phương trình chuẩn (normal equation) thứ hai là một bội của phương trình thứ nhất. Vì vậy $A^\top A$ không có nghịch đảo, và các nghiệm của $A^\top A\,f = A^\top b$ lấp đầy cả một đường thẳng. Mọi nghiệm đều để lại cùng các phần dư (leftover), nên dữ liệu không chọn được nghiệm nào.

Nếu buộc phải trả lời, bộ theo dõi lấy luồng **ngắn nhất** trong số đó, gọi là **luồng pháp tuyến (normal flow)**. Nó đi từ gốc toạ độ tới đường thẳng nghiệm theo một góc vuông, nên nó vuông góc với cạnh. Bạn tìm nó giống như đã tìm chân đường vuông góc trong *Along the Line and Away from It*.

Đây là một ví dụ nhỏ, chỉ có hai điểm ảnh với gradient $(1, 1)$ và $(2, 2)$, và $b = (2, 6)$:

$$
A^\top A = \begin{bmatrix} 5 & 5 \\ 5 & 5 \end{bmatrix} \qquad A^\top b = \begin{bmatrix} 14 \\ 14 \end{bmatrix}
$$

Cả hai phương trình chuẩn đều là $5u + 5v = 14$. Luồng ngắn nhất trên đường thẳng này là một bội của hướng vuông góc với cạnh, $c\,(1, 1)$, với $5c + 5c = 14$. Vậy luồng pháp tuyến là $\left(\tfrac{7}{5},\ \tfrac{7}{5}\right)$.

<!-- page -->

## Hãm

Bộ theo dõi không biết trước cửa sổ nào của nó nằm trên một cạnh. Nó cần một công thức dùng được cho mọi cửa sổ.

Ý tưởng là thêm phương trình cho tới khi hệ quyết định được. Hãy thêm vào cửa sổ hai điểm ảnh giả. Điểm ảnh giả thứ nhất chỉ thấy chuyển động sang phải, và nó nói rằng không có chuyển động nào như thế: $u = 0$. Điểm ảnh giả thứ hai chỉ thấy chuyển động đi xuống, và nó cũng nói như vậy: $v = 0$. Cho cả hai cùng một trọng số (weight), gọi là $\lambda$.

![Ví dụ nhỏ với hai điểm ảnh giả ở bên dưới. Gradient của chúng là $(1, 0)$ và $(0, 1)$, còn $b$ bằng 0. Bảng thứ hai ghi trọng số của từng hàng.](figure:made_up_cells)

Từ checkpoint 1, bạn đã biết một hàng có trọng số cộng gì vào hệ phương trình chuẩn. Hàng có gradient $(1, 0)$ cộng $\lambda$ vào phần tử trên cùng bên trái của ma trận, còn hàng có gradient $(0, 1)$ cộng $\lambda$ vào phần tử dưới cùng bên phải. Cả hai có $b = 0$, nên vế phải không đổi:

$$
(A^\top A + \lambda I)\,f = A^\top b
$$

Đây là bình phương tối thiểu **có hãm (damped)**, hay **điều chuẩn (regularised)**; trong thống kê nó còn có tên là hồi quy ridge (ridge regression). Luồng tìm được làm cho $\sum_i e_i^2 + \lambda\,(u^2 + v^2)$ nhỏ nhất có thể: phần dư của các điểm ảnh thật, cộng thêm một cái giá cho độ dài của luồng.

Có hai điểm ảnh giả trong cửa sổ, hướng nào cũng có điểm ảnh nhìn thấy, nên với mọi $\lambda$ lớn hơn 0 hệ có đúng một nghiệm. Trong ví dụ nhỏ, với $\lambda = 2$:

$$
\begin{bmatrix} 7 & 5 \\ 5 & 7 \end{bmatrix} f = \begin{bmatrix} 14 \\ 14 \end{bmatrix} \qquad f = \begin{bmatrix} \tfrac{7}{6} \\[0.35em] \tfrac{7}{6} \end{bmatrix}
$$

## Cần nộp

Với cửa sổ trên cạnh của bạn:

- Luồng pháp tuyến: $u$ ở ô trên, $v$ ở ô dưới.
- Luồng có hãm với $\lambda = {{ k2.lam }}$, theo cùng thứ tự.

<!-- hints -->
Các số trong một phương trình chuẩn có ước chung? Với luồng có hãm, cộng $\lambda$ rồi hãy chia.
<!-- /hints -->
