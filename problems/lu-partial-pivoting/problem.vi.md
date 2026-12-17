`np.linalg.solve` và `cv2.solve` với `DECOMP_LU` giải hệ phương trình bằng chính phép khử (elimination) bạn đã làm trong *Three Matches, One Affine Map*. Đoạn code khớp một homography với bốn cặp điểm cũng vậy. Nhưng chúng thêm một quy tắc: trước mỗi bước, hai hàng có thể đổi chỗ cho nhau. Trong *Three Matches, One Affine Map*, các cặp điểm được cho theo một thứ tự không bao giờ đặt số 0 vào chỗ cần có phần tử trụ, nên bạn chưa bao giờ cần đến quy tắc này. Ở bài này bạn viết nó thành code.

## Vì sao các hàng phải di chuyển

Nhớ lại một bước của phép khử. Để khử cột $j$ ở dưới đường chéo, bạn lấy từng hàng $i$ nằm dưới hàng $j$ trừ đi một bội của hàng $j$. Bội đó là hệ số nhân (multiplier) $\ell_{ij}$: phần tử bạn muốn khử, chia cho **phần tử trụ** (pivot), tức phần tử của hàng $j$ ở cột $j$.

**Phần tử trụ bằng 0 thì bạn phải dừng.** Bạn không thể chia cho nó. Chuyện này xảy ra với dữ liệu rất bình thường. `cv2.getPerspectiveTransform` viết bốn cặp điểm của nó thành một hệ 8 phương trình, và phần tử ở góc trên bên trái của ma trận là toạ độ $x$ của điểm đầu tiên. Góc đầu tiên của một ảnh là $(0, 0)$.

**Phần tử trụ rất nhỏ còn tệ hơn, vì không có gì bắt bạn dừng lại.** Lấy

$$
A = \begin{bmatrix} 10^{-20} & 1 \\ 1 & 1 \end{bmatrix}
$$

Ma trận này không có gì sai: hệ $Ax = b$ có nghiệm lớn cỡ $b$. Giờ hãy khử mà không di chuyển hàng nào. Hệ số nhân là $1 / 10^{-20} = 10^{20}$, và phần tử cuối thành $1 - 10^{20} \cdot 1$. Trong float64, kết quả chỉ là $-10^{20}$. Ở gần $10^{20}$, hai số float liền kề cách nhau hàng nghìn, nên số 1 bị mất.

![Hàng trên, không đổi chỗ: hệ số nhân $10^{20}$ (đỏ) làm số 1 biến mất, và $L\,U$ có số 0 ở chỗ $A$ có số 1. Hàng dưới, đổi chỗ hai hàng trước: hệ số nhân là $10^{-20}$, và $L\,U$ đúng bằng $A$ với hai hàng đã đổi chỗ.](figure:tiny_pivot)

Nhìn hàng trên của hình: nhân hai thừa số lại với nhau. Bạn được các thừa số của một ma trận khác, có số 0 ở chỗ $A$ có số 1. Mọi hệ phương trình bạn giải bằng chúng đều là hệ sai, và suốt quá trình không có cảnh báo nào.

Giờ hãy đổi chỗ hai hàng trước, như ở hàng dưới. Phần tử trụ là 1, hệ số nhân là $10^{-20}$, và phần tử cuối là $1 - 10^{-20} \cdot 1$, làm tròn thành 1. Tích của các thừa số là $A$ với hai hàng đã đổi chỗ, chính xác đến bit cuối cùng mà float64 có.

## Chọn trụ một phần

Các thư viện đổi chỗ hàng ở mọi bước, không chỉ khi phần tử trụ trông có vẻ nhỏ. Hãy nhìn một bước ở giữa quá trình khử:

![Bước 2 của phép khử một ma trận 5×5. Bên trái: hàng 0 và hàng 1 đã xong (xám). Tìm trong cột 2, từ đường chéo trở xuống (xanh nhạt): $-7$ lớn nhất về độ lớn, nên hàng 2 và hàng 4 đổi chỗ. Bên phải: giờ $-7$ là phần tử trụ (xanh dương). Các phần tử nó khử (cam) cho hệ số nhân $-3 / (-7) = 3/7$ và $2 / (-7) = -2/7$, cả hai đều không quá 1 về độ lớn.](figure:pivot_search)

Quy tắc là:

**Trước khi khử cột $j$**, hãy xem các phần tử của cột $j$ từ đường chéo trở xuống, trong ma trận như nó đang là ở thời điểm đó. Đổi chỗ hàng $j$ với hàng chứa phần tử **lớn nhất về giá trị tuyệt đối**. Rồi khử cột như trước.

