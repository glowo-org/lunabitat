---
title: Một cửa sổ trên cạnh
label_normal: "Luồng pháp tuyến của cửa sổ trên cạnh của bạn, tức luồng ngắn nhất trong mọi luồng bình phương tối thiểu của nó: $u$ ở ô trên, $v$ ở ô dưới"
label_flow: "Luồng có hãm của cùng cửa sổ đó với $\lambda = {{ k2.lam }}$: $u$ ở ô trên, $v$ ở ô dưới"
---
## Ba điểm ảnh nói cùng một điều

Bộ theo dõi (tracker) chuyển sang một điểm khác, và điểm này nằm trên một cạnh (edge) thẳng. Cửa sổ quanh nó cũng có ba điểm ảnh:

{% for q in k2.pixels -%}
- điểm ảnh {{ q.no }}: $I_x = {{ q.ix }}$, $I_y = {{ q.iy }}$, $I_t = {{ q.it }}$, nên ${{ q.eq }}${{ ";" if not loop.last else "." }}
{% endfor %}
Hãy nhìn ba gradient. Trên một cạnh, độ sáng thay đổi theo hướng vuông góc với cạnh chứ không thay đổi dọc theo cạnh, nên mọi gradient đều vuông góc với cạnh. Các gradient của bạn đều là bội của cùng một hướng.

Trong mặt phẳng luồng (flow), đường thẳng của một điểm ảnh vuông góc với gradient của nó. Ba gradient cùng một hướng cho ba đường thẳng song song:

![Ba đường thẳng của cửa sổ trên cạnh của bạn trong mặt phẳng luồng: điểm ảnh 1 xanh dương, điểm ảnh 2 cam, điểm ảnh 3 xanh ngọc. Chúng song song. Nhiễu khiến chúng không trùng thành một đường duy nhất.](figure:edge_lines)

Ở đầu bài bạn đã thấy một cạnh nhìn qua một cửa sổ. Đây là cùng tình huống đó, vẽ trong mặt phẳng luồng. Trượt một luồng dọc theo một trong các đường thẳng này, và điểm ảnh không nhận ra. Hướng của các đường thẳng là hướng của cạnh, và không điểm ảnh nào của cửa sổ thấy chuyển động dọc theo hướng đó.

## Bình phương tối thiểu cho ra gì

Viết $A$ và $b$ như trước, và lập hệ phương trình chuẩn (normal equations) $A^\top A\,f = A^\top b$:

$$
A = {{ k2.A | tex }} \qquad b = {{ k2.b | tex }}
$$

Bạn sẽ thấy phương trình chuẩn thứ hai là một bội của phương trình thứ nhất. Vậy chỉ có một phương trình cho hai ẩn, và $A^\top A$ không có nghịch đảo (inverse): định thức (determinant) của nó bằng 0. Như trong bài *None, One or a Line of Them*, các nghiệm lấp đầy cả một đường thẳng. Nó song song với ba đường thẳng của các điểm ảnh và nằm giữa chúng.

Mọi luồng trên đường thẳng đó đều là một luồng bình phương tối thiểu (least squares). Tất cả đều để lại cùng các phần dư (leftover), nên dữ liệu không thể chọn giữa chúng.

Một bộ theo dõi buộc phải trả lời sẽ lấy luồng **ngắn nhất**: luồng đi từ gốc toạ độ thẳng tới đường thẳng đó, theo một góc vuông. Nó vuông góc với cạnh, cùng phương với các gradient, và không có phần nào dọc theo cạnh. Nó được gọi là **luồng pháp tuyến (normal flow)**. Bạn tìm nó như đã tìm chân đường vuông góc trong bài *Along the Line and Away from It*.

Đây là một trường hợp nhỏ, có hai điểm ảnh. Gradient của chúng là $(1, 1)$ và $(2, 2)$, và $b = (2, 6)$:

$$
A^\top A = \begin{bmatrix} 5 & 5 \\ 5 & 5 \end{bmatrix} \qquad A^\top b = \begin{bmatrix} 14 \\ 14 \end{bmatrix}
$$

Cả hai phương trình chuẩn đều nói $5u + 5v = 14$. Đó là đường thẳng $u + v = \tfrac{14}{5}$. Luồng ngắn nhất trên nó là một bội của hướng $(1, 1)$ vuông góc với cạnh: $c\,(1, 1)$ với $c + c = \tfrac{14}{5}$. Vậy luồng pháp tuyến là $\left(\tfrac{7}{5},\ \tfrac{7}{5}\right)$.

