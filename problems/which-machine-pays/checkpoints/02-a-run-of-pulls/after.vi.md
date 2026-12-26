## Lần kéo nào cũng được tính, kể cả lần không trúng

Giả sử máy A là máy tốt hơn. Khi đó, khả năng có được đúng chuỗi lần kéo của bạn, với các lần trúng và không trúng theo đúng thứ tự này, là bao nhiêu? Các lần kéo không ảnh hưởng đến nhau, nên bạn nhân dọc theo đường đi. Làm tương tự cho trường hợp nó là máy kém hơn:

$$
\begin{aligned} \text{tốt hơn:} \quad & {{ two.path_a }} = {{ two.x }} \\ \text{kém hơn:} \quad & {{ two.path_b }} = {{ two.y }} \end{aligned}
$$

Trước lần kéo đầu tiên, hai khả năng bằng nhau. Vì vậy cả hai đường đi lại bắt đầu với 0.5, và số này được giản ước:

$$
P(\text{A tốt hơn} \mid \text{chuỗi của bạn}) = \frac{ {{- two.x -}} }{ {{- two.x }} + {{ two.y -}} } = {{ two.good }} {{ two.good_value }}
$$

![Mỗi khả năng lớn đến đâu, lúc đầu và sau mỗi lần kéo. Cam: máy A là máy tốt hơn, với xác suất ghi ở trên. Bên dưới: lần kéo, và xác suất của kết quả đó với máy tốt hơn và với máy kém hơn.](figure:pull_by_pull)

Bạn cũng có thể đi từng lần kéo một. Nhân hai phần với hai con số dưới đồng xu, rồi tăng chúng lên cho tổng lại bằng 1. Lần kéo tiếp theo bắt đầu từ đó, và cuối cùng bạn được cùng một con số. Mỗi lần trúng làm tăng khả năng máy A là máy tốt hơn, và mỗi lần không trúng làm giảm khả năng đó.

Lỗi hay gặp là chỉ tính các lần trúng: ${{ two.wins_a }} / ({{ two.wins_a }} + {{ two.wins_b }}) {{ two.only_wins_value }}$. Nhưng một lần không trúng cũng là một dấu hiệu. Máy tốt hơn không trúng với xác suất {{ two.not_a }}, máy kém hơn không trúng với xác suất {{ two.not_b }}.

## Tiếp theo

Bạn còn một đồng xu. Nên bỏ nó vào máy nào?
