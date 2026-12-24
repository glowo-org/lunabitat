## Khoảng cách tính cả độ dài

Theo khoảng cách, ứng viên gần nhất là $c_{{ show.by_distance }}$. Theo cosin, đó là $c_{{ show.by_cosine }}$. Ứng viên bị giấu là $c_3 = ({{ c3 | join(", ") }})$.

![Ba cặp của bạn, mỗi cặp vẽ trong mặt phẳng chứa hai mũi tên của nó, tất cả cùng một tỉ lệ. Khoảng cách được viết cạnh đoạn nét đứt; cung tròn đánh dấu góc.](figure:three_planes)

Phép khai triển bạn đã làm cho $c_3$ đúng với mọi ứng viên $c$, và nó cho thấy vì sao hai thước chọn khác nhau:

$$
\lVert q - c \rVert^2 = \lVert q \rVert^2 + \lVert c \rVert^2 - 2\, q \cdot c = \lVert q \rVert^2 + \lVert c \rVert^2 - 2\, \lVert q \rVert \, \lVert c \rVert \cos\theta
$$

Góc chỉ có mặt ở số hạng cuối. Mọi thứ còn lại là độ dài. Với hai ứng viên thắng cuộc của bạn:

$$
\lVert q - c_{{ show.by_distance }} \rVert^2 = {{ show.q_norm2 }} + {{ show.norm2[show.by_distance - 1] }} - 2 \cdot {{ show.dot[show.by_distance - 1] }} = {{ show.dist2[show.by_distance - 1] }}
$$

$$
\lVert q - c_{{ show.by_cosine }} \rVert^2 = {{ show.q_norm2 }} + {{ show.norm2[show.by_cosine - 1] }} - 2 \cdot {{ show.dot[show.by_cosine - 1] }} = {{ show.dist2[show.by_cosine - 1] }}
$$

$c_{{ show.by_cosine }}$ tạo với $q$ góc nhỏ hơn. Nếu mọi vectơ dài bằng nhau, nó cũng sẽ gần hơn theo khoảng cách: nó thua chỉ vì độ dài.

Một lỗi hay gặp là xếp hạng chỉ bằng tích vô hướng. Tích này bằng $\lVert q \rVert \, \lVert c \rVert \cos\theta$, nên một ứng viên dài có thể thắng dù góc của nó rộng hơn. Ở đây, cách đó sẽ chọn $c_{{ show.by_dot }}$.

## Bỏ độ dài đi

Hãy đưa mọi vectơ về độ dài 1: $\hat{q} = q / \lVert q \rVert$ và $\hat{c} = c / \lVert c \rVert$. Cả hai độ dài trong công thức trở thành 1:

$$
\lVert \hat{q} - \hat{c} \rVert^2 = 2 - 2 \cos\theta
$$

Giờ cosin lớn nhất cho khoảng cách nhỏ nhất, và cả hai thước đều chọn $c_{{ show.by_cosine }}$.

![Vẫn ba cặp đó, sau khi đưa về độ dài 1. Con số là khoảng cách mới.](figure:unit_planes)

SIFT làm đúng như vậy. Khi ảnh có độ tương phản cao hơn, mọi phần tử của bộ mô tả thô lớn lên cùng một số lần: độ dài đổi, hướng thì không. Vì thế SIFT đưa mỗi bộ mô tả về độ dài 1, và khi đó so khớp theo khoảng cách cũng chính là so khớp theo góc.

Trước khi tìm bộ mô tả gần nhất, hãy tự hỏi có nên tính đến độ dài hay không.
