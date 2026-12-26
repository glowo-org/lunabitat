**Phép mở (opening)** làm sạch một mặt nạ (mask) nhị phân: nó xoá các đốm nhỏ và những phần mảnh, tức là mọi chỗ không chứa nổi một hình vuông nhỏ, và giữ lại phần còn lại. Trước hết, **phép co (erosion)** làm mọi hình nhỏ đi, nên những phần đó biến mất; sau đó, **phép giãn (dilation)** cho những gì còn lại nở ra như cũ. Cả hai phép đều xét cùng một cửa sổ quanh mỗi điểm ảnh, là hình vuông $(2r+1) \times (2r+1)$ (phần tử cấu trúc, structuring element).

- **Phép co**: một điểm ảnh bằng 1 nếu *mọi* điểm ảnh trong cửa sổ của nó bằng 1.
- **Phép giãn**: một điểm ảnh bằng 1 nếu có *ít nhất một* điểm ảnh trong cửa sổ của nó bằng 1.

Ở cả hai phép, những vị trí của cửa sổ nằm ngoài ảnh đều được **bỏ qua**: chúng không bao giờ làm một điểm ảnh thành 0 ở phép co, hay thành 1 ở phép giãn. Vì vậy, với $r = 1$, một dải dày 2 điểm ảnh vẫn còn nếu nằm sát biên, nhưng biến mất nếu nằm giữa ảnh.

![Ví dụ bên dưới, $r = 1$. Hình vuông chỉ đặt vừa ở một chỗ (viền tím), nên sau phép co chỉ còn một điểm ảnh. Từ điểm ảnh đó, khối vuông nở lại như cũ, còn cái đuôi (nét đứt) thì không.](figure:three_steps)

## Nhiệm vụ

```python
def solve(mask: np.ndarray, r: int) -> np.ndarray
```

- `mask` có kích thước `(H, W)`, dtype `bool`, $1 \le H, W \le 1024$; $0 \le r \le 24$.
- Trả về mặt nạ sau phép mở, kiểu boolean, kích thước `(H, W)`.

## Ví dụ

```python
mask = np.array([[0, 0, 0, 0, 0],
                 [0, 1, 1, 1, 0],
                 [0, 1, 1, 1, 0],
                 [0, 1, 1, 1, 1],
                 [0, 0, 0, 0, 1]], bool)
solve(mask, 1)   # the 3×3 block survives, the 1-pixel tail on the right does not
```

## Ghi chú

Đệm số 0 quanh ảnh trước phép co sẽ cho kết quả sai: khi đó dải nằm sát biên cũng biến mất.

Đọc cả hình vuông ở từng điểm ảnh thì quá chậm khi $r$ lớn. Phép lấy giá trị nhỏ nhất hay lớn nhất trên một hình vuông có thể tách ra được, như ở [bộ lọc tách được (separable filter)](concept:separable-filters).
