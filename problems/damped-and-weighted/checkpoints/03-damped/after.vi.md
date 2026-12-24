## Khớp kém hơn, đáp án ổn định hơn

Khi cộng $\lambda = {{ k3.lam }}$ vào đường chéo, cửa sổ của bạn cho

$$
{{ k3.Nd | tex }} f = {{ k3.r0 | tex }} \qquad f = {{ k3.damped | tex }}
$$

Phần dư (leftover) của hai luồng (flow) theo từng điểm ảnh, rồi tổng bình phương của chúng, luồng không hãm trước:

$$
\text{không hãm: } {{ k3.left_plain | tex }} \qquad \text{có hãm: } {{ k3.left_damped | tex }}
$$

$$
{{ k3.sse_plain_work }} = {{ k3.sse_plain }}{% if not k3.sse_plain_whole %} \approx {{ k3.sse_plain_about }}{% endif %}
$$

$$
{{ k3.sse_damped_work }} = {{ k3.sse_damped }}{% if not k3.sse_damped_whole %} \approx {{ k3.sse_damped_about }}{% endif %}
$$

Phép khớp kém đi, và điều đó là tất yếu. Đổi lại bạn được gì?

Giả sử $I_t$ của điểm ảnh {{ k3.noisy_no }} đo được thấp hơn 1 đơn vị, một sai số nhỏ đối với máy ảnh. Khi đó $b$ của nó tăng thêm 1, và cả hai luồng đều dịch đi:

- luồng không hãm dịch ${{ k3.move_plain }}$, khoảng ${{ k3.move_plain_length }}$ điểm ảnh;
- luồng có hãm (damped) dịch ${{ k3.move_damped }}$, khoảng ${{ k3.move_damped_length }}$ điểm ảnh.

Luồng có hãm ổn định hơn. Điều này đúng với mọi điểm ảnh và mọi cửa sổ, vì các điểm ảnh giả không có nhiễu và luôn kéo về cùng một phía. Đó là sự đánh đổi của phép hãm: bạn chịu khớp kém đi một chút với dữ liệu đang có, để đáp án ít phụ thuộc hơn vào nhiễu trong dữ liệu đó.

## Hãm tác động mạnh nhất ở đâu

![Cửa sổ của bạn. Vòng tròn rỗng là luồng không hãm, $\lambda = 0$, và chấm xanh lá là luồng của bạn. Đường xanh lá cho thấy luồng có hãm khi $\lambda$ tăng: nó kết thúc ở gốc toạ độ. Đường nét đứt là đường đi thẳng tới đó.](figure:corner_damped)

Đường xanh lá không đi thẳng về gốc toạ độ. Ba gradient của bạn cho biết nhiều về một hướng, và ít hơn về hướng vuông góc với nó. Phần nào của luồng mà cửa sổ nhìn rõ thì phép hãm chỉ bớt đi một tỉ lệ nhỏ; phần nào cửa sổ nhìn kém thì bị bớt nhiều hơn. Phần nhìn kém ấy cũng là phần bị nhiễu làm dịch đi nhiều nhất, nên phép hãm tác động đúng chỗ cần đến nó. Cửa sổ trên cạnh (edge) của bạn là trường hợp cực đoan: một hướng nhìn thấy được, hướng kia thì hoàn toàn không.

## Tiếp theo

Cho tới giờ, các điểm ảnh giả nói rằng "không có gì chuyển động". Bộ theo dõi (tracker) thường biết nhiều hơn thế.
