Máy ảnh không lưu lượng ánh sáng đã tới một điểm ảnh. Nó lưu một giá trị điểm ảnh, và giữa hai đại lượng đó là một đường cong, gọi là **đường đáp ứng** (response) của máy ảnh. Đường cong này không phải đường thẳng. Nhiều máy ảnh dành cho các tông tối nhiều giá trị điểm ảnh hơn tỉ lệ thật của chúng, và nén các vùng sáng lại. Một số khác, như phim chụp ảnh, nén cả hai đầu. Mỗi đời máy có một đường cong riêng.

Mọi phương pháp cộng ánh sáng lại với nhau đều phải khử đường cong đó trước. Ghép ảnh HDR là phương pháp được biết đến nhiều nhất: nó kết hợp một ảnh phơi sáng ngắn và một ảnh phơi sáng dài của cùng một cảnh, và tổng chỉ có nghĩa khi các giá trị tỉ lệ với ánh sáng.

Vì vậy người ta đo đường cong. Bạn chụp một bảng các ô xám với nhiều tốc độ màn trập. Mỗi ô trong mỗi bức ảnh cho một **mẫu đo** (sample): giá trị điểm ảnh $x$ mà máy ảnh đã lưu, và độ phơi sáng $y$ mà ô đó thật sự nhận được, tính được từ bảng xám và tốc độ màn trập. Rồi bạn khớp một đường cong với các mẫu đo. Một mô hình thường dùng là đa thức có bậc tới khoảng 10 (Mitsunaga và Nayar, 1999).

![Các mẫu đo của một máy ảnh (chấm) và đa thức bậc 9 khớp với chúng (xanh lá). Đường cong dốc ở cả hai đầu, vì máy ảnh này nén cả vùng tối lẫn vùng sáng.](figure:samples)

Đây là bình phương tối thiểu (least squares), như trong bài *The Line Nobody Is On*, với tới mười một ẩn thay vì hai. Khi làm bằng tay, bạn giải nó bằng hệ phương trình chuẩn (normal equations). Trong code, cách đó chỉ tốn hai dòng, và ở bậc 10 hai dòng đó trả về một đường cong sai mà không có cảnh báo nào. Bài *What a Fit Can Reach* đã cho thấy cách kia, đi qua $Q$ và $R$, và nói rằng code chọn cách đó. Ở đây bạn thấy vì sao, trên những con số mà máy tính làm tròn, và bạn viết cách đó thành code.

## Phép khớp viết thành một hệ

Mô hình là một đa thức bậc $d$ theo giá trị điểm ảnh:

$$
y \approx c_0 + c_1 x + c_2 x^2 + \dots + c_d x^d
$$

Đường cong thì uốn, nhưng các ẩn là các hệ số $c_0, \dots, c_d$, và đối với chúng mô hình chỉ là một tổng đơn giản. Bình phương tối thiểu chỉ đòi hỏi có thế. Mỗi mẫu đo cho một phương trình, và tất cả tạo thành hệ $A\,c \approx y$ với một hàng cho mỗi mẫu đo:

$$
A = \begin{bmatrix} 1 & x_1 & x_1^2 & \cdots & x_1^d \\ 1 & x_2 & x_2^2 & \cdots & x_2^d \\ \vdots & \vdots & \vdots & & \vdots \\ 1 & x_N & x_N^2 & \cdots & x_N^d \end{bmatrix}
$$

$A$ có $N$ hàng và $n = d + 1$ cột. Hãy đếm các cột từ 0, như numpy: cột $k$ chứa $x^k$ của mọi mẫu đo. Gọi nó là $a_k$.

Giờ hãy nhìn các cột này như những đường cong.

![Các luỹ thừa $1, x, x^2, \dots, x^{10}$ với giá trị điểm ảnh $x$ từ 0 đến 1. Sáu luỹ thừa thấp nhất, từ $1$ đến $x^5$ (xanh dương), dễ phân biệt. Từ $x^6$ trở đi (cam), các đường cong gần như nằm đè lên nhau.](figure:powers)

