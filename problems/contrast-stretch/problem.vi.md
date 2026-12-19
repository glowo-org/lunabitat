---
title: Percentile Contrast Stretch
---
Ảnh X-quang, ảnh nhiệt và ảnh chụp đêm thường chỉ dùng một dải mức xám hẹp, nên trông nhợt nhạt. **Giãn tương phản** (contrast stretch) kéo dải hẹp đó ra cho phủ hết khoảng từ 0 (đen) đến 1 (trắng).

![Một ảnh nhợt nhạt và hai cách giãn nó. Đỏ: một **điểm ảnh nóng** (hot pixel), tức điểm ảnh bị lỗi trên cảm biến, báo giá trị sáng quá mức. Giữa: giá trị nhỏ nhất thành 0, lớn nhất thành 1. Phải: cách giãn bạn sẽ viết.](figure:three_images)

Mỗi cách giãn chọn hai mức xám: $\mathrm{lo}$ thành 0, $\mathrm{hi}$ thành 1, còn các mức ở giữa đi theo một đường thẳng. Mọi mức thấp hơn $\mathrm{lo}$ đều thành 0, mọi mức cao hơn $\mathrm{hi}$ đều thành 1: các giá trị đó bị **cắt** (clip).

![Xanh dương: đường thẳng vừa nói. Xám: số điểm ảnh ở mỗi mức. Xanh lá: giá trị ra của mọi điểm ảnh, trừ điểm ảnh nóng.](figure:two_lines)

Bên trái là **giãn min–max**: $\mathrm{lo}$ và $\mathrm{hi}$ là giá trị nhỏ nhất và lớn nhất của ảnh. Chỉ một điểm ảnh nóng đã kéo $\mathrm{hi}$ sang tận bên phải, khiến mọi điểm ảnh khác đều tối. Bên phải là **giãn theo phân vị** (percentile stretch) với $p = 5$: $\mathrm{lo}$ là phân vị thứ 5, $\mathrm{hi}$ là phân vị thứ 95. Trong dãy giá trị đã sắp xếp, hai phân vị này nằm cách hai đầu một chút, nên ở một ảnh lớn, một điểm ảnh nóng hầu như không làm chúng xê dịch.

**Phân vị** (percentile). Sắp xếp các giá trị từ nhỏ đến lớn. Phân vị thứ $p$ là giá trị bạn gặp khi đi được $p$ phần trăm dãy: phân vị thứ 0 là giá trị nhỏ nhất, thứ 100 là giá trị lớn nhất.

![Dãy đã sắp xếp 10, 20, 40, 50, 100, trải đều từ 0 đến 100 phần trăm. Tím: $\mathrm{lo}$ và $\mathrm{hi}$ khi $p = 10$, tức phân vị thứ 10 và thứ 90.](figure:percentile_of_a_list)

Phân vị thứ 10 nằm ở $10 / 25 = 0.4$ quãng đường từ chấm thứ nhất sang chấm thứ hai, nên giá trị của nó cũng nằm ở 0.4 quãng đường từ 10 đến 20, tức là 14. Đây là **nội suy tuyến tính** (linear interpolation), cách mặc định của `np.percentile(image, p)`. Phép giãn bạn cần viết là

$$
\mathrm{lo} = \operatorname{percentile}(\texttt{image}, p) \qquad \mathrm{hi} = \operatorname{percentile}(\texttt{image}, 100 - p)
$$

$$
\texttt{out} = \operatorname{clip}\!\left(\frac{\texttt{image} - \mathrm{lo}}{\mathrm{hi} - \mathrm{lo}},\ 0,\ 1\right)
$$

Nếu $\mathrm{hi} = \mathrm{lo}$, trả về toàn số 0.

## Nhiệm vụ

```python
def solve(image: np.ndarray, p: float) -> np.ndarray
```

- `image` có kích thước `(H, W)`, giá trị thực, $1 \le H, W \le 2048$; $0 \le p < 50$.
- Trả về ảnh đã giãn, kích thước `(H, W)`.

## Ví dụ

```python
image = np.arange(100, dtype=float)[None, :]   # 0, 1, …, 99 ...
image[0, -1] = 1000                            # ... with one hot pixel at the end
solve(image, 0)[0, 50]   # 0.05: lo = 0, hi = 1000, everything is squashed near 0
solve(image, 5)[0, 50]   # ≈ 0.506: lo = 4.95, hi = 94.05, the hot pixel is clipped to 1
```

Ở lần gọi thứ hai, giữa 100 giá trị đã sắp xếp có 99 bước, và 5 phần trăm của 99 là 4.95. Dãy bắt đầu bằng $0, 1, 2, \dots$, nên $\mathrm{lo} = 4.95$. Khi đó 50 trở thành $(50 - 4.95) / (94.05 - 4.95) \approx 0.506$.
