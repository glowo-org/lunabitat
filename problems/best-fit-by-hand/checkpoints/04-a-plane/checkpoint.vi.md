---
title: Một mặt phẳng qua nhiều mẫu hơn mức cần
label_plane: "Mặt phẳng bình phương tối thiểu $d = u\,x + v\,y + h$ qua {{ count_word }} mẫu của bạn: $u$ ở ô trên cùng, $v$ ở ô giữa, $h$ ở ô dưới cùng"
label_d: "Độ lệch mà mặt phẳng này cho điểm ảnh $Q = ({{ Q | join(', ') }})$"
---
## Nhiều mẫu hơn mức một mặt phẳng cần

Một camera stereo trên ô tô nhìn vào mặt đường. Hai ống kính của nó thấy mỗi điểm của cảnh ở hai chỗ hơi khác nhau, và khoảng dịch giữa hai chỗ đó, tính bằng điểm ảnh, là **độ lệch (disparity)** của điểm ảnh. Vật ở gần dịch nhiều, vật ở xa gần như không dịch.

Bài *None, One or a Line of Them* đã cho thấy một camera như vậy nhìn một bề mặt phẳng thế nào. Trên một mặt phẳng, độ lệch $d$ của điểm ảnh $(x, y)$ là

$$
d = u\,x + v\,y + h
$$

Ở đây $u$ là lượng độ lệch tăng thêm khi đi từ một điểm ảnh sang điểm ảnh kế bên phải, $v$ là lượng nó tăng thêm khi đi xuống điểm ảnh kế bên dưới, còn $h$ là độ lệch tại điểm ảnh $(0, 0)$.

Trong bài đó, ba mẫu nằm trên cùng một đường thẳng của ảnh là quá ít để xác định mặt phẳng. Ba mẫu không thẳng hàng thì xác định nó chính xác. Nhưng một bộ so khớp (matcher) thật trả về nhiều hơn ba mẫu rất nhiều, mẫu nào cũng có chút nhiễu, và khi đó không mặt phẳng nào đi qua tất cả. Đây là {{ count_word }} mẫu lấy từ mặt đường:

{% for q in pix -%}
- điểm ảnh $({{ q[0] }}, {{ q[1] }})$ có độ lệch ${{ dis[loop.index0] }}${{ ";" if not loop.last else "." }}
{% endfor %}
![{{ count_word | capitalize }} mẫu của bạn trong ảnh, $y$ hướng xuống. Số cạnh mỗi mẫu là độ lệch của nó. Tại điểm ảnh $Q$, bộ so khớp không tìm được gì.](figure:disparity_samples)

## Cùng phương pháp, thêm một cột

Mỗi mẫu là một phương trình, $u\,x_i + v\,y_i + h = d_i$. Vậy $A$ có một hàng cho mỗi mẫu và một cột cho mỗi ẩn, theo thứ tự $(u, v, h)$: hàng $i$ là $(x_i, y_i, 1)$. Vectơ $b$ chứa các độ lệch. Mặt phẳng tốt nhất là nghiệm của hệ phương trình chuẩn (normal equations)

$$
A^\top A \begin{bmatrix} u \\ v \\ h \end{bmatrix} = A^\top b
$$

và giờ đây là ba phương trình cho ba ẩn. Các phần tử của $A^\top A$ vẫn là tích vô hướng của hai cột: tổng các $x_i^2$, tổng các $x_i y_i$, tổng các $x_i$, và cứ thế.

**Một mẹo trước khi khử.** Bạn có thể giải ba phương trình theo thứ tự nào cũng được. Hãy nhìn phương trình thứ ba trước. Nó đến từ cột số 1, và có các số nhỏ nhất. Nếu bạn dùng nó để khử $h$ khỏi hai phương trình kia, các số của bạn sẽ vẫn nhỏ. Các trang sau checkpoint này cho thấy bước đó có ý nghĩa gì.

## Nhiệm vụ

1. Lập hệ phương trình chuẩn cho {{ count_word }} mẫu của bạn rồi giải nó. Nghiệm $(u, v, h)$ là mặt phẳng có tổng bình phương các phần dư (leftover) $d_i - (u\,x_i + v\,y_i + h)$ nhỏ nhất.
2. Tại điểm ảnh $Q = ({{ Q | join(', ') }})$, bộ so khớp không tìm được độ lệch. Hãy cho biết độ lệch mà mặt phẳng của bạn có tại đó.

## Cần nộp

- Mặt phẳng: $u$ ở ô trên cùng, $v$ ở ô giữa, $h$ ở ô dưới cùng.
- Độ lệch tại $Q$: một số.

Checkpoint được chấp nhận khi cả hai đều đúng.
