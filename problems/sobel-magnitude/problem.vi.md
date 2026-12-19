---
title: Sobel Gradient Magnitude
---
Cạnh (edge) là nơi độ sáng thay đổi nhanh: đường viền của một chiếc cốc, vạch kẻ trên mặt đường. Toán tử **Sobel** cho mỗi điểm ảnh (pixel) một con số: bằng 0 ở vùng phẳng, lớn ở chỗ có cạnh. Bộ dò cạnh Canny của OpenCV bắt đầu từ toán tử này.

**Một kernel tại một điểm ảnh.** **Kernel** là một bảng hệ số nhỏ. Đặt nó lên ảnh sao cho tâm nằm đúng vào một điểm ảnh, nhân mỗi hệ số với điểm ảnh nằm dưới nó, rồi cộng chín tích lại.

![Kernel $G_x$ nằm trên chín điểm ảnh trong khung tím. Mỗi tích được viết ở đúng chỗ của điểm ảnh đã cho ra nó. Tổng của chúng, 16, là đáp ứng (response) của kernel tại điểm ảnh ở giữa khung.](figure:one_pixel)

Sobel dùng hai kernel:

$$
G_x = \begin{bmatrix} -1 & 0 & 1 \\ -2 & 0 & 2 \\ -1 & 0 & 1 \end{bmatrix} \qquad G_y = \begin{bmatrix} -1 & -2 & -1 \\ 0 & 0 & 0 \\ 1 & 2 & 1 \end{bmatrix}
$$

$G_x$ tính "phải trừ trái": độ sáng thay đổi nhanh đến đâu khi bạn đi sang phải, tức là đạo hàm theo hướng đó. Nó dùng ba hàng chứ không phải một, để bớt bị nhiễu ảnh hưởng. $G_y$ tính "dưới trừ trên" theo cách tương tự.

Gọi hai tổng tại một điểm ảnh là $g_x$ và $g_y$. Phép tính này là **tương quan chéo** (cross-correlation), như trong *Same-Size 2D Convolution*: không lật kernel. Đừng chia các tổng cho số nào cả.

**Mỗi kernel thấy một loại cạnh.** Nhìn hình vuông sáng bên dưới. Cửa sổ tím ở phía bên trái của nó nằm trên một cạnh dọc: cột phải sáng, cột trái tối, nên $g_x = 1 + 2 + 1 = 4$. Hàng trên và hàng dưới của cửa sổ giống nhau, nên $g_y = 0$. Ở phía trên của hình vuông là một cạnh ngang: $g_x = 0$ và $g_y = 4$. Dấu cho biết bên nào sáng hơn.

![Một hình vuông sáng (1) trên nền tối (0), và đáp ứng của hai kernel: cam là dương, xanh dương là âm. Các ô viền tím nhỏ là đáp ứng của hai cửa sổ vẽ trên ảnh.](figure:two_kernels)

**Gộp thành một độ dài.** Đi $g_x$ sang phải rồi $g_y$ xuống dưới, bạn được một mũi tên, gọi là **gradient**. Độ dài của nó là **độ lớn gradient** (gradient magnitude):

$$
\sqrt{g_x^2 + g_y^2}
$$

![Bên trái: điểm ảnh của hình đầu tiên, nơi $G_y$ cho $(2 + 8 + 7) - (1 + 2 + 2) = 12$. Độ dài là $\sqrt{16^2 + 12^2} = 20$. Bên phải: không còn dấu nữa, và cả bốn phía của hình vuông đều sáng lên.](figure:one_length)

**Ở rìa ảnh.** Với một điểm ảnh ở rìa, một phần kernel nằm ra ngoài ảnh. Mỗi điểm ảnh còn thiếu lấy giá trị của **điểm ảnh gần nhất ở rìa**, không phải 0. Cách này gọi là **đệm lặp biên** (replicate padding).

![Vòng nhạt màu bên ngoài là các bản sao. Với điểm ảnh 7 ở góc, kernel phủ lên bốn điểm ảnh thật và năm bản sao.](figure:replicate)

## Nhiệm vụ

```python
def solve(image: np.ndarray) -> np.ndarray
```

- `image` có kích thước `(H, W)`, giá trị thực, $1 \le H, W \le 1024$.
- Trả về độ lớn gradient, kích thước `(H, W)`.

## Ví dụ

```python
image = np.array([[0, 0, 1, 1]] * 3, float)
solve(image)  # [[0, 4, 4, 0]] * 3
```

Mọi hàng đều giống nhau, nên $g_y = 0$. Ở cột cuối, phần bên phải nằm ngoài ảnh nên là bản sao của chính cột đó. Vậy bên trái và bên phải đều bằng 1, và $g_x = (1 + 2 + 1) - (1 + 2 + 1) = 0$.

## Ghi chú

- Vì sao lại đệm lặp biên? Hãy thử đệm bằng số 0 cho một ảnh sáng đều, rồi xem chuyện gì xảy ra dọc theo rìa ảnh.
- Với một triệu điểm ảnh, cắt ra một cửa sổ 3×3 tại từng điểm thì quá chậm. Bạn có thể áp một hệ số của kernel lên cả ảnh cùng một lúc không?
