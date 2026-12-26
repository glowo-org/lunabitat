## Hai loại ảnh cùng có cờ

Trong 10 000 ảnh của bạn có {{ one.generated }} ảnh do AI tạo và {{ one.real }} ảnh thật. Loại nào cũng có một số ảnh bị bộ lọc (filter) gắn cờ (flag):

$$
{{ one.m.generated }} \cdot {{ one.m.hit }} = {{ one.m.right }} \qquad {{ one.m.real }} \cdot {{ one.m.false }} = {{ one.m.wrong }} \qquad {{ one.m.right }} + {{ one.m.wrong }} = {{ one.m.flags }}
$$

![10 000 ảnh của bạn: ảnh do AI tạo ở bên trái, ảnh thật ở bên phải. Các phần tô màu là những ảnh có cờ.](figure:all_uploads)

Bộ lọc chỉ sai ở {{ mistaken }}% số ảnh thật. Nhưng số ảnh thật gấp {{ one.times }} lần số ảnh do AI tạo. Vì vậy một phần nhỏ của ảnh thật vẫn nhiều hơn một phần lớn của ảnh do AI tạo.

Bây giờ bạn thấy một cái cờ. Hãy gạch bỏ mọi ảnh không có cờ. Còn lại {{ one.flags }} ảnh, và {{ one.right }} ảnh trong đó do AI tạo:

![Chỉ riêng {{ one.flags }} ảnh có cờ, kéo dài ra cho đủ cả dải.](figure:only_flagged)

$$
P(\text{AI tạo} \mid \text{có cờ}) = \frac{ {{- one.m.right -}} }{ {{- one.m.flags -}} } = {{ one.m.worth }} {{ one.m.worth_is }}
$$

Vậy phần lớn các cờ trên trang này là sai.

## Vẫn {{ one.right }} ảnh đó, chia cho một số khác

Lỗi hay gặp là trả lời {{ one.hit }}, vì bộ lọc gắn cờ {{ hit }}% số ảnh do AI tạo. Vẫn là {{ one.right }} ảnh đó, nhưng chia cho tất cả các ảnh *do AI tạo*:

$$
P(\text{có cờ} \mid \text{AI tạo}) = \frac{ {{- one.m.right -}} }{ {{- one.m.generated -}} } = {{ one.m.hit }}
$$

Để biết một cờ đáng tin đến đâu, hãy chia chúng cho tất cả các ảnh *có cờ*. Con số này gọi là **precision** của bộ lọc, còn {{ one.hit }} là **recall** của nó. Các bộ phát hiện vật thể (object detector) cũng được đánh giá bằng chính hai con số này.

## Tiếp theo

Bộ lọc vẫn giữ nguyên. Nhưng bây giờ nó làm việc trên một trang web mà ảnh do AI tạo không hiếm.
