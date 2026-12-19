Hãy nghĩ đến một bức ảnh chụp ban đêm. Các pixel của nó chỉ dùng vài mức xám tối, còn mọi mức sáng hơn đều bỏ trống. Ngôi nhà và cái cây có trong ảnh, nhưng các mức xám của chúng nằm sát nhau đến mức bạn gần như không nhìn ra. Phép **cân bằng biểu đồ tần suất** (histogram equalization) trải các mức xám ra, sao cho mức tối nhất thành 0 và mức sáng nhất thành 255. Đây là bước đầu thường gặp với ảnh X-quang và với ảnh tối hay ảnh có sương mù, trước khi con người hoặc chương trình xem ảnh.

![Một bức ảnh tối và chính bức ảnh đó sau khi cân bằng. Dưới mỗi ảnh là biểu đồ tần suất (histogram) của nó: với mỗi mức xám từ 0 đến 255, một cột đếm số pixel có mức đó.](figure:night_scene)

Mỗi mức nên dời đi bao xa? Ý tưởng là dành nhiều chỗ nhất cho những mức có nhiều pixel. Có ba bước: đếm pixel, cộng dồn các số đếm, rồi đọc các mức mới từ những tổng đó.

**Đếm.** Gọi $N$ là số pixel của ảnh. **Biểu đồ tần suất** $\mathrm{hist}[v]$ là số pixel có giá trị $v$, với mỗi $v$ từ 0 đến 255.

**Cộng dồn.** Bây giờ hãy đi qua các mức từ tối đến sáng, vừa đi vừa cộng dồn. Kết quả là **hàm phân phối tích luỹ** (cumulative distribution function), gọi tắt là CDF, ở đây tính bằng số pixel:

$$
\mathrm{cdf}[v] = \mathrm{hist}[0] + \mathrm{hist}[1] + \dots + \mathrm{hist}[v]
$$

Vậy $\mathrm{cdf}[v]$ cho biết có bao nhiêu pixel mang giá trị $v$ hoặc tối hơn. Vẽ theo các mức xám, nó là một cầu thang. Mỗi mức có trong ảnh là một bậc, và bậc đó cao đúng bằng cột của mức ấy. Bậc cuối cùng lên tới $N$.

Đây là một ảnh nhỏ gồm 20 pixel để bạn tính theo bằng tay.

![Một ảnh có $N = 20$ pixel, biểu đồ tần suất và CDF của nó. Các cột 5, 6, 4, … trở thành các bậc của cầu thang: 5, rồi $5 + 6 = 11$, rồi $11 + 4 = 15$, cứ thế cho đến 20.](figure:count_and_add)

**Đọc các mức mới.** Hãy nhìn lại cầu thang đó, giờ có thêm một thang đo thứ hai ở bên phải, màu xanh lá. Bắt đầu từ một mức, đi lên đến đỉnh bậc của nó, rồi đi ngang sang thang đo xanh lá. Ở đó bạn đọc được mức mới.

![Cầu thang của ảnh nhỏ biến một mức vào (xanh dương) thành một mức ra (xanh lá): 40 trở thành 102. Số 0 xanh lá nằm ngang với đỉnh bậc đầu tiên, không phải ở mặt sàn, còn số 255 xanh lá nằm ngang với đỉnh bậc cuối cùng.](figure:levels_in_and_out)

Hãy nhìn độ cao của đỉnh các bậc. Bậc đầu tiên, ở mức tối nhất, có độ cao $\mathrm{cdf}_\text{min}$: giá trị **nhỏ nhất khác 0** của $\mathrm{cdf}$. Bậc cuối cùng, ở mức sáng nhất, có độ cao $N$. Ta muốn bậc đầu thành 0 và bậc cuối thành 255. Vậy hãy trừ đi $\mathrm{cdf}_\text{min}$, chia cho $N - \mathrm{cdf}_\text{min}$, rồi nhân với 255. Mỗi pixel có giá trị $v$ trở thành

$$
\operatorname{round}\!\left(\frac{\mathrm{cdf}[v] - \mathrm{cdf}_\text{min}}{N - \mathrm{cdf}_\text{min}} \cdot 255\right), \qquad \operatorname{round}(x) = \lfloor x + 0.5 \rfloor
$$

Với phép $\operatorname{round}$ này, một số nằm đúng chính giữa hai số nguyên được làm tròn lên.

Trong ảnh nhỏ, $\mathrm{cdf}_\text{min} = 5$ và $N = 20$. Mức 40 có $\mathrm{cdf}[40] = 11$, nên nó trở thành $\frac{11 - 5}{20 - 5} \cdot 255 = 102$, đúng như trong hình.

Hãy xem các cột đi đâu. Mức 40 có nhiều pixel, nên bậc của nó cao, và nó rơi xuống cách xa mức đứng trước. Mức 80 chỉ có một pixel, nên nó rơi xuống gần mức đứng trước.

![Biểu đồ tần suất của ảnh nhỏ trước (xanh dương) và sau (xanh lá), cả hai trên khoảng từ 0 đến 255. Mỗi cột giữ nguyên chiều cao và dời đến mức mới của nó.](figure:bars_move)

**Chỉ có một mức.** Nếu mọi pixel bằng nhau, cầu thang chỉ có một bậc, nên $\mathrm{cdf}_\text{min} = N$ và công thức sẽ chia cho 0. Không có gì để trải ra cả: hãy trả về ảnh giữ nguyên.

## Nhiệm vụ

```python
def solve(image: np.ndarray) -> np.ndarray
```

- `image` có kích thước `(H, W)`, dtype `uint8`, $1 \le H, W \le 2048$.
- Trả về một mảng `uint8` kích thước `(H, W)`; mọi pixel phải khớp chính xác.

## Ví dụ

```python
image = np.array([[52, 55], [61, 52]], np.uint8)
solve(image)  # [[0, 128], [255, 0]]
```

Mức 52 xuất hiện hai lần, 55 và 61 mỗi mức một lần, nên CDF lần lượt là 2, 3, 4 và $\mathrm{cdf}_\text{min} = 2$. Mức 55 trở thành $\frac{3 - 2}{4 - 2} \cdot 255 = 127.5$, làm tròn lên thành 128.

## Ghi chú

Hai pixel có cùng giá trị thì luôn nhận cùng một giá trị mới. Vậy hãy tính mức mới một lần cho mỗi giá trị trong 256 giá trị, lưu chúng vào một bảng tra (lookup table), rồi áp bảng đó lên cả ảnh cùng một lúc bằng `lut[image]`. Một vòng lặp Python đi qua từng pixel thì quá chậm.

Cẩn thận với `np.round`: nó đưa một số có phần lẻ đúng bằng 0.5 về số nguyên *chẵn* gần nhất, nên 0.5 thành 0. Ở đây 0.5 phải thành 1.
