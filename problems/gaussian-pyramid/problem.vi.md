Nhiều thuật toán (phát hiện đặc trưng, luồng quang học, trộn ảnh) xem một ảnh ở nhiều tỉ lệ. **Kim tự tháp Gauss (Gaussian pyramid)** tạo ra các tỉ lệ đó bằng cách làm mờ rồi giảm nửa kích thước, lặp đi lặp lại. Phải làm mờ trước: nếu cứ thế giảm nửa, các sọc mịn sẽ biến thành những sọc thô không hề có trong ảnh: đó là **răng cưa (aliasing)**.

![Giảm nửa mà không làm mờ thì sọc trở nên thô hơn, thậm chí còn nghiêng về phía ngược lại. Làm mờ trước thì những sọc quá mịn so với ảnh nhỏ nhoà thành màu xám.](figure:halved)

Mỗi lần giảm một tầng gồm hai bước:

1. Làm mờ bằng kernel [tách được (separable)](concept:separable-filters) có 5 trọng số `[1, 4, 6, 4, 1] / 16`, theo hàng trước rồi theo cột, với [**đệm phản chiếu (reflect padding)**](concept:boundary-handling), không lặp lại điểm ảnh ở mép (`np.pad(…, mode="reflect")`, trong OpenCV là `BORDER_REFLECT_101`).
2. Giữ lại các điểm ảnh có cả chỉ số hàng lẫn chỉ số cột là số chẵn: `blurred[::2, ::2]`.

Hãy làm như vậy `levels` lần rồi trả về ảnh cuối cùng. (Kết quả khớp với `pyrDown` của OpenCV.)

## Nhiệm vụ

```python
def solve(image: np.ndarray, levels: int) -> np.ndarray
```

- `image` có kích thước `(H, W)`, giá trị thực; $1 \le \texttt{levels} \le 6$; trước mỗi lần giảm, ảnh có ít nhất 3 điểm ảnh ở mỗi chiều; $H, W \le 2048$.
- Trả về ảnh sau `levels` lần giảm, kích thước `(ceil(H / 2^levels), ceil(W / 2^levels))` (làm tròn lên ở mỗi tầng).

## Ví dụ

```python
image = np.zeros((5, 5)); image[2, 2] = 256.0
solve(image, 1)
# [[ 4, 12,  4],
#  [12, 36, 12],
#  [ 4, 12,  4]]
```

Giá trị ở giữa là $256 \cdot (6/16)^2$. Các góc bằng 4 chứ không phải 1: do đệm phản chiếu, kernel gặp số 256 hai lần theo hàng và hai lần theo cột.
