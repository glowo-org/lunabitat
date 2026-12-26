Làm mờ (smoothing) thay mỗi điểm ảnh bằng trung bình có trọng số của các điểm ảnh quanh nó, nhờ vậy nhiễu giảm đi. Bộ trọng số thường dùng là **kernel Gauss (Gaussian kernel)**: điểm ở giữa có trọng số lớn nhất, điểm lân cận càng xa thì trọng số càng nhỏ, và hướng nào cũng như nhau. Hãy dựng một kernel như vậy.

Với `size` lẻ và $r = \lfloor \texttt{size} / 2 \rfloor$, kernel khi chưa chuẩn hoá là

$$
g[i, j] = \exp\!\left(-\frac{(i - r)^2 + (j - r)^2}{2\sigma^2}\right) \qquad \text{với } i, j \in [0, \texttt{size})
$$

Hãy trả về kernel **đã chuẩn hoá (normalised)**, tức là có tổng các phần tử bằng 1: khi đó, làm mờ không khiến ảnh sáng lên hay tối đi.

![Hai kernel 5×5 (số đã làm tròn), ô càng sáng thì trọng số càng lớn; các cột bên dưới là hàng giữa của mỗi kernel. Cả hai kernel đều có tổng bằng 1; $\sigma$ lớn hơn thì trọng số trải rộng hơn.](figure:two_widths)

## Nhiệm vụ

```python
def solve(size: int, sigma: float) -> np.ndarray
```

- `size` là số lẻ, $1 \le \texttt{size} \le 101$; $0.1 \le \sigma \le 50$.
- Trả về một mảng kích thước `(size, size)`.

## Ví dụ

```python
solve(3, 1.0)
# [[0.0751, 0.1238, 0.0751],
#  [0.1238, 0.2042, 0.1238],
#  [0.0751, 0.1238, 0.0751]]   (rounded)
```

## Ghi chú

Hệ số $1 / (2\pi\sigma^2)$ trong sách giáo khoa không chuẩn hoá được kernel này: nó đúng cho cả hàm Gauss liên tục, chứ không đúng cho một số ít giá trị lấy mẫu từ hàm đó.

Kernel Gauss là một [bộ lọc tách được (separable filter)](concept:separable-filters), nhờ vậy làm mờ bằng nó tốn ít phép tính. Bài tiếp theo: *Separable Gaussian Blur*.
