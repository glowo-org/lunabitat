## Điểm ảnh kia chỉ là một con số

Khi chỉ $a$ thay đổi, $b$ vẫn là ${{ show.b }}$. Vậy hãy coi $b$ là một con số, và dùng các quy tắc bạn đã biết. Trong ${{ show.mixed }}$, số đứng trước $a$ là ${{ show.mixed_a }}$, và đó là độ dốc (slope) của nó. Các số hạng không có $a$ thì không thay đổi gì, nên độ dốc của chúng là 0:

$$
\frac{\partial z}{\partial a} = {{ show.ga_f }} = {{ show.ga_n }} = {{ show.ga }}
$$

Với độ dốc còn lại, đến lượt $a$ là con số:

$$
\frac{\partial z}{\partial b} = {{ show.gb_f }} = {{ show.gb_n }} = {{ show.gb }}
$$

![Điểm số khi chỉ $a$ thay đổi (xanh dương), và khi chỉ $b$ thay đổi (cam). Xanh lá: độ dốc tại các mức xám trong ảnh của bạn.](figure:one_at_a_time)

Vậy mỗi điểm ảnh (pixel) có một tỉ giá riêng. Cho điểm ảnh thứ nhất sáng lên một chút, và điểm số (score) {% if show.a_up %}tăng{% else %}giảm{% endif %} một lượng gấp khoảng {{ show.a_times }} lần thay đổi đó. Cho điểm ảnh thứ hai sáng lên một chút, và điểm số {% if show.b_up %}tăng{% else %}giảm{% endif %} một lượng gấp khoảng {{ show.b_times }} lần thay đổi đó. Điểm ảnh {{ show.steeper }} ảnh hưởng nhiều hơn.

*Sobel Gradient Magnitude* dùng từ "gradient" cho một thứ khác. Ở đó, bạn đi dọc bức ảnh, và hỏi mức xám thay đổi thế nào từ điểm ảnh này sang điểm ảnh bên cạnh. Ở đây, bạn ở nguyên tại một điểm ảnh, thay đổi mức xám của nó, và hỏi điều đó làm gì với điểm số.

## Đứng yên không có nghĩa là 0

Lỗi hay gặp là bỏ mất số hạng ${{ show.mixed }}$, như thể điểm ảnh đứng yên có màu đen. Nhưng $b$ đứng yên ở ${{ show.b }}$, không phải ở 0. Với $b = 0$, độ dốc theo $a$ sẽ là ${{ show.ga_black }}$ chứ không phải ${{ show.ga }}$.

## Tiếp theo

Đến giờ, mỗi lần chỉ có một điểm ảnh thay đổi. Bây giờ cả hai cùng thay đổi.
