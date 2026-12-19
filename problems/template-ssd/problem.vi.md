---
title: Template Matching by SSD
---
Nút bấm nằm ở đâu trên ảnh chụp màn hình, con chip nằm ở đâu trên bảng mạch? **So khớp mẫu** (template matching) đi tìm bằng một tấm ảnh nhỏ của chính vật đó, gọi là **ảnh mẫu** (template): đặt nó lên ảnh, chấm điểm xem khớp đến đâu, dời đi một điểm ảnh (pixel), rồi chấm lại.

![Mỗi vị trí của ảnh mẫu có một điểm số; ô càng tối thì càng khớp. Tím: vị trí đầu tiên, có viết rõ phép tính. Xanh lá: chỗ khớp hoàn toàn.](figure:slide)

Điểm số là **tổng bình phương sai lệch** (sum of squared differences, SSD): lấy các điểm ảnh nằm dưới ảnh mẫu (gọi là **cửa sổ**) trừ đi ảnh mẫu, bình phương từng hiệu, rồi cộng lại. Khớp hoàn toàn thì được 0; trong ảnh chụp thật thì không chỗ nào khớp hoàn toàn, và chỗ có điểm số thấp nhất là phỏng đoán tốt nhất. Đặt điểm ảnh ở góc trên bên trái của ảnh mẫu vào hàng $y$, cột $x$ của ảnh $I$, và gọi $i$, $j$ là hàng và cột bên trong ảnh mẫu $T$. Khi đó:

$$
\mathrm{ssd}[y, x] = \sum_{i < h,\ j < w} \left(I[y + i, x + j] - T[i, j]\right)^2
$$

**Chỉ tính những chỗ đặt lọt cả ảnh mẫu.** Vị trí nào làm ảnh mẫu thò ra ngoài ảnh thì không có điểm số. Trong hình trên, ảnh mẫu rộng 2 và ảnh rộng 5, nên mỗi hàng có $5 - 2 + 1 = 4$ vị trí.

## Nhiệm vụ

```python
def solve(image: np.ndarray, template: np.ndarray) -> np.ndarray
```

- `image` có kích thước `(H, W)`, `template` có kích thước `(h, w)`, với $1 \le h \le H \le 512$, $1 \le w \le W \le 512$, giá trị trong $[0, 1]$.
- Trả về một mảng kích thước `(H − h + 1, W − w + 1)`.

## Ví dụ

```python
image = np.array([[0, 1, 2], [3, 4, 5]], float)
template = np.array([[4, 5]], float)
solve(image, template)  # [[32, 18], [2, 0]]
```

Điểm số đầu tiên là $(0 - 4)^2 + (1 - 5)^2 = 32$. Điểm số cuối là 0: ở đó, ảnh mẫu nằm đúng lên một bản sao của chính nó. (Ví dụ dùng các số lớn hơn 1 chỉ để bạn dễ tính tay.)

## Ghi chú

**Vòng lặp qua từng vị trí** chạy tốt với ảnh nhỏ, và rất tiện để đối chiếu với lời giải nhanh của bạn. Nhưng ảnh mẫu 256×256 trên ảnh 512×512 có $257 \cdot 257 = 66\,049$ vị trí, mỗi vị trí $65\,536$ điểm ảnh: khoảng 4.3 tỉ phép bình phương, quá chậm dù không dùng vòng lặp Python nào.

**Tách điểm số ra.** Vì $(I - T)^2 = I^2 - 2 \cdot I \cdot T + T^2$, mỗi điểm số được ghép từ ba tổng:

![Mỗi tổng lấy trên cả cửa sổ. Hãy theo dõi vị trí màu tím: $6 - 2 \cdot 11 + 46 = 30$, đúng như trước.](figure:three_sums)

Tổng của $I^2$ là tổng của một hình chữ nhật trong ảnh đã bình phương từng điểm: **ảnh tích phân** (integral image) cho bạn tổng đó chỉ bằng bốn lần đọc bảng, như trong *Rectangle Sums*. Tổng của $T^2$ thì ở đâu cũng như nhau. Tổng của $I \cdot T$ là **tương quan chéo** (cross-correlation), và đây mới là phần chậm.

**FFT tính nó ở mọi vị trí cùng một lúc.** `np.fft.fft2` biến một mảng thành **phổ** (spectrum) của nó, tức một mảng số phức cùng kích thước, còn `np.fft.ifft2` biến phổ trở lại thành mảng. **Định lý tích chập** (convolution theorem) nói rằng: muốn trượt một mảng trên một mảng khác và cộng các tích ở từng vị trí, chỉ cần nhân hai phổ với nhau, từng phần tử một, rồi biến đổi ngược kết quả. Bạn dùng được định lý này mà chưa cần biết vì sao nó đúng, nhưng phải nhớ ba điều:

- Hai phổ phải cùng kích thước. Hãy thêm số 0 vào bên dưới và bên phải ảnh mẫu cho tới khi nó to bằng ảnh.
- Nếu chỉ nhân như vậy, ảnh mẫu trượt đi sẽ bị lật, cả chiều dọc lẫn chiều ngang. Để nó không bị lật, hãy lấy liên hợp phức (complex conjugate, `np.conj`) của phổ ảnh mẫu trước khi nhân. Khi đó phần tử $[y, x]$ của kết quả là tổng của cửa sổ có góc trên bên trái ở $[y, x]$. Chỉ giữ phần thực; phần còn lại là sai số làm tròn.
- FFT cuộn vòng (wrap around): cửa sổ thò ra khỏi ảnh ở bên phải sẽ quay lại từ bên trái, thò ra ở bên dưới sẽ quay lại từ bên trên. Việc này chỉ làm hỏng $h - 1$ hàng cuối và $w - 1$ cột cuối, những chỗ không đặt lọt ảnh mẫu. Hãy cắt chúng đi.

![Trái: một cửa sổ bắt đầu ở cột cuối. Phải: tổng của nó là ô có viền. Đỏ: những chỗ phải cắt đi. Các ô còn lại chính là tương quan chéo ở hình trên.](figure:wrap_around)
