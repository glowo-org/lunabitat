Máy ảnh không lưu lượng ánh sáng đã tới một điểm ảnh. Nó lưu một giá trị điểm ảnh, và giữa hai đại lượng đó là một đường cong, gọi là **đường đáp ứng (response)** của máy ảnh. Để tìm đường cong này, bạn chụp một bảng các ô xám ở nhiều tốc độ màn trập, rồi khớp một đa thức với các mẫu đo. [Hệ phương trình chuẩn (normal equations)](concept:least-squares) làm việc đó trong hai dòng code. Nhưng nó nhân các cột của hệ với nhau, và ở bậc 10, phép nhân ấy làm mất khoảng một nửa số chữ số mà máy tính giữ được: đường cong tính ra bị sai mà không có cảnh báo nào. Trong bài này bạn sẽ thấy vì sao, và viết một phép khớp giữ được các chữ số đó.

Mọi phương pháp cộng ánh sáng lại với nhau đều cần đường cong này, vì trước hết phải khử nó đi. Quen thuộc nhất là ghép ảnh HDR, kết hợp một ảnh phơi sáng ngắn với một ảnh phơi sáng dài của cùng một cảnh.

## Viết phép khớp thành một hệ

Mỗi ô xám trong mỗi bức ảnh cho một **mẫu đo (sample)**: giá trị điểm ảnh $x$ mà máy ảnh đã lưu, từ 0 đến 1, và độ phơi sáng (exposure) $y$ mà ô đó thật sự nhận được. Mô hình là một đa thức bậc $d$, trong thực tế có bậc tới khoảng 10 (Mitsunaga và Nayar, 1999):

$$
y \approx c_0 + c_1 x + c_2 x^2 + \dots + c_d x^d
$$

Đây là bình phương tối thiểu (least squares), như trong *The Line Nobody Is On*, nhưng có tới mười một ẩn thay vì hai. Hệ là $A\,c \approx y$, mỗi mẫu đo một hàng:

$$
A = \begin{bmatrix} 1 & x_1 & x_1^2 & \cdots & x_1^d \\ 1 & x_2 & x_2^2 & \cdots & x_2^d \\ \vdots & \vdots & \vdots & & \vdots \\ 1 & x_N & x_N^2 & \cdots & x_N^d \end{bmatrix}
$$

$A$ có $N$ hàng và $n = d + 1$ cột. Các cột được đếm từ 0: cột $k$, gọi là $a_k$, chứa $x^k$ của mọi mẫu đo.

Trong khoảng từ 0 đến 1, các luỹ thừa bậc cao trông đều giống nhau: phẳng ở gần 0, rồi dốc đứng lên 1. Vì vậy các cột cuối của $A$ gần như song song: khi các mẫu đo trải đều, góc giữa $a_9$ và $a_{10}$ chưa tới $3^\circ$. Đường cong tốt nhất vẫn tồn tại, và chỉ có một. Nhưng phần khác biệt giữa các cột này rất nhỏ, và cách giải phải giữ được nó.

## Bình phương gây ra điều gì

Hệ phương trình chuẩn là $A^\top A\,c = A^\top y$, trong đó $A^\top A$ chứa tích vô hướng của mọi cặp cột. Để thấy chuyện gì xảy ra với những cột gần giống nhau, hãy lấy ví dụ nhỏ nhất có thể:

$$
A = \begin{bmatrix} 1 & 1 \\ \varepsilon & 0 \\ 0 & \varepsilon \end{bmatrix} \qquad \varepsilon = 10^{-8}
$$

Chỉ có $\varepsilon$ phân biệt hai cột. float64 giữ [khoảng 16 chữ số](concept:float-precision) của mỗi số, nên nó lưu ma trận $A$ này không khó khăn gì. Giờ hãy tính các tích vô hướng:

$$
A^\top A = \begin{bmatrix} 1 + \varepsilon^2 & 1 \\ 1 & 1 + \varepsilon^2 \end{bmatrix}
$$

Khác biệt trước đây là $\varepsilon = 10^{-8}$. Giờ nó là $\varepsilon^2 = 10^{-16}$, lại đứng cạnh một số 1. Như vậy là quá một chữ số so với những gì float64 giữ được: $1 + 10^{-16}$ được lưu thành $1$. Khi đó cả bốn phần tử bằng nhau, và một ma trận như thế không có nghịch đảo. Khác biệt đã mất trước khi bạn bắt đầu giải, mà không có lỗi nào được báo.

**Khi hướng của hai cột khác nhau khoảng $\varepsilon$, thứ phân biệt chúng trong $A^\top A$ chỉ còn cỡ $\varepsilon^2$.** Một khác biệt ở chữ số thứ 8 bị đẩy tới chữ số thứ 16. Vì vậy với $A^\top A$, bạn chỉ dùng được khoảng một nửa số chữ số mình có.

## Trực giao hoá thay vì bình phương

[Quy trình Gram–Schmidt](concept:gram-schmidt) không tính tích đó. Nó trừ. Hãy chạy nó trên chính ma trận $A$ này:

