## Tỉ lệ đúng chung di chuyển trên một đường thẳng

Phép thử của B đã cố định, nên tỉ lệ đúng chung của nó là một con số:

$$
{{ two.not_h }} \cdot {{ one.b1 }} + {{ two.h }} \cdot {{ one.b2 }} = {{ two.s }}
$$

Với phép thử của A, hãy gọi phần trang viết tay là $m$. Phần còn lại, $1 - m$, là trang in. Đó là hai trọng số (weight):

$$
(1 - m) \cdot {{ one.a1 }} + m \cdot {{ one.a2 }} = {{ one.a1 }} - {{ two.drop }}\,m
$$

![Tỉ lệ đúng chung của A ứng với mọi phần trang viết tay trong phép thử của nó (xanh dương), và tỉ lệ đúng chung của B (cam). Ở điểm xanh lá, chúng bằng nhau.](figure:overall_by_mix)

Hãy đi theo đường xanh dương từ bên trái. Khi chỉ có trang in, tỉ lệ đúng chung của A là {{ one.a1 }}, bằng tỉ lệ đúng của nó trên trang in. Khi chỉ có trang viết tay, nó là {{ one.a2 }}. Giữa hai đầu này, nó giảm đều, tổng cộng {{ two.drop }}. Trung bình có trọng số (weighted average) luôn nằm giữa các số mà nó lấy trung bình, và các trọng số quyết định nó nằm ở đâu.

Để gặp B, đường xanh dương phải giảm từ {{ one.a1 }} xuống {{ two.s }}, tức là giảm {{ two.fall }}:

$$
m = \frac{ {{- two.fall -}} }{ {{- two.drop -}} } = {{ two.mix }} {{ two.mix_is }}
$$

Khi có nhiều trang viết tay hơn mức này, bản báo cáo chọn B. A không hề kém đi: ở mọi điểm của đường xanh dương, nó vẫn đọc cả hai loại trang tốt như trước.

## Đó là loại trang nào?

Lỗi hay gặp là trả lời ${{ two.other }}$. Đó là trọng số của trang in. Để kiểm tra một đáp án, hãy đặt nó trở lại vào phép thử: nếu ${{ two.other }}$ số trang là trang viết tay, tỉ lệ đúng chung của A sẽ là {{ two.other_a }}, chứ không phải {{ two.s }}.

## Tiếp theo

Bạn đã thấy nhóm của A có thể chọn điều mà con số của mình nói ra. Vậy văn phòng nên nhìn vào đâu?
