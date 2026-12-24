## Phần dư trực giao với $a$

Mọi bội $g\,a$ đều nằm trên một đường thẳng, và điểm của đường thẳng đó gần $b$ nhất là hình chiếu của $b$ lên $a$. Vì vậy phần dư (leftover) của độ lợi (gain) tốt nhất **trực giao (orthogonal)** với $a$, và chỉ riêng điều này đã quyết định độ lợi:

$$
a \cdot (b - g\,a) = 0 \quad\Longrightarrow\quad g = \frac{a \cdot b}{a \cdot a}
$$

Với mảnh ảnh của bạn:

$$
a \cdot b = {{ gain.ab_work }} = {{ gain.ab }} \qquad a \cdot a = {{ gain.aa_work }} = {{ gain.aa }}
$$

$$
g = {{ gain.g_work }} \qquad e = b - g\,a = {{ gain.left | tex }}
$$

![Mỗi điểm ảnh của bạn là một điểm: độ sáng trong ảnh {{ scaled }} theo chiều ngang, trong ảnh {{ other }} theo chiều dọc. Đường xanh lá là $b = g\,a$, và mỗi đoạn tím là một phần dư.](figure:gain_line)

Không điểm ảnh nào được khớp chính xác: độ lợi tốt nhất là sự dung hoà giữa cả bốn. Nhưng phần dư không có phần nào dọc theo $a$:

$$
a \cdot e = {{ gain.check }} = 0
$$

Đó là lý do không độ lợi nào khác tốt hơn. Độ lợi nào khác cũng dời $g\,a$ dọc theo đường thẳng, ra xa chân đường vuông góc, và theo định lý Pythagoras thì phần dư dài ra.

## Tỉ số của hai tổng

Bạn rất dễ nghĩ tới việc lấy tổng của $b$ chia cho tổng của $a$: ${{ gain.ratio_work }}$. Với độ lợi này, các phần dư cộng lại bằng 0, nên phần dư trực giao với $(1, 1, 1, 1)$, chứ không trực giao với $a$. Tổng bình phương của nó khoảng ${{ gain.sse_ratio }}$. Của bạn là {{ gain.sse }}.

## Trung bình cũng là một phép khớp

Bây giờ hãy đặt $\mathbf{1} = (1, 1, 1, 1)$ vào chỗ của $a$, và hỏi: số $c$ nào gần cả bốn điểm ảnh của $b$ nhất?

$$
c = \frac{\mathbf{1} \cdot b}{\mathbf{1} \cdot \mathbf{1}} = \frac{ {{ gain.b_sum }} }{4} = {{ gain.mean_b }}
$$

Đó chính là trung bình của $b$, phép khớp bình phương tối thiểu (least squares) đơn giản nhất.

## Tiếp theo

Một đường thẳng có hai ẩn, hệ số góc (slope) và tung độ gốc (intercept). Khi đó góc vuông trở thành điều kiện gì?