- $a_0$ có độ dài $\sqrt{1 + \varepsilon^2}$, được float64 lưu thành 1. Vậy $q_0 = a_0 = (1, \varepsilon, 0)$.
- $q_0 \cdot a_1 = 1$, nên $u_1 = a_1 - 1 \cdot q_0 = (0, -\varepsilon, \varepsilon)$.

Số lớn mà hai cột có chung đã triệt tiêu. Chỉ còn lại khác biệt, vẫn giữ nguyên cỡ $\varepsilon$, và không có số nào lớn hơn đứng cạnh nó. Độ dài $\sqrt{2}\,\varepsilon$ của nó nằm ở góc của $R$.

![Trái: $A$, có hai cột chỉ khác nhau ở $\varepsilon = 10^{-8}$ (cam). Trên: trong $A^\top A$, khác biệt đã mất (đỏ). Dưới: trong $R$, nó vẫn còn (cam).](figure:squared)

Với mọi $A$ có các cột độc lập, quy trình này cho $A = QR$, như trong *What a Fit Can Reach*. $Q$ có $N$ hàng và $n$ cột, và các cột của nó trực chuẩn (orthonormal): $Q^\top Q = I$. $R$ có kích thước $n \times n$, với các số 0 ở dưới đường chéo. Phép khớp là nghiệm của một hệ tam giác:

$$
R\,c = Q^\top y
$$

Trên giấy, hệ này có cùng nghiệm với hệ phương trình chuẩn. Trong float64, nó giữ được nhiều chữ số hơn, vì không bao giờ phải tính $A^\top A$:

![Các mẫu đo của test mẫu thứ ba, được khớp với mọi bậc từ 1 đến 10. Mỗi đường lưới ứng với sai số lớn gấp một trăm lần đường ngay dưới nó. Nét đứt: mức mà bộ chấm cho phép.](figure:kept)

Ở những bậc thấp nhất, bạn không thể phân biệt hai cách. Từ bậc 4 đến bậc 10, hệ phương trình chuẩn mất chín chữ số, còn $R\,c = Q^\top y$ chỉ mất ba.

Sai số $0.00003$ ở bậc 10, trên thang từ 0 đến 1, trông có vẻ vô hại. Nhưng nhiều code GPU chạy bằng float32, chỉ giữ khoảng 7 chữ số. Ở đó, với cùng các mẫu đo này, hệ phương trình chuẩn đã sai khoảng $0.02$ ngay ở bậc 6.

## Nhiệm vụ

```python
def solve(x: np.ndarray, y: np.ndarray, degree: int, query: np.ndarray) -> np.ndarray
```

- `x` và `y` là các mảng float64 có shape `(N,)`, chứa các mẫu đo. `x[i]` là một giá trị điểm ảnh, $0 \le x_i \le 1$. `y[i]` là độ phơi sáng của nó, từ khoảng 0 đến khoảng 1 (nhiễu đưa vài giá trị ra ngoài một chút).
- `degree` là bậc $d$ của đa thức, một số nguyên với $0 \le d \le 10$. Đặt $n = d + 1$.
- $n \le N \le 2 \cdot 10^5$. `x` chứa ít nhất $n$ giá trị khác nhau, nên các cột của $A$ độc lập. Mẫu đo tối nhất không quá $0.005$ và mẫu đo sáng nhất ít nhất là $0.995$.
- `query` là một mảng float64 có shape `(M,)`, $1 \le M \le 4096$: các giá trị điểm ảnh từ 0 đến 1, theo thứ tự bất kỳ. Thường thì đó là mọi mức của một ảnh, $0, \tfrac{1}{255}, \dots, 1$.
- Trả về một mảng float64 có shape `(n * n + M,)`, tức là `np.concatenate([R.ravel(), values])`:
  - trước hết là $n^2$ phần tử của $R$, lần lượt từng hàng, kể cả các số 0 ở dưới đường chéo. $R$ là thừa số tam giác của $A = QR$, với $A$ của đề bài này, và có đường chéo dương;
  - sau đó là `values`: giá trị của đa thức khớp được, $c_0 + c_1 q + \dots + c_d q^d$, tại mọi $q$ của `query`, theo thứ tự của `query`.
- Lời giải chỉ chạy với numpy. Bạn có thể gọi hàm phân tích QR của nó, `np.linalg.qr`, hoặc tự viết Gram–Schmidt. Hãy đọc phần Ghi chú trước: công thức Gram–Schmidt, nếu chép nguyên thành code, cũng làm mất chữ số.
- Các test lớn nhất có $N = 2 \cdot 10^5$. Một lời giải tính trên cả cột thì đủ nhanh. Một vòng lặp Python qua các mẫu đo thì quá chậm.

## Cách chấm

$R$ của bạn không được so từng số với $R$ của lời giải mẫu. Bộ chấm dựa vào công dụng của $R$: với $R$ đúng, ma trận $A\,R^{-1}$ là $Q$, và các cột của nó trực chuẩn. Một đáp án được chấp nhận khi tất cả các điều sau đều đúng:

