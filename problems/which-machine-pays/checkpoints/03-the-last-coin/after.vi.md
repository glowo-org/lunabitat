## Ở mỗi máy, hai đường đi dẫn tới trúng

Bạn vẫn chưa biết máy nào là máy nào. Vì vậy máy A có hai đường đi dẫn tới trúng: nó có thể là máy tốt hơn, hoặc có thể là máy kém hơn. Hai đường đi này bắt đầu từ những gì chuỗi lần kéo để lại cho bạn, ${{ two.good }}$ và ${{ two.rest }}$:

$$
P(\text{A trúng} \mid \text{chuỗi của bạn}) = {{ two.good }} \cdot {{ one.a }} + {{ two.rest }} \cdot {{ one.b }} = {{ two.tried }} {{ two.tried_value }}
$$

Máy B là máy tốt hơn đúng khi A không phải là máy tốt hơn. Vì vậy các đường đi của nó cũng bắt đầu từ hai con số đó, nhưng đổi chỗ cho nhau:

$$
P(\text{B trúng} \mid \text{chuỗi của bạn}) = {{ two.rest }} \cdot {{ one.a }} + {{ two.good }} \cdot {{ one.b }} = {{ two.other }} {{ two.other_value }}
$$

![Đồng xu cuối cùng của bạn ở mỗi máy. Chiều rộng: khả năng máy này là máy tốt hơn hay kém hơn. Phần tô màu: lần kéo trúng. Hai diện tích tô màu của một máy cộng lại là xác suất để nó trúng: ở {% if two.a_first %}máy A lớn hơn ở máy B{% else %}máy B lớn hơn ở máy A{% endif %}.](figure:last_coin)

Vậy hãy bỏ đồng xu cuối cùng vào máy {% if two.a_first %}A{% else %}B{% endif %}.

Lỗi hay gặp là trả lời {{ one.paid }} cho máy B, vì bạn chưa kéo nó lần nào. Nhưng một trong hai máy là máy tốt hơn, nên những gì bạn thấy ở A cũng cho bạn biết về B.

Trong một bài toán multi-armed bandit, tác nhân (agent) thường không biết một điều như vậy, và mỗi lần kéo chỉ cho nó biết về chính chiếc máy mà nó đã kéo. Vì vậy nó phải chọn hết lần này đến lần khác: dùng chiếc máy có vẻ tốt nhất đến giờ, hoặc thử một chiếc máy mà nó còn biết ít.

## Tiếp theo

Đến giờ, bạn tự chọn những gì mình thấy. Bây giờ người khác chọn thay bạn.
