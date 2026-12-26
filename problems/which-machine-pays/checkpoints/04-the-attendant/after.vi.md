## Cùng thấy một điều, hai đáp án

Điều bạn đã thấy là: người trông máy mở máy 3, và nó trống. Với mỗi khả năng, hãy hỏi điều đó có xác suất bao nhiêu:

$$
\begin{array}{l|ccc} \text{giải thưởng ở trong} & \text{máy 1} & \text{máy 2} & \text{máy 3} \\ \hline \text{người biết} & 0.5 & 1 & 0 \\ \text{người không biết} & 0.5 & 0.5 & 0 \end{array}
$$

Cột cuối cùng là 0 với cả hai người: nếu giải thưởng ở trong máy 3 thì máy 3 đã không trống. Chỉ một con số khác nhau. Nếu giải thưởng ở trong máy 2, người biết không có lựa chọn nào khác: phải mở máy 3. Còn người không biết thì tung đồng xu.

![Tất cả các buổi tối. Trên mỗi cột: giải thưởng ở đâu. Trong cột: máy được mở. Phần tô màu: máy được mở là máy 3, và nó trống.](figure:both_attendants)

$$
\begin{aligned} \text{người biết:} \quad & \frac{ {{- three.first }} \cdot 0.5}{ {{- three.first }} \cdot 0.5 + {{ three.second }} \cdot 1} = {{ three.knows }} {{ three.knows_value }} \\[10pt] \text{người không biết:} \quad & \frac{ {{- three.first }} \cdot 0.5}{ {{- three.first }} \cdot 0.5 + {{ three.second }} \cdot 0.5} = {{ three.blind }} {{ three.blind_value }} \end{aligned}
$$

{% if mode == "down" -%}
Trước khi có người mở máy 3, xác suất là {{ three.first }}. Người biết đã làm nó giảm, còn người không biết đã làm nó tăng. Vậy mà cả hai cho bạn thấy cùng một điều.
{%- else -%}
Trước khi có người mở máy 3, xác suất là {{ three.first }}. Cả hai người đều làm nó tăng, người không biết làm nó tăng nhiều hơn. Vậy mà cả hai cho bạn thấy cùng một điều.
{%- endif %}

## Ai đã chọn những gì bạn thấy?

Vì vậy, với bất cứ điều gì bạn thấy, hãy hỏi hai câu. Với mỗi khả năng, điều đó có xác suất bao nhiêu? Và ai đã chọn cho bạn thấy nó?

Lỗi hay gặp là quên câu hỏi thứ hai và trả lời ${{ three.blind }}$ cả hai lần: gạch bỏ máy 3, rồi tăng hai máy còn lại lên. Cách đó đúng với người trông máy không biết: lựa chọn của người này không liên quan gì đến giải thưởng.

Với người trông máy biết giải thưởng ở đâu, đây chính là câu đố cũ về ba cánh cửa, bài toán Monty Hall. Ở đó cả ba cửa có khả năng như nhau, và xác suất của cánh cửa bạn đã chọn vẫn là 1/3. Ở đây nó thay đổi, vì máy 2 và máy 3 không có khả năng như nhau.

Tác giả của một mô hình tạo ảnh cũng chọn những bức ảnh mà bạn được thấy. Khi viết "uncurated" (không tuyển chọn) bên dưới, họ cho bạn biết quy tắc của mình: không ai chọn ra những ảnh đẹp nhất.

## Máy tính cũng cho kết quả đó

```python
import random

def first_has_it(knows):
    kept = []
    for _ in range(100_000):
        prize = random.choices([1, 2, 3], [{{ prize | join(", ") }}])[0]
        opened = random.choice([m for m in (2, 3) if not (knows and m == prize)])
        if opened == 3 and prize != 3:  # this evening fits what you saw
            kept.append(prize == 1)
    return sum(kept) / len(kept)

print(first_has_it(True), first_has_it(False))
```

Chương trình in ra hai số gần với {{ three.knows_dec }} và {{ three.blind_dec }}. Hai người trông máy chỉ khác nhau ở một điều kiện, `not (knows and m == prize)`.

## Tiếp theo

Các lần kéo ở một máy không ảnh hưởng đến nhau, vậy mà một lần trúng vẫn làm cho lần kéo sau dễ trúng hơn. Vậy khi nào bạn được nhân hai xác suất với nhau, và khi nào thì không? Luyện tiếp điều này trong *When Both Cameras Miss*.
