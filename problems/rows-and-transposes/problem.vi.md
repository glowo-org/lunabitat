Hãy nhìn ba điểm theo cách numpy và OpenCV lưu chúng: một bảng với **mỗi hàng một điểm**. numpy đếm hàng từ 0, nên `points[0]` là điểm đầu tiên. Các trang sau đếm từ 1, như toán học vẫn làm.

![Cùng ba điểm, vẽ hai lần: dưới dạng bảng, mỗi hàng một điểm, và vẽ trên mặt phẳng. Mỗi hàng và điểm của nó có chung một màu.](figure:rows_and_points)

Toán học viết một điểm theo cách khác, thành một cột, và đặt ánh xạ (map) ở bên trái nó: $x$ đi tới $Ax$. Mọi công thức cho phép quay, cho camera hay cho phép biến dạng ảnh (warp) đều viết như vậy.

Giữa hai thói quen đó có một phép toán nhỏ, phép **chuyển vị (transpose)**. Nó biến hàng thành cột. Vì thế code thị giác máy tính có `.T` ở khắp nơi. Và một `.T` bị thiếu, hoặc đặt sai chỗ, cho ra những con số trông đúng y như số đúng.

Bài này nói về phép chuyển vị, và về tích của hai ma trận, thứ bạn cần để nói về nó. Bài dựa trên *Where the Basis Lands*: ma trận nhân vectơ, đọc theo cột và theo hàng, và tích vô hướng (dot product). Các trang sẽ giải thích tích hai ma trận và phép chuyển vị trước khi bạn dùng. Mọi thứ đều làm bằng tay, với các số nguyên nhỏ: bạn gõ số, vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận một bộ số mới.

Vectơ là cột, trừ khi trang nói khác, và một điểm $(x, y)$ của mặt phẳng có $x$ đứng trước. Bút chì và giấy là đủ.
