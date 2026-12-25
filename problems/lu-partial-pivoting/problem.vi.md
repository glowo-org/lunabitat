`np.linalg.solve` và `cv2.solve` với `DECOMP_LU` giải hệ phương trình bằng [phép khử (elimination)](concept:gaussian-elimination), và đoạn code tìm homography từ bốn cặp điểm khớp cũng vậy. Nhưng chúng thêm một quy tắc: trước mỗi bước, hai hàng có thể đổi chỗ cho nhau. Thiếu quy tắc này, một phần tử trụ bằng 0 làm phép khử dừng giữa chừng, còn một phần tử trụ rất nhỏ cho kết quả sai mà không có cảnh báo nào. Ở bài này, bạn viết code cho phép khử có thêm quy tắc đó.

## Vì sao phải đổi chỗ các hàng

Mỗi bước khử một cột $j$ ở phía dưới đường chéo: lấy từng hàng $i$ nằm dưới hàng $j$ trừ đi $\ell_{ij}$ lần hàng $j$. **Hệ số nhân (multiplier)** $\ell_{ij}$ là phần tử cần khử chia cho **phần tử trụ (pivot)**, tức phần tử của hàng $j$ ở cột $j$. Các hệ số nhân được ghi vào $L$, ma trận còn lại khi khử xong là $U$, và $A = LU$, như trong *Three Matches, One Affine Map*. Ở bài đó, không hàng nào phải đổi chỗ.

**Phần tử trụ bằng 0 thì bạn phải dừng**, vì không thể chia cho 0. Dữ liệu rất bình thường cũng gặp chuyện này: `cv2.getPerspectiveTransform` viết bốn cặp điểm khớp thành một hệ 8 phương trình, và phần tử ở góc trên bên trái của ma trận là toạ độ $x$ của điểm đầu tiên. Mà góc đầu tiên của một bức ảnh là $(0, 0)$.

**Phần tử trụ rất nhỏ còn tệ hơn, vì không có gì bắt bạn dừng lại.** Lấy ví dụ

$$
A = \begin{bmatrix} 10^{-20} & 1 \\ 1 & 1 \end{bmatrix}
$$

Hệ số nhân là $1 / 10^{-20} = 10^{20}$, và phần tử cuối trở thành $1 - 10^{20} \cdot 1$. Trong `float64`, số này bị [làm tròn](concept:float-precision) thành $-10^{20}$: số 1 đã mất. Hãy nhân hai thừa số trở lại với nhau:

$$
L\,U = \begin{bmatrix} 1 & 0 \\ 10^{20} & 1 \end{bmatrix} \begin{bmatrix} 10^{-20} & 1 \\ 0 & -10^{20} \end{bmatrix} = \begin{bmatrix} 10^{-20} & 1 \\ 1 & 0 \end{bmatrix}
$$

Chỗ $A$ có số 1 thì ở đây là số 0. Dùng hai thừa số này để giải hệ nào thì bạn cũng đang giải nhầm sang một hệ khác.

Vậy mà bản thân $A$ không có vấn đề gì. Nếu đổi chỗ hai hàng của nó trước khi khử, hệ số nhân là $10^{-20}$, phần tử cuối $1 - 10^{-20} \cdot 1$ được làm tròn thành 1, và $L\,U$ đúng là $A$ với hai hàng đã đổi chỗ, chính xác hết mức mà `float64` lưu được.

## Chọn trụ một phần (partial pivoting)

**Trước khi khử cột $j$**, hãy xét các phần tử của cột $j$ từ đường chéo trở xuống, trong ma trận ở đúng thời điểm đó. Đổi chỗ hàng $j$ với hàng chứa phần tử **lớn nhất về giá trị tuyệt đối**. Sau đó khử cột như bình thường.

Hãy làm vậy ở mọi bước, không chỉ khi phần tử trụ trông có vẻ nhỏ. Khi đó, xét về độ lớn, không phần tử cần khử nào vượt quá phần tử trụ, nên mọi hệ số nhân đều có $|\ell_{ij}| \le 1$. Không hàng nào bị nhân với một số lớn trước khi đem trừ, nhờ vậy sai số làm tròn luôn nhỏ. Hàng và cột được đếm từ 0.

![Ma trận của phần Ví dụ bên dưới. Xanh dương: phần tử trụ, lớn nhất về độ lớn trong các phần tử được xét (xanh dương nhạt). Cam: các hệ số nhân, ghi ở đúng chỗ của phần tử đã khử; chúng di chuyển cùng với hàng của mình.](figure:example_steps)

Kết quả gồm ba thứ:

- `perm`, thứ tự của các hàng: hàng $i$ của ma trận đã sắp lại là hàng `perm[i]` của $A$. Trong numpy, ma trận đã sắp lại là `A[perm]`. Các thẻ xám trong hình cho biết mỗi hàng vốn là hàng nào của $A$; ở ma trận cuối, đọc các thẻ từ trên xuống ta được `perm`.
- $U$, ma trận tam giác trên (upper triangular) còn lại khi khử xong.
- $L$, có các số 1 trên đường chéo và các số 0 phía trên đường chéo. Phía dưới đường chéo, $L_{ij}$ là hệ số nhân đã dùng để khử cột $j$ của hàng mà **cuối cùng** nằm ở vị trí $i$. Khi bị đổi chỗ ở một bước sau, một hàng mang theo mọi hệ số nhân mà nó đã có.

