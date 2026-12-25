Kéo ba góc của một bức ảnh trong phần mềm chỉnh ảnh, và cả bức ảnh đi theo. Nó dịch đi, xoay, giãn ra và nghiêng đi cho tới khi ba góc nằm đúng chỗ bạn đặt.

![Trái: một bức ảnh có ba góc được đánh dấu. Phải: ba góc được kéo tới chỗ mới, và mọi điểm khác đi theo. Đường thẳng vẫn thẳng, các đường song song vẫn song song.](figure:drag_corners)

OpenCV làm việc này bằng `cv2.getAffineTransform`: đưa vào ba cặp điểm khớp, nhận về một ánh xạ (map) của cả mặt phẳng. Ở giữa là một hệ phương trình tuyến tính. Mỗi phương trình chứa nhiều ẩn, nên không thể nhìn vào mà biết ngay ẩn nào bằng bao nhiêu.

**Phép khử (elimination)** loại dần từng ẩn khỏi các phương trình, cho tới khi có một phương trình chỉ còn một ẩn. Mục tiêu của bài này là tự tay làm việc đó, đúng như các thư viện vẫn làm, và giữ lại phần tính toán dùng lại được: nhờ vậy, giải thêm một hệ nữa với cùng ba điểm ấy sẽ đỡ tốn công hơn nhiều.

Bạn cần biết [ma trận nhân vectơ](concept:matrix-vector-product) (*Where the Basis Lands*) và [tích của hai ma trận](concept:matrix-multiplication) (*Points as Rows*).

## Ánh xạ

Một **ánh xạ affine (affine map)** của mặt phẳng gồm một ánh xạ tuyến tính, rồi tới một phép dịch. Nó đưa điểm $(x, y)$ tới điểm $(x', y')$ với

$$
x' = a\,x + b\,y + c \qquad y' = d\,x + e\,y + f
$$

Code lưu sáu số này trong một ma trận hai hàng, ba cột: phần tuyến tính trước, rồi phép dịch ở cột cuối. Vì vậy $(a, b, c)$ được gọi là hàng thứ nhất của ánh xạ, và $(d, e, f)$ là hàng thứ hai.

Một **cặp điểm khớp (match)** là một điểm cùng với chỗ nó phải rơi vào. Mỗi lượt làm bài cho bạn ba cặp điểm khớp mới. Các số là số nguyên, hoặc phân số có mẫu nhỏ: hãy để nguyên dạng phân số. Đáp án sau dựa trên đáp án trước, nên hãy giữ lại phần tính của bạn.
