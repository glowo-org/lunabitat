## Vế phải quyết định

Khử cột thứ nhất cần các hệ số nhân (multiplier) ${{ show.l21 }}$ và ${{ show.l31 }}$, khử cột thứ hai cần ${{ show.l32 }}$. Hệ trở thành

$$
\begin{aligned} {{ show.rows[0] }} &= {{ dis[0] }} \\ {{ show.rows[1] }} &= {{ show.f2 }} \\ 0 &= k - {{ show.k }} \end{aligned}
$$

Hàng cuối đã mất cả ba ẩn: $S$ có hạng 2. Vậy dù chọn $u$, $v$ và $h$ thế nào, bạn cũng không làm cho hàng đó đúng được. Chỉ $k = {{ show.k }}$ làm được. Với mọi $k$ khác, ba phương trình mâu thuẫn nhau và hệ **không có nghiệm**.

Các điểm ảnh của bạn cho thấy vì sao. Chúng nằm trên một đường thẳng của ảnh, và điểm thứ ba bằng điểm thứ nhất cộng ${{ show.t }}$ lần bước đi từ điểm thứ nhất tới điểm thứ hai. Dọc theo một đường thẳng của ảnh, độ lệch của một mặt phẳng thay đổi đều, nên

$$
k = {{ show.t_work }} = {{ show.k }}
$$

![Độ lệch dọc theo đường thẳng chứa các điểm ảnh của bạn, theo $x$. Hai mẫu đầu xác định một đường thẳng, và độ lệch thứ ba phải nằm trên đường đó.](figure:disparity_line)

Với $k$ này, hàng cuối là $0 = 0$, và còn lại hai phương trình cho ba ẩn. $h$ không có phần tử trụ nên nó tự do: chọn $h$, rồi hai hàng cho ra $v$ và sau đó $u$. Với $h = {{ h0 }}$, ta có

$$
q = {{ show.plane | tex }} \qquad d = {{ show.plane_formula }}
$$

Một ma trận vuông có hạng nhỏ hơn số hàng của nó, như $S$, gọi là ma trận **suy biến (singular)**; định thức của nó bằng 0. Điều đó không có nghĩa là "không có nghiệm". Nó có nghĩa là vế phải quyết định: không có nghiệm, hoặc có nhiều hơn một nghiệm.

Lỗi hay gặp là bỏ quên vế phải. Hệ số nhân ${{ show.l32 }}$ nhân với thành phần thứ hai mà bước đầu để lại, ${{ show.f2 }}$. Nếu dùng số ${{ dis[1] }}$ ban đầu, bạn sẽ được $k = {{ show.k_stale }}$.

## Tiếp theo

Một giá trị của $h$ cho một mặt phẳng. Checkpoint tiếp theo mô tả tất cả các mặt phẳng đó cùng lúc, rồi tìm xem cần thêm gì để chỉ còn lại một.
