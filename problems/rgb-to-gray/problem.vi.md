Phần lớn thuật toán kinh điển chỉ làm việc trên một kênh, nên bước đầu tiên của nhiều quy trình xử lý ảnh là đổi ảnh màu sang ảnh xám. **Luma** theo chuẩn ITU-R BT.601 cho mỗi kênh một trọng số, tuỳ mắt người nhạy với màu đó đến đâu: xanh lá lớn nhất, xanh dương nhỏ nhất. Nếu chỉ lấy trung bình cộng, đỏ thuần, xanh lá thuần và xanh dương thuần sẽ ra cùng một mức xám.

Với một điểm ảnh có ba kênh $R, G, B$ (số nguyên 0–255), mức xám là

```
Y = (299 * R + 587 * G + 114 * B + 500) // 1000
```

(tính bằng số nguyên: đây là $0.299 R + 0.587 G + 0.114 B$ làm tròn đến số nguyên gần nhất, đúng nửa thì làm tròn lên).

![Ba màu trong phần Ví dụ và một màu tím. Mỗi thanh cộng dồn ba kênh đã nhân trọng số: độ dài của nó, trên thang 255, là mức xám $Y$.](figure:weights)

## Nhiệm vụ

```python
def solve(image: np.ndarray) -> np.ndarray
```

- `image` có kích thước `(H, W, 3)`, dtype `uint8`, các kênh theo thứ tự **RGB**, $1 \le H, W \le 2048$.
- Trả về một mảng `uint8` kích thước `(H, W)`.

## Ví dụ

```python
image = np.array([[[255, 0, 0], [0, 255, 0], [0, 0, 255]]], np.uint8)
solve(image)  # [[76, 150, 29]]
```

## Ghi chú

Trước khi chia, tổng có thể lên tới 255 500: quá lớn với `uint8`, và với cả kiểu 16 bit. Khi bị tràn số (overflow), mảng numpy quay vòng (wrap around) mà không báo lỗi, nên hãy đổi sang một kiểu đủ rộng trước khi nhân.
