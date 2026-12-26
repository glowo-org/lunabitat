## Chỉ tử số, rồi chỉ mẫu số

Phần giao có diện tích $I = {{ show.a }} \cdot {{ show.b }} = {{ show.shared }}$. Hộp (box) và vật (object) đều có diện tích {{ show.whole }}, nên phần hợp là $U = 2 \cdot {{ show.whole }} - I = {{ show.both }}$. $I$ mất bao nhiêu thì $U$ được thêm bấy nhiêu: từ checkpoint 2 bạn biết $I' = -{{ show.loss }}$, nên $U' = {{ show.loss }}$.

IoU là tích $100 \cdot I \cdot U^{-1}$, nên $I$ và $U$ lần lượt thay đổi. Khi chỉ $I$ thay đổi, độ dốc (slope) là

$$
100 \cdot \frac{I'}{U} = -\frac{100 \cdot {{ show.loss }} }{ {{- show.both -}} } {{ show.top }}
$$

Khi chỉ $U$ thay đổi, bạn cần độ dốc của $U^{-1}$. Quy tắc luỹ thừa cho $-U^{-2}$, và quy tắc chuỗi (chain rule) nhân nó với $U'$:

$$
-100 \cdot \frac{I\,U'}{U^2} = -\frac{100 \cdot {{ show.shared }} \cdot {{ show.loss }} }{ {{- show.both -}} ^2} {{ show.bottom }}
$$

Cộng lại, độ dốc là {% if show.exact_sum %}{% else %}khoảng {% endif %}$-{{ show.sum }}$ điểm mỗi khung hình (frame). Với một phân số bất kỳ, đây là **quy tắc thương (quotient rule)**:

$$
\left(\frac{I}{U}\right)' = \frac{I'}{U} - \frac{I\,U'}{U^2}
$$

Sách thường viết nó với một mẫu số chung, $\frac{I'U - I\,U'}{U^2}$. Đó vẫn là quy tắc này.

Lỗi hay gặp là chia hai độ dốc cho nhau, $\frac{I'}{U'}$. Ở đây thương đó là $-1$ với mọi hộp, chừng nào hộp và vật còn chạm nhau, nên nó không thể đúng.

![IoU theo lần trượt của bạn, và độ dốc của nó tại $t = {{ t }}$. Từ {% if show.exact_last %}khung hình {{ show.last }}{% else %}khoảng khung hình {{ show.last }}{% endif %} trở đi, hộp và vật không còn phần giao.](figure:iou_over_time)

Ở đoạn cuối, IoU bằng 0 và giữ nguyên bằng 0, nên độ dốc của nó cũng là 0. Ở đó, một mạng chỉ học từ IoU không thể biết phải dời hộp của mình về phía nào. Đó là một lý do khiến nhiều bộ phát hiện (detector) được huấn luyện với cả khoảng cách tâm.

## Tiếp theo

Đến giờ, bạn luôn biết trước cái hộp. Điểm ảnh đầu tiên làm mất bao nhiêu trên một hộp nhỏ, và bao nhiêu trên một hộp lớn?
