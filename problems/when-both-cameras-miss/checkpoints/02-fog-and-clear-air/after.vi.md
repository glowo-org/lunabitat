## Nhân trong từng thời tiết, rồi mới cộng

![1 000 người đi bộ, vẽ hai lần. Cam hoặc tím: A bỏ sót. Xanh dương hoặc tím: B bỏ sót. Tím: cả hai bỏ sót. Ở hình bên phải, mỗi camera bỏ sót tổng cộng nhiều bằng ở hình bên trái.](figure:apart_and_together)

Trong riêng từng thời tiết, các lần bỏ sót độc lập (independent), nên ở đó bạn được nhân. Trong 1 000 người đi bộ, {{ two.in_fog }} người sang đường trong sương mù và {{ two.in_clear }} người khi trời quang:

$$
\begin{aligned} \text{trong sương mù:} \quad & {{ two.in_fog }} \cdot {{ two.qa }} \cdot {{ two.qb }} = {{ two.fog_both }} \\ \text{khi trời quang:} \quad & {{ two.in_clear }} \cdot {{ two.ra }} \cdot {{ two.rb }} = {{ two.clear_both }} \end{aligned}
$$

Cộng lại được {{ two.both }}{% if two.both != two.both_people %}, tức {{ two.both_people }}{% endif %} trong 1 000 người đi bộ.

Ta nói rằng các lần bỏ sót **độc lập khi biết thời tiết**, hay **độc lập có điều kiện (conditionally independent)**. Trong sương mù, điều này nghĩa là

$$
P(\text{cả hai bỏ sót} \mid \text{sương mù}) = P(\text{A bỏ sót} \mid \text{sương mù}) \cdot P(\text{B bỏ sót} \mid \text{sương mù})
$$

và khi trời quang cũng vậy. Thời tiết là **nguyên nhân chung (common cause)** của các lần bỏ sót. Không camera nào ảnh hưởng đến camera kia, nhưng sương mù ảnh hưởng đến cả hai.

## Không làm theo thứ tự ngược lại

Lỗi hay gặp là cộng trước rồi cuối cùng mới nhân. Kỹ sư đã làm như vậy. Trong tất cả người đi bộ, A bỏ sót tỉ lệ ${{ two.f }} \cdot {{ two.qa }} + {{ two.c }} \cdot {{ two.ra }} = {{ two.a }}$, còn B bỏ sót tỉ lệ ${{ two.f }} \cdot {{ two.qb }} + {{ two.c }} \cdot {{ two.rb }} = {{ two.b }}$. Tích rút gọn của hai số này cho

$$
1000 \cdot {{ two.a }} \cdot {{ two.b }} = {{ two.naive }}
$$

Con số này nhỏ hơn thực tế rất nhiều. Tích rút gọn trải các lần bỏ sót của mỗi camera ra đều khắp tất cả người đi bộ, như ở hình bên phải. Nhưng trong sương mù, cả hai camera cùng kém một lúc. Cả hai cùng bỏ sót {{ two.both_people }} người đi bộ, và {{ two.fog_people }} người trong số này sang đường trong sương mù.

## Tiếp theo

Cho tới đây, bạn biết thời tiết. Bây giờ bạn không thấy được thời tiết nữa. Bạn chỉ biết rằng A vừa bỏ sót một người.
