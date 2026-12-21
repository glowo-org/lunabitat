Một bộ theo dõi (tracker) bám theo một điểm từ khung hình này sang khung hình kế tiếp của một video. Bài *Lucas–Kanade Flow* làm việc đó bằng một cửa sổ nhỏ quanh điểm. Mỗi điểm ảnh của cửa sổ cho một phương trình về chuyển động, và bình phương tối thiểu (least squares) tìm chuyển động khớp tốt nhất với tất cả các phương trình đó.

Cách này dùng được ở một góc (corner), nơi các điểm ảnh thấy độ sáng thay đổi theo những hướng khác nhau. Trên một cạnh (edge) thẳng thì nó thất bại.

![Một cạnh nhìn qua một cửa sổ nhỏ. Giữa hai khung hình, nó đi từ đường nét liền tới đường nét đứt. Mỗi mũi tên là một chuyển động của cạnh biến hình ảnh thứ nhất thành hình ảnh thứ hai. Mũi tên xanh lá đi vuông góc với cạnh. Nhìn qua cửa sổ, bạn không phân biệt được ba chuyển động này.](figure:aperture)

Hãy nhìn hình. Có thể cạnh đã đi thẳng theo hướng vuông góc với nó. Cũng có thể nó vừa đi theo hướng đó, vừa trượt một đoạn dài dọc theo chính nó. Bên trong cửa sổ, hai trường hợp trông như nhau. Vì vậy mọi điểm ảnh của cửa sổ đều nói cùng một điều, và một hướng của chuyển động bị bỏ ngỏ. Các phương trình không quyết định được hướng đó. Bài *Lucas–Kanade Flow* bỏ qua một cửa sổ như vậy và trả lời $(0, 0)$.

Một bộ theo dõi có thể bỏ qua những điểm như vậy. Nhưng đôi khi bạn cần biết chuyển động cả ở đó. Khi ấy bạn thay đổi bài toán bình phương tối thiểu một chút, theo hai cách.

- Bạn cho một số phương trình **được tính nhiều hơn** các phương trình khác. Một điểm ảnh ở giữa cửa sổ có nhiều khả năng chuyển động cùng điểm đang theo dõi hơn một điểm ảnh ở rìa.
- Bạn thêm vào điều bạn tin **trước khi** nhìn dữ liệu: rằng chuyển động nhỏ, hoặc rằng nó gần với chuyển động của khung hình trước. Ở chỗ dữ liệu không quyết định được, niềm tin này quyết định.

Cách thứ nhất gọi là bình phương tối thiểu **có trọng số (weighted)**. Cách thứ hai gọi là bình phương tối thiểu **điều chuẩn (regularised)**, hay **có hãm (damped)**. Nghe như hai phương pháp mới. Trong bài này bạn sẽ thấy cả hai đều là bình phương tối thiểu mà bạn đã biết, áp dụng cho một hệ có một phương trình bị thay đổi hoặc có thêm vài phương trình.

Bạn cần hệ phương trình chuẩn (normal equations) và các phần dư (leftover) của bài *The Line Nobody Is On*, phép chiếu lên một hướng của bài *Along the Line and Away from It*, và một hệ có cả một đường thẳng nghiệm của bài *None, One or a Line of Them*.

Các quy ước sau dùng cho cả bài:

- Chuyển động của một cửa sổ giữa hai khung hình là **luồng (flow)** $f = (u, v)$ của nó, tính bằng điểm ảnh: $u$ hướng sang phải và $v$ hướng **xuống**, như trong ảnh.
- Hình vẽ các luồng cũng có $u$ hướng sang phải và $v$ hướng xuống. Một mũi tên từ gốc toạ độ của hình như vậy chỉ theo hướng cửa sổ di chuyển.
- Một điểm ảnh có ba con số. $I_x$ cho biết tại điểm ảnh đó, độ sáng tăng nhanh đến đâu khi đi sang phải, còn $I_y$ cho biết nó tăng nhanh đến đâu khi đi xuống. Hai số này hợp thành **gradient** $g = (I_x, I_y)$ của điểm ảnh. $I_t$ cho biết ở khung hình thứ hai điểm ảnh sáng hơn bao nhiêu so với khung hình thứ nhất.
- Một điểm ảnh cho phương trình $I_x\,u + I_y\,v = -I_t$. Đừng quên dấu trừ.
- Tất cả các điểm ảnh của một cửa sổ gộp lại là $A\,f \approx b$. Hàng $i$ của $A$ là gradient của điểm ảnh $i$, và $b_i$ là $-I_t$ của điểm ảnh $i$.
- Một **phần dư** là giá trị đo được trừ đi giá trị khớp, $e = b - A\,f$, như trong bài *The Line Nobody Is On*.
- Trong hai bài trước của khối này, các ẩn được gọi là $w$. Ở đây các ẩn là $u$ và $v$, còn chữ $w$ là một **trọng số (weight)**, như trong phần lớn sách.
- Vectơ được viết thành cột.

Bạn làm mọi thứ bằng tay: bạn gõ các số, vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận một bộ số khác. Dữ liệu là số nguyên, và mọi đáp án là số nguyên hoặc phân số. Hãy giữ phân số ở dạng phân số, và gõ chúng cũng ở dạng phân số, chẳng hạn `-7/12`. Một ô cũng nhận một tổng, chẳng hạn `(3/7)^2 + (5/7)^2`. Bút chì và giấy là đủ.
