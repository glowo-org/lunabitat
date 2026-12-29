---
title: Cả bức ảnh
label_limit: "Điểm số là ${{ show.z0 }}$, và bảng cho biết có bao nhiêu điểm ảnh ứng với mỗi độ dốc. Mỗi điểm ảnh được sáng lên hoặc tối đi nhiều nhất $\varepsilon$. Giới hạn $\varepsilon$ nhỏ nhất mà với nó điểm số có thể về đến 0, tính theo độ dốc. Số thập phân phải đúng đến năm chữ số thập phân"
---
Bây giờ cả $32 \cdot 32 = 1024$ điểm ảnh (pixel) của bức ảnh đều được phép thay đổi. Không ai được nhìn ra điều đó, nên có một giới hạn $\varepsilon$ (epsilon): mỗi điểm ảnh được sáng lên hoặc tối đi nhiều nhất $\varepsilon$. Độ dài của cú đẩy (push) không còn quan trọng nữa, chỉ có giới hạn này.

Mỗi điểm ảnh có một độ dốc (slope). Bảng cho biết có bao nhiêu điểm ảnh ứng với mỗi độ dốc, và hai điểm ảnh của bạn cũng nằm trong số đó:

![Trái: độ dốc của mọi điểm ảnh, vẽ bằng màu, với hai điểm ảnh của bạn trong khung. Xanh ngọc: điểm số tăng khi điểm ảnh sáng lên. Đỏ: điểm số giảm. Phải: số điểm ảnh ứng với mỗi độ dốc.](figure:slope_map)

Mọi độ dốc giữ nguyên như trong bảng, dù các mức xám thay đổi thế nào. Điểm số (score) của ảnh là ${{ show.z0 }}$, và mạng đổi câu trả lời tại 0. Với một giới hạn nhỏ, điểm số chỉ thay đổi được một chút. Với một giới hạn lớn hơn, nó thay đổi được nhiều hơn.

## Cần nộp

Giới hạn $\varepsilon$ nhỏ nhất mà với nó điểm số có thể về đến 0, tính theo độ dốc. Bạn có thể gõ một phép tính thay cho kết quả của nó. Số thập phân phải đúng đến năm chữ số thập phân.

<!-- hints -->
Thử với $\varepsilon = 0.001$: điểm số thay đổi được nhiều nhất bao nhiêu?

<!-- hint -->
Một điểm ảnh xanh ngọc nên thay đổi thế nào để giúp được nhiều nhất? Còn một điểm ảnh đỏ?
<!-- /hints -->
