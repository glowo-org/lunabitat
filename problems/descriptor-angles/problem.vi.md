So khớp trong thị giác máy tính hiếm khi so sánh trực tiếp các điểm ảnh. Trước hết, mỗi thứ cần so khớp (một mảng ảnh quanh một điểm đặc trưng, một khuôn mặt, cả một bức ảnh) được biến thành một **bộ mô tả (descriptor)**: một danh sách các con số, 128 số với SIFT, 512 số với một embedding khuôn mặt hay CLIP thông thường. Bộ mô tả được xây dựng sao cho những thứ trông giống nhau có danh sách số giống nhau. Khi đó, tìm một cặp khớp nghĩa là: trong tất cả các bộ mô tả bạn đã lưu, cái nào *gần nhất* với cái này?

Một bộ mô tả là một vectơ, nên bạn có thể vẽ nó thành một mũi tên. Hãy nhìn một truy vấn (query) $q$ và hai bộ mô tả đã lưu $a$ và $b$ trong mặt phẳng:

![Cùng ba mũi tên, vẽ hai lần. Trái: đầu mũi tên $a$ gần đầu mũi tên $q$ hơn. Phải: $b$ chỉ gần như đúng hướng của $q$, nên góc của nó với $q$ nhỏ hơn.](figure:two_rulers)

Cái nào gần $q$ hơn? Điều đó tuỳ vào cây thước bạn dùng. Có hai cây thước được dùng ở khắp nơi: **khoảng cách (distance)** giữa hai đầu mũi tên, và **góc (angle)** giữa hai mũi tên.

Cả hai đều đến từ một phép toán, **tích vô hướng (dot product)**. Với hai vectơ có $n$ phần tử, nhân các phần tử theo từng cặp rồi cộng các tích lại:

$$
a \cdot b = a_1 b_1 + \dots + a_n b_n
$$

Từ nó, bạn có:

- **độ dài** (length, hay chuẩn, norm) của một vectơ, $\lVert a \rVert = \sqrt{a \cdot a}$;
- **khoảng cách Euclid (Euclidean distance)** giữa hai vectơ, $\lVert a - b \rVert$, tức độ dài của hiệu hai vectơ;
- **độ tương đồng cosin (cosine similarity)** của chúng,

$$
\cos\theta = \frac{a \cdot b}{\lVert a \rVert \, \lVert b \rVert}
$$

trong đó $\theta$, nằm giữa $0^\circ$ và $180^\circ$, là góc giữa hai vectơ.

Các bộ mô tả trong bài này có 3 hoặc 4 phần tử là số nguyên nhỏ, nên bút chì và giấy là đủ. Với 3 phần tử, các trang vẽ chúng thành mũi tên trong không gian. Mũi tên có 4 phần tử thì không vẽ được trên một trang giấy phẳng, nên các trang vẽ mỗi bộ mô tả thành các cột, mỗi phần tử một cột, giống cách vẽ một biểu đồ tần suất (histogram). Công thức không thay đổi, dù có 4 phần tử hay 128.

Bài này không cần viết code: bạn gõ các con số vào một biểu mẫu ngắn, và mỗi lượt làm bài nhận một bộ mô tả riêng.