Một giá trị điểm ảnh nằm giữa 0 và 1. Trong khoảng đó, các luỹ thừa cao trông đều giống nhau: phẳng ở gần 0, rồi dốc đứng lên 1. Mỗi cột của $A$ là một trong những đường cong này, đọc tại các mẫu đo. Vì vậy các cột cuối của $A$ gần như là cùng một dãy số. Xem như các mũi tên trong không gian, chúng có hướng gần như giống nhau: khi các mẫu đo trải đều, góc giữa $a_9$ và $a_{10}$ nhỏ hơn $3^\circ$, và $a_{10}$ còn gần hơn nữa với một tổ hợp của tất cả các cột đứng trước nó.

Điều đó không làm cho phép khớp sai. Đường cong tốt nhất vẫn tồn tại, và chỉ có một. Nhưng thứ phân biệt $x^{10}$ với các luỹ thừa thấp hơn thì nhỏ, và nó nằm ở những chữ số rất xa phía sau của $A$. Một cách giải phải giữ được những chữ số đó.

## Bình phương gây ra điều gì

Hệ phương trình chuẩn là $A^\top A\,c = A^\top y$. Ma trận $A^\top A$ chứa tích vô hướng (dot product) của mọi cặp cột. Để thấy điều đó làm gì với những cột gần như giống nhau, hãy lấy ví dụ nhỏ nhất có thể:

$$
A = \begin{bmatrix} 1 & 1 \\ \varepsilon & 0 \\ 0 & \varepsilon \end{bmatrix} \qquad \varepsilon = 10^{-8}
$$

Hai cột giống nhau ở phần tử đầu. Bên dưới, chúng khác nhau một lượng $\varepsilon$. Chỉ con số nhỏ đó phân biệt được chúng. float64 giữ khoảng 16 chữ số của mỗi số, nên ma trận $A$ này không gây khó khăn gì: mỗi phần tử được lưu riêng, số $1$ cũng như số $\varepsilon$.

Giờ hãy lập các tích vô hướng:

$$
A^\top A = \begin{bmatrix} 1 + \varepsilon^2 & 1 \\ 1 & 1 + \varepsilon^2 \end{bmatrix}
$$

Trong $A$, khác biệt là $\varepsilon = 10^{-8}$. Trong $A^\top A$, nó là $\varepsilon^2 = 10^{-16}$, và nó đứng cạnh một số 1. Như vậy là thừa một chữ số so với những gì float64 có: nó lưu $1 + 10^{-16}$ thành $1$.

![Trái: $A$, có hai cột chỉ khác nhau một lượng $\varepsilon = 10^{-8}$ (cam). Trên: $A^\top A$ như float64 lưu nó. $\varepsilon^2$ đã mất (đỏ), và cả bốn phần tử bằng nhau. Dưới: nhân tử tam giác $R$ của cùng ma trận $A$, như float64 lưu nó. Khác biệt vẫn còn đó, ở góc (cam).](figure:squared)

Hai cột được lưu giờ là cùng một cột, và một ma trận như vậy không có nghịch đảo. Dù sau đó hệ phương trình chuẩn được giải bằng cách nào, cách đó cũng bắt đầu từ một ma trận đã mất khác biệt, và không có lỗi nào được báo.

Đây là quy tắc cần nhớ. **Khi hướng của hai cột khác nhau khoảng $\varepsilon$, thứ phân biệt chúng trong $A^\top A$ chỉ có độ lớn $\varepsilon^2$.** Một khác biệt ở chữ số thứ 8 bị đẩy tới chữ số thứ 16. Vì vậy với $A^\top A$, bạn chỉ dùng được khoảng một nửa số chữ số mình có. (Một khối sau đo điều này bằng **số điều kiện** (condition number) của ma trận: khoảng $2 \cdot 10^7$ với các luỹ thừa ở bậc 10, và bình phương của số đó với $A^\top A$.)

## Thay vào đó, hãy trực giao hoá

Gram–Schmidt, từ bài *Six Numbers, One Rotation* và bài *What a Fit Can Reach*, không nhân các cột của $A$ với nhau rồi giữ lại các tích. Nó trừ. Hãy chạy nó trên cùng ma trận $A$:

