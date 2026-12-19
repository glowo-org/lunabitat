Hãy nhìn đường viền của một vật trong ảnh chụp. Khi bạn đi ngang qua nó, độ sáng thay đổi nhanh từ pixel này sang pixel kế bên: đó là một **cạnh** (edge). Nhiều phương pháp thị giác máy tính bắt đầu bằng việc tìm cạnh. Để tìm cạnh bằng con số, hãy hỏi hai câu tại mỗi pixel: độ sáng thay đổi bao nhiêu từ trái sang phải, và bao nhiêu từ trên xuống dưới?

Toán tử **Sobel** trả lời mỗi câu hỏi bằng một bảng trọng số nhỏ, gọi là **kernel**:

$$
G_x = \begin{bmatrix} -1 & 0 & 1 \\ -2 & 0 & 2 \\ -1 & 0 & 1 \end{bmatrix} \qquad G_y = \begin{bmatrix} -1 & -2 & -1 \\ 0 & 0 & 0 \\ 1 & 2 & 1 \end{bmatrix}
$$

**Hai kernel đo gì.** Hãy nhìn hàng đầu tiên của $G_x$: nó cho pixel bên phải trừ pixel bên trái. Cả ba hàng đều làm như vậy rồi các kết quả được cộng lại, nên nhiễu ở một pixel ít ảnh hưởng hơn. Hàng giữa được tính gấp đôi, vì nó gần pixel đang xét nhất. $G_y$ cũng làm như vậy nhưng theo chiều từ trên xuống dưới: hàng bên dưới trừ hàng bên trên. Vậy $G_x$ ước lượng đạo hàm của độ sáng theo $x$ (sang phải), còn $G_y$ ước lượng đạo hàm theo $y$ (xuống dưới).

Kết quả ước lượng lớn gấp 8 lần đạo hàm thật: khi độ sáng tăng 1 sau mỗi pixel sang phải, $G_x$ cho $2 + 4 + 2 = 8$. Hãy giữ nguyên như vậy, đừng chia cho 8.

**Từng pixel một.** Đặt tâm của kernel lên một pixel. Nhân mỗi trọng số trong chín trọng số với pixel nằm dưới nó, rồi cộng chín tích lại.

![Cửa sổ $3 \times 3$ (tím) quanh pixel chính giữa của một ảnh nhỏ. Nhân nó với từng kernel, ô với ô, rồi cộng lại: $G_x$ cho 24 và $G_y$ cho 10. Độ sáng tăng theo chiều sang phải nhanh hơn theo chiều xuống dưới.](figure:kernel_on_window)

Làm như vậy ở mọi pixel. Gọi $I$ là ảnh và $I[y, x]$ = `image[y, x]`, trong đó $x$ là cột và $y$ là hàng. Khi đó

$$
g_x[y, x] = \sum_{d_y=0}^{2} \sum_{d_x=0}^{2} G_x[d_y, d_x] \cdot I[y + d_y - 1,\ x + d_x - 1]
$$

và $g_y$ cũng là tổng đó, với $G_y$. Đây là **tương quan chéo** (cross-correlation), như trong *Same-Size 2D Convolution*: kernel giữ nguyên như đã viết, bạn không lật nó. Gần biên ảnh, một số pixel trong tổng này nằm ngoài ảnh; phần cuối sẽ nói dùng giá trị nào ở đó.

**Từ hai số thành một số.** Ở một cạnh dọc, độ sáng thay đổi từ trái sang phải, nên $G_x$ cho giá trị khác 0 còn $G_y$ cho 0. Ở một cạnh ngang, $G_y$ cho giá trị khác 0 còn $G_x$ cho 0. Ở một cạnh xiên, cả hai đều khác 0. Hãy ghép hai số thành một mũi tên, $g_x$ sang phải và $g_y$ xuống dưới: đó là **gradient** $(g_x, g_y)$.

![Pixel tối là 0, pixel sáng là 1. Xanh dương là $g_x$, cam là $g_y$. Gradient chỉ về phía sáng; ở cạnh xiên, nó là mũi tên xanh lá, ghép từ cả hai phần.](figure:which_kernel_answers)

Độ dài của mũi tên cho biết cạnh mạnh đến đâu. Đó là **độ lớn gradient** (gradient magnitude), và là thứ bạn trả về:

$$
\sqrt{g_x^2 + g_y^2}
$$

Với cửa sổ có $g_x = 24$ và $g_y = 10$, độ lớn là $\sqrt{576 + 100} = 26$.

**Ở biên ảnh.** Cửa sổ của một pixel ở biên lấn ra ngoài ảnh. Mỗi pixel còn thiếu nhận giá trị của **pixel biên gần nhất**, chứ không phải 0. Cách này gọi là **đệm lặp biên** (replicate padding).

![Một ảnh $3 \times 4$ (khung nét liền) và các giá trị được chép ra xung quanh (xám). Mỗi hàng và cột ngoài cùng được chép thẳng ra ngoài, và mỗi pixel ở góc còn lấp luôn ô góc bên ngoài nó. Cửa sổ của pixel $(0, 0)$ (nét đứt) dùng năm giá trị chép.](figure:copied_border)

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

Cạnh nằm giữa cột 1 và cột 2, nên cửa sổ ở cả hai cột đều thấy nó: $g_x = 1 + 2 + 1 = 4$. Các hàng đều giống nhau, nên $g_y = 0$. Ở cột 0 và cột 3, cửa sổ chỉ thấy một giá trị duy nhất, kể cả các giá trị chép, nên kết quả là 0.

## Ghi chú

Vì sao lại đệm lặp biên? Hãy thử đệm bằng số 0 (zero padding) trên một ảnh sáng đều và xem điều gì xảy ra dọc theo biên.
