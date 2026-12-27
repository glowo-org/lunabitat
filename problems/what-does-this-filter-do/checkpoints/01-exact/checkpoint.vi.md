---
title: Phiên bản trong phòng thí nghiệm
---
Những người làm ra ứng dụng có một phiên bản của nút để dùng trong phòng thí nghiệm. Những gì nó trả về, gọi là **phản hồi (reply)**, đúng bằng những gì bộ lọc (filter) tính ra. Hãy bắt đầu với phiên bản này.

## Chín trọng số

Đặt bảng trọng số (weight) lên ảnh, sao cho ô giữa của bảng nằm trên một điểm ảnh. Nhân mỗi điểm ảnh trong chín điểm ảnh nằm dưới bảng với trọng số nằm trên nó, rồi cộng chín tích lại. Tổng đó là điểm ảnh của phản hồi tại vị trí của ô giữa.

![Một điểm ảnh của phản hồi: chín tích cộng lại bằng 180. Trọng số ở góc trên bên trái đi với điểm lân cận ở góc trên bên trái (cam).](figure:one_sum)

Vậy mỗi trọng số đi với một điểm lân cận: trọng số ở góc trên bên trái đi với điểm lân cận ở góc trên bên trái, trọng số bên phải đi với điểm lân cận bên phải, và cứ như thế. Rồi bảng dời sang điểm ảnh tiếp theo. Gọi $P$ là ảnh, $K$ là các trọng số và $R$ là phản hồi:

$$
R[y, x] = \sum_{i=0}^{2} \sum_{j=0}^{2} K[i, j] \cdot P[y + i - 1,\ x + j - 1]
$$

Điểm ảnh nằm ngoài ảnh được coi là 0, nên phản hồi có cùng kích thước với ảnh. Trọng số có thể âm, và các số trong phản hồi cũng vậy.

## Nhiệm vụ

```python
def solve(act) -> np.ndarray
```

- `act(picture)` gửi một ảnh qua bộ lọc ẩn và trả về phản hồi, một mảng có cùng kích thước. Bạn chỉ được gọi nó **một lần**.
- `picture` là một mảng 2D, cao nhiều nhất 32 điểm ảnh và rộng nhiều nhất 32. Các điểm ảnh là số từ 0 đến 255, nguyên hay không cũng được.
- Trả về các trọng số $K$, một mảng có kích thước `(3, 3)`. `K[0, 0]` là trọng số ở góc trên bên trái, và `K[0, 2]` là trọng số ở góc trên bên phải.

`solve` chạy một lần cho mỗi bộ lọc ẩn, và mỗi lần chạy đó được gọi `act` một lần.

## Cách chấm

Bộ chấm lần lượt đặt 200 bộ lọc khác nhau vào sau `act`, trong bốn test, mỗi test 50 bộ lọc. Một bộ lọc được tính là tìm ra khi cả chín trọng số của bạn đều lệch không quá 0.02 so với trọng số thật. Bạn đạt khi tìm ra cả 200 bộ lọc.

Nếu bạn gọi lần thứ hai, hoặc gửi một ảnh không theo các quy tắc trên, mọi thứ dừng lại với một thông báo lỗi. Dòng cuối của thông báo cho biết sai ở đâu.

## Ví dụ

Ở đây, các trọng số đằng sau `act` là `[[0, 0, 0], [0, 0, 1], [0, 0, 0]]`:

```python
act(np.array([[10, 20, 30], [40, 50, 60]]))
# [[20. 30.  0.]
#  [50. 60.  0.]]
```

Chỉ có trọng số bên phải khác 0, nên mỗi điểm ảnh nhận giá trị của điểm lân cận bên phải nó.

<!-- hints -->
Khi nào một tổng chỉ cho thấy đúng một trọng số?

<!-- hint -->
Một điểm ảnh có mặt trong những tổng nào, và đi với trọng số nào?
<!-- /hints -->
