Một bộ theo dõi (tracker) bám theo một điểm trong video. Nó giữ một **cửa sổ (window)** nhỏ gồm các điểm ảnh quanh điểm đó, và với mỗi khung hình mới, nó hỏi: cửa sổ đã dời đi bao xa? *One Window, Checked* đã trả lời bằng bình phương tối thiểu (least squares). Nhưng không phải câu trả lời nào cũng đáng tin như nhau. Ở một góc (corner), các điểm ảnh thấy được chuyển động theo mọi hướng. Trên một cạnh (edge) thẳng, chúng chỉ thấy chuyển động cắt ngang cạnh, còn những gì bộ theo dõi nói về chuyển động dọc theo cạnh thì chủ yếu là nhiễu (noise).

![Hai cửa sổ, mỗi cửa sổ có ba điểm ảnh. Mỗi điểm ảnh được tô sáng dần theo hướng độ sáng tăng, và mũi tên là gradient của nó.](figure:overview)

Vì vậy bộ theo dõi phải biết cửa sổ của nó thấy được gì và không thấy được gì. Nó xếp gradient của các điểm ảnh vào một ma trận. Nhìn vào các con số của ma trận này thì chưa biết được cửa sổ thấy gì. Phân tích trị kỳ dị (singular value decomposition) của nó thì cho biết điều đó.

Đây là **bài kiểm tra cuối khối** (gate) của khối *The singular value decomposition*, khối thứ bảy của lộ trình đại số tuyến tính. Mục tiêu của bài là cho biết bạn đã tự phân tích được một ma trận như vậy, và tự làm việc được với các phần của nó, mà không cần trợ giúp hay chưa. Vì thế các câu hỏi không kèm lời giải thích nào. Nếu đã biết phân tích trị kỳ dị rồi, bạn có thể bỏ qua các bài luyện tập của khối và bắt đầu ngay từ đây.

Mỗi lượt làm bài cho bạn hai cửa sổ, mỗi cửa sổ có ba điểm ảnh, và lượt sau bạn nhận những cửa sổ khác. Khi câu trả lời của bạn cho một câu hỏi không đạt, câu hỏi đó sẽ nêu tên kỹ năng cần luyện thêm. Hãy làm bài luyện tập của kỹ năng đó, rồi quay lại với những cửa sổ mới.

## Cửa sổ đọc được gì

Chuyển động của cửa sổ giữa hai khung hình là **luồng (flow)** $f = (u, v)$ của nó, tính bằng điểm ảnh: $u$ hướng sang phải và $v$ hướng **xuống**, như trong ảnh. **Luồng đơn vị (unit flow)** là luồng có độ dài 1.

Mỗi điểm ảnh có một **gradient** $(I_x, I_y)$: độ sáng của nó tăng nhanh đến đâu theo chiều sang phải, và nhanh đến đâu theo chiều đi xuống. Khi cửa sổ dời đi theo luồng $f$, điểm ảnh **đọc (read)** được số $I_x\,u + I_y\,v$. Số này cho biết điểm ảnh tối đi bao nhiêu, tức là $-I_t$ của *One Window, Checked*.

Đặt gradient của điểm ảnh $i$ vào hàng $i$ của một ma trận $A$. Khi đó các số đọc (reading) ứng với luồng $f$ là vectơ $A\,f$. Các số đọc $b$ của một khung hình thật có nhiễu, nên $A\,f \approx b$, và không luồng nào khớp chính xác.

Vectơ là cột, và $\lVert x \rVert$ là độ dài của $x$. Bạn chỉ cần giấy và bút chì. Biểu mẫu nhận phân số, căn bậc hai và các biểu thức khác: `11/17`, `sqrt(19)`, `3/sqrt(19)`.
