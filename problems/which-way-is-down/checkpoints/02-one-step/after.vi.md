## Đường mức càng sít, bước càng dài

Từ một đường mức (level line) sang đường kế tiếp, mất mát (loss) luôn thay đổi {{ gap }}. Ở chỗ hai đường nằm gần nhau, thay đổi đó diễn ra trên một quãng ngắn, và mất mát dốc. Vậy hãy đo khoảng cách giữa hai đường mức ở hai bên điểm của bạn, theo hướng cắt thẳng qua chúng. Rồi chia:

$$
\begin{array}{c|ccc} & \text{khoảng cách} & \text{độ dốc} = {{ gap }} \div \text{khoảng cách} & \text{bước} = {{ show.rate }} \cdot \text{độ dốc} \\[0.2em] \hline \rule{0pt}{1.1em} {{ show.table }} \end{array}
$$

![Xám: khoảng cách giữa hai đường mức ở hai bên mỗi điểm. Xanh dương: các bước.](figure:three_steps)

Độ dốc (slope) này là độ dài của gradient. Vậy mỗi bước cắt thẳng qua các đường mức, như ở checkpoint 1, và độ dài của nó nằm ở cột cuối.

Hãy so sánh {{ show.steepest }} và {{ show.flattest }}. {{ show.flattest }} ở xa điểm thấp nhất hơn, vậy mà bước của nó lại ngắn hơn. Một bước không biết còn bao xa mới tới điểm thấp nhất. Nó chỉ biết mất mát dốc đến đâu tại chỗ nó bắt đầu.

## Tốc độ học không phải là độ dài

Lỗi hay gặp là cho cả ba bước dài bằng nhau, vì tốc độ học (learning rate) của chúng như nhau. Nhưng tốc độ học chỉ là một trong hai thừa số. Thừa số kia là độ dốc, và nó khác nhau ở mỗi điểm.

## Tiếp theo

Sau một bước, lượt huấn luyện đứng ở một điểm khác, và ở đó gradient cũng khác. Ba bước liên tiếp trông thế nào?