Ba thứ này thoả mãn

$$
A[\texttt{perm}] = L\,U
$$

## Nhiệm vụ

```python
def solve(A: np.ndarray) -> np.ndarray
```

- `A` là một mảng float64 có kích thước `(n, n)`, $1 \le n \le 600$. Ma trận này khả nghịch, nên khi đổi chỗ các hàng theo quy tắc trên, không phần tử trụ nào bằng 0.
- Trả về một mảng float64 có kích thước `(2n + 1, n)`, tức là `np.vstack([perm, L, U])`: hàng 0 là `perm`, một hoán vị (permutation) của $0, \dots, n - 1$; các hàng từ $1$ đến $n$ là $L$; các hàng từ $n + 1$ đến $2n$ là $U$.
- Khi trong cột có nhiều phần tử cùng lớn nhất về độ lớn, chọn phần tử nào trong số đó làm phần tử trụ cũng được.
- Bài nộp chỉ được dùng numpy, và numpy không có hàm nào trả về các thừa số này.
- Các test lớn nhất dùng để kiểm tra giới hạn thời gian: xem phần Ghi chú.

## Cách chấm

Các thừa số của bạn không bị so với lời giải mẫu, vì khi có nhiều phần tử cùng lớn nhất thì có nhiều đáp án đúng. Gọi $s$ là giá trị $|a_{ij}|$ lớn nhất của ma trận trong test. Một đáp án được chấp nhận khi thoả mãn tất cả các điều kiện sau:

- `perm` chứa mỗi số $0, \dots, n - 1$ đúng một lần.
- $L$ có các số 1 trên đường chéo và các số 0 phía trên đường chéo, mỗi số lệch không quá $10^{-9}$.
- $U$ có các số 0 phía dưới đường chéo, lệch không quá $10^{-9} \cdot s$.
- Mọi phần tử của $L$ có độ lớn không quá $1 + 10^{-9}$. Khi tích đã đúng, điều kiện này tương đương với việc luôn chọn phần tử lớn nhất của mỗi cột.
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

Hình ở trên vẽ từng bước với chính ma trận này.

**Bước 0.** Cột 0 có $0$, $2$ và $-4$. Lớn nhất về độ lớn là $-4$, nên hàng 0 và hàng 2 đổi chỗ. Hệ số nhân là $2 / (-4) = -\tfrac{1}{2}$ với hàng $(2, 1, 3)$ và $0$ với hàng $(0, 4, 1)$.

**Bước 1.** Từ đường chéo trở xuống, cột 1 giờ có $2$ và $4$, nên hàng 1 và hàng 2 đổi chỗ, mỗi hàng mang theo hệ số nhân của mình. Hệ số nhân cuối cùng là $2 / 4 = \tfrac{1}{2}$, và phần tử cuối trở thành $4 - \tfrac{1}{2} \cdot 1 = 3.5$.

Thử lại với hàng cuối của tích: $-\tfrac{1}{2} \cdot (-4, 2, 2) + \tfrac{1}{2} \cdot (0, 4, 1) + (0, 0, 3.5) = (2, 1, 3)$. Đó là hàng 1 của $A$, khớp với `perm[2] = 1`.

Test mẫu thứ hai là ma trận có $10^{-20}$ ở trên. Test mẫu thứ ba là hệ phương trình mà `cv2.getPerspectiveTransform` viết cho bốn góc của một bức ảnh 640×480. Cột đầu của nó có hai phần tử cùng lớn nhất, nên các thừa số của bạn có thể khác với đáp án hiển thị mà vẫn đúng.

## Ghi chú

- **Tốc độ.** Trong một bước, mỗi hàng nằm dưới hàng trụ bị trừ đi một bội riêng của hàng trụ, và numpy có thể đổi tất cả các hàng đó trong một phép toán. Dùng một vòng lặp Python qua các hàng này thì chậm hơn vài lần nhưng vẫn kịp giờ. Thêm một vòng lặp nữa bên trong, qua từng phần tử, thì quá chậm với các test lớn nhất.
- **Đổi chỗ hai hàng của một mảng.** `W[j], W[p] = W[p], W[j]` đổi chỗ được hai hàng của một list gồm các list, nhưng không đổi được hai hàng của một mảng numpy. Với mảng, `W[j]` và `W[p]` là các view trỏ vào chính mảng đó, không phải bản sao: ghi đè lên hàng thứ nhất là nội dung cũ của nó mất luôn.
- **Các thừa số dùng để làm gì.** Để giải $Ax = b$, hãy sắp lại $b$ theo đúng thứ tự mới của các hàng: $L\,U x = b[\texttt{perm}]$. Sau đó giải hai hệ tam giác như trong *Three Matches, One Affine Map*. Định thức trong *Undoing a Warp* bằng tích các phần tử trên đường chéo của $U$, đổi dấu một lần cho mỗi lần đổi chỗ hai hàng.
- **Vì sao gọi là "một phần".** Mỗi bước chỉ tìm trong một cột, và chỉ đổi chỗ các hàng. Chọn trụ *toàn phần* (complete pivoting) tìm trong cả khối còn lại và đổi chỗ cả các cột. Cách đó chậm hơn và hiếm khi cần đến.
