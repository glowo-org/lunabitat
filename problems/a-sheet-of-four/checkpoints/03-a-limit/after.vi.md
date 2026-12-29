## Mỗi số ảnh, nhân với xác suất của nó

Chỉ có {{ limit }} trường hợp: {% if limit == 3 %}1, 2 hoặc 3{% else %}1, 2, 3 hoặc 4{% endif %} ảnh. Tiệm tạo ảnh thứ {{ limit }} mỗi khi {% if limit == 3 %}hai{% else %}ba{% endif %} ảnh trước nó đều hỏng, rồi dừng lại, dù ảnh này đạt hay hỏng:

$$
\begin{array}{r|{% if limit == 3 %}ccc{% else %}cccc{% endif %}} \text{số ảnh} & {% if limit == 3 %}1 & 2 & 3{% else %}1 & 2 & 3 & 4{% endif %} \\ \hline \rule{0pt}{1.2em} \text{xác suất} & {{ show.products | join(' & ') }} \end{array}
$$

Trong rất nhiều khách, tỉ lệ khách có một ảnh là {{ show.chances[0] }}, tỉ lệ khách có hai ảnh là {{ show.chances[1] }}, và cứ thế tiếp tục. Hãy nhân mỗi số ảnh với tỉ lệ khách có chừng ấy ảnh, rồi cộng lại. Đây là một **trung bình có trọng số (weighted average)**: số nào xuất hiện thường xuyên hơn thì được tính nhiều hơn. Ở đây, các trọng số là các xác suất:

$$
{{ show.sum }} = {{ show.average }}
$$

Trung bình này gọi là **kỳ vọng (expectation)**, tiếng Anh còn gọi là expected value. Với một số $N$ do ngẫu nhiên quyết định, kỳ vọng là

$$
E[N] = \sum_n n \cdot P(N = n)
$$

Bạn có thể kiểm tra mà không cần công thức nào. Hãy để một đoạn mã phục vụ 100 000 khách:

```python
import random

def pictures():
    for n in range(1, {{ limit + 1 }}):
        if random.random() < {{ show.c }}:  # picture n is good
            return n
    return {{ limit }}

print(sum(pictures() for _ in range(100_000)) / 100_000)
```

Nó in ra một số chỉ cách đáp án của bạn chưa tới 0.02.

Lỗi hay gặp là cho trường hợp {{ limit }} ảnh xác suất {{ show.last_good }}, như thể ảnh cuối cùng phải đạt. Khi đó các xác suất cộng lại là {{ show.without_sum }} chứ không phải 1. Thiếu mất một số khách: những khách có cả {{ limit }} ảnh đều hỏng. Tiệm cũng đã tạo những ảnh đó.

<!-- page -->

## Nếu không có giới hạn thì sao?

Hãy tăng dần giới hạn. Với giới hạn 5, trung bình là {{ show.at[0] }}, với giới hạn 10 là {{ show.at[1] }}, và với giới hạn 20 là {{ show.at[2] }}, đều đã làm tròn:

![Trung bình ứng với mọi giới hạn từ 1 đến 20. Giới hạn của bạn là điểm đậm.](figure:growing_limit)

Các điểm tiến dần về một con số, và đó là một con số đơn giản: ${{ '1/' ~ show.c }} {{ show.wait }}$. Vì sao lại là số này?

Khi không có giới hạn, hãy để tiệm phục vụ hết khách này đến khách khác, và xếp tất cả các ảnh thành một hàng dài. Khách nào cũng kết thúc bằng một ảnh đạt, nên hãy cắt hàng này sau mỗi ảnh đạt:

![{{ of }} ảnh trong hàng, trong đó có {{ good }} ảnh đạt. Mỗi đoạn là của một khách.](figure:cut_row)

Bây giờ hãy hình dung một hàng rất dài. Cứ {{ of }} ảnh thì có {{ good }} ảnh đạt, và mỗi ảnh đạt kết thúc một đoạn. Vậy cứ {{ of }} ảnh thì có {{ good }} đoạn. Trung bình mỗi đoạn có {{ of }}/{{ good }} ảnh, tức là $1/{{ show.c }}$.

Điều này đúng với mọi lần thử độc lập (independent) và có cùng xác suất thành công $p$: **trung bình phải thử $1/p$ lần mới có lần thành công đầu tiên.**

## Tiếp theo

Đến giờ, tiệm vẫn mua riêng được từng ảnh. Khi không mua riêng được nữa, tiệm phải trả bao nhiêu?
