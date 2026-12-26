Tổng bình phương hiệu (SSD, *Template Matching by SSD*) giả định rằng vật trong ảnh trông giống hệt như trong mẫu (template) $T$. Chỉ cần một bóng râm phủ lên vật, hoặc máy ảnh đổi độ phơi sáng (exposure), là các điểm ảnh của vật trở thành $a \cdot T + b$: khi đó SSD có thể rất lớn ở đúng vị trí cần tìm, và lại chọn một vùng gần như đều màu chỉ vì vùng đó có cùng độ sáng trung bình với mẫu. **Tương quan chéo chuẩn hoá có trừ trung bình (zero-mean normalised cross-correlation, ZNCC)**, trong OpenCV là `TM_CCOEFF_NORMED`, so sánh hoạ tiết thay vì so sánh giá trị: mỗi bên trừ đi trung bình của chính nó, rồi chia cho năng lượng (energy) của cả hai.

![Mẫu và hai cửa sổ. SSD chọn cửa sổ gần như đều màu, dù nó chỉ giống mẫu ở trung bình; ZNCC chọn bản sao tối hơn và kém tương phản hơn.](figure:shadow_or_dull)

Với mẫu $T$ có kích thước `(h, w)` và cửa sổ $P[i, j] = I[y + i, x + j]$ của ảnh tại $(y, x)$:

$$
\mathrm{zncc}[y, x] = \frac{\sum (P[i, j] - \mu_P) \cdot (T[i, j] - \mu_T)}{\sqrt{\sum (P[i, j] - \mu_P)^2 \cdot \sum (T[i, j] - \mu_T)^2}}
$$

- Mọi tổng đều lấy trên $i < h,\ j < w$. $\mu_T$ là trung bình của mẫu, còn $\mu_P$ là trung bình của **chính cửa sổ này**, không phải của cả ảnh.
- Điểm số này là [hệ số tương quan (correlation coefficient)](concept:covariance-and-correlation) giữa cửa sổ và mẫu. Nó nằm trong $[-1, 1]$: bằng 1 khi cửa sổ là $a \cdot T + b$ với $a > 0$, bất kể $a$ và $b$ là bao nhiêu, và bằng −1 khi $a < 0$.
- **Phẳng (flat)**: khi cửa sổ hoặc mẫu là hằng số, không có hoạ tiết nào để so sánh và mẫu số (denominator) của công thức bằng 0. Khi đó điểm số được quy ước là 0.

Hãy tính điểm số tại mọi vị trí mà mẫu nằm trọn trong ảnh.

## Nhiệm vụ

```python
def solve(image: np.ndarray, template: np.ndarray) -> np.ndarray
```

- `image` có kích thước `(H, W)`, `template` có kích thước `(h, w)` với $1 \le h \le H \le 1024$, $1 \le w \le W \le 1024$, giá trị float64 trong $[0, 1]$.
- Trả về một mảng điểm số `(H − h + 1, W − w + 1)`.
- Trong mọi test, một cửa sổ hoặc hoàn toàn là hằng số, hoặc khác hằng số một cách rõ ràng: $\sum (P - \mu_P)^2$ bằng 0 hoặc ít nhất là 0.01. Với mẫu cũng vậy.

## Cách chấm

Mỗi điểm số được lệch không quá $10^{-6}$ so với đáp án.

## Ví dụ

```python
image = np.array([[0.1, 0.3, 0.5, 0.5],
                  [0.7, 0.7, 0.7, 0.3]])
template = np.array([[0.0, 0.5, 1.0]])
solve(image, template)
# [[1.0,  0.8660],
#  [0.0, -0.8660]]
```

`[0.1, 0.3, 0.5]` là $0.4 \cdot T + 0.1$ nên được điểm 1. `[0.7, 0.7, 0.7]` là cửa sổ phẳng: 0. `[0.7, 0.7, 0.3]` giảm ở chỗ mẫu tăng: điểm âm. Với `[0.3, 0.5, 0.5]`, các độ lệch so với trung bình là `[−2, 1, 1] / 15`, còn của mẫu là `[−0.5, 0, 0.5]`: $0.1 / \sqrt{2/75 \cdot 0.5} = 0.8660$.

## Ghi chú

- $\mu_P$ thay đổi theo từng cửa sổ, nên tưởng như không thể chỉ dùng một phép tương quan chéo (cross-correlation). Hãy khai triển tử số và xem $\sum (T - \mu_T)$ bằng bao nhiêu; sau đó FFT có thể tính tử số cho mọi vị trí cùng một lúc ([định lý tích chập (convolution theorem)](concept:convolution-theorem)).
- $\sum (P - \mu_P)^2$ có thể viết chỉ bằng tổng của $P$ và tổng của $P^2$ trên cửa sổ.
- Công thức đó trừ hai số gần bằng nhau, nên [sai số làm tròn](concept:float-precision) lộ ra. Trên một cửa sổ hằng số, nó không cho 0 mà cho một phần dư rất nhỏ, có thể dương hoặc âm: phép so sánh `== 0` bỏ sót nó, còn căn bậc hai của một số âm là NaN. Hãy so sánh với một ngưỡng; với các test ở đây, ngưỡng nào từ $10^{-6}$ đến $10^{-3}$ cũng dùng được. Và hãy giữ float64: với float32, sai số làm tròn tích luỹ qua một triệu điểm ảnh có thể lớn hơn cả $\sum (P - \mu_P)^2$ của một cửa sổ.