- $R$ bằng 0 ở dưới đường chéo, mỗi phần tử sai lệch không quá $10^{-9}$ lần phần tử lớn nhất của $R$, và mọi số trên đường chéo đều dương.
- Các cột của $Q = A\,R^{-1}$ trực chuẩn: mọi phần tử của $Q^\top Q - I$ có độ lớn không quá $10^{-7}$. Chỉ thừa số tam giác của $A$ mới thoả mãn điều này.
- Mọi phần tử của `values` sai lệch không quá $10^{-7}$ so với lời giải mẫu.

Một lời giải giữ được các chữ số thì đúng tới khoảng $10^{-9}$ ở cả hai phép kiểm tra, nên các giới hạn trên vẫn còn rộng. Một lời giải đi qua $A^\top A$ thì qua được các test bậc thấp và trượt phần lớn các test bậc cao.

## Ví dụ

```python
x = np.array([0.0, 0.0, 1.0, 1.0])
y = np.array([0.1, 0.3, 0.8, 1.0])
solve(x, y, 1, np.array([0.0, 0.5, 1.0]))
# [2.   1.   0.   1.   0.2  0.55 0.9 ]
#  R, row by row       values
```

Đây là hai ô xám, một ô tối và một ô sáng, mỗi ô được đo hai lần. Bậc là 1, nên $A$ có hai cột $a_0 = (1, 1, 1, 1)$ và $a_1 = (0, 0, 1, 1)$. Gram–Schmidt cho $q_0 = \left(\tfrac{1}{2}, \tfrac{1}{2}, \tfrac{1}{2}, \tfrac{1}{2}\right)$ và $q_1 = \left(-\tfrac{1}{2}, -\tfrac{1}{2}, \tfrac{1}{2}, \tfrac{1}{2}\right)$, nên

$$
R = \begin{bmatrix} 2 & 1 \\ 0 & 1 \end{bmatrix} \qquad Q^\top y = \begin{bmatrix} q_0 \cdot y \\ q_1 \cdot y \end{bmatrix} = \begin{bmatrix} 1.1 \\ 0.7 \end{bmatrix}
$$

Hàng dưới của $R\,c = Q^\top y$ cho $c_1 = 0.7$. Hàng trên cho $2\,c_0 + 0.7 = 1.1$, nên $c_0 = 0.2$. Đường thẳng khớp được là $0.2 + 0.7\,x$, và tại ba giá trị của `query` nó bằng $0.2$, $0.55$ và $0.9$.

Test mẫu thứ hai là một đường cong gamma, khớp với bậc 3; ở đó hệ phương trình chuẩn vẫn đúng tới 14 chữ số. Test mẫu thứ ba là một máy ảnh có đường cong dốc ở cả hai đầu, khớp với bậc 9. Ở đó hệ phương trình chuẩn sai vài phần triệu, quá nhỏ để nhìn thấy, nên độ chênh được vẽ thêm một lần nữa, phóng to.

## Ghi chú

- **Dấu.** `np.linalg.qr(A)` trả về $Q$ và $R$ với $QR = A$, nhưng trên đường chéo của $R$ này có thể có số âm. Để đổi một số như vậy thành dương, hãy đổi dấu hàng đó của $R$ **và** cột tương ứng của $Q$. Nếu chỉ đổi một trong hai, $Q$ không còn đi cùng $R$ nữa.
- **Kích thước của $Q$.** Mặc định, `np.linalg.qr` trả về đúng $Q$ bạn cần, có $N$ hàng và $n$ cột. Với `mode="complete"`, nó có $N$ hàng và $N$ cột: 320 GB ở $N$ lớn nhất.
- **Gram–Schmidt khi có làm tròn.** Công thức trong *Six Numbers, One Rotation* lấy mọi tích vô hướng với chính cột $a_k$. Trên giấy thì đúng. Trong float64, các $q$ tính được không vuông góc hẳn với nhau, các sai số cộng dồn lại, và ở bậc 10 đường cong sai tới $0.01$, tệ hơn cả hệ phương trình chuẩn. Hãy trừ hình chiếu lên $q_0$ trước, lấy tích vô hướng tiếp theo với **phần còn lại**, rồi cứ thế tiếp tục: khi đó mỗi bước cũng bỏ bớt sai số của các bước trước.
- **Co giãn các cột không giúp được gì ở đây.** Chia mỗi cột cho độ dài của nó thì chữa được trường hợp các cột có độ lớn rất khác nhau. Các cột gần song song thì vẫn gần song song.
- **Các thư viện làm thế nào.** `np.polyfit`, `np.linalg.lstsq` và `cv2.createCalibrateDebevec` của OpenCV (hàm tìm đường đáp ứng từ nhiều ảnh có độ phơi sáng khác nhau) dùng SVD, một phép phân tích khác, trên chính $A$. Chúng cũng không bao giờ tính $A^\top A$.
