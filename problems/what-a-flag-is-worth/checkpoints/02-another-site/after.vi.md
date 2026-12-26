## Vẫn bộ lọc đó, nhưng cờ đáng tin hơn

![Các ảnh được đăng lên hai trang, ở mỗi trang ảnh do AI tạo nằm bên trái. Các phần tô màu là những ảnh có cờ.](figure:two_sites)

Hãy so sánh hai hình. Các phần tô màu ở hai hình có cùng chiều cao, vì bộ lọc (filter) vẫn là một. Chỉ chiều rộng là khác. Trên trang thứ hai, ảnh do AI tạo chiếm nhiều chỗ hơn, nên phần lớn các cờ (flag) nằm ở chúng.

Diện tích của mỗi phần là một tích dọc theo một đường đi. Có hai đường đi kết thúc ở một cái cờ, một đường từ ảnh do AI tạo và một đường từ ảnh thật:

$$
P(\text{AI tạo} \mid \text{có cờ}) = \frac{ {{- two.s }} \cdot {{ two.hit -}} }{ {{- two.s }} \cdot {{ two.hit }} + {{ two.not_s }} \cdot {{ two.false -}} } = \frac{ {{- two.right -}} }{ {{- two.flagged -}} } = {{ two.worth }} {{ two.worth_is }}
$$

Trên trang thứ nhất, con số này là {{ one.worth_about }}. Cách đi ngược từ một dấu hiệu (sign) về nguyên nhân (cause) của nó như vậy gọi là **quy tắc Bayes (Bayes' rule)**. Tử số là đường đi từ nguyên nhân mà bạn hỏi tới dấu hiệu. Mẫu số là tất cả các đường đi tới dấu hiệu này, cộng lại:

$$
P(\text{nguyên nhân} \mid \text{dấu hiệu}) = \frac{P(\text{nguyên nhân}) \cdot P(\text{dấu hiệu} \mid \text{nguyên nhân})}{\text{tổng mọi đường đi tới dấu hiệu}}
$$

Đây vẫn là quy tắc của xác suất có điều kiện (conditional probability): tử số là $P(\text{nguyên nhân và dấu hiệu})$, mẫu số là $P(\text{dấu hiệu})$.

"Không có cờ" cũng là một dấu hiệu, và quy tắc vẫn thế:

$$
P(\text{AI tạo} \mid \text{không có cờ}) = \frac{ {{- two.s }} \cdot {{ two.miss -}} }{ {{- two.s }} \cdot {{ two.miss }} + {{ two.not_s }} \cdot {{ two.pass -}} } = \frac{ {{- two.missed -}} }{ {{- two.unflagged -}} } = {{ two.quiet }}
$$

Vậy nếu trang web ghi "ảnh thật" dưới 1 000 ảnh không có cờ, thì khoảng {{ two.notes }} dòng ghi như thế là sai:

$$
1000 \cdot {{ two.quiet }} {{ two.quiet_is }}
$$

## Hai tỉ lệ thì chưa đủ

Lỗi hay gặp là chỉ so hai tỉ lệ của bộ lọc với nhau: ${{ two.hit }} / ({{ two.hit }} + {{ two.false }}) {{ two.half_is }}$. Cách này chỉ đúng ở nơi mà một nửa số ảnh do AI tạo. Các tập kiểm tra (test set) cho những bộ lọc như vậy thường được làm đúng như thế, mỗi loại một nửa. Vì vậy, khi có người nói với bạn rằng cờ của một bộ lọc đúng bao nhiêu phần trăm, hãy hỏi ở nơi họ đếm, ảnh do AI tạo phổ biến đến đâu.

## Tiếp theo

Hãy quay lại trang thứ nhất, nơi ảnh do AI tạo rất hiếm. Một bộ lọc phải tốt đến mức nào thì bạn mới tin được cờ của nó ở đó?
