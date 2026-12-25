Hai tấm ảnh chụp cùng một cảnh, cách nhau một chút thời gian, và máy ảnh đã xê dịch một ít. Muốn ghép ảnh, chống rung hay so sánh hai ảnh, trước hết bạn cần biết ảnh này dời đi bao nhiêu so với ảnh kia. **Tương quan pha (phase correlation)** tìm ra độ dời đó bằng cách chấm điểm mọi độ dời cùng một lúc.

`b` là `a` bị dời đi một số nguyên điểm ảnh theo mỗi chiều, cộng thêm nhiễu: $b[y, x] \approx a[y + d_y, x + d_x]$ ở mọi chỗ mà cả hai vị trí đều nằm trong ảnh. Hãy tìm $(d_y, d_x)$.

Khi ảnh bị dời, mỗi sóng trong [biến đổi Fourier (Fourier transform)](concept:discrete-fourier-transform) của nó giữ nguyên biên độ, chỉ có pha thay đổi. Vì vậy, hãy chia bỏ biên độ rồi so sánh các pha:

$$
r = F^{-1}\!\left(\frac{F_a \cdot \overline{F_b}}{|F_a \cdot \overline{F_b}|}\right)
$$

$F_a$ và $F_b$ là biến đổi Fourier của `a` và `b`, còn $F^{-1}$ là biến đổi ngược. Dấu gạch ngang là liên hợp phức (complex conjugate): nó đổi dấu pha, nên tích chứa hiệu của hai pha. Phân số này, gọi là **phổ công suất chéo chuẩn hoá (normalised cross-power spectrum)**, chỉ giữ lại hiệu đó. Bản đồ $r$ có một đỉnh nhọn duy nhất, nằm đúng ở độ dời; nhiễu và phần rìa ảnh chỉ thêm những đốm mờ li ti.

![Từ $a$ sang $b$, mặt trăng đi lên 8 hàng và sang phải 14 cột, nên $(d_y, d_x) = (8, -14)$. Đỉnh nằm ở hàng $8$ và, do quay vòng, ở cột $80 - 14 = 66$.](figure:peak)

## Nhiệm vụ

```python
def solve(a: np.ndarray, b: np.ndarray) -> np.ndarray
```

- `a`, `b` có cùng kích thước `(H, W)`, giá trị trong $[0, 1]$, $64 \le H, W \le 1024$.
- $|d_y| \le H / 4$ và $|d_x| \le W / 4$.
- Trả về $[d_y, d_x]$ là các số nguyên; kết quả phải chính xác tuyệt đối.

## Ví dụ

```python
big = np.random.default_rng(0).uniform(0, 1, (80, 80))
a, b = big[10:74, 10:74], big[13:77, 5:69]
solve(a, b)   # [3, -5]
```

## Ghi chú

- Nếu đặt dấu gạch ngang trên $F_a$ thay vì $F_b$, $d_y$ và $d_x$ đều bị đổi dấu.
- FFT quay vòng: đỉnh ở hàng $H - 3$ nghĩa là $d_y = -3$; với cột cũng vậy.
