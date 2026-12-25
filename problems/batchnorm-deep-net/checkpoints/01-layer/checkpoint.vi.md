---
title: Một lớp, tính xuôi và tính ngược
---
Ở đây bạn viết lớp chuẩn hoá theo lô (batch normalisation) theo cả hai chiều, xuôi và ngược, đúng như khi nó chạy **trong lúc huấn luyện**. Chiều ngược khó hơn: trung bình và phương sai lấy từ cả lô, nên mỗi đầu vào của một kênh ảnh hưởng đến mọi đầu ra của kênh đó.

## Lượt tính xuôi (forward pass)

Đầu vào `x` có kích thước `(N, C, H, W)`: một lô gồm `N` bản đồ đặc trưng (feature map), mỗi bản đồ có `C` kênh. Kênh $c$ có $m = N \cdot H \cdot W$ số $x_{ncij}$. Lớp này tính trung bình và phương sai của chúng,

$$\mu_c = \frac{1}{m} \sum_{n,i,j} x_{ncij} \qquad \sigma_c^2 = \frac{1}{m} \sum_{n,i,j} (x_{ncij} - \mu_c)^2$$

dùng hai số đó để chuẩn hoá, rồi nhân và cộng với hai tham số của mỗi kênh, $\gamma_c$ và $\beta_c$:

$$\hat{x}_{ncij} = \frac{x_{ncij} - \mu_c}{\sqrt{\sigma_c^2 + \varepsilon}} \qquad y_{ncij} = \gamma_c \, \hat{x}_{ncij} + \beta_c$$

Ba quy ước:

- trung bình và phương sai tính trên cả lô **và** cả hai trục của ảnh: mỗi kênh có một trung bình và một phương sai, không phải mỗi vị trí điểm ảnh một cặp, cũng không phải mỗi ảnh một cặp;
- phương sai chia cho $m$, không phải $m - 1$;
- hằng số nhỏ $\varepsilon$ được cộng vào phương sai, bên trong dấu căn.

## Lượt tính ngược (backward pass)

Phần còn lại của mạng biến `y` thành một con số, giá trị mất mát (loss) $L$. Lan truyền ngược (backpropagation) đưa về `dy`, với $dy_{ncij} = \partial L / \partial y_{ncij}$, và lớp này phải trả lại ba gradient:

- `dgamma` $= \partial L / \partial \gamma$ và `dbeta` $= \partial L / \partial \beta$, mỗi mảng có kích thước `(C,)`;
- `dx` $= \partial L / \partial x$, cùng kích thước với `x`.

Hai gradient đầu chỉ là của một phép nhân và một phép cộng bình thường. Gradient thứ ba thì không: mỗi $x$ tác động trực tiếp đến $y$ của chính nó, và còn tác động đến mọi $y$ trong kênh qua trung bình và qua phương sai. [Quy tắc chuỗi (chain rule)](concept:multivariable-chain-rule) phải đi theo cả ba con đường.

## Nhiệm vụ

```python
def solve(x: np.ndarray, gamma: np.ndarray, beta: np.ndarray, eps: float, dy: np.ndarray) -> np.ndarray
```

- `x` và `dy` là các mảng float64 kích thước `(N, C, H, W)`, với `1 ≤ N ≤ 128`, `1 ≤ C ≤ 512`, `1 ≤ H, W ≤ 64` và tổng cộng nhiều nhất 524 288 số.
- `gamma` và `beta` là các mảng float64 kích thước `(C,)`. Một phần tử của `gamma` có thể bằng 0 hoặc âm.
- `0 ≤ eps ≤ 0.1`. Một kênh có thể gồm toàn các số bằng nhau, hoặc chỉ có một số (`N = H = W = 1`); hễ có phương sai bằng 0 thì `eps` dương.
- Trả về một mảng phẳng gồm `2·N·C·H·W + 2·C` số: `y`, rồi `dx`, rồi `dgamma`, rồi `dbeta`, mỗi mảng được trải phẳng (flatten) lần lượt theo từng hàng (row-major), tức là `np.concatenate([y.ravel(), dx.ravel(), dgamma, dbeta])`.

Chỉ dùng được numpy.

## Cách chấm

Mỗi số được lệch không quá `1e-6 · max(1, |expected|)` so với đáp án (expected). Khi bài sai, kết quả chấm chỉ ra phần tử sai đầu tiên của mỗi phần trong bốn phần, và cho biết phần nào đã đúng.

## Ví dụ

Một kênh, hai bản đồ 2×2, và `eps = 0` để các số đều nguyên:

```python
x = np.array([2.0, 4, 4, 4, 5, 5, 7, 9]).reshape(2, 1, 2, 2)
gamma, beta, eps = np.array([2.0]), np.array([1.0]), 0.0
dy = np.zeros((2, 1, 2, 2)); dy[1, 0, 1, 1] = 8.0      # the loss looks at one output only
solve(x, gamma, beta, eps, dy)
# y      = [-2, 0, 0, 0, 1, 1, 3, 5]
# dx     = [ 2, 0, 0, 0, -1, -1, -3, 3]
# dgamma = [16]        dbeta = [8]
```

Tám số này có trung bình 5 và phương sai 4, nên $\hat{x}$ là `[-1.5, -0.5, -0.5, -0.5, 0, 0, 1, 2]` và `y = 2·x̂ + 1`. (Lớp có sẵn của PyTorch không nhận `eps = 0` khi huấn luyện; muốn so với nó, hãy dùng một `eps` rất nhỏ như `1e-12`.)

Chỉ đầu ra cuối cùng có mặt trong hàm mất mát, vậy mà bốn đầu vào khác cũng nhận được gradient. Thử tăng số 2 ở góc: trung bình tăng, độ phân tán giảm, và cả hai làm đầu ra cuối cùng thay đổi. Một lớp có hệ số nhân và độ dịch cố định thì sẽ cho `dx = [0, 0, 0, 0, 0, 0, 0, 8]`.

## Ghi chú

- **Đi theo đồ thị tính toán.** Viết lượt tính xuôi thành các bước nhỏ (trung bình, các giá trị đã trừ trung bình, phương sai, căn bậc hai, phép chia, rồi nhân và cộng) và đi ngược lại từng bước một, như trong *A Hidden Layer by Hand*. Các giá trị đã trừ trung bình được dùng hai lần, `x` cũng vậy.
- **Hai phép thử không cần đáp án.** Cộng cùng một số vào mọi $x$ của một kênh thì $y$ không đổi: các phần tử của `dx` trong một kênh phải có **tổng bằng 0**. Nhân các giá trị đã trừ trung bình với cùng một thừa số thì, khi `eps = 0`, cũng không có gì thay đổi: tổng của `dx · x̂` trên một kênh cũng phải bằng 0.
- **Thử bằng số**, với phép [kiểm tra bằng sai phân hữu hạn (finite-difference check)](concept:finite-difference-check). Lấy $L = \sum y \cdot dy$ với `dy` cố định. Nhích một phần tử của `x` lên rồi xuống một đoạn nhỏ $h$, và so $(L_+ - L_-) / 2h$ với phần tử tương ứng trong `dx` của bạn.
- `gamma` có kích thước `(C,)`, và numpy khớp mảng 1D với trục **cuối cùng** của `x`.
- Trong test mẫu thứ ba, lô là một bức ảnh nhỏ ở bốn mức phơi sáng (exposure), và hàm mất mát chỉ xét ảnh đầu tiên: hãy xem gradient về đến những đâu.
