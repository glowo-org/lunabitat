Kéo ba góc của một bức ảnh trong phần mềm chỉnh ảnh, và cả bức ảnh đi theo. Nó dịch đi, xoay, giãn ra và nghiêng đi cho tới khi ba góc nằm đúng chỗ bạn đặt.

![Trái: một bức ảnh có ba góc được đánh dấu. Phải: ba góc được kéo tới chỗ mới, và mọi điểm khác của bức ảnh đi theo. Đường thẳng vẫn thẳng, và các đường song song vẫn song song.](figure:drag_corners)

OpenCV làm việc này bằng `cv2.getAffineTransform`: đưa vào ba cặp điểm ghép, nhận ra một ánh xạ của cả mặt phẳng. Phần mềm ghép ảnh toàn cảnh (panorama) cũng xếp một tấm ảnh khớp với tấm kế tiếp theo cách tương tự, với một ánh xạ có thêm vài con số.

Giữa các cặp điểm ghép và ánh xạ là một hệ phương trình tuyến tính. Trong bài này bạn giải nó theo cách mọi thư viện vẫn làm bên dưới: bằng **phép khử (elimination)**. Đây là bài đầu tiên của nhóm bài về hệ phương trình tuyến tính. Bạn cần biết nhân ma trận với vectơ (*Where the Basis Lands*) và tích của hai ma trận (*Points as Rows*).

## Ánh xạ

Một **ánh xạ affine (affine map)** của mặt phẳng là một ánh xạ tuyến tính theo sau là một phép dịch. Nó đưa điểm $(x, y)$ tới điểm $(x', y')$ với

$$
x' = a\,x + b\,y + c \qquad y' = d\,x + e\,y + f
$$

Sáu con số xác định nó. Code giữ chúng trong một ma trận hai hàng, ba cột: $(a, b, c)$ được gọi là hàng thứ nhất của ánh xạ, và $(d, e, f)$ là hàng thứ hai.

Một **cặp điểm ghép (match)** là một điểm cùng với chỗ nó phải rơi vào. Mỗi lượt làm bài cho bạn ba cặp điểm ghép với toạ độ nguyên nhỏ, và bạn tìm sáu con số của ánh xạ thực hiện được cả ba.

Bạn làm mọi thứ bằng tay rồi gõ số và ma trận vào một biểu mẫu; mỗi lượt làm bài có các cặp điểm ghép mới. Các số là số nguyên, hoặc phân số có mẫu nhỏ: hãy giữ phân số ở dạng phân số. Các đáp án sau dựa trên các đáp án trước, nên hãy giữ lại phần tính của bạn. Bút chì và giấy là đủ.
