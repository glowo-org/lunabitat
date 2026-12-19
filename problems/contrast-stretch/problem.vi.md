Một bức ảnh chụp trong ánh sáng yếu chỉ dùng vài mức xám, tất cả nằm sát nhau. Phép **kéo giãn** (stretch) trải chúng ra: mức tối nhất thành 0, mức sáng nhất thành 1, còn các mức ở giữa giữ nguyên thứ tự và tỉ lệ khoảng cách giữa chúng. Nhờ vậy một bức ảnh xỉn màu trở nên dễ nhìn hơn. Các chương trình cũng làm việc này trước khi so sánh những bức ảnh chụp trong ánh sáng khác nhau.

Phép **kéo giãn min–max** lấy giá trị nhỏ nhất và giá trị lớn nhất của ảnh làm hai đầu. Chỉ một pixel lỗi là đủ làm hỏng nó. **Pixel nóng** (hot pixel) là một điểm hỏng trên cảm biến, lúc nào cũng cho giá trị sáng quá mức. Hãy nhìn xem nó gây ra chuyện gì, và nhìn phép kéo giãn của bài này ở bên phải:

![Cùng một bức ảnh ba lần, pixel nóng nằm trong khung đỏ. Kéo giãn min–max: chỉ pixel nóng có màu trắng, mọi thứ khác gần như đen. Kéo giãn theo phân vị (phần tiếp theo, ở đây với $p = 2$): pixel nóng cũng chỉ là màu trắng, và ngôi nhà hiện rõ.](figure:hot_pixel)

Phép **kéo giãn theo phân vị** (percentile stretch) không lấy các giá trị cực trị làm hai đầu. Nó chọn $\mathrm{lo}$ sao cho khoảng $p$ phần trăm số pixel tối hơn, và chọn $\mathrm{hi}$ sao cho khoảng $p$ phần trăm số pixel sáng hơn.

Các hình về bức ảnh dùng thang quen thuộc từ 0 (đen) đến 255 (trắng). `image` của bạn có thể chứa số thực bất kỳ.

![Biểu đồ tần suất (histogram) của bức ảnh: cột càng cao thì càng nhiều pixel có mức xám ở gần đó. Thêm một pixel nóng thì max nhảy lên 255, còn $\mathrm{lo}$ và $\mathrm{hi}$ vẫn ở nguyên chỗ cũ. Ở đây $p = 2$.](figure:ranges)

**Hai đầu.** Chúng là hai phân vị của toàn bộ giá trị trong ảnh:

$$
\mathrm{lo} = \operatorname{percentile}(\texttt{image}, p) \qquad \mathrm{hi} = \operatorname{percentile}(\texttt{image}, 100 - p)
$$

Để tìm một phân vị, hãy sắp xếp $N = H \cdot W$ giá trị theo thứ tự tăng dần và đánh số vị trí của chúng từ $0$ đến $N - 1$. Phân vị thứ $p$ là giá trị ở vị trí $(N - 1)\,p / 100$. Khi vị trí này rơi vào giữa hai vị trí nguyên, hãy đọc giá trị trên đoạn thẳng nối hai giá trị kề bên (nội suy tuyến tính, linear interpolation). Đây là cách tính mặc định của numpy, `np.percentile(image, p)`.

Chẳng hạn, lấy năm giá trị 2, 4, 7, 8, 12 và $p = 10$. Vị trí là $4 \cdot 0.1 = 0.4$, tức là đi được 0.4 quãng đường từ 2 đến 4. Vậy $\mathrm{lo} = 2 + 0.4 \cdot 2 = 2.8$. Với $\mathrm{hi}$, dùng $100 - p = 90$: vị trí $4 \cdot 0.9 = 3.6$, nên $\mathrm{hi} = 8 + 0.6 \cdot 4 = 10.4$.

![Năm giá trị đã sắp xếp. Vị trí 0.4 cho $\mathrm{lo} = 2.8$ (xanh dương), và vị trí 3.6 cho $\mathrm{hi} = 10.4$ (cam).](figure:between_positions)

**Phép kéo giãn.** Đưa $\mathrm{lo}$ về 0 và $\mathrm{hi}$ về 1, ở giữa là một đường thẳng. Phần nằm ngoài bị **cắt** (clip): dưới $\mathrm{lo}$ thì thành 0, trên $\mathrm{hi}$ thì thành 1.

$$
\texttt{out} = \operatorname{clip}\!\left(\frac{\texttt{image} - \mathrm{lo}}{\mathrm{hi} - \mathrm{lo}},\ 0,\ 1\right)
$$

![Mỗi phép kéo giãn là một đồ thị, vẽ trên biểu đồ tần suất của bức ảnh có pixel nóng. Phép kéo giãn theo phân vị (xanh lá) đi lên ở đúng chỗ có các pixel, và nằm ngang ở dưới $\mathrm{lo}$ và trên $\mathrm{hi}$. Phép kéo giãn min–max (nét đứt) đi lên chậm, từ giá trị nhỏ nhất đến tận pixel nóng.](figure:stretch_line)

**Không có khoảng nào để kéo.** Nếu $\mathrm{hi} = \mathrm{lo}$ thì không có gì để kéo giãn, và công thức sẽ chia cho 0. Khi đó hãy trả về toàn số 0. Điều này xảy ra khi mọi pixel có cùng một giá trị. Nó cũng có thể xảy ra khi chỉ vài pixel khác với phần còn lại.

## Nhiệm vụ

```python
def solve(image: np.ndarray, p: float) -> np.ndarray
```

- `image` có kích thước `(H, W)`, giá trị thực, $1 \le H, W \le 2048$; $0 \le p < 50$.
- Trả về ảnh đã kéo giãn, kích thước `(H, W)`.

## Ví dụ

```python
image = np.arange(100, dtype=float)[None, :]   # 0, 1, …, 99 ...
image[0, -1] = 1000                            # ... with one hot pixel at the end
solve(image, 0)[0, 50]   # 0.05: lo = 0, hi = 1000, everything is squashed near 0
solve(image, 5)[0, 50]   # ≈ 0.506: lo = 4.95, hi = 94.05, the hot pixel is clipped to 1
```

Với $p = 0$, hai đầu là giá trị nhỏ nhất và giá trị lớn nhất: đây chính là phép kéo giãn min–max. Với $p = 5$, pixel nóng không còn quyết định thang giá trị nữa.

## Ghi chú

Phép kéo giãn này chỉ bỏ qua được các pixel lỗi khi chúng ít: dưới khoảng $p$ phần trăm của ảnh ở mỗi đầu. Nhưng mọi pixel tốt nằm ngoài $\mathrm{lo}$ hoặc $\mathrm{hi}$ cũng bị cắt, và chi tiết của nó mất đi. Vì vậy $p$ thường nhỏ, 1 hoặc 2.
