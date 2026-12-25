Khi PyTorch chạy `loss.backward()`, mỗi lớp nhận được gradient của hàm mất mát (loss) theo **đầu ra** của nó. Lớp đó phải trả lại hai thứ: gradient theo các **tham số** của nó, để bộ tối ưu (optimizer) dùng, và gradient theo **đầu vào** của nó, để chuyển cho lớp đứng trước. Với lớp kết nối đầy đủ (fully connected), mỗi thứ chỉ là một phép nhân ma trận. Còn trong lớp tích chập (convolution layer), một trọng số nhân với nhiều điểm ảnh, và một điểm ảnh góp vào nhiều đầu ra. Vì vậy, gradient của một trọng số hay một điểm ảnh là tổng trên mọi tích mà nó tham gia.

Lớp ở đây là `Conv2d` của PyTorch: một phép tương quan chéo (cross-correlation, không lật kernel) với bước trượt (stride) $s$ và phần đệm (padding) gồm các số 0 rộng $p$. Đầu vào `x` có kích thước `(N, C_in, H, W)`, trọng số `w` có kích thước `(C_out, C_in, k, k)`, còn bias `b` có kích thước `(C_out,)`. Gọi `xp` là `x` sau khi thêm $p$ hàng số 0 vào phía trên và phía dưới mỗi ảnh, và $p$ cột số 0 vào bên trái và bên phải. Lượt tính xuôi (forward pass) là

$$
y[n, o, i, j] = b[o] + \sum_{c=0}^{C_\text{in}-1} \sum_{u=0}^{k-1} \sum_{v=0}^{k-1} w[o, c, u, v] \cdot \texttt{xp}[n,\ c,\ i \cdot s + u,\ j \cdot s + v]
$$

với $0 \le i < H_\text{out}$ và $0 \le j < W_\text{out}$, trong đó

$$
H_\text{out} = \left\lfloor \frac{H + 2p - k}{s} \right\rfloor + 1 \qquad W_\text{out} = \left\lfloor \frac{W + 2p - k}{s} \right\rfloor + 1
$$

Chỉ dùng những [cửa sổ](concept:sliding-window-views) nằm trọn trong `xp`. Khi $H + 2p - k$ không chia hết cho $s$, các hàng cuối của `xp` không thuộc cửa sổ nào; với các cột cũng vậy.

Phần còn lại của mạng biến `y` thành một con số, giá trị mất mát $L$. Bạn không được biết nó làm thế nào, chỉ biết những gì lan truyền ngược (backpropagation) đã đưa về đến lớp này: $\texttt{dy}[n, o, i, j] = \partial L / \partial y[n, o, i, j]$, một mảng cùng kích thước với `y`. Hãy tính ba gradient mà lớp này phải trả lại:

- $\texttt{dx} = \partial L / \partial x$, cùng kích thước với `x`;
- $\texttt{dw} = \partial L / \partial w$, cùng kích thước với `w`;
- $\texttt{db} = \partial L / \partial b$, cùng kích thước với `b`.

Mỗi số trong `y` là bias cộng với một tổng các tích, mỗi tích là một trọng số nhân với một điểm ảnh. Theo [quy tắc chuỗi (chain rule)](concept:multivariable-chain-rule), mỗi tích gửi ngược một phần về trọng số và một phần về điểm ảnh của nó, và các phần gửi về cùng một chỗ thì cộng lại.

![Ví dụ đầu tiên ở bên dưới. Điểm ảnh ở giữa (xanh dương) nằm trong cả bốn cửa sổ (tím). Mỗi cửa sổ gửi về $\texttt{dy}$ của nó nhân với trọng số đặt trên điểm ảnh đó, và bốn phần cộng lại bằng 9.](figure:shares)

## Nhiệm vụ

```python
def solve(x: np.ndarray, w: np.ndarray, b: np.ndarray, s: int, p: int, dy: np.ndarray) -> np.ndarray
```

