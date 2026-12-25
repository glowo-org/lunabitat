Hãy cắt một bức ảnh thành những hình vuông nhỏ, gọi là các **mảnh ảnh (patch)**, rồi nhìn từng mảnh một. Phần lớn chỉ có rất ít thứ để xem: một khoảng tường, một biên giữa bên tối và bên sáng, một đốm. Một mảnh ảnh $64 \times 64$ điểm ảnh là 4096 con số, nhưng những mảnh như vậy không cần đến 4096 con số cho mỗi mảnh.

Phân tích thành phần chính (principal component analysis, PCA) học từ nhiều mảnh ảnh những gì chúng có chung: **mảnh ảnh trung bình (mean patch)**, và vài hướng mà dọc theo đó các mảnh khác mảnh trung bình nhiều nhất. Một hướng có một con số cho mỗi điểm ảnh, nên nó cũng là một mảnh ảnh, gọi là **eigen-patch**. Khi đó, một mảnh ảnh mới, không nằm trong số các mảnh đã học, được mô tả bằng vài **số đo (score)**, mỗi eigen-patch một số.

![Mảnh ảnh trung bình cộng với ba số đo nhân ba eigen-patch cho một bản mờ của mảnh ảnh mới: 3 con số thay cho 1024. Thêm eigen-patch thì bản này nét hơn. Trong một eigen-patch, xám trung bình là 0, sáng hơn là dương và tối hơn là âm. Mỗi eigen-patch có độ dài 1, nên các phần tử của nó đều nhỏ.](figure:patch_from_scores)

Ví dụ nổi tiếng nhất là khuôn mặt. Các hướng của một bảng ảnh khuôn mặt được gọi là **eigenface** (Turk và Pentland, 1991), và một khuôn mặt mới được nhận ra nhờ các số đo của nó.

Trong *Fewer Numbers per Point*, bạn đã làm tất cả những việc này bằng tay, với vài điểm có hai hoặc ba toạ độ. Các định nghĩa không thay đổi. Nhưng giờ mỗi điểm là một mảnh ảnh có hàng nghìn toạ độ, và cách đã dùng khi làm bằng tay thì quá chậm ở cỡ này. Ở đây bạn viết code đủ nhanh: code học một vài mẫu chung từ nhiều mảnh ảnh, rồi dùng chúng để mô tả các mảnh ảnh mới.

Bạn cũng cần biết [phân tích trị kỳ dị (singular value decomposition)](concept:svd), như trong *A Few Layers Are Enough*.

## Cần tính gì

Hãy viết các mảnh ảnh dùng để học thành một bảng $X$, mỗi hàng một mảnh. Bảng có $N$ hàng và $D$ cột, mỗi cột ứng với một điểm ảnh: các điểm ảnh của một mảnh được đọc lần lượt từng hàng.

- **Mảnh ảnh trung bình** $\mu$ chứa trung bình của từng cột của $X$. Trừ $\mu$ khỏi mọi hàng, bạn được bảng **đã trung tâm hoá (centred)** $X_c$.
- [Ma trận hiệp phương sai (covariance matrix)](concept:covariance-and-correlation) của các mảnh ảnh là $C = \frac{1}{N} X_c^\top X_c$. Nó có $D$ hàng và $D$ cột. Hãy chia cho $N$, không bao giờ chia cho $N - 1$.
- Các **thành phần (component)** $q_1, q_2, \dots$ là các hướng chính (principal direction) của các mảnh ảnh: các vectơ riêng (eigenvector) của $C$, có độ dài 1, xếp theo trị riêng (eigenvalue) giảm dần $\lambda_1 \ge \lambda_2 \ge \dots$ Trị riêng $\lambda_i$ là **phương sai (variance)** của các mảnh ảnh dọc theo $q_i$.
- **Tỉ lệ (share)** của $k$ thành phần đầu tiên là phần mà chúng chiếm trong tổng phương sai, $(\lambda_1 + \dots + \lambda_k) / (\lambda_1 + \dots + \lambda_D)$.

Tiếp theo là một **mảnh ảnh mới** $y$. Nó cũng có $D$ điểm ảnh như vậy, và không nhất thiết là một hàng của $X$:

- Số đo của nó dọc theo $q_i$ là $z_i = q_i \cdot (y - \mu)$, với mảnh ảnh trung bình của $X$.
- Nó được **dựng lại (rebuilt)** từ $k$ số đo đầu tiên: $\hat y = \mu + z_1 q_1 + \dots + z_k q_k$.
- **Sai số (error)** của nó là khoảng cách từ $y$ tới $\hat y$. **Sai số bình phương trung bình (mean squared error)** của nhiều mảnh ảnh mới là trung bình của các bình phương sai số.

Nếu $q_i$ là một vectơ riêng có độ dài 1 thì $-q_i$ cũng vậy. Dùng vectơ nào cũng được: số đo cũng đổi dấu theo, và $\hat y$ giữ nguyên.

## Vì sao không thể làm đúng như định nghĩa

Hãy đếm những gì định nghĩa phải tạo ra khi có $N = 600$ mảnh ảnh $64 \times 64$ điểm ảnh. $C$ có $4096 \cdot 4096$ phần tử, gần 17 triệu: gấp bảy lần số phần tử của bảng đã sinh ra nó. Sau đó `np.linalg.eigh` tìm cả 4096 vectơ riêng, dù chỉ cần 16, và khối lượng tính toán của nó tăng theo $D^3$. Việc đó mất vài giây, lâu hơn mười lần thời gian lời giải mẫu cần cho cả test.

