**Bộ lọc hộp (box filter)** thay mỗi điểm ảnh bằng trung bình của cửa sổ $(2r+1) \times (2r+1)$ quanh nó. Cộng trực tiếp từng cửa sổ thì tốn $O(H \cdot W \cdot r^2)$, quá chậm khi $r$ lớn. Chỉ cần một bảng tổng, gọi là [ảnh tích phân (integral image)](concept:integral-images), là tính được tổng của bất kỳ hình chữ nhật nào trong $O(1)$. Nhờ vậy, lọc cả ảnh chỉ tốn $O(H \cdot W)$, dù $r$ là bao nhiêu. Bộ phát hiện khuôn mặt Viola–Jones cũng dùng mẹo này.

Ở gần biên, cửa sổ bị mép ảnh cắt bớt, và trung bình **chỉ tính trên các điểm ảnh nằm trong ảnh**.

![Hai cửa sổ với $r = 1$. Cửa sổ xanh dương còn nguyên. Cửa sổ cam bị cắt ở góc ảnh: khi tính trung bình thì chia cho 4, không phải cho 9.](figure:two_windows)

## Nhiệm vụ

```python
def solve(image: np.ndarray, r: int) -> np.ndarray
```

- `image` có kích thước `(H, W)`, giá trị trong $[0, 1]$ (ở Ví dụ là các số nguyên nhỏ), $1 \le H, W \le 2000$; $0 \le r \le 200$.
- Trả về ảnh đã lọc, kích thước `(H, W)`.

## Ví dụ

```python
image = np.array([[1, 2, 3], [4, 5, 6]], float)
solve(image, 1)  # [[3, 3.5, 4], [3, 3.5, 4]]
```

## Ghi chú

Hãy thêm vào bảng một hàng số 0 ở trên cùng và một cột số 0 ở ngoài cùng bên trái, nếu không thì các cửa sổ chạm mép trên hoặc mép trái sẽ cho kết quả sai. Kể cả khi đã có bảng, dùng vòng lặp Python qua từng điểm ảnh vẫn quá chậm với những ảnh lớn nhất.

Trung bình là loại đơn giản nhất trong các [thống kê cục bộ (local statistics)](concept:local-statistics).
