---
title: Nhiều nhất hai dòng
---
Chương trình này đã tạo ra tất cả các ảnh huấn luyện. Nó cắt một hình vuông ở giữa ảnh chụp, chuyển hình đó sang [màu xám](concept:luma), thu nhỏ bốn lần, rồi trả về với các giá trị từ 0 đến 1.

```python
import numpy as np


def solve(photo):
    # the largest square in the middle of the photo whose side can be divided by 4
    height, width, _ = photo.shape
    side = min(height, width) // 4 * 4
    top, left = (height - side) // 2, (width - side) // 2
    square = photo[top : top + side, left : left + side]
    # red, green and blue make one gray level
    gray = square @ np.array([0.299, 0.587, 0.114])
    # four times smaller, down and across
    small = gray[::4, ::4]
    # from 0 ... 255 to 0 ... 1
    return small / 255
```

Đây là những gì nó làm với hai mảnh vải trên mặt bàn, một mảnh có sọc mịn và một mảnh không có sọc:

![Trái: hai mảnh vải, trong ảnh xám. Giữa: chương trình biến các sọc mịn thành sọc to. Phải: hai mảnh vải cần hiện ra như thế này.](figure:must_be)

Các sọc này quá mịn so với ảnh nhỏ, nên thay vào đó ảnh nhỏ phải cho thấy một màu xám đều.

## Nhiệm vụ

Hãy sửa chương trình bằng cách thay đổi nhiều nhất **hai dòng**: thay một dòng, thêm một dòng hoặc xoá một dòng. Chú thích (comment) và dòng trống không tính. Mỗi dòng bạn viết có nhiều nhất 100 ký tự và chỉ chứa một câu lệnh.

- `photo` là một ảnh chụp RGB, một mảng `uint8` có kích thước `(H, W, 3)` với $256 \le H, W \le 700$.
- `solve` trả về ảnh nhỏ: một mảng có kích thước `(side // 4, side // 4)`, với các giá trị từ 0 (đen) đến 1 (trắng).

## Cách chấm

Không ai nói được chính xác một ảnh chụp thật phải trông thế nào khi thu nhỏ. Vì vậy bộ chấm đã vẽ sáu bức ảnh có các mảnh vải trên mặt bàn, và ở những ảnh này ta biết chắc điều đó:

- **Vải kẻ sọc** phải hiện ra thành một màu xám đều. Với các sọc 60 và 180, màu xám đó là 120 nếu các sọc rộng bằng nhau, và là 150 nếu chỉ một phần tư mảnh vải là sọc tối.
- **Mọi thứ còn lại** phải giữ nguyên mức xám và giữ các mép sắc nét.

Sai số của một điểm ảnh nhỏ, tức là một điểm ảnh của ảnh nhỏ, là khoảng cách từ nó đến mức xám mà nó phải có, tính bằng mức xám từ 0 đến 255. Hai con số quyết định kết quả:

- **Sọc giả (false stripes)**: sai số trung bình bên trong các mảnh vải kẻ sọc. Nhiều nhất **10** thì đạt. Với chương trình khi chưa sửa, con số này khoảng 80.
- **Hư hại (damage)**: sai số trung bình ở mọi chỗ còn lại. Nhiều nhất **4** thì đạt. Với chương trình khi chưa sửa, nó là 0.

Ảnh nào cũng phải đạt cả hai. Điểm của bạn là con số sọc giả của ảnh tệ nhất: càng thấp càng tốt. Các điểm ảnh nhỏ ngoài cùng của bức ảnh và của mỗi mảnh vải kẻ sọc không được tính.

<!-- hints -->
Những điểm ảnh nào của mảnh vải kẻ sọc lọt được vào `small`?

<!-- hint -->
Những điểm ảnh mà `small` bỏ qua: còn tìm được chúng ở đâu?
<!-- /hints -->
