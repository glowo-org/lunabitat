Chỉ một **hot pixel**, tức một điểm hỏng trên cảm biến lúc nào cũng cho giá trị quá sáng, là đủ làm hỏng [min–max stretch](concept:min-max-stretch): mọi giá trị khác bị dồn về sát 0. **Percentile stretch** bỏ qua những giá trị quá nhỏ hoặc quá lớn: đưa [phân vị (percentile)](concept:percentile) thứ $p$ về 0, phân vị thứ $(100 - p)$ về 1, còn phần nằm ngoài thì [clip](concept:clip) về 0 hoặc 1.

![Khung đỏ: hot pixel. Nó làm ảnh sau min–max stretch gần như đen; percentile stretch ($p = 2$) clip nó về 1, và ngôi nhà hiện rõ.](figure:hot_pixel)

$$
\mathrm{lo} = \operatorname{percentile}(\texttt{image}, p) \qquad \mathrm{hi} = \operatorname{percentile}(\texttt{image}, 100 - p)
$$

$$
\texttt{out} = \operatorname{clip}\!\left(\frac{\texttt{image} - \mathrm{lo}}{\mathrm{hi} - \mathrm{lo}},\ 0,\ 1\right)
$$

Điều quan trọng là có bao nhiêu hot pixel, chứ không phải chúng sáng đến mức nào. Khi chúng chiếm chưa tới khoảng $p$ phần trăm số điểm ảnh, $\mathrm{hi}$ vẫn nằm trong vùng giá trị bình thường, còn các hot pixel bị clip về 1.

Phân vị được tính theo mặc định của numpy (nội suy tuyến tính), tức là `np.percentile(image, p)`. Nếu $\mathrm{hi} = \mathrm{lo}$, trả về toàn số 0.

## Nhiệm vụ

```python
def solve(image: np.ndarray, p: float) -> np.ndarray
```

- `image` có kích thước `(H, W)`, giá trị thực, $1 \le H, W \le 2048$; $0 \le p < 50$.
- Trả về ảnh sau khi stretch, kích thước `(H, W)`.

## Ví dụ

```python
image = np.arange(100, dtype=float)[None, :]   # 0, 1, …, 99 ...
image[0, -1] = 1000                            # ... with one hot pixel at the end
solve(image, 0)[0, 50]   # 0.05: lo = 0, hi = 1000, everything is squashed near 0
solve(image, 5)[0, 50]   # ≈ 0.506: lo = 4.95, hi = 94.05, the hot pixel is clipped to 1
```
