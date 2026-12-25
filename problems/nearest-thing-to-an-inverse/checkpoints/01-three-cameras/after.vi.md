## Một ma trận dẫn ngược về

Hệ phương trình chuẩn (normal equations) là $A^\top A\,X = A^\top b$, và $A^\top A$ của bạn có nghịch đảo. Chuyển nó sang vế kia, và điểm cần tìm là một ma trận nhân với các số đọc (reading):

$$
A^+ = (A^\top A)^{-1} A^\top = {{ k1.Ap | tex }} \qquad A^+ b = {{ k1.X | tex }}
$$

$A^+$ đã xong từ trước khi có số đọc nào: nó chỉ được tạo từ các máy ảnh. Với điểm tiếp theo, bạn chỉ tốn một phép nhân, $A^+$ nhân với các số đọc của điểm đó.

**Vì sao nó xứng với cái tên nghịch đảo.** Hãy nhân nó với $A$:

$$
A^+ A = (A^\top A)^{-1}\,(A^\top A) = I
$$

Vậy nếu một điểm $X$ cho các số đọc chính xác $b = AX$, thì $A^+ b = A^+ A X = X$. Từ các số đọc trở về điểm: đó chính là việc của một nghịch đảo.

**Vì sao chỉ là "giả".** Các số đọc của bạn không phải là $AX$ của điểm nào cả. $A^+$ vẫn cho một điểm, và điểm đó sẽ có các số đọc $({{ k1.fitted | join(',\\ ') }})$, lệch so với các số đọc của bạn $({{ k1.left | join(',\\ ') }})$. Không điểm nào khác có tổng bình phương độ lệch nhỏ hơn. Vì vậy, nhân theo thứ tự kia thì không được ma trận đơn vị: $A A^+ b$ là các số đọc của điểm đó, không phải chính $b$. $A A^+$ là ma trận chiếu (projection matrix) của *What a Fit Can Reach*.

![Ba đường thẳng của bạn nhìn từ gần, và $A^+ b$ (xanh lá). Các đường nét đứt đi từ nó thẳng tới từng đường ngắm (line of sight). Vòng tròn đỏ là chỗ hai đường của máy ảnh 1 và 2 cắt nhau.](figure:best_point)

Độ lệch được tính theo số đọc: nó bằng khoảng cách trong hình nhân với độ dài của hàng ứng với máy ảnh đó. Vì vậy máy ảnh có hàng dài hơn kéo điểm lại gần đường của nó hơn.

## Lỗi hay gặp

Hai ẩn thì chỉ cần hai phương trình. Vì vậy ta dễ bỏ máy ảnh 3 đi rồi lấy nghịch đảo của phần còn lại. Cách đó cho vòng tròn đỏ, $({{ k1.two | join(',\\ ') }})$, và ma trận

$$
L = {{ k1.L | tex }}
$$

$L$ cũng dẫn ngược về được: $LA = I$. Có nhiều ma trận như vậy. Chúng khác nhau ở cách xử lý những số đọc không khớp với điểm nào. $L$ tin máy ảnh 1 và 2, và không bao giờ nhìn đến máy ảnh 3. $A^+$ là ma trận cho ra điểm có tổng bình phương độ lệch nhỏ nhất.

Trong numpy, `np.linalg.pinv(A)` là $A^+$, còn `np.linalg.lstsq(A, b)[0]` là $A^+ b$ mà không cần tính ma trận ở giữa. Một điểm được nhiều máy ảnh ở rất xa nhìn thấy được tìm theo cách này.

## Tiếp theo

Ba máy ảnh là quá đủ. Còn khi có quá ít máy ảnh thì $A^+$ có thể là gì?
