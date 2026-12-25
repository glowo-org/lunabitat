Trên một con đường thẳng, các vạch kẻ làn đường (lane marking) chạy song song bên nhau. Trong ảnh của một máy ảnh đặt trên xe, chúng chụm lại ở một điểm ảnh, gọi là **điểm tụ (vanishing point)**. Hãy viết điểm ảnh đó là $p = (x, y, 1)$, và mỗi vạch kẻ là một hàng $(a, b, c)$ của ma trận $A$. Nếu các đường thẳng chính xác, điểm ảnh đó là nghiệm của $Ap = 0$, như trong *None, One or a Line of Them*.

Một bộ dò đường thẳng (line detector) thật thì không chính xác: đường thẳng nào nó tìm được cũng lệch đi một chút. Vì vậy bốn vạch kẻ của cùng một con đường chỉ gần như gặp nhau, và không điểm ảnh nào nằm trên cả bốn.

![Trái: bốn vạch kẻ làn đường do bộ dò tìm được. Trông như chúng gặp nhau ở một điểm. Phải: hình vuông xám, vẽ lớn hơn. Các đường thẳng cắt nhau ở sáu chỗ, và không điểm nào nằm trên cả bốn.](figure:almost_meet)

Bây giờ $Ap = 0$ chỉ có một nghiệm, $p = 0$, và đó không phải là điểm ảnh. Vậy hãy đòi hỏi ít hơn: tìm $p$ đưa $Ap$ tới gần 0 nhất. Nhưng nếu $p$ ngắn đi một nửa thì $Ap$ cũng ngắn đi một nửa, nên $p = 0$ lại thắng. Độ dài của $p$ không nói gì về điểm ảnh, vì $(x, y, 1)$ và $(2x, 2y, 2)$ là cùng một điểm ảnh. Vậy hãy cố định độ dài bằng 1.

Mục tiêu của bài này là tự tay tìm ra $p$ có độ dài 1 đưa $Ap$ tới gần 0 nhất, khi không điểm ảnh nào làm nó bằng 0. Số đo không bao giờ chính xác, nên thị giác máy tính gặp câu hỏi này hết lần này đến lần khác. Các chương trình tính homography hay ma trận cơ bản (fundamental matrix) từ những cặp điểm khớp có nhiễu trả lời nó bằng một lần gọi `np.linalg.svd`, và lần gọi đó không cho thấy câu trả lời đến từ đâu.

Bạn cần biết [phân tích trị kỳ dị (singular value decomposition)](concept:svd) của một ma trận nhỏ, như trong *Turn, Stretch, Turn*, các [vectơ riêng (eigenvector) đơn vị của ma trận đối xứng](concept:spectral-theorem), như trong *Two Stretches at Right Angles*, và cách viết điểm ảnh và đường thẳng bằng [toạ độ thuần nhất (homogeneous coordinates)](concept:homogeneous-coordinates). Bạn gõ các số, vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận những con số khác.

Các quy ước sau dùng cho cả bài:

- Vectơ là cột, trong câu thì viết là $(x, y)$. $x$ hướng sang phải và $y$ hướng **xuống**, như trong một bức ảnh. Các toạ độ đều nhỏ để tính được bằng tay, và có thể âm.
- Đường thẳng $(a, b, c)$ gồm các điểm ảnh có $ax + by + c = 0$.
- **Vectơ đơn vị (unit vector)** có độ dài 1. Gõ $\frac{2}{\sqrt{31}}$ là `2/sqrt(31)`. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân.
