## Độ lợi để lại gì

Hai tích vô hướng (dot product) của bạn là

$$
a \cdot b = {{ gain.ab_work }} = {{ gain.ab }} \qquad a \cdot a = {{ gain.aa_work }} = {{ gain.aa }}
$$

nên độ lợi (gain) tốt nhất là $g = {{ gain.g_work }}$. Ảnh {{ scaled }} nhân với độ lợi này, và phần nó vẫn còn trượt so với ảnh {{ other }}:

$$
g\,a = {{ gain.ga | tex }} \qquad e = b - g\,a = {{ gain.left | tex }}
$$

![Lại là bốn điểm ảnh của bạn, cùng đường thẳng $b = g\,a$ (xanh lá). Mỗi đoạn tím là một phần dư: điểm ảnh nằm trên hay dưới đường thẳng bao xa.](figure:gain_line)

Không điểm ảnh nào được khớp chính xác: cả bốn phần dư (leftover) đều khác 0. Độ lợi tốt nhất không phải là độ lợi của riêng một điểm ảnh nào. Nó là một sự dung hoà giữa cả bốn.

Giờ hãy làm phép kiểm tra quan trọng: nhân vô hướng phần dư với $a$.

$$
a \cdot e = {{ gain.check }} = 0
$$

Phần dư không có phần nào dọc theo $a$. Đó là lý do không độ lợi nào khác làm tốt hơn. Một độ lợi khác dời $g\,a$ dọc theo đường thẳng của $a$, ra xa chân đường vuông góc, và theo định lý Pythagoras, phần dư dài ra.

## Cùng một điều, để cầm nắm

Bình phương tối thiểu (least squares) với một ẩn chính là phép chiếu của bài *Along the Line and Away from It*: $g\,a$ là cái bóng của $b$ trên $a$. Dưới đây là mảnh ảnh hai điểm ảnh của phần đề bài. Hãy kéo đầu mũi tên $b$ và nhìn phần dư nét đứt. Nó luôn gặp cái bóng theo một góc vuông.

![Mảnh ảnh hai điểm ảnh: $a$ (xanh dương), $b$ (cam), cái bóng $g\,a$ (tím) và phần dư (nét đứt). Đặt đầu mũi tên $b$ vào $(6, 3)$, trên đường thẳng của $a$: phần dư biến mất. Chỉ khi đó một độ lợi mới dùng được cho cả hai điểm ảnh.](figure:drag_the_patch)

<!-- page -->

## Ba độ lợi trông có vẻ đúng

- **Tỉ số của các tổng.** Tổng của $b$ chia cho tổng của $a$: ${{ gain.ratio_work }}$. Với độ lợi này, các phần dư cộng lại bằng 0. Điều đó làm phần dư trực giao với $(1, 1, 1, 1)$, chứ không trực giao với $a$.
- **Trung bình của các tỉ số.** Bốn điểm ảnh đòi {{ gain.asks }}, và trung bình của chúng là {{ gain.mean }}. Ở đây một điểm ảnh tối có tiếng nói ngang với một điểm ảnh sáng. Nhưng cùng một lượng nhiễu làm tỉ số của một điểm ảnh tối thay đổi nhiều hơn hẳn.
- **Nhân ảnh kia.** Độ lợi đưa $b$ về $a$ là $\frac{a \cdot b}{b \cdot b} = {{ gain.back_work }}$. Nó trả lời một câu hỏi khác. Nó thậm chí không phải là $1 / g$, tức ${{ gain.inverse }}$. Bình phương tối thiểu không đối xử với hai vectơ như nhau. Một vectơ được nhân, còn vectơ kia là đích cần khớp.

Tổng bình phương các phần dư của bạn là {{ gain.sse }}. Tỉ số của các tổng để lại khoảng ${{ gain.sse_ratio }}$, và trung bình của các tỉ số để lại khoảng ${{ gain.sse_mean }}$.

![Tổng bình phương các phần dư với mỗi độ lợi. Đó là một parabol, và $g$ của bạn là điểm thấp nhất của nó (xanh lá). Tỉ số của các tổng và trung bình của các tỉ số (đỏ) nằm cao hơn trên đó. Trục đứng không bắt đầu từ 0, để phân biệt được ba điểm.](figure:sum_of_squares)

## Một cột toàn số 1

Công thức này còn một cách dùng thứ hai. Tạm quên ảnh {{ scaled }} đi và hỏi: độ sáng duy nhất $c$ nào gần cả bốn điểm ảnh của $b$ nhất? Bốn phương trình là $c \cdot 1 = b_i$. Vectơ đã biết giờ là $\mathbf{1} = (1, 1, 1, 1)$, và công thức cho

$$
c = \frac{\mathbf{1} \cdot b}{\mathbf{1} \cdot \mathbf{1}} = \frac{ {{ gain.b_sum }} }{4} = {{ gain.mean_b }}
$$

Đó là trung bình của $b$. Vậy trung bình là một phép khớp bình phương tối thiểu, phép đơn giản nhất có thể: con số duy nhất để lại phần dư ngắn nhất. Và khi code trừ trung bình khỏi một mảnh ảnh, như bài *Template Matching by ZNCC* làm, mảnh ảnh còn lại chính là phần dư này. Nó trực giao với $\mathbf{1}$: các thành phần của nó cộng lại bằng 0.

## Tiếp theo

Một ẩn cho một điều kiện: phần dư trực giao với $a$. Một đường thẳng có hai ẩn, hệ số góc (slope) và tung độ gốc (intercept). Checkpoint tiếp theo cho thấy khi đó điều kiện trở thành gì.
