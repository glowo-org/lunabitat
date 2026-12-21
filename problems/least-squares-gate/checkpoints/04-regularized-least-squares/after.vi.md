## Kết quả cho thấy gì

**Trọng số (weight).** Một điểm ảnh được tính {{ k4.times }} thì góp số hạng của nó {{ k4.times }} vào cả hai tổng của hệ phương trình chuẩn (normal equations): $A^\top W A\,f = A^\top W b$, với các trọng số nằm trên đường chéo của $W$. Hãy bắt đầu từ các tổng thường,

$$
A^\top A = {{ k4.N0 | tex }} \qquad A^\top b = {{ k4.r0 | tex }}
$$

rồi cộng số hạng của điểm ảnh {{ k4.heavy_no }} thêm {{ k4.more_words }}. Gradient của nó là $g = ({{ k4.heavy_g | join(',\\ ') }})$ và $b$ của nó là ${{ k4.heavy_b }}$. Vậy ma trận được cộng ${{ k4.more_g }}$ và vế phải được cộng ${{ k4.more_b }}$:

$$
{{ k4.more_g }} = {{ k4.extra | tex }} \qquad {{ k4.more_b }} = {{ k4.extra_r | tex }}
$$

$$
{{ k4.Nw | tex }} f = {{ k4.rw | tex }} \qquad f = {{ k4.flow_w | tex }}
$$

![Vòng tròn rỗng xanh lá là luồng khi mọi trọng số bằng 1, {{ k4.plain }}. Chấm tròn là luồng có trọng số của bạn. Đường xanh lá cho thấy luồng khi trọng số của điểm ảnh {{ k4.heavy_no }} tăng từ 1 lên mãi: nó kết thúc trên đường đậm, ở vòng tròn rỗng màu xám.](figure:later_weight)

Trọng số kéo luồng (flow) về phía đường thẳng của điểm ảnh {{ k4.heavy_no }}. Phần dư (leftover) của điểm ảnh đó là {{ k4.left_plain }} khi mọi trọng số bằng 1, và giờ là ${{ k4.left_weighted }}$. Đổi lại, phần dư của hai điểm ảnh kia lớn lên. Phần dư được bình phương, nên một hàng nhân với $s$ được tính $s^2$ lần. Để cho điểm ảnh {{ k4.heavy_no }} trọng số ${{ k4.w }}$, hãy nhân hàng của nó với ${{ k4.root }}$, không phải với ${{ k4.w }}$.

**Hãm (damping).** Cái giá $\lambda\,\lVert f - f_0 \rVert^2$ là bình phương phần dư của hai phương trình giả, $u = u_0$ và $v = v_0$, mỗi phương trình có trọng số $\lambda$. Gradient của chúng là $(1, 0)$ và $(0, 1)$. Vì vậy $\lambda$ được cộng vào đường chéo của ma trận, và $\lambda\,f_0$ được cộng vào vế phải:

$$
(A^\top A + \lambda I)\,f = A^\top b + \lambda\,f_0 \qquad \lambda\,f_0 = {{ k4.lam_prior | tex }}
$$

$$
{{ k4.Nd | tex }} f = {{ k4.rd | tex }} \qquad f = {{ k4.flow_d | tex }}
$$

![Vòng tròn rỗng lại là luồng khi mọi trọng số bằng 1, và chấm xanh lá là luồng có hãm của bạn. Đường xanh lá cho thấy luồng khi $\lambda$ tăng từ 0 lên mãi: nó bắt đầu ở vòng tròn rỗng và kết thúc ở $f_0$.](figure:later_damped)

Hãy nhìn đường xanh lá. Với $\lambda = 0$, bộ theo dõi (tracker) chỉ tin các điểm ảnh. Với một $\lambda$ rất lớn, nó lặp lại đáp án trước của nó và không nhìn khung hình. $\lambda$ của bạn chọn một vị trí ở giữa. {% if k4.bends %}Đường này không thẳng. Các{% else %}Ở đây đường này gần như thẳng. Nói chung thì nó cong: các{% endif %} điểm ảnh xác định luồng rõ ở một hướng và kém rõ hơn ở một hướng khác, và luồng đi về phía $f_0$ trước tiên theo hướng mà các điểm ảnh yếu.

Cả hai thay đổi đều là bình phương tối thiểu (least squares) thường trên một hệ đã thay đổi: một phương trình được nhân lên, hoặc hai phương trình được thêm vào.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *When the Data Cannot Decide*.

<!-- page -->

## Một cửa sổ, bốn cách nhìn

Cả khối này hỏi cùng một câu về một hệ $A\,f \approx b$ có nhiều phương trình hơn số ẩn: đáp án tốt nhất là gì? Và nó để lại gì? Bốn checkpoint đã trả lời câu đó cho một cửa sổ.

**Bình phương tối thiểu (least squares)** tìm luồng (flow) của khung hình 1 từ hệ phương trình chuẩn (normal equations) $A^\top A\,f = A^\top b$. Hệ này nói rằng phần dư (leftover) trực giao với mọi cột của $A$.

**Ma trận chiếu (projection matrix)** đọc cùng phép khớp đó từ phía $b$. $P$ tách mọi $b$ thành một phần mà một luồng giải thích được và một phần mà không luồng nào giải thích được, và nó chỉ được tạo từ các gradient.

**Các nhân tử $Q$ và $R$** làm một lần phần việc không phụ thuộc vào khung hình. Sau đó mỗi khung hình chỉ cần hai tích vô hướng (dot product) và một hệ tam giác, và $\lVert b \rVert^2 - \lVert c \rVert^2$ cho biết nó khớp tốt đến đâu.

**Trọng số (weight) và hãm (damping)** thay đổi câu hỏi. Trọng số cho biết nên tin những phương trình nào. Hãm cho biết nên tin điều gì ở chỗ các phương trình yếu. Cả hai vẫn là bình phương tối thiểu.

Trong OpenCV, `cv2.calcOpticalFlowPyrLK` chạy một cửa sổ như vậy cho mỗi điểm được theo dõi, với những cửa sổ vài trăm điểm ảnh chứ không phải ba. Bài *Lucas–Kanade Flow* là cùng vòng lặp đó viết bằng code, còn bài *Harris Corner Response* đọc ma trận $A^\top A$ của một cửa sổ để biết có theo dõi được nó hay không.

## Xong khối này

Khi bài kiểm tra cuối khối này được chấp nhận, khối *Least squares* đã xong.

Khối tiếp theo là *Eigenvalues and eigenvectors*.
