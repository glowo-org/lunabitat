## Từ lần trúng đến chiếc máy

Có hai khả năng: máy A là máy tốt hơn, hoặc là máy kém hơn. Trước lần kéo, hai khả năng này bằng nhau, nên mỗi đường đi bắt đầu với 0.5. Bạn đã thấy một lần trúng, nên chỉ còn lại hai đường đi dẫn tới trúng:

$$
P(\text{A tốt hơn} \mid \text{A đã trúng}) = \frac{0.5 \cdot {{ one.a }}}{0.5 \cdot {{ one.a }} + 0.5 \cdot {{ one.b }}} = \frac{ {{- one.x -}} }{ {{- one.paid -}} } = {{ one.good }} {{ one.good_value }}
$$

Đây là quy tắc Bayes (Bayes' rule): đường đi mà bạn hỏi tới, chia cho tổng mọi đường đi dẫn tới điều bạn đã thấy.

## Từ chiếc máy đến lần kéo tiếp theo

![Hai lần kéo ở máy A. Chiều rộng: mỗi khả năng lớn đến đâu. Phần tô màu: lần kéo trúng. Hai diện tích tô màu của lần kéo đầu, tăng lên cho đủ tổng bằng 1, chính là các chiều rộng của lần kéo sau.](figure:two_pulls)

Với lần kéo tiếp theo, lại có hai đường đi, vì bạn vẫn chưa biết đây là máy nào. Nhưng chúng không còn bắt đầu với 0.5 mỗi đường nữa. Chúng bắt đầu từ những gì lần kéo đầu để lại cho bạn, ${{ one.good }}$ và ${{ one.rest }}$:

$$
P(\text{A lại trúng} \mid \text{A đã trúng}) = {{ one.good }} \cdot {{ one.a }} + {{ one.rest }} \cdot {{ one.b }} = {{ one.again }} {{ one.again_value }}
$$

Trước lần kéo đầu tiên, xác suất trúng là {{ one.paid }}. Bây giờ nó cao hơn. Lần trúng không làm chiếc máy thay đổi. Nó làm thay đổi điều bạn biết về chiếc máy.

Lỗi hay gặp là trả lời {{ one.a }}, như thể lần trúng đã chứng minh rằng đây là máy tốt hơn. Máy kém hơn cũng có lúc trúng, nên đường đi của nó cũng phải có trong tổng.

## Tiếp theo

Sau một lần kéo, bạn vẫn còn nghi ngờ. Vì vậy bạn bỏ thêm xu vào máy.