Bây giờ phần tử trụ lớn ít nhất bằng mọi phần tử nó khử (về độ lớn), nên mọi hệ số nhân đều có $|\ell_{ij}| \le 1$. Không hàng nào bị nhân với một số lớn trước khi đem trừ, và nhờ vậy sai số làm tròn được giữ nhỏ. Quy tắc này gọi là chọn trụ một phần (partial pivoting).

## Kết quả gồm những gì

Các hàng kết thúc theo một thứ tự mới, nên các thừa số mô tả $A$ với các hàng đã sắp lại. Có ba thứ:

- `perm`, thứ tự của các hàng: hàng $i$ của ma trận đã sắp lại là hàng `perm[i]` của $A$. Trong numpy, ma trận đã sắp lại là `A[perm]`.
- $U$, tam giác trên (upper triangular): thứ mà phép khử để lại.
- $L$, có các số 1 trên đường chéo và các số 0 ở phía trên. Dưới đường chéo, $L_{ij}$ là hệ số nhân đã dùng ở cột $j$ để khử hàng mà **cuối cùng** nằm ở vị trí $i$. Khi một hàng bị đổi chỗ ở một bước sau, nó mang theo các hệ số nhân nó đã gom được cho đến lúc đó.

Ba thứ này thoả mãn

$$
A[\texttt{perm}] = L\,U
$$

Đây là phân tích $M = LU$ (LU factorisation) của *Three Matches, One Affine Map*, cho ma trận đã sắp lại. Bạn trả về cả ba, xếp chồng trong một mảng:

![Mảng bạn trả về, vẽ với $n = 4$: `perm` ở hàng 0, sau đó là $L$ với các hệ số nhân $\ell$ dưới đường chéo (cam), rồi đến $U$ với các phần tử trụ trên đường chéo (xanh dương). Các ô xám luôn bằng 0.](figure:output_layout)

## Nhiệm vụ

```python
def solve(A: np.ndarray) -> np.ndarray
```

- `A` là một mảng float64 có shape `(n, n)`, $1 \le n \le 600$. Nó khả nghịch, nên khi đổi chỗ hàng theo quy tắc thì không phần tử trụ nào bằng 0.
- Trả về một mảng float64 có shape `(2n + 1, n)`, tức là `np.vstack([perm, L, U])`: hàng 0 là `perm`, một hoán vị (permutation) của $0, \dots, n - 1$; các hàng $1$ đến $n$ là $L$; các hàng $n + 1$ đến $2n$ là $U$.
- Khi nhiều phần tử của cột có độ lớn bằng nhau, phần tử nào trong số đó cũng có thể làm phần tử trụ.
- Lời giải chỉ chạy với numpy, và numpy không có hàm nào trả về các thừa số này.
- Các test lớn nhất dùng để kiểm tra giới hạn thời gian: xem phần Ghi chú.

## Cách chấm

Các thừa số của bạn không được so với các thừa số của lời giải mẫu, vì khi có các phần tử bằng nhau thì có thể có nhiều đáp án. Gọi $s$ là $|a_{ij}|$ lớn nhất của ma trận trong test; một đáp án được chấp nhận khi tất cả các điều sau đều đúng:

- `perm` chứa mỗi số $0, \dots, n - 1$ đúng một lần.
- $L$ có các số 1 trên đường chéo và các số 0 ở phía trên, mỗi số sai lệch không quá $10^{-9}$.
- $U$ có các số 0 dưới đường chéo, sai lệch không quá $10^{-9} \cdot s$.
- Mọi phần tử của $L$ có độ lớn không quá $1 + 10^{-9}$. Cùng với tích đúng, điều kiện này chính là kết quả của việc chọn phần tử lớn nhất ở mỗi cột.
- Mọi phần tử của `A[perm] - L @ U` có độ lớn không quá $10^{-9} \cdot s$.

## Ví dụ

```python
A = np.array([[0, 4, 1], [2, 1, 3], [-4, 2, 2]], float)
solve(A)
# [[ 2.   0.   1. ]    perm
#  [ 1.   0.   0. ]    L
#  [ 0.   1.   0. ]
#  [-0.5  0.5  1. ]
#  [-4.   2.   2. ]    U
#  [ 0.   4.   1. ]
#  [ 0.   0.   3.5]]
```

Ở đây hàng và cột được đếm từ 0, như numpy đếm. Hãy theo dõi hình từ trái sang phải.

![Thẻ xám bên trái mỗi hàng cho biết hàng đó từng nằm ở đâu trong $A$. Ở mỗi bước, phần xanh nhạt của cột là chỗ được tìm, phần tử lớn nhất về độ lớn trong đó (xanh dương) là phần tử trụ, và mũi tên cong đổi chỗ hai hàng. Số màu xám thuộc về một hàng đã xong. Một ô đã khử hiện hệ số nhân đã khử nó (cam): $U$ có số 0 ở đó, còn $L$ giữ hệ số nhân. Hệ số nhân di chuyển cùng hàng của nó.](figure:example_steps)

