Một bộ theo dõi (tracker) bám theo một điểm trong video. Nó giữ một **cửa sổ (window)** nhỏ gồm các điểm ảnh quanh điểm đó, và với mỗi khung hình mới, nó phải trả lời: cửa sổ đã dời đi bao xa? Các điểm ảnh không bao giờ thống nhất với nhau về một chuyển động, nên bộ theo dõi chọn chuyển động khớp tốt nhất với tất cả. *Lucas–Kanade Flow* làm theo cách này, và các bộ theo dõi trong chống rung video hay thực tế tăng cường (augmented reality) cũng vậy.

Đây là **bài kiểm tra cuối khối** (gate) của khối *Least squares*, khối thứ năm của lộ trình đại số tuyến tính. Mục tiêu của bài là cho biết bạn đã tự làm việc được với một phép khớp như thế mà không cần trợ giúp hay chưa. Vì thế các câu hỏi không kèm lời giải thích nào. Nếu đã biết bình phương tối thiểu (least squares) rồi, bạn có thể bỏ qua các bài luyện tập của khối và bắt đầu ngay từ đây.

Mỗi lượt làm bài cho bạn một cửa sổ gồm ba điểm ảnh và theo nó qua vài khung hình. Lượt sau, bạn nhận một cửa sổ khác.

Khi câu trả lời của bạn cho một câu hỏi không đạt, câu hỏi đó sẽ nêu tên kỹ năng cần luyện thêm. Hãy làm bài luyện tập của kỹ năng đó, rồi quay lại với một cửa sổ mới.

## Một điểm ảnh cho biết gì

Chuyển động của cửa sổ giữa hai khung hình là **luồng (flow)** $f = (u, v)$ của nó, tính bằng điểm ảnh: $u$ hướng sang phải và $v$ hướng **xuống**, như trong ảnh.

Mỗi điểm ảnh có ba con số. $I_x$ cho biết độ sáng tại đó tăng nhanh đến đâu theo chiều sang phải, còn $I_y$ là theo chiều đi xuống. Hai số này hợp thành **gradient** $(I_x, I_y)$ của điểm ảnh. $I_t$ cho biết điểm ảnh sáng hơn bao nhiêu so với khung hình trước. Một phương trình nối ba số đó với luồng:

$$
I_x\,u + I_y\,v = -I_t
$$

Trong mặt phẳng của mọi luồng, phương trình này là một đường thẳng. Điểm ảnh chấp nhận mọi luồng nằm trên đường thẳng của nó.

![Một cửa sổ ví dụ. Trái: ba điểm ảnh của nó. Mỗi điểm ảnh được tô sáng dần theo hướng độ sáng tăng, và mũi tên là gradient của nó. Phải: đường thẳng của từng điểm ảnh trong mặt phẳng luồng. Không điểm nào nằm trên cả ba đường.](figure:overview)

Ba phương trình của một cửa sổ được viết thành $A\,f \approx b$. Hàng $i$ của $A$ là gradient của điểm ảnh $i$, và $b_i$ là $-I_t$ của điểm ảnh $i$. Các gradient chỉ được đo một lần, nên trong cả lượt làm bài, $A$ giữ nguyên ở mọi khung hình và chỉ có $b$ là mới.

**Phần dư (leftover)** là giá trị đo được trừ đi giá trị khớp, $e = b - A\,f$. Vectơ là cột.

Bạn chỉ cần giấy và bút chì. Mọi đáp án là số nguyên hoặc phân số, và phải chính xác: phân số thì cứ gõ nguyên dạng, chẳng hạn `-12/11`.
