## Từ A đến thời tiết, và từ thời tiết đến B

![Trái: tất cả người đi bộ, màu cam là những người mà A bỏ sót. Phải: chỉ những người màu cam, trong một hình riêng, màu tím là những người mà B cũng bỏ sót.](figure:one_miss)

Có hai đường đi dẫn tới một lần bỏ sót của A, một đường qua sương mù và một đường qua trời quang. Quy tắc Bayes (Bayes' rule) cho biết bây giờ sương mù có khả năng bao nhiêu:

$$
P(\text{sương mù} \mid \text{A bỏ sót}) = \frac{ {{- two.f }} \cdot {{ two.qa -}} }{ {{- two.f }} \cdot {{ two.qa }} + {{ two.c }} \cdot {{ two.ra -}} } = \frac{ {{- three.path_fog -}} }{ {{- two.a -}} } = {{ three.fog }} {{ three.fog_is }}
$$

Trước lần bỏ sót, xác suất này là {{ two.f }}. Bây giờ đến camera B. Trong từng thời tiết, các lần bỏ sót độc lập (independent), nên B vẫn bỏ sót {{ b_fog }}% trong sương mù và {{ b_clear }}% khi trời quang. Nhưng hai đường đi của nó bắt đầu từ các con số mới, ${{ three.fog }}$ và ${{ three.not_fog }}$:

$$
P(\text{B bỏ sót} \mid \text{A bỏ sót}) = {{ three.fog }} \cdot {{ two.qb }} + {{ three.not_fog }} \cdot {{ two.rb }} = {{ three.next }} {{ three.next_is }}
$$

Nếu không có lần bỏ sót của A, xác suất này là {{ two.b }}. Lỗi hay gặp là giữ nguyên con số đó, vì không có tín hiệu nào đi từ A sang B. Nhưng lần bỏ sót của A đã cho bạn biết thêm về thời tiết, và thời tiết thì quan trọng với B.

## Khi bạn đã biết thời tiết

Bây giờ giả sử có người ở lối sang đường gọi điện cho bạn và nói rằng ở đó có sương mù. Khi đó B bỏ sót người này với xác suất {{ two.qb }}, dù A đã thấy hay bỏ sót. Những gì lần bỏ sót của A có thể cho bạn biết về B, cuộc gọi đã cho bạn biết hết rồi.

Sương mù làm cả hai camera kém đi. Vì vậy **khi bạn chưa biết thời tiết, một camera bỏ sót làm cho camera kia dễ bỏ sót hơn. Khi bạn đã biết thời tiết, các lần bỏ sót độc lập với nhau.** Trong *Which Machine Pays?* cũng vậy: một lần trúng làm cho lần kéo sau dễ trúng hơn, chỉ vì bạn không biết máy A có phải là máy tốt hơn hay không.

## Tiếp theo

Hai camera này cùng thất bại một lúc. Nên đặt gì bên cạnh một camera, để ít người bị bỏ sót hơn?
