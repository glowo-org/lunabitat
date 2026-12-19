Bạn có một ảnh nhỏ của một thứ gì đó, chẳng hạn một nút bấm trên màn hình hay góc của một tờ đơn in sẵn, và muốn tìm nó trong một ảnh lớn. Đặt ảnh nhỏ lên ảnh lớn, so hai ảnh từng pixel một, rồi ghi lại chúng khác nhau bao nhiêu. Sau đó dời ảnh nhỏ đi một pixel và so lại. Chỗ khác ít nhất là chỗ có khả năng đúng nhất. Đó là **so khớp mẫu** (template matching), và ảnh nhỏ gọi là **mẫu** (template).

**Mỗi chỗ một điểm số.** Ở mỗi chỗ, mẫu che một phần của ảnh, lớn đúng bằng nó. Gọi phần này là **cửa sổ** (window). Lấy cửa sổ trừ mẫu, bình phương từng hiệu, rồi cộng các bình phương lại. Đó là **tổng bình phương hiệu** (sum of squared differences), viết tắt là SSD.

![Một ảnh 5×7, có ghi số hàng và số cột, và một mẫu 2×3 (xanh dương) được đặt thử ở hai chỗ. Ở chỗ màu cam, các pixel khác nhau nhiều, và điểm số là 32. Ở chỗ màu xanh lá, chúng gần như giống hệt, và điểm số là 2.](figure:two_places)

Bình phương không bao giờ âm, nên một pixel quá sáng không thể bù trừ cho một pixel quá tối. Điểm số 0 nghĩa là cửa sổ giống hệt mẫu. Điểm số càng lớn thì càng không khớp.

Gọi tên mỗi chỗ bằng pixel $(y, x)$ nằm dưới pixel trên cùng bên trái của mẫu: hàng $y$, cột $x$. Cửa sổ màu cam ở $(0, 1)$, còn cửa sổ xanh lá ở $(2, 3)$. Với $I$ là ảnh và $T$ là mẫu, có $h$ hàng và $w$ cột, điểm số là

$$
\mathrm{ssd}[y, x] = \sum_{i < h,\ j < w} \left(I[y + i, x + j] - T[i, j]\right)^2
$$

trong đó $i$ và $j$ đếm các hàng và các cột của mẫu, bắt đầu từ 0.

**Mẫu đặt vừa ở đâu.** Chỉ dùng những chỗ mà cả mẫu nằm trọn trong ảnh. Đó là các vị trí **hợp lệ** (valid). Ảnh không bao giờ được đệm thêm (padding). Nếu ảnh có $H$ hàng, hàng hợp lệ cuối cùng cho pixel trên cùng bên trái là $H - h$. Đếm từ hàng 0, ta có $H - h + 1$ hàng. Tương tự, nếu ảnh có $W$ cột thì có $W - w + 1$ cột hợp lệ.

![Bên trái: pixel trên cùng bên trái của mẫu (dấu chấm) có thể nằm ở bất kỳ pixel xanh dương nào. Khung xanh dương là chỗ hợp lệ cuối cùng; khung đỏ nét đứt thò ra ngoài ảnh, nên không có điểm số. Bên phải: kết quả, có $5 - 2 + 1 = 4$ hàng và $7 - 3 + 1 = 5$ cột. Hai chỗ của hình đầu tiên giữ nguyên màu.](figure:where_it_fits)

Vậy kết quả là một bản đồ điểm số, mỗi vị trí hợp lệ một số. Chỗ khớp nhất là chỗ bản đồ thấp nhất: ở đây là số 2, ở hàng 2, cột 3.

## Nhiệm vụ

```python
def solve(image: np.ndarray, template: np.ndarray) -> np.ndarray
```

- `image` có kích thước `(H, W)`, `template` có kích thước `(h, w)` với $1 \le h \le H \le 512$, $1 \le w \le W \le 512$, giá trị trong $[0, 1]$.
- Trả về một mảng `(H − h + 1, W − w + 1)`, trong đó phần tử `[y, x]` là $\mathrm{ssd}[y, x]$.

## Ví dụ

```python
image = np.array([[0, 1, 2], [3, 4, 5]], float)
template = np.array([[4, 5]], float)
solve(image, template)  # [[32, 18], [2, 0]]
```

Mẫu đặt vừa ở hai hàng và hai cột. Ở $(0, 0)$, cửa sổ là $[0, 1]$: cả hai hiệu đều là $-4$, và điểm số là $16 + 16 = 32$. Ở $(1, 1)$, cửa sổ là $[4, 5]$, giống hệt mẫu, và điểm số là 0. (Ví dụ và các hình dùng số nguyên vì dễ đọc hơn. Với các giá trị trong $[0, 1]$, công thức vẫn như vậy.)

## Ghi chú

Tính riêng từng cửa sổ thì chậm. Một mẫu 256×256 có khoảng 66 000 vị trí hợp lệ trong một ảnh 512×512, và mỗi vị trí cần 65 536 phép bình phương: tổng cộng hơn bốn tỉ.

Thay vào đó, hãy khai triển bình phương. Ở mỗi vị trí, với mỗi tổng lấy trên cửa sổ,

$$
\sum (I - T)^2 = \sum I^2 - 2 \sum I \cdot T + \sum T^2
$$

![Lại là chỗ màu xanh lá, với $I$ là các pixel trong cửa sổ của nó. Dưới mỗi bảng là tổng của bảng đó, và ba tổng cho ra đúng điểm số cũ: $76 - 2 \times 71 + 68 = 2$.](figure:three_sums)

Hãy xem mỗi tổng thay đổi thế nào khi mẫu dời đi:

- $\sum I^2$ cộng ảnh đã bình phương trên một hình chữ nhật. Đó là một tổng trên hình chữ nhật (box sum), và ảnh tích phân (integral image) cho ra nó rất nhanh, như trong *Rectangle Sums*.
- $\sum I \cdot T$ là một tương quan chéo (cross-correlation): nhân mẫu với cửa sổ rồi cộng lại, ở mọi vị trí, như trong *Same-Size 2D Convolution*. FFT tính nó cho tất cả các vị trí cùng một lúc.
- $\sum T^2$ không phụ thuộc vào vị trí: nó là một hằng số.
