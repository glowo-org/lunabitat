**Biến đổi Hough (Hough transform)** tìm đường thẳng bằng cách bỏ phiếu. Bản đồ cạnh (edge map) đánh dấu các điểm ảnh nằm trên cạnh, nhưng không cho biết những điểm nào cùng nằm trên một đường thẳng. Vì vậy, mỗi điểm ảnh cạnh bỏ phiếu cho mọi đường thẳng đi qua nó: các điểm ảnh của cùng một đường thẳng đều bỏ phiếu cho đường thẳng đó, và nó hiện lên thành một đỉnh (peak) trong bảng phiếu. Đường thẳng bị đứt quãng, hay nằm giữa nhiễu, vẫn gom được phiếu của mình.

Mọi đường thẳng đều viết được ở [dạng pháp tuyến (normal form)](concept:line-normal-form), $\rho = x \cos\theta + y \sin\theta$. Với một điểm ảnh $(x, y)$, mỗi $\theta$ cho ra một $\rho$: các phiếu của nó nằm trên một đường cong.

![Mỗi điểm ảnh cạnh ở bên trái bỏ phiếu dọc theo đường cong cùng màu ở bên phải. Đường cong của $A$, $B$ và $C$ gặp nhau tại một điểm, chính là $\theta$ và $\rho$ của đường thẳng chứa chúng; đường cong của $Q$ không đi qua điểm đó.](figure:votes)

Hãy lập bảng phiếu (accumulator):

- $\theta_j = j \cdot \pi / \texttt{n\_theta}$ với $j = 0, \dots, \texttt{n\_theta} - 1$, tính bằng `np.arange(n_theta) * np.pi / n_theta`.
- $D = \left\lceil \sqrt{(H - 1)^2 + (W - 1)^2} \right\rceil$, và có $2D + 1$ ô (bin) cho $\rho$.
- Mỗi điểm ảnh cạnh ở cột $x$, hàng $y$ cộng một phiếu vào ô $[\lfloor \rho + 0.5 \rfloor + D,\ j]$ với mọi $j$, trong đó $\rho = x \cdot \cos(\theta_j) + y \cdot \sin(\theta_j)$ (tính đúng theo thứ tự này).

## Nhiệm vụ

```python
def solve(edges: np.ndarray, n_theta: int) -> np.ndarray
```

- `edges` có kích thước `(H, W)`, dtype `bool`, $1 \le H, W \le 1024$, có nhiều nhất 50 000 điểm ảnh cạnh; $1 \le \texttt{n\_theta} \le 360$.
- Trả về một mảng số nguyên kích thước `(2D + 1, n_theta)` chứa số phiếu.

## Ví dụ

```python
edges = np.zeros((3, 3), bool); edges[:, 1] = True     # vertical line x = 1
acc = solve(edges, 2)                                  # θ = 0 and θ = π/2; D = 3
acc[:, 0]   # column θ = 0: all 3 votes at ρ = 1, i.e. row 1 + 3 = 4
acc[:, 1]   # column θ = π/2: one vote each at ρ = 0, 1, 2 (rows 3, 4, 5)
```

## Ghi chú

Tính $\rho$ cho mọi điểm ảnh cạnh và mọi góc trong một ma trận `(P, n_theta)`, rồi [đếm phiếu](concept:grouped-reductions) bằng `np.add.at`, hoặc bằng một lần gọi `np.bincount` trên các chỉ số `(rho_bin, j)` đã trải phẳng (flatten).
