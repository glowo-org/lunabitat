---
title: Nút thật
---
Phản hồi của nút trong ứng dụng phải hiện được trên màn hình: các số nguyên từ 0 đến 255. Vì vậy, nút làm tròn mỗi tổng đến số nguyên gần nhất, rồi **cắt (clip)** nó: số nhỏ hơn 0 thành 0, và số lớn hơn 255 thành 255. Trong numpy, [`np.clip`](concept:clip) cắt đúng như vậy.

$$
R[y, x] = \text{cắt}\Big(\text{làm tròn}\Big(\sum_{i=0}^{2} \sum_{j=0}^{2} K[i, j] \cdot P[y + i - 1,\ x + j - 1]\Big)\Big)
$$

Hãy nhìn xem điều này làm gì với một điểm ảnh trắng trên nền đen. Bộ lọc (filter) ở đây là một **bộ lọc làm nét (sharpener)**: nó có một trọng số (weight) lớn ở giữa và các trọng số âm bên cạnh.

![Ảnh, các trọng số, các tổng, và phản hồi của nút. Các tổng trên nền đỏ đã bị cắt.](figure:cut_away)

Phản hồi giống hệt ảnh đã gửi đi, như thể nút không làm gì cả. Các trọng số âm đã biến mất, và không ai biết được trọng số ở giữa lớn bao nhiêu.

Vậy hãy tìm những ảnh tốt hơn. Bây giờ bạn được gửi ba ảnh cho mỗi bộ lọc.

## Nhiệm vụ

```python
def solve(act) -> np.ndarray
```

- `act(picture)` gửi một ảnh tới nút và trả về phản hồi: một mảng có cùng kích thước, gồm các số nguyên từ 0 đến 255. Bạn được gọi nó **ba lần** cho mỗi bộ lọc.
- `picture` theo các quy tắc như trước: một mảng 2D, cao nhiều nhất 32 điểm ảnh và rộng nhiều nhất 32, gồm các số từ 0 đến 255. Điểm ảnh nằm ngoài ảnh được coi là 0.
- Mỗi trọng số nằm trong khoảng từ $-3$ đến $3$. Chín trọng số cộng lại bằng 1, hoặc bằng 0 với các bộ lọc tìm cạnh (edge filter) ở test 3.
- Trả về các trọng số $K$, một mảng có kích thước `(3, 3)`, như trước.

## Cách chấm

Bộ chấm lại đặt 200 bộ lọc khác nhau vào sau `act`, trong bốn test, mỗi test 50 bộ lọc:

- test 1: bộ lọc làm mờ (blur), không có trọng số âm;
- test 2: bộ lọc làm nét, có một trọng số lớn ở giữa và các trọng số âm ở khắp xung quanh;
- test 3: bộ lọc tìm cạnh, có các trọng số cộng lại bằng 0;
- test 4: bộ lọc có cả trọng số dương lẫn trọng số âm, ở vị trí bất kỳ.

Một bộ lọc được tính là tìm ra khi cả chín trọng số của bạn đều lệch không quá 0.02 so với trọng số thật. Bạn đạt khi tìm ra cả 200 bộ lọc, và kết quả cho biết bạn tìm ra bao nhiêu bộ lọc trong mỗi test.

Nếu bạn gọi lần thứ tư, hoặc gửi một ảnh không theo các quy tắc, mọi thứ dừng lại với một thông báo lỗi. Dòng cuối của thông báo cho biết sai ở đâu.

<!-- hints -->
Nếu cả chín tổng đều xuất phát từ cùng một mức trên 0 thì sao?

<!-- hint -->
Một điểm ảnh nên chênh với các điểm ảnh còn lại bao nhiêu? Hãy nghĩ tới cả phép cắt lẫn phép làm tròn.

<!-- hint -->
Với bộ lọc tìm cạnh: điểm ảnh đó có thể chênh theo hai chiều.
<!-- /hints -->
