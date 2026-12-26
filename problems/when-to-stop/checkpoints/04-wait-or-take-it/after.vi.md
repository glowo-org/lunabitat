## Cái hũ cho bạn biết khi nào nên lấy

Cả hai thừa số đều thay đổi theo $t$, nên bạn cần quy tắc tích, và quy tắc chuỗi (chain rule) cho $e^{-t/{{ n }}}$:

$$
V'(t) = {{ r }}\,e^{-t/{{ n }}} - ({{ c }} + {{ r }}\,t) \cdot \frac{1}{ {{- n -}} }\,e^{-t/{{ n }}} = \left({{ r }} - \frac{ {{- c }} + {{ r }}\,t}{ {{- n -}} }\right) e^{-t/{{ n }}}
$$

Hàm mũ không bao giờ bằng 0, nên biểu thức trong ngoặc phải bằng 0. Hãy hiểu nó là những gì việc chờ làm tại thời điểm này, tính theo mỗi giây: {{ r }} đồng xu rơi vào, và tất cả đồng xu trong hũ mất $\frac{1}{ {{- n -}} }$ giá trị của chúng. Hai bên bằng nhau khi

$$
{{ c }} + {{ r }}\,t = {{ n }} \cdot {{ r }} = {{ show.full }}
$$

Vậy hãy chờ đến khi trong hũ có {{ show.full }} đồng xu. Đó là lúc $t = {{ show.t4 }}$, và khi đó giá trị của hũ là

$$
{{ show.full }} \cdot e^{-{{ show.t4 }}/{{ n }}} \approx {{ show.V }}
$$

Khi trong hũ có ít đồng xu hơn, việc chờ đem lại nhiều hơn lấy đi. Khi có nhiều hơn, nó lấy đi nhiều hơn đem lại. Vậy không có thời điểm nào tốt hơn.

Các chương trình thường đếm thời gian theo bước, và viết chiết khấu (discounting) là $\gamma^t$. Đó vẫn là cùng một cách tính: nếu mỗi giây là một bước thì ở đây $\gamma = e^{-1/{{ n }}} \approx {{ show.gamma }}$.

## Khi nào không nên chờ chút nào

Con số {{ show.full }} không phụ thuộc vào số đồng xu lúc đầu. Vậy một hũ có sẵn {{ show.full }} đồng xu lúc đầu, hoặc nhiều hơn, đã ở vào thời điểm mà việc chờ lấy đi nhiều hơn đem lại. Giá trị của nó chỉ giảm, và thời điểm tốt nhất của nó là lúc đầu.

![Xanh dương: giá trị của hũ của bạn. Xanh mòng két: số đồng xu trong hũ, cho đến khi có {{ show.full }}. Tại thời điểm đó, đường xanh dương cao nhất. Tím: giá trị của một hũ bắt đầu với {{ show.full }} đồng xu.](figure:two_pots)

## Đừng quên lúc đầu

Lỗi hay gặp là trả lời $t = {{ n }}$. Đó là thời điểm tốt nhất với một hũ rỗng lúc đầu. Hũ của bạn đã có sẵn {{ c }} đồng xu, nên nó có đủ {{ show.full }} đồng xu sớm hơn.

## Tiếp theo

Tại thời điểm tốt nhất, đi thêm một bước đem lại bao nhiêu thì lấy đi bấy nhiêu, và độ dốc (slope) bằng 0. Nhưng ở thời điểm tệ nhất cũng có thể gặp độ dốc 0, và thời điểm tốt nhất có thể là lúc bắt đầu hoặc lúc kết thúc. Vì vậy hãy nhìn các dấu, và so sánh.

Bài nên luyện tiếp là *How Far a Line Holds*. Bài đó đặt một đường thẳng, rồi một parabol, vào chỗ của một đường cong, và hỏi bạn tin chúng được đến đâu.