<!-- page -->

## Hãm

Chọn luồng ngắn nhất bằng tay chưa phải là một phương pháp. Bộ theo dõi không biết trước cửa sổ nào của nó nằm trên một cạnh, và phần lớn cửa sổ là một thứ ở giữa cạnh và góc (corner). Nó cần một công thức dùng được cho tất cả.

Ý tưởng là thêm phương trình cho tới khi hệ quyết định được. Hãy thêm vào cửa sổ hai điểm ảnh giả. Điểm ảnh thứ nhất chỉ thấy chuyển động sang phải, và nói rằng không có chuyển động đó: $u = 0$. Điểm ảnh thứ hai chỉ thấy chuyển động xuống dưới, và cũng nói như vậy: $v = 0$. Cùng nhau, chúng nói "cửa sổ không di chuyển". Cho mỗi điểm ảnh giả một trọng số (weight), và gọi nó là $\lambda$.

![Cửa sổ ví dụ với hai điểm ảnh giả bên dưới. Gradient của chúng là $(1, 0)$ và $(0, 1)$, và $b$ của chúng bằng 0. Bảng thứ hai chứa trọng số của từng hàng.](figure:made_up_cells)

Từ checkpoint 1, bạn đã biết một hàng có trọng số cộng gì vào hệ phương trình chuẩn. Một hàng có gradient $(1, 0)$ và trọng số $\lambda$ cộng $\lambda$ vào phần tử trên cùng bên trái của ma trận. Hàng có $(0, 1)$ cộng $\lambda$ vào phần tử dưới cùng bên phải. Cả hai có $b = 0$, nên vế phải không được cộng gì:

$$
(A^\top A + \lambda I)\,f = A^\top b
$$

Đây là bình phương tối thiểu **có hãm (damped)**. Các tên khác là bình phương tối thiểu **điều chuẩn (regularised)**, điều chuẩn Tikhonov, và trong thống kê là hồi quy ridge (ridge regression). Luồng của nó làm cho $\sum_i e_i^2 + \lambda\,(u^2 + v^2)$ nhỏ nhất có thể: các phần dư của những điểm ảnh thật, cộng với một cái giá cho độ dài của luồng.

Hai điểm ảnh giả có gradient theo hai hướng. Khi có chúng trong cửa sổ, mọi hướng đều được nhìn thấy, và ma trận luôn có nghịch đảo.

Tiếp tục với trường hợp nhỏ, và lấy $\lambda = 2$:

$$
\begin{bmatrix} 7 & 5 \\ 5 & 7 \end{bmatrix} f = \begin{bmatrix} 14 \\ 14 \end{bmatrix} \qquad f = \begin{bmatrix} \tfrac{7}{6} \\[0.35em] \tfrac{7}{6} \end{bmatrix}
$$

![Trường hợp nhỏ. Hai điểm ảnh là đường xanh dương và đường cam. Mọi luồng trên đường xanh lá nét đứt đều là một luồng bình phương tối thiểu, và mũi tên xanh lá là luồng ngắn nhất trong số đó, tức luồng pháp tuyến. Chấm tròn là luồng có hãm với $\lambda = 2$.](figure:edge_example)

Giờ một công thức dùng được cho mọi cửa sổ, và nó luôn có đúng một nghiệm.

## Nhiệm vụ

Với cửa sổ trên cạnh của bạn:

1. Tìm luồng pháp tuyến: luồng ngắn nhất trong mọi luồng giải $A^\top A\,f = A^\top b$.
2. Tìm luồng có hãm với $\lambda = {{ k2.lam }}$: nghiệm của $(A^\top A + \lambda I)\,f = A^\top b$.

Một mẹo khi tính: khi mọi số của một phương trình có một ước chung, hãy chia cho nó trước khi đi tiếp.

## Cần nộp

- Luồng pháp tuyến: $u$ ở ô trên, $v$ ở ô dưới.
- Luồng có hãm, theo cùng thứ tự.

Gõ phân số ở dạng phân số, chẳng hạn `13/11`. Checkpoint được chấp nhận khi cả hai luồng đều đúng.