- $a_0$ có độ dài $\sqrt{1 + \varepsilon^2}$, mà float64 lưu thành 1. Vậy $q_0 = a_0 = (1, \varepsilon, 0)$.
- $q_0 \cdot a_1 = 1$, nên $u_1 = a_1 - 1 \cdot q_0 = (0, -\varepsilon, \varepsilon)$.

Con số lớn mà hai cột có chung đã triệt tiêu. Chỉ còn lại khác biệt, với đúng độ lớn $\varepsilon$ của nó, và không có số nào lớn hơn đứng cạnh. Độ dài $\sqrt{2}\,\varepsilon$ của nó được đưa vào góc của $R$, như phần dưới của hình cho thấy.

Với mọi $A$ có các cột độc lập, Gram–Schmidt cho phép phân tích của bài *What a Fit Can Reach*:

$$
A = QR
$$

$Q$ có $N$ hàng và $n$ cột, và các cột của nó trực chuẩn (orthonormal): $Q^\top Q = I$. $R$ là một ma trận $n \times n$ có các số 0 dưới đường chéo, và nó giữ các tích vô hướng cùng các độ dài mà Gram–Schmidt tìm ra trên đường đi. Khi đó phép khớp đến từ một hệ tam giác, giải từ hàng dưới cùng lên:

$$
R\,c = Q^\top y
$$

Trên giấy, nó có cùng nghiệm với hệ phương trình chuẩn. Trong float64 thì không, vì $A^\top A$ không bao giờ được lập.

Hãy nhìn đường chéo của $R$. $R_{jj}$ là độ dài của $u_j$, phần của cột $j$ mà các cột đứng trước nó không với tới được. Nó cho biết cột $j$ có bao nhiêu điều mới. Với các luỹ thừa, số này giảm nhanh: ở bậc 10, khi các mẫu đo trải đều, phần mới của cột cuối ngắn hơn chính cột đó khoảng 200 000 lần. Phép khớp phụ thuộc vào phần nhỏ ấy, và $R$ giữ nó như một con số bình thường.

Hai lựa chọn làm cho $R$ là duy nhất, và bài này cố định cả hai: các cột của $A$ đứng theo thứ tự $1, x, \dots, x^d$, và mọi số trên đường chéo của $R$ đều dương.

Rốt cuộc, cách giải quan trọng đến mức nào? Đây là một bộ mẫu đo, được khớp với mọi bậc từ 1 đến 10, theo bốn cách:

![Các mẫu đo của test mẫu thứ ba, được khớp với mọi bậc từ 1 đến 10 trên một máy. Mỗi điểm là sai số lớn nhất của đường cong khớp. Mỗi đường lưới ứng với sai số lớn gấp một trăm lần đường ngay dưới nó. Cam: hệ phương trình chuẩn. Xanh dương: $R\,c = Q^\top y$ với `np.linalg.qr`. Xanh lá và tím: $R\,c = Q^\top y$ với hai cách viết Gram–Schmidt, được giải thích ở phần Ghi chú. Nét đứt: mức mà bộ chấm cho phép.](figure:kept)

Hãy đọc hình từ bên trái. Ở những bậc thấp nhất, cả bốn cách đều đúng tới 13 chữ số hoặc hơn, và bạn không thể phân biệt chúng. Rồi đường cam leo dốc gấp khoảng hai lần đường xanh lá: bình phương làm số chữ số bị mất tăng gấp đôi. Nó vượt đường nét đứt sau bậc 8. Đường xanh dương và đường xanh lá vẫn ở xa bên dưới cho tới bậc 10.

Đường tím là một điều bất ngờ: nó cũng là Gram–Schmidt, và nó kết thúc còn tệ hơn hệ phương trình chuẩn. Nó làm mất các góc vuông giữa các $q$. Nếu bạn tự viết Gram–Schmidt, hãy đọc phần Ghi chú trước.

Trong float64, thiệt hại do hệ phương trình chuẩn gây ra ở đây là nhỏ: vài phần triệu ở bậc 9. Nhưng nhiều code GPU chạy bằng float32, loại số chỉ giữ khoảng 7 chữ số. Ở đó, hệ phương trình chuẩn cho chính các mẫu đo này đã sai khoảng $0.02$ ở bậc 6, trên thang từ 0 đến 1, và ở bậc 10 thì không cách giải nào có đủ chữ số.

