## Hai cây thước, hai người thắng

Ứng viên bị giấu là $c_3 = ({{ c3 | join(", ") }})$. {% if given == "distance" %}Nhân nó với $q$ theo từng phần tử, bạn được đúng số ${{ show.dot[2] }}$ mà bạn đã tìm ra khi chưa nhìn thấy nó.{% else %}Lấy $q$ trừ nó theo từng phần tử, độ dài của phần còn lại đúng bằng ${{ show.dist[2] }}$ mà bạn đã tìm ra khi chưa nhìn thấy nó.{% endif %} Giờ có thể đo cả ba ứng viên:

- $c_1$: khoảng cách ${{ show.dist[0] }}$, cosin ${{ show.cos[0] }}$, tích vô hướng ${{ show.dot[0] }}$
- $c_2$: khoảng cách ${{ show.dist[1] }}$, cosin ${{ show.cos[1] }}$, tích vô hướng ${{ show.dot[1] }}$
- $c_3$: khoảng cách ${{ show.dist[2] }}$, cosin ${{ show.cos[2] }}$, tích vô hướng ${{ show.dot[2] }}$

Hãy nhìn từng ứng viên cùng với $q$, trong mặt phẳng mà hai vectơ đó tạo ra:

![Cả ba cặp, vẽ cùng một tỉ lệ. Khoảng hở nét đứt là khoảng cách, được viết cạnh nó; cung tròn đánh dấu góc.](figure:three_planes)

Theo khoảng cách, ứng viên gần nhất là $c_{{ show.by_distance }}$. Theo cosin, đó là $c_{{ show.by_cosine }}$. Không cây thước nào sai: chúng đo những thứ khác nhau. Tích mà bạn đã khai triển cho $c_3$ cho thấy hai thứ đó gắn với nhau thế nào:

$$
\lVert q - c \rVert^2 = \lVert q \rVert^2 + \lVert c \rVert^2 - 2\, q \cdot c = \lVert q \rVert^2 + \lVert c \rVert^2 - 2\, \lVert q \rVert \, \lVert c \rVert \cos\theta
$$

Đây là định lý cosin (law of cosines), cho tam giác trong mỗi hình: các cạnh của nó là $q$, $c$ và khoảng hở $q - c$. Khoảng cách trộn góc với cả hai độ dài. Vì vậy một ứng viên có thể gần vì nó chỉ đúng hướng, hoặc vì độ dài của nó vừa khéo. Cosin thì chỉ là góc, không gì khác: với $c_1$ nó bằng ${{ show.cos1 }}$, tức một góc ${{ show.angle }}^\circ$, dù $c_1$ dài bao nhiêu.

Tích vô hướng trần là cây thước thứ ba, và là cây tệ nhất trong ba cây cho việc này. Nó bằng $\lVert q \rVert \, \lVert c \rVert \cos\theta$, nên nó tăng theo độ dài của $c$: một ứng viên dài với góc rộng hơn lại thắng một ứng viên ngắn chỉ gần như đúng hướng của $q$. Ở đây nó sẽ chọn $c_{{ show.by_dot }}$, chứ không phải $c_{{ show.by_cosine }}$.

## Bỏ độ dài đi

Giờ hãy đưa mọi vectơ về độ dài 1: $\hat{a} = a / \lVert a \rVert$. Cả hai độ dài trong đẳng thức trên trở thành 1, và nó rút gọn thành

$$
\lVert \hat{q} - \hat{c} \rVert^2 = 2 - 2 \cos\theta
$$

Khoảng cách giờ chỉ phụ thuộc vào cosin, và nó giảm khi cosin tăng: cosin lớn nhất cho khoảng cách nhỏ nhất.

![Vẫn ba cặp đó, mọi vectơ được đưa về độ dài 1, nằm trên đường tròn bán kính 1. Mỗi khoảng hở giờ chỉ phụ thuộc vào góc.](figure:unit_planes)

Với ba ứng viên của bạn, các khoảng cách sau khi đưa về độ dài 1 là ${{ show.unit_dist[0] }}$, ${{ show.unit_dist[1] }}$ và ${{ show.unit_dist[2] }}$, và $c_{{ show.by_cosine }}$ là gần nhất theo cả hai cây thước. Giữa các vectơ có độ dài 1, chỉ còn một cây thước.

<!-- page -->

## Thị giác máy tính dùng điều này ở đâu

**SIFT.** Một bộ mô tả SIFT đếm các hướng gradient quanh một điểm đặc trưng (keypoint): 16 biểu đồ tần suất (histogram) nhỏ, mỗi cái 8 hướng, tổng cộng 128 con số. Hãy nhìn xem một thay đổi độ tương phản (contrast) làm gì với một biểu đồ trong số đó:

![Trái: một biểu đồ tần suất gồm 8 hướng. Giữa: biểu đồ của cùng mảng ảnh đó với độ tương phản gấp đôi, mỗi cột cao gấp đôi. Phải: một trong hai biểu đồ, đưa về độ dài 1 (vẽ to hơn): cả hai cho ra cùng các cột.](figure:contrast)

Khi bạn tăng độ tương phản của bức ảnh, mọi gradient trong mảng ảnh lớn lên cùng một hệ số. Vì vậy mọi cột của biểu đồ cũng lớn lên đúng hệ số đó: bộ mô tả dài ra, còn hướng của nó giữ nguyên. Đó là lý do SIFT đưa mỗi bộ mô tả về độ dài 1 trước khi lưu. Sau đó các bộ so khớp so sánh bộ mô tả SIFT bằng khoảng cách Euclid, và theo đẳng thức ở trên, như vậy chính là so khớp theo góc.

**Embedding.** Một mạng nhận diện khuôn mặt hay CLIP biến một bức ảnh thành một vectơ vài trăm con số (embedding). Mạng được huấn luyện sao cho hướng của vectơ cho biết ai hoặc cái gì có trong ảnh. FaceNet đưa embedding của nó về độ dài 1 rồi so sánh bằng khoảng cách; ArcFace và CLIP so sánh bằng cosin. Trên các vectơ có độ dài 1, hai cách cho cùng một thứ hạng.

**Tìm kiếm.** Một chỉ mục tìm láng giềng gần nhất (nearest-neighbour index) xây cho khoảng cách Euclid cũng làm được tìm kiếm theo cosin, một khi các vectơ đã được đưa về độ dài 1. Và khi nó báo một khoảng cách $d$ giữa hai vectơ có độ dài 1, cosin của chúng là $1 - d^2 / 2$: chính đẳng thức bạn đã dùng cho $c_3$, với cả hai độ dài bằng 1.

**Khớp mẫu (template matching).** Tương quan chéo chuẩn hoá (normalised cross-correlation) của `ncc-matching` lại chính là cosin này. Trừ giá trị trung bình khỏi cửa sổ và khỏi mẫu, đọc mỗi thứ như một vectơ dài, và điểm số là cosin của góc giữa hai vectơ đó. Co giãn một vectơ không đổi hướng của nó, nên thay đổi độ tương phản không làm đổi điểm số. Trừ giá trị trung bình cũng làm điều tương tự với một thay đổi độ sáng.
