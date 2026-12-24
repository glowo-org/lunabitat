Một bộ theo dõi (tracker) bám theo một điểm từ khung hình này sang khung hình kế tiếp của video. *Lucas–Kanade Flow* làm việc đó bằng một cửa sổ nhỏ quanh điểm. Mỗi điểm ảnh trong cửa sổ cho một phương trình về chuyển động, và bình phương tối thiểu tìm chuyển động khớp tốt nhất với tất cả các phương trình đó.

Cách này dùng được ở một góc (corner), nơi các điểm ảnh thấy độ sáng thay đổi theo nhiều hướng khác nhau. Gặp một cạnh (edge) thẳng thì nó thất bại.

![Một cạnh nhìn qua một cửa sổ nhỏ, ở hai khung hình. Mỗi mũi tên là một chuyển động biến hình ảnh thứ nhất thành hình ảnh thứ hai; mũi tên xanh lá đi vuông góc với cạnh.](figure:aperture)

Có thể cạnh đã dời đi theo hướng vuông góc với nó. Cũng có thể nó còn trượt một đoạn dài dọc theo chính nó. Nhìn qua cửa sổ, hai trường hợp trông như nhau. Vì vậy chuyển động còn một hướng bỏ ngỏ, và các phương trình không quyết định được hướng đó.

Nhưng trước khi nhìn vào dữ liệu, bạn đã có sẵn vài phán đoán. Chuyển động có lẽ nhỏ, hoặc gần giống chuyển động ở khung hình trước. Và một điểm ảnh ở giữa cửa sổ dễ chuyển động cùng với điểm đang theo dõi hơn một điểm ảnh ở rìa.

Mục tiêu của bài này là đưa những phán đoán như thế vào phép khớp, để cửa sổ nào cũng có đáp án. Ở chỗ dữ liệu không quyết định được, phán đoán của bạn sẽ quyết định. Những phép khớp như vậy gọi là bình phương tối thiểu **có trọng số (weighted)** và **có hãm (damped)**, hay **điều chuẩn (regularised)**. Nghe như những phương pháp mới. Rồi bạn sẽ thấy đó vẫn là phép bình phương tối thiểu bạn đã biết, trên một hệ có một phương trình được sửa đi hoặc có thêm vài phương trình.

Bạn cần biết [bình phương tối thiểu (least squares) và hệ phương trình chuẩn (normal equations)](concept:least-squares) của bài *The Line Nobody Is On*, [hình chiếu lên một hướng](concept:vector-projection) của bài *Along the Line and Away from It*, và loại hệ phương trình có [cả một đường thẳng nghiệm](concept:rank-nullspace) của bài *None, One or a Line of Them*.

Hai quy ước dùng cho cả bài:

- Chuyển động của cửa sổ giữa hai khung hình là **luồng (flow)** $f = (u, v)$ của nó, tính bằng điểm ảnh: $u$ hướng sang phải và $v$ hướng **xuống**, như trong ảnh. Các hình vẽ luồng cũng theo quy ước này.
- Vectơ là cột.

Bạn làm bằng bút chì và giấy rồi gõ đáp án vào một biểu mẫu, và mỗi lượt làm bài nhận những con số khác. Mọi đáp án đều là số nguyên hoặc phân số. Phân số thì cứ gõ nguyên dạng, chẳng hạn `-7/12`; gõ một tổng như `(3/7)^2 + (5/7)^2` cũng được.
