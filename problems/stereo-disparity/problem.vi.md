Hai máy ảnh đặt cạnh nhau nhìn cùng một cảnh từ hai vị trí hơi khác nhau. Từ ảnh này sang ảnh kia, một điểm ở gần dịch đi nhiều, còn một điểm ở xa gần như không dịch: robot, ô tô và điện thoại đo độ sâu (depth) từ chính độ dịch đó. Để tìm độ dịch của một điểm ảnh, hãy so sánh cửa sổ nhỏ quanh nó với các cửa sổ của ảnh kia (**block matching**), bằng một chi phí (cost) không thay đổi khi độ phơi sáng (exposure) của một máy ảnh thay đổi.

Cặp ảnh đã được **nắn thẳng hàng (rectified)**: một điểm của cảnh nằm ở `left[y, x]` sẽ xuất hiện trên cùng hàng đó của ảnh phải, lệch về bên trái $d \ge 0$ điểm ảnh:

$$
\texttt{left}[y, x] \approx \texttt{right}[y,\ x - d[y, x]]
$$

![Cùng một hàng trong hai ảnh: một tấm phẳng ở gần (khung cam) đứng trước bức tường ở xa. Máy ảnh bên phải không thấy các điểm ảnh gạch chéo của bức tường, vì bị tấm phẳng che mất.](figure:one_row)

$d$ là **độ chênh lệch (disparity)** của điểm ảnh $(y, x)$ trong ảnh trái, và độ sâu bằng $\text{tiêu cự} \times \text{khoảng cách giữa hai máy ảnh} / d$. Hãy tính disparity của mọi điểm ảnh trong ảnh trái.

Mỗi cảnh gồm các bề mặt có vân: một bức tường ở xa, một mặt sàn trải dần về phía máy ảnh, cùng các tấm phẳng và hình tròn đứng phía trước. Một số bề mặt nằm nghiêng, nên disparity của chúng thay đổi dần và không phải số nguyên. Giống như với máy ảnh thật:

- **Nhiễu (noise)**: mỗi ảnh có nhiễu cảm biến riêng (độ lệch chuẩn tối đa 0.03).
- **Độ phơi sáng**: máy ảnh bên phải được chỉnh khác máy ảnh bên trái, và ánh sáng không đều. Một điểm có độ sáng $v$ trong ảnh trái sẽ có độ sáng $\mathrm{gain} \cdot v + \mathrm{offset}$ trong ảnh phải. Cả $\mathrm{gain}$ (từ 0.35 đến 1.65) và $\mathrm{offset}$ (trong khoảng ±0.2) đều thay đổi dần trên ảnh, tạo thành những mảng sáng tối rộng ít nhất khoảng một phần năm bề ngang ảnh.
- **Che khuất (occlusion)**: ngay bên trái một vật ở gần, máy ảnh bên trái thấy một dải nền mà máy ảnh bên phải không thấy, vì bị vật đó che mất. Những điểm ảnh này không có điểm khớp.

## Nhiệm vụ

```python
def solve(left: np.ndarray, right: np.ndarray, max_disparity: int) -> np.ndarray
```

- `left` và `right` có cùng kích thước `(H, W)`, giá trị trong $[0, 1]$, $32 \le H \le 384$, $48 \le W \le 512$.
- $4 \le \texttt{max\_disparity} \le 64$ và $\texttt{max\_disparity} \le W / 3$. Mọi disparity thật đều nằm trong $[0, \texttt{max\_disparity}]$, kể cả hai đầu.
- Trả về một mảng kích thước `(H, W)`: disparity của mọi điểm ảnh trong `left` (chỉ cần số nguyên; số thực cũng được chấp nhận).

## Cách chấm

Một điểm ảnh được tính là đúng nếu disparity của bạn lệch không quá 1 so với giá trị thật (một số thực). Chỉ những điểm ảnh mà máy ảnh bên phải nhìn thấy mới được chấm: các điểm ảnh bị che khuất, và các điểm ảnh có điểm khớp $x - d$ nằm ngoài mép trái của ảnh phải, đều được bỏ qua, nên ở đó bạn trả về gì cũng được.

Một test đạt nếu ít nhất 80% số điểm ảnh được chấm của test đó đúng.

## Ví dụ

```python
scene = np.random.default_rng(0).uniform(0, 1, (40, 60))
left, right = scene[:, :-5], scene[:, 5:]   # every point sits 5 pixels further left in the right image
solve(left, right, 16)                      # 5 wherever x ≥ 5
```

Với $x < 5$, điểm khớp nằm ngoài ảnh phải, nên các cột đó không được chấm.

## Ghi chú

Một điểm ảnh thì không đủ để nhận ra một điểm của cảnh: trên cùng hàng còn những điểm ảnh khác có độ sáng gần như vậy. Vì thế hãy so sánh các cửa sổ, và với mỗi điểm ảnh, giữ lại disparity có chi phí thấp nhất. Có ba điều cần nghĩ tới:

- **Tốc độ.** Với một giá trị $d$, hiệu tại mọi điểm ảnh chính là một ảnh duy nhất, `left[:, d:] - right[:, :W - d]`, và chi phí của các cửa sổ là một [bộ lọc hộp (box filter)](concept:local-statistics) áp lên một đại lượng tính từ ảnh đó. Như vậy mỗi disparity chỉ cần một lượt qua ảnh, thay vì mỗi điểm ảnh một lượt.
- **Độ phơi sáng.** Nếu dùng tổng bình phương hay tổng trị tuyệt đối của các hiệu, một cửa sổ sai nhưng tình cờ có độ sáng phù hợp sẽ thắng cửa sổ khớp thật. Chỉnh sáng một lần cho cả ảnh là chưa đủ, vì độ phơi sáng thay đổi từ chỗ này sang chỗ khác. Nhưng trong một cửa sổ nhỏ, thay đổi đó gần như chỉ là cộng thêm một hằng số: đại lượng thống kê nào của các hiệu trong cửa sổ không đổi khi cộng thêm một hằng số?
- **Kích thước cửa sổ.** Cửa sổ nhỏ thì chạy theo nhiễu; cửa sổ lớn thì làm nhoè qua các ranh giới độ sâu, khiến vật ở gần bị phình ra. Hãy xem ảnh lỗi của các test mẫu và tìm kích thước cân bằng được hai điều đó.
