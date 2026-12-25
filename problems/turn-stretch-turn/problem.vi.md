Hãy chụp một tấm áp phích, bước lại gần và sang một bên, rồi chụp thêm một tấm nữa. Giờ hãy nhìn cùng một mảnh ảnh (patch) nhỏ của tấm áp phích trong cả hai tấm ảnh. Ở tấm thứ hai, mảnh ảnh bị quay đi, và bị kéo giãn theo hướng này nhiều hơn theo hướng khác.

![Một mảnh của tấm áp phích trong ảnh thứ nhất, trên đó có một chữ cái, và cũng mảnh đó trong ảnh thứ hai. Vùng tròn đã trở thành một hình elip.](figure:two_views)

Với một mảnh ảnh nhỏ như vậy, thay đổi này là một ánh xạ (map) của mặt phẳng. Bước $x$ tính từ tâm của mảnh ảnh trở thành bước $Ax$ trong ảnh thứ hai. Một hàm như `cv2.estimateAffine2D` tìm ra **phép biến dạng (warp)** $A$ này từ vài cặp điểm khớp, kèm theo một phép dịch (shift) không quan trọng ở đây:

$$
A = \begin{bmatrix} 1.3 & 0.8 \\ -0.5 & 1.1 \end{bmatrix}
$$

Mảnh ảnh bị kéo giãn nhiều nhất theo hướng nào, và bao nhiêu? Một bộ phát hiện (detector) đã đánh dấu một vùng tròn trong ảnh thứ nhất: nó phải tìm hình elip nào trong ảnh thứ hai? Câu trả lời nằm trong bốn con số đó, nhưng nhìn vào chúng thì chưa thấy được.

*Two Stretches at Right Angles* đọc một ma trận đối xứng như hai phép kéo giãn theo hai hướng vuông góc với nhau. Ma trận $A$ này không đối xứng, nhưng cũng đơn giản gần như thế. Ma trận nào cũng quay mặt phẳng, kéo giãn nó dọc theo hai trục, rồi quay nó thêm lần nữa; một trong hai phép quay có thể kèm theo phép lật (flip), như trong gương. Mục tiêu của bài này là tự tay tách một ma trận thành ba bước đó, để từ một ma trận bất kỳ, bạn đọc được nó kéo giãn bao nhiêu và theo những hướng nào.

Bạn cần biết các trị riêng (eigenvalue) và các [vectơ riêng (eigenvector) đơn vị của ma trận đối xứng](concept:spectral-theorem), như trong *Two Stretches at Right Angles*, cùng giá trị nhỏ nhất và lớn nhất của một [dạng toàn phương (quadratic form)](concept:quadratic-forms) trên các vectơ đơn vị, như trong *Bowl, Trough or Saddle*. Bạn gõ các số, vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận những con số khác.

Các quy ước sau dùng cho cả bài:

- Vectơ là cột, trong câu thì viết là $(x, y)$. $x$ hướng sang phải và $y$ hướng **lên**, trong ảnh chụp cũng vậy.
- **Vectơ đơn vị (unit vector)** có độ dài 1.
- Gõ $\frac{3}{\sqrt{17}}$ là `3/sqrt(17)`. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân.
