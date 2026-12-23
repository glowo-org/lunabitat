Hãy nhìn ba điểm theo cách numpy và OpenCV lưu chúng: một bảng với **mỗi hàng một điểm**.

![Cùng ba điểm, vẽ hai lần: dưới dạng bảng, mỗi hàng một điểm, và trên mặt phẳng.](figure:rows_and_points)

Toán học viết một điểm theo cách khác, thành một cột, và đặt ánh xạ (map) ở bên trái nó: $x$ đi tới $Ax$. Mọi công thức cho phép quay, cho máy ảnh hay cho phép biến dạng ảnh (warp) đều viết như vậy.

Giữa hai thói quen đó có một phép toán nhỏ, phép **chuyển vị (transpose)**. Nó biến hàng thành cột. Vì thế code thị giác máy tính có `.T` ở khắp nơi. Và một `.T` bị thiếu, hoặc đặt sai chỗ, cho ra những con số trông không khác gì số đúng.

Trong bài này, bạn tự tay chuyển qua lại giữa hai cách viết đó. Bạn sẽ tìm ra phép chuyển vị phải đặt ở đâu, và nó làm gì với một tích các ma trận cũng như với một tích vô hướng.

Bạn cần biết [tích vô hướng (dot product)](concept:dot-product), và [ma trận nhân vectơ](concept:matrix-vector), như trong *Where the Basis Lands*. Tích của hai ma trận và phép chuyển vị sẽ được định nghĩa khi cần đến. Các con số đều là số nguyên nhỏ. Bạn gõ số, vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận một bộ số mới.

Vectơ là cột, trừ khi trang nói khác; một điểm $(x, y)$ của mặt phẳng có $x$ đứng trước; hàng và cột được đếm từ 1.
