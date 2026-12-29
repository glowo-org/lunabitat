## Hai tác động, một tổng

Tính theo độ dốc (slope), điểm ảnh (pixel) thứ nhất làm điểm số (score) thay đổi ${{ show.ga }} \cdot {{ show.da }} = {{ show.effect }}$. Điểm ảnh thứ hai phải bù lại đúng chừng đó. Viết $\Delta b$ cho thay đổi của nó:

$$
{{ show.gb }} \cdot \Delta b = {{ show.undo }} \quad\Longrightarrow\quad \Delta b = \frac{ {{- show.undo -}} }{ {{- show.gb -}} } = {{ show.db }}
$$

Với hai thay đổi nhỏ $\Delta a$ và $\Delta b$ bất kỳ thì cũng vậy. Mỗi điểm ảnh có tác động riêng, và các tác động cộng lại với nhau:

$$
\text{thay đổi của } z \approx {{ show.both }} = \nabla z \cdot (\Delta a, \Delta b)
$$

Đây là một tích vô hướng (dot product): gradient với mũi tên của các thay đổi.

![Xanh lá: mọi thay đổi của hai mức xám mà, tính theo độ dốc, giữ nguyên điểm số. Dải rộng màu nhạt: các mức xám mà ở đó điểm số thật sự là ${{ show.z0 }}$.](figure:level_line)

Nếu $a$ thay đổi gấp đôi, $b$ cũng phải thay đổi gấp đôi. Vậy mọi thay đổi giữ nguyên điểm số đều nằm trên một đường thẳng. Còn các mức xám mà ở đó điểm số thật sự là ${{ show.z0 }}$ thì nằm trên một đường cong, gọi là **đường mức (level line)** của điểm số. Gần ảnh của bạn, hai đường này gần như trùng nhau. Vì vậy bạn được phép tính theo độ dốc, miễn là các thay đổi còn nhỏ.

## Độ dốc nào nằm ở mẫu số

Lỗi hay gặp là lật ngược phân số. Hãy hỏi điểm ảnh nào ảnh hưởng nhiều hơn. {% if show.a_steeper -%}
Ở đây là điểm ảnh thứ nhất. Vậy điểm ảnh thứ hai phải thay đổi nhiều hơn ${{ show.da }}$ để bù lại những gì điểm ảnh thứ nhất đã làm.
{%- else -%}
Ở đây là điểm ảnh thứ hai. Vậy nó bù lại được những gì điểm ảnh thứ nhất đã làm bằng một thay đổi nhỏ hơn ${{ show.da }}$.
{%- endif %}

## Tiếp theo

Dọc theo đường xanh lá, điểm số không thay đổi gì. Bây giờ bạn muốn nó thay đổi nhiều nhất có thể.
