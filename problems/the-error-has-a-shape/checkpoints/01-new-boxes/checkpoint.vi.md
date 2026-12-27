---
title: Bốn trăm hộp mới
---
Đây là dự án, đúng như lúc bạn nhận nó.

## Dữ liệu

Robot đã ghi lại các hộp trong sáu ngày. Với 600 hộp trong đó, có người đã đo khoảng cách ngay tại chỗ và ghi lại. Tệp `inputs.npz` chứa ba mảng. Đường dẫn tải nằm ở cuối trang này; hãy lưu tệp bên cạnh chương trình của bạn. Ghi chú của dự án mô tả các mảng như sau:

- `boxes`, kích thước `(600, 4)`: mỗi hàng một hộp, có bốn cột:
  - cột 0: **chiều cao** của hộp, tính bằng điểm ảnh;
  - cột 1: **chiều rộng** của nó, tính bằng điểm ảnh;
  - cột 2: **chân hộp**, tức là hàng của ảnh nơi cạnh dưới của hộp nằm, tính bằng điểm ảnh từ mép trên của ảnh;
  - cột 3: **ngày** ghi lại hộp, từ 1 đến 6.
- `distance`, kích thước `(600,)`: **nhãn (label)** của mỗi hộp, tức là khoảng cách đo được từ máy ảnh đến người, tính bằng mét.
- `new_boxes`, kích thước `(400, 4)`: các hộp không có nhãn, cũng từ sáu ngày đó, với cùng bốn cột.

![Ba cột đầu của một hộp. Chân hộp được đo từ mép trên của ảnh.](figure:one_box)

## Mô hình

Một người cao $H$ ở khoảng cách $d$ cho một hộp có chiều cao $h = fH/d$. Ở đây $f$ là **tiêu cự (focal length)** của máy ảnh, tính bằng điểm ảnh. Đó là một số cố định: nó càng lớn thì mọi thứ hiện ra trong ảnh càng lớn. Dự án dùng cùng một $H$ cho mọi người. Khi đó $fH$ chỉ là một con số $c$, và

$$
d \approx \frac{c}{h}
$$

Bình phương tối thiểu (least squares) tìm $c$ từ 600 nhãn. Đây là toàn bộ chương trình:

```python
import numpy as np

data = np.load("inputs.npz")
boxes, distance, new_boxes = data["boxes"], data["distance"], data["new_boxes"]

x = 1 / boxes[:, 0]
c = (x @ distance) / (x @ x)  # 2144
error = distance - c * x      # label minus model

np.save("predictions.npy", c / new_boxes[:, 0])
```

## Kết quả đến lúc này

Bộ chấm biết khoảng cách thật của các hộp mới. So với chúng, khoảng cách mà chương trình này cho ra lệch trung bình 5.6 m. Khi mô hình có thêm hai đầu vào là chiều rộng của hộp và chân hộp, nó vẫn lệch 5.5 m.

## Cần nộp

Một mảng kích thước `(400,)`, lưu bằng `np.save`: khoảng cách của mỗi hộp mới, tính bằng mét, theo thứ tự các hàng của `new_boxes`. Bạn được thay đổi bất cứ chỗ nào trong chương trình, hoặc tự viết một chương trình khác.

Bài đạt khi khoảng cách của bạn lệch trung bình không quá 0.6 m:

$$
\frac{1}{400} \sum_{i=1}^{400} \bigl| \text{khoảng cách của bạn}_i - \text{khoảng cách thật}_i \bigr| \le 0.6
$$

<!-- hints -->
Vẽ 600 sai số ra. Có nhóm nào đứng tách riêng không?

<!-- hint -->
Các hộp có sai số trên 0: cột nào làm chúng khác các hộp còn lại?

<!-- hint -->
Hai hộp cao bằng nhau, mỗi nhóm một hộp: đáng ra khoảng cách của chúng có khác nhau không?
<!-- /hints -->
