Một bộ theo dõi (tracker) bám theo một vật trong suốt đoạn video. Ở mỗi khung hình, nó tìm lại vật nhờ các **điểm đặc trưng (keypoint)** của vật: những chỗ nhỏ, chẳng hạn các góc (corner), mà nó khớp được từ khung hình này sang khung hình kế tiếp.

![Các điểm đặc trưng khớp được trên cùng một vật, ở hai khung hình của một đoạn video.](figure:two_frames)

Hãy nhìn hai khung hình. Ở khung hình thứ hai, vật nằm xa hơn về bên phải, to hơn, và đã xoay đi. Bạn thấy ngay điều đó. Bộ theo dõi thì chỉ có hai danh sách điểm, mà chúng còn không dài bằng nhau: qua các khung hình, vài điểm đặc trưng bị mất, và có những điểm mới được tìm thấy. Không một điểm riêng lẻ nào cho nó biết vật ở đâu hay nằm theo hướng nào.

Cả đám điểm thì cho biết: nó ở đâu, trải rộng bao nhiêu, và nằm theo hướng nào. Mục tiêu của bài này là gói một đám điểm, dù có bao nhiêu điểm, vào năm con số nói lên những điều đó: hai số cho biết nó ở đâu, và ba số cho biết nó trải rộng bao nhiêu và nằm theo hướng nào. Bạn tính chúng bằng tay, và học cách đọc chúng.

Thị giác máy tính gặp những đám điểm như vậy ở khắp nơi: các điểm ảnh của một hình, các màu của một vật, những vị trí mà bộ theo dõi dự đoán mục tiêu của nó sẽ tới ở khung hình kế tiếp.

Bạn cần biết [phương sai (variance)](concept:variance) của một dãy số, và [dạng toàn phương (quadratic form)](concept:quadratic-forms) $x^\top M x$ của một ma trận đối xứng, cùng các [trị riêng (eigenvalue) và vectơ riêng (eigenvector)](concept:spectral-theorem) của ma trận đó, như trong *Bowl, Trough or Saddle*. Bạn gõ các số, vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận một đám điểm khác.

Các quy ước sau dùng cho cả bài:

- Một điểm là $(x, y)$, tính bằng điểm ảnh: $x$ hướng sang phải và $y$ hướng **xuống**, như trong ảnh. Trong bảng điểm, mỗi hàng là một điểm. Vectơ là cột.
- Mọi trung bình và mọi phương sai đều chia cho $N$, số điểm, không bao giờ chia cho $N - 1$.
- Gõ phân số như `23/4` và căn bậc hai như `sqrt(23)`. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân.