## Nhiệm vụ

```python
def solve(x: np.ndarray, y: np.ndarray, degree: int, query: np.ndarray) -> np.ndarray
```

- `x` và `y` là các mảng float64 có shape `(N,)`, chứa các mẫu đo. `x[i]` là một giá trị điểm ảnh, $0 \le x_i \le 1$. `y[i]` là độ phơi sáng của nó, từ khoảng 0 đến khoảng 1 (nhiễu đưa vài giá trị ra ngoài một chút).
- `degree` là bậc $d$ của đa thức, một số nguyên với $0 \le d \le 10$. Viết $n = d + 1$.
- $n \le N \le 2 \cdot 10^5$. `x` chứa ít nhất $n$ giá trị khác nhau, nên các cột của $A$ độc lập. Mẫu đo tối nhất không quá $0.005$ và mẫu đo sáng nhất ít nhất là $0.995$.
- `query` là một mảng float64 có shape `(M,)`, $1 \le M \le 4096$: các giá trị điểm ảnh từ 0 đến 1, theo thứ tự bất kỳ. Thường thì đó là mọi mức của một ảnh, $0, \tfrac{1}{255}, \dots, 1$.
- Trả về một mảng float64 có shape `(n * n + M,)`, tức là `np.concatenate([R.ravel(), values])`:
  - trước hết là $n^2$ phần tử của $R$, từng hàng một, kể cả các số 0 dưới đường chéo. $R$ là nhân tử tam giác của $A = QR$, với $A$ của đề bài này, có đường chéo dương;
  - sau đó là `values`: đa thức khớp $c_0 + c_1 q + \dots + c_d q^d$ tại mọi $q$ của `query`, theo thứ tự của `query`.
- Lời giải chỉ chạy với numpy. Bạn có thể gọi phép phân tích QR của nó, `np.linalg.qr`, hoặc tự viết Gram–Schmidt. Phần Ghi chú nói cần để ý điều gì trong từng trường hợp.
- Các test lớn nhất có $N = 2 \cdot 10^5$. Một lời giải làm việc trên cả cột thì đủ nhanh ở đó. Một vòng lặp Python qua các mẫu đo thì quá chậm.

## Cách chấm

$R$ của bạn không được so từng số với $R$ của lời giải mẫu. Bộ chấm dùng chính công dụng của $R$: với $R$ đúng, ma trận $A\,R^{-1}$ là $Q$, và các cột của nó trực chuẩn. Một đáp án được chấp nhận khi tất cả các điều sau đều đúng:

- $R$ bằng 0 ở dưới đường chéo, mỗi phần tử sai lệch không quá $10^{-9}$ lần phần tử lớn nhất của $R$, và mọi số trên đường chéo của nó đều dương.
- Các cột của $Q = A\,R^{-1}$ trực chuẩn: mọi phần tử của $Q^\top Q - I$ có độ lớn không quá $10^{-7}$. Chỉ nhân tử tam giác của $A$ mới qua được điều kiện này.
- Mọi phần tử của `values` sai lệch không quá $10^{-7}$ so với lời giải mẫu.

Một lời giải giữ được các chữ số thì đúng tới khoảng $10^{-9}$ ở cả hai phép kiểm tra, nên các giới hạn vẫn còn rộng cho nó. Một lời giải đi qua $A^\top A$ thì qua các test bậc thấp và trượt phần lớn các test bậc cao.

## Ví dụ

```python
x = np.array([0.0, 0.0, 1.0, 1.0])
y = np.array([0.1, 0.3, 0.8, 1.0])
solve(x, y, 1, np.array([0.0, 0.5, 1.0]))
# [2.   1.   0.   1.   0.2  0.55 0.9 ]
#  R, row by row       values
```

Đây là hai ô xám, một ô tối và một ô sáng, mỗi ô được đo hai lần. Bậc là 1, nên $A$ có hai cột $a_0 = (1, 1, 1, 1)$ và $a_1 = (0, 0, 1, 1)$.

