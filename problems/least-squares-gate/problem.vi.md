Một bộ theo dõi (tracker) bám theo một điểm trong suốt một video. Nó giữ một **cửa sổ (window)** nhỏ gồm các điểm ảnh quanh điểm đó, và với mỗi khung hình mới, nó hỏi một câu: cửa sổ đã di chuyển bao xa? Bài *Lucas–Kanade Flow* trả lời câu đó bằng bình phương tối thiểu (least squares). Các bộ theo dõi trong chống rung video, ước lượng chuyển động của máy ảnh từ video (visual odometry) và thực tế tăng cường (augmented reality) ngày nay vẫn làm như vậy.

![Một cửa sổ ví dụ. Trái: ba điểm ảnh của nó. Mỗi điểm ảnh được tô sáng dần theo hướng độ sáng của nó tăng, và mũi tên là gradient của nó. Phải: mặt phẳng luồng. Mỗi điểm ảnh chấp nhận các luồng nằm trên đường thẳng của riêng nó, từ 1 đến 3, và không điểm nào nằm trên cả ba đường.](figure:overview)

Bài này là **bài kiểm tra cuối khối** (gate) của khối *Least squares*, khối thứ năm của lộ trình đại số tuyến tính. Các bài luyện tập của khối có nhiệm vụ dạy. Bài kiểm tra thì không dạy, nó chỉ kiểm tra. Kết quả của nó cho bạn và cho lộ trình (roadmap) biết bạn đã nắm khối này đủ vững hay chưa. Nếu bạn đã biết hệ phương trình chuẩn (normal equations), ma trận chiếu (projection matrix), phép khớp đi qua $Q$ và $R$, và bình phương tối thiểu có trọng số (weighted) và có hãm (damped), hãy bỏ qua phần luyện tập và vào thẳng đây.

Mỗi lượt làm bài cho bạn một cửa sổ ba điểm ảnh, rồi hỏi bạn về nó những câu cần đến điều mà khối này dạy. Không có lời giải thích nào trên đường đi. Mỗi câu hỏi nói rõ nó hỏi gì và câu trả lời theo những quy ước nào, và bạn gõ các con số, vectơ và ma trận vào một biểu mẫu. Mỗi lượt làm bài nhận một cửa sổ khác.

Khi câu trả lời của bạn cho một câu hỏi không đạt, câu hỏi đó nêu tên kỹ năng cần luyện. Hãy làm bài luyện tập cho kỹ năng đó, rồi quay lại lấy một cửa sổ mới.

## Một điểm ảnh nói gì

Chuyển động của cửa sổ giữa hai khung hình là **luồng (flow)** $f = (u, v)$ của nó, tính bằng điểm ảnh: $u$ hướng sang phải và $v$ hướng **xuống**, như trong ảnh.

Một điểm ảnh của cửa sổ có ba con số. $I_x$ cho biết tại điểm ảnh đó, độ sáng tăng nhanh đến đâu khi đi sang phải, còn $I_y$ cho biết nó tăng nhanh đến đâu khi đi xuống. Hai số này hợp thành **gradient** $(I_x, I_y)$ của điểm ảnh. $I_t$ cho biết ở khung hình mới điểm ảnh sáng hơn bao nhiêu so với khung hình trước. Khi cửa sổ di chuyển một đoạn $(u, v)$, ba con số đó liên hệ với nhau bằng một phương trình:

$$
I_x\,u + I_y\,v = -I_t
$$

Đừng quên dấu trừ. Đây là một phương trình cho hai ẩn. Trong mặt phẳng của mọi luồng, nó là một đường thẳng, và mọi luồng trên đường thẳng đó đều giải thích điểm ảnh này tốt như nhau.

Ba điểm ảnh của một cửa sổ cho ba phương trình, viết thành $A\,f \approx b$. Hàng $i$ của $A$ là gradient của điểm ảnh $i$, và $b_i$ là $-I_t$ của điểm ảnh $i$. Mọi $I_t$ đều có nhiễu, nên không luồng nào thoả cả ba phương trình.

Bộ theo dõi này chỉ đo các gradient một lần, ở khung hình mà điểm được chọn, rồi giữ chúng. Vì vậy $A$ giống nhau ở mọi khung hình của một lượt làm bài. Chỉ các $I_t$, và cùng với chúng là $b$, đổi mới ở mỗi khung hình.

Còn ba quy ước nữa dùng cho cả bài. Một **phần dư (leftover)** là giá trị đo được trừ đi giá trị khớp, $e = b - A\,f$. Vectơ là cột. Hình vẽ các luồng có $u$ hướng sang phải và $v$ hướng xuống, nên một mũi tên từ gốc toạ độ của hình chỉ theo hướng cửa sổ di chuyển.

Giấy và bút chì là đủ. Mọi đáp án là số nguyên hoặc phân số. Phân số thì gõ đúng như nó, ví dụ `-12/11`. Một ô cũng nhận một tổng, chẳng hạn `(2/11)^2 + (6/11)^2`.
