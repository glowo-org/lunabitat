---
title: Histogram Equalization
---
Trong ảnh chụp một căn phòng tối có một ngọn đèn, gần như mọi điểm ảnh (pixel) dồn vào vài mức xám tối, nên rất khó nhìn ra chi tiết. Trong một ảnh nhợt nhạt, chúng dồn vào vài mức ở giữa. **Cân bằng histogram** (histogram equalization) kéo các mức bị dồn đó ra xa nhau.

![Một căn phòng tối tí hon có một ngọn đèn. Giữa: các mức được giãn đều nhau cho phủ hết khoảng từ 0 đến 255. Ngọn đèn chiếm mức 255, nên căn phòng vẫn tối. Phải: cách bạn sẽ viết.](figure:three_images)

Ảnh ở giữa đi theo một đường thẳng từ mức xám vào đến mức xám ra, như trong *Percentile Contrast Stretch*. Ở bài này, bạn thay đường thẳng bằng một đường cong, dựng lên bằng cách đếm điểm ảnh.

**Đếm.** Histogram (biểu đồ tần suất) cho biết mỗi mức xám có bao nhiêu điểm ảnh: $\mathrm{hist}[v]$ là số điểm ảnh có mức xám $v$. **Hàm phân phối tích luỹ** (cumulative distribution function, CDF) đếm các điểm ảnh có mức $v$ hoặc tối hơn: $\mathrm{cdf}[v] = \mathrm{hist}[0] + \dots + \mathrm{hist}[v]$.

![Các cột xám: histogram của căn phòng. Xanh dương: CDF của nó, có dạng bậc thang. Mỗi bậc cao đúng bằng cột nằm dưới nó.](figure:staircase)

Đường bậc thang này chính là đường cong ta cần. Chỉ còn việc chỉnh độ cao của nó cho chạy từ 0 đến 255.

**Chỉnh độ cao.** Gọi $N$ là số điểm ảnh, còn $\mathrm{cdf}_\text{min}$ là giá trị **nhỏ nhất khác 0** của $\mathrm{cdf}$, tức số điểm ảnh ở mức tối nhất của ảnh (số 3 màu tím trong hình trên). Mỗi điểm ảnh $v$ trở thành

$$
\operatorname{round}\!\left(\frac{\mathrm{cdf}[v] - \mathrm{cdf}_\text{min}}{N - \mathrm{cdf}_\text{min}} \cdot 255\right)
$$

![Trái: vẫn đường bậc thang đó, sau khi chỉnh độ cao. Xanh lá: giá trị ra của từng mức xám trong căn phòng. Phải: các cột của histogram giữ nguyên chiều cao, chỉ dời chỗ.](figure:curve_and_result)

Nhiều điểm ảnh có mức 60, nên đường cong lên rất cao ở đó: mức 40 và mức 60 vốn cách nhau 20, giờ cách nhau 105. Chỉ có 3 điểm ảnh ở mức 180, nên mức 100 và mức 180 lại gần nhau hơn: từ cách 80 xuống còn 45.

- **Vì sao phải trừ $\mathrm{cdf}_\text{min}$?** Để các điểm ảnh tối nhất thành 0. Nếu không trừ, chúng sẽ thành $3/20 \cdot 255 \approx 38$, và trong ảnh không còn chỗ nào đen hẳn.
- **Làm tròn.** $\operatorname{round}(x)$ là $\lfloor x + 0.5 \rfloor$: phần lẻ đúng bằng một nửa thì luôn làm tròn lên, nên 42.5 thành 43. Còn `np.round` làm tròn một nửa về số chẵn gần nhất, ở đây là 42.
- **Mọi điểm ảnh bằng nhau.** Khi đó $N = \mathrm{cdf}_\text{min}$ và công thức chia cho 0: hãy trả về ảnh nguyên như cũ.

## Nhiệm vụ

```python
def solve(image: np.ndarray) -> np.ndarray
```

- `image` có kích thước `(H, W)`, dtype `uint8`, $1 \le H, W \le 2048$.
- Trả về một mảng `uint8` kích thước `(H, W)`; mọi điểm ảnh phải khớp chính xác.

## Ví dụ

```python
image = np.array([[52, 55], [61, 52]], np.uint8)
solve(image)  # [[0, 128], [255, 0]]
```

Hai điểm ảnh có mức tối nhất là 52, nên $\mathrm{cdf}_\text{min} = 2$. Ba điểm ảnh có mức 55 hoặc tối hơn, nên 55 trở thành $\frac{3 - 2}{4 - 2} \cdot 255 = 127.5$, làm tròn thành 128 (`np.round` cũng cho 128, vì 128 là số chẵn).

## Ghi chú

Giá trị ra chỉ phụ thuộc vào mức xám. Vậy hãy tính sẵn 256 giá trị ra một lần, đặt vào một **bảng tra** (lookup table), tức một mảng mà phần tử thứ $v$ là giá trị ra của mức $v$. Rồi áp bảng cho cả ảnh bằng `lut[image]`, thay vì xử lý từng điểm ảnh. Với các mức tối hơn điểm ảnh tối nhất, công thức cho số âm, nhưng không điểm ảnh nào đọc đến các phần tử đó.
