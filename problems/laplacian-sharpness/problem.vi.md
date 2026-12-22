Bức ảnh này có nét không? Ở ảnh nét, độ sáng có những bước nhảy đột ngột; ở ảnh mờ, độ sáng chỉ thay đổi từ từ. Cách trả lời kinh điển bằng một con số, dùng để lấy nét tự động (autofocus) và để loại những khung hình mờ: áp dụng **Laplacian** rồi đo xem kết quả biến thiên nhiều hay ít.

Laplacian cho đáp ứng (response) khác 0 ở chỗ độ sáng thay đổi không đều, và cho 0 ở vùng phẳng hay vùng sáng dần đều. Khi ảnh bị mờ, một bước nhảy đột ngột trở thành một đoạn sáng dần, nên các đáp ứng nhỏ lại và [phương sai (variance)](concept:variance) của chúng giảm.

![Cùng một cạnh (edge), lúc nét và lúc mờ: một hàng điểm ảnh, dưới mỗi điểm ảnh bên trong là đáp ứng của nó. Các hàng phía trên và phía dưới cũng giống hệt.](figure:one_edge)

[Trượt](concept:cross-correlation) kernel Laplacian 3×3 `[[0, 1, 0], [1, -4, 1], [0, 1, 0]]` chỉ trên các điểm ảnh **bên trong** (các hàng $1, \dots, H-2$, các cột $1, \dots, W-2$), không thêm phần đệm (padding), rồi trả về phương sai tổng thể (population variance), tức là chia cho số phần tử, của các đáp ứng.

## Nhiệm vụ

```python
def solve(images: np.ndarray) -> np.ndarray
```

- `images` có kích thước `(B, H, W)`, giá trị trong $[0, 1]$, $1 \le B \le 50$, $3 \le H, W \le 1024$.
- Trả về một mảng `(B,)`: phương sai Laplacian của từng ảnh.

## Ví dụ

```python
flat = np.full((5, 5), 0.5)
checker = (np.indices((5, 5)).sum(0) % 2).astype(float)
solve(np.stack([flat, checker]))   # [0, 15.802…]: the responses are ±4, five of one sign and four of the other
```

## Ghi chú

Đáp ứng tại một điểm ảnh bên trong là $\text{trên} + \text{dưới} + \text{trái} + \text{phải} - 4 \cdot \text{giữa}$: bốn lát cắt (slice) lệch nhau của ảnh, không cần vòng lặp.

Con số này còn phụ thuộc vào cảnh chụp: ảnh nét chụp một bức tường trơn cũng cho kết quả thấp.
