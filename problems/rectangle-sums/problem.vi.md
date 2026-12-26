Cho một ảnh và rất nhiều truy vấn (query), mỗi truy vấn hỏi: "tổng của hình chữ nhật này là bao nhiêu?". Nhờ bảng **ảnh tích phân (integral image)**, muốn trả lời một truy vấn chỉ cần đọc bốn giá trị trong bảng, dù hình chữ nhật lớn đến đâu.

Mỗi truy vấn là $[y_0, x_0, y_1, x_1]$ và hỏi tổng của `image[y0:y1, x0:x1]` (tính cả đầu, không tính cuối, như cách cắt mảng của Python). Hình chữ nhật rỗng ($y_0 = y_1$ hoặc $x_0 = x_1$) có tổng bằng 0.

Trong bảng ở bài *Integral Image*, $S[y, x]$ là tổng của `image[:y, :x]`, tức một hình chữ nhật bắt đầu từ điểm ảnh trên cùng bên trái của ảnh. Còn hình chữ nhật của truy vấn thì có thể bắt đầu ở bất kỳ đâu.

![Truy vấn $1, 1, 3, 4$ hỏi tổng của các điểm ảnh xanh lá, bằng 14. Đọc một giá trị trong bảng, ở $y = 3$, $x = 4$, thì được cả xanh lá lẫn xanh dương: 24.](figure:one_lookup)

Đọc thêm ba giá trị nữa là chỉ còn lại phần xanh lá.

## Nhiệm vụ

```python
def solve(image: np.ndarray, rects: np.ndarray) -> np.ndarray
```

- `image` có kích thước `(H, W)`, giá trị trong $[0, 1]$ (ở Ví dụ là các số nguyên nhỏ), $1 \le H, W \le 2000$.
- `rects` có kích thước `(Q, 4)`, gồm các số nguyên với $0 \le y_0 \le y_1 \le H$, $0 \le x_0 \le x_1 \le W$, $1 \le Q \le 200\,000$.
- Trả về một mảng `(Q,)` chứa các tổng.

## Ví dụ

```python
image = np.array([[1, 2], [3, 4]], float)
rects = np.array([[0, 0, 2, 2], [1, 0, 2, 2], [0, 1, 1, 2], [1, 1, 1, 2]])
solve(image, rects)  # [10, 7, 2, 0]
```

## Ghi chú

Bảng này là một [tổng tích luỹ hai chiều (2D prefix sum)](concept:integral-images). Với 200 000 truy vấn, cắt từng hình chữ nhật ra rồi cộng thì quá chậm. Kể cả khi đã có bảng, dùng vòng lặp Python qua từng truy vấn vẫn chậm: [fancy indexing](concept:fancy-indexing) đọc bảng cho mọi truy vấn cùng một lúc.
