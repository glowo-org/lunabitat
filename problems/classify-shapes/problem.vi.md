Mỗi ảnh có một hình tô đặc, thuộc một trong ba lớp (class): **hình tròn** (lớp 0), **hình vuông** (lớp 1) hoặc **tam giác đều** (lớp 2), với vị trí, kích thước và góc xoay ngẫu nhiên. Hãy phân loại chúng.

Bài này không cần học máy. Hãy đo một đại lượng không đổi khi vị trí, kích thước hay góc xoay thay đổi, tức là một **đặc trưng bất biến (invariant feature)**: chỉ một đặc trưng tốt thuộc loại này cũng có thể thay cho một mô hình đã huấn luyện. Tỉ lệ giữa hai diện tích là một đặc trưng như vậy: hãy nghĩ xem mỗi hình lấp đầy bao nhiêu phần bên trong đường tròn bao quanh nhỏ nhất, với tâm là trọng tâm (centroid) của hình.

![Mỗi lớp ở hai kích thước và hai góc xoay, trong đường tròn nhỏ nhất chứa trọn hình, với tâm là trọng tâm của hình (dấu chấm). Phần màu xanh chiếm bao nhiêu bên trong đường tròn chỉ phụ thuộc vào lớp.](figure:same_share)

## Nhiệm vụ

```python
def solve(masks: np.ndarray) -> np.ndarray
```

- `masks` có kích thước `(B, H, W)`, kiểu `bool`, mỗi ảnh một hình, $1 \le B \le 200$, $64 \le H, W \le 256$. Bề ngang mỗi hình ít nhất là 20 điểm ảnh.
- Trả về một mảng số nguyên kích thước `(B,)` chứa số thứ tự lớp của từng ảnh.

## Cách chấm

Một test đạt nếu độ chính xác ít nhất là 95%.

## Ghi chú

Các hình được tạo từ điểm ảnh, nên ngay cả một đặc trưng bất biến cũng thay đổi chút ít giữa các ảnh. Hãy chừa khoảng cho sự thay đổi đó khi bạn tách các lớp.