**Bước 0.** Cột 0 chứa $0$, $2$ và $-4$. Số lớn nhất về độ lớn là $-4$, nên hàng 0 và hàng 2 đổi chỗ. Các hệ số nhân là $2 / (-4) = -\tfrac{1}{2}$ cho hàng $(2, 1, 3)$ và $0$ cho hàng $(0, 4, 1)$, và ma trận trở thành

$$
\begin{bmatrix} -4 & 2 & 2 \\ 0 & 2 & 4 \\ 0 & 4 & 1 \end{bmatrix}
$$

**Bước 1.** Từ đường chéo trở xuống, cột 1 chứa $2$ và $4$, nên hàng 1 và hàng 2 đổi chỗ, và mỗi hàng mang theo hệ số nhân của nó. Hệ số nhân cuối cùng là $2 / 4 = \tfrac{1}{2}$, và phần tử cuối thành $4 - \tfrac{1}{2} \cdot 1 = 3.5$.

Các thẻ của ma trận cuối, đọc từ trên xuống, là 2, 0, 1: đó chính là `perm`. Kiểm tra hàng cuối của tích: $-\tfrac{1}{2} \cdot (-4, 2, 2) + \tfrac{1}{2} \cdot (0, 4, 1) + (0, 0, 3.5) = (2, 1, 3)$. Đó là hàng 1 của $A$, đúng như `perm[2] = 1` cho biết.

Mẫu thứ hai là ma trận của phần *Vì sao các hàng phải di chuyển*. Mẫu thứ ba là hệ mà `cv2.getPerspectiveTransform` viết cho bốn góc của một ảnh 640×480, bắt đầu bằng một số 0. Hai phần tử trong cột đầu của nó bằng nhau về độ lớn, nên các thừa số của bạn có thể khác các thừa số được hiển thị mà vẫn đúng.

## Ghi chú

- **Chỉ có một quy tắc mới.** Mọi thứ khác là phép khử bạn đã làm bằng tay: các hệ số nhân, các phép biến đổi hàng, và $L$, nơi giữ nguyên các hệ số nhân. "Lớn nhất *về độ lớn*" nghĩa là $-4$ thắng $2$.
- **Tốc độ.** Một bước khử cả một cột. Mọi hàng dưới hàng trụ đều thay đổi, mỗi hàng trừ đi một bội riêng của hàng trụ. Một cột hệ số nhân nhân với một hàng là một khối của ma trận, và numpy trừ cả một khối trong một phép toán. Vậy một bước là vài lệnh numpy, và cả phép phân tích là một vòng lặp Python duy nhất chạy qua các cột. Thêm một vòng lặp qua các hàng bên trong thì chậm hơn vài lần nhưng vẫn qua. Vòng lặp thứ ba, qua từng phần tử, quá chậm cho các test lớn nhất.

![Một bước, vẽ ở bước 1 của một ma trận 5×5: cột hệ số nhân (cam) nhân với hàng trụ (xanh dương) được trừ khỏi khối ở bên dưới và bên phải (tím). Các phần xám không thay đổi.](figure:block_update)

- **Đổi chỗ hai hàng của một mảng.** `W[j], W[p] = W[p], W[j]` đổi chỗ hai hàng của một list các list, nhưng không đổi được với mảng numpy. Ở đó `W[j]` và `W[p]` là các view vào mảng, không phải bản sao: khi hàng đầu tiên bị ghi đè, hàng cũ mất luôn.
- **Số 0 phải đúng là 0.** Với số float, $a - (a / p) \cdot p$ không phải lúc nào cũng đúng bằng 0. Bạn biết các phần tử mà một bước khử đều bằng 0, nên hãy ghi thẳng số 0 vào thay vì tính chúng.
- **Các thừa số dùng để làm gì.** Để giải $Ax = b$, hãy sắp lại $b$ theo cách các hàng đã được sắp lại: $L\,U x = b[\texttt{perm}]$. Rồi giải hai hệ tam giác như trong *Three Matches, One Affine Map*. Định thức của *Undoing a Warp* là tích các phần tử trên đường chéo của $U$, đổi dấu một lần cho mỗi lần đổi chỗ hai hàng. `scipy.linalg.lu_factor` trả về các thừa số này, với $L$ và $U$ gói chung trong một mảng và các lần đổi chỗ ghi thành một danh sách, và `np.linalg.solve` phân tích bằng cùng hàm LAPACK đó ở bên dưới.
- **Vì sao gọi là "một phần".** Chỉ một cột được tìm, và chỉ các hàng di chuyển. Chọn trụ *toàn phần* (complete pivoting) tìm trong cả khối còn lại và di chuyển cả các cột. Cách đó chậm hơn và hiếm khi cần: với các ma trận gặp trong thực tế, chọn trụ một phần là đủ.
