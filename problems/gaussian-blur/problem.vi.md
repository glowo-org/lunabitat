Hãy làm mờ một ảnh bằng kernel Gauss có độ lệch chuẩn $\sigma$, theo cách các thư viện thực tế vẫn làm: **hai lượt 1D (1D pass)**, lượt đầu theo hàng, lượt sau theo cột trên kết quả của lượt đầu. Mỗi trọng số của kernel Gauss 2D là tích của hai trọng số 1D, nên ảnh ra giống hệt như khi dùng cả kernel 2D, mà chỉ tốn một phần nhỏ số phép tính.

- Bán kính $r = \lceil 3\sigma \rceil$, nên kernel 1D có $2r + 1$ trọng số: $k[i] = \exp\!\left(-(i - r)^2 / (2\sigma^2)\right)$, đã chuẩn hoá (normalised) để có tổng bằng 1.
- [Biên ảnh](concept:boundary-handling) được **đệm phản chiếu (reflect padding)**, không lặp lại điểm ảnh ở mép (`dcba|abcd|dcba`… là sai; `dcb|abcd|cba` là đúng). Đây là `mode="reflect"` của numpy và `BORDER_REFLECT_101`, kiểu mặc định của OpenCV.

![Ví dụ bên dưới: lượt đầu trải số 1 ra dọc theo hàng của nó (xanh dương), lượt sau trải từng giá trị đó ra dọc theo cột của nó (một cột được viền cam). Hai đầu hàng là 0.0005 chứ không phải 0.0003: biên phản chiếu số 1, nên ở đó nó được tính hai lần ($2 \cdot 0.00026$).](figure:two_passes)

## Nhiệm vụ

```python
def solve(image: np.ndarray, sigma: float) -> np.ndarray
```

- `image` có kích thước `(H, W)`, giá trị thực; $0.3 \le \sigma \le 10$; $\lceil 3\sigma \rceil < \min(H, W)$ và $H, W \le 1024$.
- Trả về ảnh đã làm mờ, kích thước `(H, W)`.

## Ví dụ

```python
image = np.zeros((5, 5)); image[2, 2] = 1.0
out = solve(image, 0.5)            # r = 2, 1D kernel ≈ [0.0003, 0.1065, 0.7866, 0.1065, 0.0003]
out[2]                             # ≈ [0.0004, 0.0837, 0.6187, 0.0837, 0.0004]
```

## Ghi chú

Tích chập 2D với cả kernel $(2r+1)^2$ tốn $(2r+1)^2$ phép nhân–cộng cho mỗi điểm ảnh; hai lượt 1D chỉ tốn $2(2r+1)$. Với $\sigma = 10$, đó là 3721 so với 122: cách 2D sẽ không kịp giới hạn thời gian.

Không phải kernel nào cũng tách được như vậy. Kernel tách được gọi là [bộ lọc tách được (separable filter)](concept:separable-filters).
