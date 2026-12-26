## Phần còn lại trở thành toàn bộ

![Trên: bảng của bạn vẽ thành một dải, với khung trống cho các từ mà lấy mẫu top-p gạch bỏ. Dưới: các từ được giữ lại, kéo dài ra cho đủ cả dải, với các số đã làm tròn. Các {{ kinds2 }} có màu xanh dương.](figure:rescaled)

Từ tiếp theo phải là một trong các từ còn lại, nên khả năng của chúng cộng lại phải bằng 1 như trước. Và chúng giữ nguyên tỉ lệ với nhau, nên tất cả cùng tăng theo một hệ số. Muốn vậy, hãy chia mỗi khả năng cho tổng các khả năng còn lại.

Khi `{{ banned }}` bị cấm, tổng đó là $1 - {{ cut.banned }} = {{ cut.left }}$:

$$
P(\text{ {{- asked -}} } \mid \text{không phải {{ banned }}}) = \frac{ {{- cut.asked -}} }{ {{- cut.left -}} } = {{ cut.ban }} \approx {{ cut.ban_dec }}
$$

Dấu gạch $\mid$ đọc là "khi biết". Lấy mẫu top-p (top-p sampling) giữ {{ cut.count }} từ, có tổng là {{ cut.total }}. Trong đó, {% if cut.of_kinds == 1 %}chỉ có {{ cut.of_kind }} là {{ a_kind2 }}, với {{ cut.part }}{% else %}các {{ kinds2 }} là {{ cut.of_kind }}, với ${{ cut.part_sum }} = {{ cut.part }}${% endif %}:

$$
P(\text{ {{- a_kind2 -}} } \mid \text{được giữ}) = \frac{ {{- cut.part -}} }{ {{- cut.total -}} } = {{ cut.top }} \approx {{ cut.top_dec }}
$$

Một xác suất như hai xác suất này gọi là **xác suất có điều kiện (conditional probability)**. Khi đã biết biến cố (event) $A$ xảy ra, chỉ các dòng của nó còn lại, và bạn hỏi về $B$ trong bảng nhỏ hơn này:

$$
P(B \mid A) = \frac{P(A \text{ và } B)}{P(A)}
$$

Các mô hình tạo ảnh theo từng token cũng làm như vậy: bộ lấy mẫu (sampler) của chúng gạch bỏ các token có khả năng thấp, rồi tăng các token còn lại theo cùng một hệ số.

## Bước dễ quên

Lỗi hay gặp là dừng lại ở {{ cut.part }}. Số đó vẫn là một phần của cả bảng, nơi các từ bị gạch bỏ vẫn chiếm {{ cut.lost }}%. Với những con số như vậy, cứ 100 câu thì có {{ cut.lost }} câu không nhận được từ tiếp theo nào.

## Tiếp theo

Đó mới là một từ. Từ tiếp theo nhận một bảng mới, và bảng đó phụ thuộc vào từ đứng trước nó.
