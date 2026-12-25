Hãy nhìn ba cửa sổ nhỏ của một bức ảnh. Một bộ theo dõi (tracker) muốn bám theo từng cửa sổ sang khung hình tiếp theo của video.

![Ba cửa sổ, mỗi cửa sổ ba điểm ảnh. Mỗi điểm ảnh được tô sáng dần theo hướng độ sáng tăng, và mũi tên trên nó là gradient của nó. Dưới mỗi cửa sổ là tensor cấu trúc $M$ của cửa sổ đó.](figure:three_windows)

Chỉ có góc (corner) là bám theo được. Cửa sổ phẳng (flat) không có gì để bám vào, còn cạnh (edge) thì trượt dọc theo chính nó xong trông vẫn y như cũ. Vì vậy, với mỗi cửa sổ, việc đầu tiên của bộ theo dõi là hỏi: phẳng, cạnh hay góc?

Nó có trong tay **gradient** của các điểm ảnh: $(I_x, I_y)$ cho biết độ sáng của một điểm ảnh tăng nhanh đến đâu theo chiều sang phải và theo chiều đi xuống. Nó gom các gradient đó vào [tensor cấu trúc (structure tensor)](concept:structure-tensor) $M = G^\top G$ của cửa sổ, trong đó mỗi hàng của bảng $G$ là một gradient. Câu trả lời nằm trong bốn con số của $M$, nhưng nhìn vào chúng thì chưa thấy được. Con số nào cũng nhỏ nghĩa là cửa sổ phẳng. Nhưng ở hai cửa sổ còn lại, điều gì nói lên cạnh, và điều gì nói lên góc?

$M$ là ma trận **đối xứng (symmetric)**: nó bằng chuyển vị (transpose) của chính nó. Ma trận đối xứng là một ánh xạ (map) rất đơn giản. Nó kéo giãn mặt phẳng dọc theo hai hướng vuông góc với nhau, mỗi hướng một hệ số, và không làm gì khác. Mục tiêu của bài này là tự tay tách một ma trận đối xứng thành những phép kéo giãn như vậy, rồi đọc từ các hệ số xem tensor cấu trúc nói gì về cửa sổ của nó.

Những hướng mà ánh xạ chỉ kéo giãn là các vectơ riêng của nó, và các hệ số là các trị riêng. Bạn cần biết sẵn cách tìm [trị riêng (eigenvalue) và vectơ riêng (eigenvector)](concept:eigenvalues-and-eigenvectors) của một ma trận hai hàng, như trong *Directions That Stay*. Bạn gõ các số, vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận những cửa sổ khác.

Các quy ước sau dùng cho cả bài:

- Vectơ là cột. Trong ảnh, $x$ hướng sang phải và $y$ hướng **xuống**; trong video, $t$ đếm các khung hình.
- **Vectơ đơn vị (unit vector)** có độ dài 1. Các phần tử của nó thường chứa căn bậc hai: gõ $\frac{4}{\sqrt{17}}$ là `4/sqrt(17)`, và gõ phân số như `7/3`.