Vậy mà bảng này chỉ có 600 hàng. Mọi thứ đề bài hỏi về nó đều tìm được mà không cần một mảng có 4096 hàng và 4096 cột. Tìm ra cách làm chính là bài toán này.

## Nhiệm vụ

```python
def solve(X: np.ndarray, Y: np.ndarray, k: int) -> np.ndarray
```

- `X` là một mảng uint8 có shape `(N, D)`: các mảnh ảnh dùng để học, mỗi hàng một mảnh, mức xám từ 0 đến 255. $2 \le N \le 3000$ và $1 \le D \le 6144$. Có bảng cao, $N > D$, và có bảng rộng, $N < D$. Bảng nào có hơn 600 mảnh ảnh thì mỗi mảnh có không quá 256 điểm ảnh.
- `Y` là một mảng uint8 có shape `(M, D)`: các mảnh ảnh mới, mỗi hàng một mảnh, $1 \le M \le 16$.
- `k` là số thành phần cần giữ: $1 \le k \le 16$ và $k \le \min(N - 1, D)$. Trong mọi test, $k$ phương sai đầu tiên đều dương, và $\lambda_k$ lớn hơn $\lambda_{k+1}$ ít nhất 2%, nên các mảnh ảnh dựng lại là hoàn toàn xác định.
- Trả về một mảng float64 có shape `(k + 1 + M * D + 1,)`, tức là `np.concatenate([variances, [share], rebuilt.ravel(), [error]])`:
  - `variances`, có shape `(k,)`: $\lambda_1, \dots, \lambda_k$;
  - `share`: một số, tỉ lệ của $k$ thành phần này;
  - `rebuilt`, có shape `(M, D)`: hàng $i$ là mảnh ảnh mới `Y[i]` dựng lại từ $k$ số đo của nó, không làm tròn và không cắt về khoảng mức xám;
  - `error`: một số, sai số bình phương trung bình của $M$ mảnh ảnh mới.
- Hãy tính toán bằng float64. Lời giải chỉ chạy với numpy.
- Các test lớn nhất dùng để kiểm tra giới hạn thời gian. Các bảng rộng lớn nhất có 600 mảnh ảnh, mỗi mảnh 6144 điểm ảnh; bảng cao lớn nhất có 3000 mảnh ảnh, mỗi mảnh 256 điểm ảnh. Giới hạn bộ nhớ là 1024 MB.

## Cách chấm

Mọi số trong mảng của bạn phải lệch không quá $10^{-6} \cdot \max(1, |v|)$ so với giá trị $v$ của lời giải mẫu.

## Ví dụ

```python
X = np.array([[80, 20], [20, 100], [70, 75], [30, 45]], np.uint8)   # 4 patches of 2 pixels
Y = np.array([[60, 90], [50, 10]], np.uint8)                        # 2 new patches
solve(X, Y, 1)
# [1250.  0.8  39.2  74.4  74.  28.  788.]
#  variance, share, two rebuilt patches, error
```

Bảng này đủ nhỏ để tính đúng theo định nghĩa. Mảnh ảnh trung bình là $(50, 60)$, và các mảnh ảnh đã trung tâm hoá là $(30, -40)$, $(-30, 40)$, $(20, 15)$ và $(-20, -15)$. Vậy

$$
C = \frac{1}{4} \begin{bmatrix} 2600 & -1800 \\ -1800 & 3650 \end{bmatrix} = \begin{bmatrix} 650 & -450 \\ -450 & 912.5 \end{bmatrix}
$$

Các trị riêng của nó là $1250$ và $312.5$, nên tỉ lệ của thành phần thứ nhất là $1250 / 1562.5 = 0.8$. Một vectơ riêng có độ dài 1 ứng với $1250$ là $q_1 = (-0.6, 0.8)$.

Nhìn từ mảnh ảnh trung bình, mảnh ảnh mới thứ nhất là $(10, 30)$. Số đo của nó là $-0.6 \cdot 10 + 0.8 \cdot 30 = 18$, nên nó được dựng lại thành $(50, 60) + 18\,(-0.6, 0.8) = (39.2, 74.4)$. Điểm đó cách $(60, 90)$ một khoảng $26$. Mảnh ảnh mới thứ hai có số đo $-40$ và được dựng lại thành $(74, 28)$, cách $(50, 10)$ một khoảng $30$. Sai số bình phương trung bình là $(26^2 + 30^2) / 2 = 788$.

Test mẫu thứ hai là một bảng cao, 300 mảnh ảnh $16 \times 16$ điểm ảnh. Test mẫu thứ ba là một bảng rộng, 120 mảnh ảnh $32 \times 32$. Hình của hai test này cho thấy mảnh ảnh trung bình, các thành phần đầu tiên được vẽ thành mảnh ảnh, và các mảnh ảnh mới đặt phía trên những gì dựng lại được từ chúng.

## Ghi chú

- **Mảnh ảnh cũ và mảnh ảnh mới.** Với chính các mảnh ảnh của $X$, sai số bình phương trung bình đúng bằng tổng các phương sai đã bỏ đi, như trong *Fewer Numbers per Point*: các thành phần được khớp với chính những mảnh đó. Với các mảnh ảnh mới, nó là một số khác, và bạn phải đo nó.
- **Trong scikit-learn**, thư viện không được cài ở đây: sau `pca = PCA(k, svd_solver="full").fit(X)`, tỉ lệ là tổng của `pca.explained_variance_ratio_`, và `rebuilt` là `pca.inverse_transform(pca.transform(Y))`.