- `x`, `w`, `b` và `dy` là các mảng float64 có kích thước như trên, với $1 \le N \le 8$, $1 \le C_\text{in}, C_\text{out} \le 16$, $1 \le H, W \le 1024$, $1 \le k \le 7$, $1 \le s \le 4$, $0 \le p < k$, và $k \le \min(H, W) + 2p$, nên luôn có ít nhất một cửa sổ.
- Đầu vào có nhiều nhất 1 048 576 số ($N \cdot C_\text{in} \cdot H \cdot W$), và tất cả các cửa sổ của `xp` chứa tổng cộng nhiều nhất 5 000 000 số ($N \cdot C_\text{in} \cdot H_\text{out} \cdot W_\text{out} \cdot k^2$).
- `b` được đưa vào vì nó là một phần của lớp. Có gradient nào cần đến nó hay không, bạn hãy tự tìm ra.
- Trả về một mảng phẳng gồm $N \cdot C_\text{in} \cdot H \cdot W + C_\text{out} \cdot C_\text{in} \cdot k \cdot k + C_\text{out}$ số: `dx`, rồi `dw`, rồi `db`, mỗi mảng được trải phẳng (flatten) lần lượt theo từng hàng (row-major), tức là `np.concatenate([dx.ravel(), dw.ravel(), db])`.

## Cách chấm

Mỗi số được lệch không quá $10^{-6} \cdot \max(1, |\text{expected}|)$ so với đáp án (expected). Khi bài sai, kết quả chấm chỉ ra phần tử sai đầu tiên của mỗi gradient, và cho biết gradient nào trong ba gradient đã đúng.

## Ví dụ

```python
x = np.arange(1.0, 10.0).reshape(1, 1, 3, 3)    # [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
w = np.array([[[[1.0, 2.0], [0.0, -1.0]]]])
b = np.array([0.5])
dy = np.array([[[[1.0, 2.0], [3.0, 4.0]]]])
solve(x, w, b, 1, 0, dy)
# dx = [[1, 4, 4], [3, 9, 6], [0, -3, -4]]    dw = [[37, 47], [67, 77]]    db = [10]
# returned as [1, 4, 4, 3, 9, 6, 0, -3, -4, 37, 47, 67, 77, 10]
```

Số 9 ở giữa `dx` chính là tổng trong hình. Trọng số `w[0, 0, 0, 0]` nhân với điểm ảnh ở góc trên bên trái của mọi cửa sổ: $\texttt{dw}[0, 0, 0, 0] = 1 \cdot 1 + 2 \cdot 2 + 3 \cdot 4 + 4 \cdot 5 = 37$.

```python
x = np.array([[[[1.0, 2.0, 3.0, 4.0, 5.0]]]])   # one row of five pixels
w = np.array([[[[2.0]]]])                       # k = 1
dy = np.array([[[[10.0, 20.0, 30.0]]]])
solve(x, w, np.array([-1.0]), 2, 0, dy)
# dx = [[20, 0, 40, 0, 60]]    dw = [[220]]    db = [60]
```

Với bước trượt 2, lớp này chỉ đọc các điểm ảnh 1, 3 và 5. Hai điểm ảnh còn lại không thể làm thay đổi hàm mất mát, nên gradient của chúng bằng 0.

Test mẫu thứ ba là một bức ảnh nhỏ đi qua một lớp có bước trượt 2 với hai bộ lọc 3×3, một bộ dò cạnh và một bộ làm mờ hộp (box blur). Hàm mất mát là $L = \tfrac{1}{2} \sum y^2$, có gradient là $\texttt{dy} = y$.

## Ghi chú

- Lặp qua từng cửa sổ bằng vòng lặp Python thì quá chậm: có thể có đến một triệu cửa sổ. Cách thường dùng để làm việc này bằng phép nhân ma trận có tên là **im2col**; bước ngược lại, dành cho `dx`, là **col2im**.
- Phép tính từ `dy` ra `dx` cũng là một loại lớp riêng, gọi là **tích chập chuyển vị (transposed convolution)**, trong PyTorch là `ConvTranspose2d`.
- **Kiểm tra trước khi nộp.** Phép [kiểm tra bằng sai phân hữu hạn (finite-difference check)](concept:finite-difference-check) thử được một gradient mà không cần biết đáp án. Lấy $L = \sum y \cdot \texttt{dy}$ với `dy` cố định, khi đó $\partial L / \partial y$ đúng bằng `dy`. Chọn một phần tử của `x`, `w` hoặc `b`, một lần cộng thêm $\varepsilon$ nhỏ, một lần trừ đi $\varepsilon$, và mỗi lần tính $L$ bằng một lượt tính xuôi bình thường. $\dfrac{L_+ - L_-}{2\varepsilon}$ phải khớp với gradient của bạn tại phần tử đó.