Gram–Schmidt: $\lVert a_0 \rVert = 2$, nên $q_0 = \left(\tfrac{1}{2}, \tfrac{1}{2}, \tfrac{1}{2}, \tfrac{1}{2}\right)$. Rồi $q_0 \cdot a_1 = 1$ và $u_1 = a_1 - q_0 = \left(-\tfrac{1}{2}, -\tfrac{1}{2}, \tfrac{1}{2}, \tfrac{1}{2}\right)$. Độ dài của nó là 1, nên $q_1 = u_1$.

$$
R = \begin{bmatrix} 2 & 1 \\ 0 & 1 \end{bmatrix} \qquad Q^\top y = \begin{bmatrix} q_0 \cdot y \\ q_1 \cdot y \end{bmatrix} = \begin{bmatrix} 1.1 \\ 0.7 \end{bmatrix}
$$

Hàng dưới của $R\,c = Q^\top y$ nói $c_1 = 0.7$. Hàng trên nói $2\,c_0 + 0.7 = 1.1$, nên $c_0 = 0.2$. Đường thẳng khớp là $0.2 + 0.7\,x$. Nó đi qua trung bình của mỗi cặp mẫu đo, $0.2$ tại $x = 0$ và $0.9$ tại $x = 1$, và tại ba giá trị của `query` nó cho $0.2$, $0.55$ và $0.9$.

Test mẫu thứ hai là một đường cong gamma, khớp với bậc 3, và ở đó hệ phương trình chuẩn vẫn đúng tới 14 chữ số. Test mẫu thứ ba là một máy ảnh có đường cong dốc ở cả hai đầu, khớp với bậc 9: một đường cong trượt ở đó chỉ sai vài phần triệu, chưa tới một điểm ảnh của hình, nên độ chênh được vẽ thêm một lần nữa, phóng to.

## Ghi chú

- **Dấu.** `np.linalg.qr(A)` trả về một $Q$ và một $R$ với $QR = A$, nhưng đường chéo của $R$ này có thể chứa số âm, như bài *What a Fit Can Reach* đã cảnh báo. Để một số trong đó thành dương, hãy đổi dấu hàng đó của $R$ **và** cột tương ứng của $Q$. Tích vẫn là $A$. Nếu chỉ đổi một trong hai, $Q$ không còn đi với $R$ nữa.
- **Kích thước của $Q$.** Mặc định, `np.linalg.qr` trả về đúng $Q$ bạn cần, có $N$ hàng và $n$ cột. Với `mode="complete"`, nó có $N$ hàng và $N$ cột: 320 GB ở $N$ lớn nhất.
- **Gram–Schmidt khi có làm tròn.** Trong bài *Six Numbers, One Rotation*, bạn tạo $u_3$ bằng cách lấy cả hai tích vô hướng với chính $a_3$. Trên giấy thì đúng. Trong float64, các $q$ tính được không vuông góc với nhau một cách chính xác, và các sai số cộng dồn: đó là đường tím. Tốt hơn là trừ phần dọc theo $q_0$ trước, lấy tích vô hướng tiếp theo với **phần còn lại**, lại trừ, và cứ thế tiếp tục. Khi đó mỗi bước cũng bỏ bớt sai số của các bước trước: đó là đường xanh lá.
- **Đừng đánh giá một phép khớp qua các hệ số của nó.** Với test mẫu thứ ba, chúng lên tới hàng nghìn và đổi dấu từ số này sang số kế tiếp: $\dots, 4032, -6293, 5941, \dots$ Làm tròn thay đổi chúng nhiều hơn hẳn so với đường cong, nên bộ chấm so đường cong chứ không so $c$.
- **Các thư viện làm gì.** `np.polyfit` và `np.linalg.lstsq` dùng SVD, một phép phân tích của một khối sau, trên chính $A$ và không bao giờ lập $A^\top A$. `cv2.createCalibrateDebevec` của OpenCV, hàm khôi phục đường đáp ứng từ nhiều ảnh có độ phơi sáng khác nhau, cũng làm như vậy.
- **Co giãn các cột không giúp được gì ở đây.** Các cột có độ lớn rất khác nhau có thể làm $A^\top A$ trông cũng tệ như vậy, và chia mỗi cột cho độ dài của nó thì chữa được điều đó. Các cột gần song song vẫn gần song song, dù bạn co giãn chúng thế nào.
