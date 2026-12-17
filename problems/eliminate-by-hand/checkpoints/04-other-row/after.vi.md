## Phép khử là một phép phân tích

![$L$ nhân $U$ cho lại $M$. Mỗi hệ số nhân nằm trong $L$ (cam) ở đúng chỗ mà $U$ có số không do nó tạo ra; các phần tử trụ của $U$ màu xanh dương.](figure:lu_product)

$$
L\,U = {{ show.L | tex }} {{ show.U | tex }} = {{ M | tex }} = M
$$

Hãy nhân ra một lần. Hàng 2 của tích là $\ell_{21}$ lần hàng 1 của $U$ cộng hàng 2 của $U$: nó hoàn tác phép trừ đầu tiên bạn đã làm. Nếu ở chỗ đó là $-\ell_{21}$, hàng sẽ ra ${{ show.L_negative_row2 }}$ chứ không phải ${{ show.row2 }}$. Dấu trừ thuộc về phép toán, "trừ", còn $L$ lưu chính hệ số nhân (multiplier).

## Hàng thứ hai của ánh xạ

$$
z = {{ show.zy | tex }} \qquad \begin{bmatrix} d \\ e \\ f \end{bmatrix} = {{ show.def | tex }}
$$

Thế xuôi (forward substitution) cho $z_1 = {{ ys[0] }}$, rồi

$$
z_2 = {{ show.zy_work[0] }} = {{ show.zy[1] }} \qquad z_3 = {{ show.zy_work[1] }} = {{ show.zy[2] }}
$$

So với $z$ của hàng thứ nhất: đây lại là đúng ba bước đó, trên một vế phải khác. Đưa một vế phải $r$ qua phép khử *chính là* giải $Lz = r$, và $z$ bạn tìm được cho $x'$ là nghiệm của $Lz = x'$. Ba hệ số nhân ghi lại đầy đủ phép khử, và $L$ là nơi giữ chúng.

Gộp cả hai hàng:

$$
\begin{bmatrix} x' \\ y' \end{bmatrix} = {{ show.A | tex }} \begin{bmatrix} x \\ y \\ 1 \end{bmatrix}
$$

tức là $x' = {{ show.x_formula }}$ và $y' = {{ show.y_formula }}$.

![Ánh xạ của bạn hoạt động, mỗi bên một tỉ lệ riêng. Trái: ba điểm của bạn trên một mảnh giấy kẻ ô, với các đường $x$ không đổi (xanh mòng két) và $y$ không đổi (xám). Phải: ánh xạ đưa tam giác tới các điểm rơi, và mang mảnh giấy theo. Các đường kẻ vẫn thẳng, song song và cách đều, nên mọi ô vuông thành cùng một hình bình hành.](figure:your_warp)

Ánh xạ đưa ba điểm của bạn tới đúng chỗ các cặp điểm ghép yêu cầu, và giờ nó cũng cho biết mọi điểm khác đi đâu. Chẳng hạn gốc toạ độ rơi vào $({{ show.origin | join(", ") }})$, cột cuối của ma trận. Một ma trận dạng này là thứ bài *Affine Warp* nhận làm ánh xạ. Thêm hàng $(0, 0, 1)$ bên dưới, nó là ma trận ba nhân ba của bài *Order of Composition*.

## Tiết kiệm được gì

Phép khử là phần tốn công, và nó không hề nhìn tới vế phải. Với $n$ ẩn, nó cần khoảng $n^3 / 3$ phép nhân. Một hệ tam giác cần khoảng $n^2 / 2$, nên khi đã có $L$ và $U$, mỗi vế phải mới tốn khoảng $n^2$. Với $n = 3$, cách này chỉ tiết kiệm vài dòng tính. Với $n = 1000$, phép phân tích tốn khoảng 300 triệu phép nhân, còn mỗi vế phải tiếp theo khoảng một triệu.

<!-- page -->

## Thị giác máy tính làm việc này ở đâu

**Ba cặp điểm ghép.** `cv2.getAffineTransform(src, dst)` nhận ba điểm và ba chỗ chúng rơi vào, rồi trả về ma trận hai nhân ba của ánh xạ. Bên trong, nó viết sáu phương trình ở đầu bài này thành một hệ sáu ẩn. Nó giải hệ đó bằng phép khử có đổi chỗ hàng (`cv::solve` với `DECOMP_LU`), không tách thành hai hệ như bạn đã làm.

**Một ma trận, nhiều vế phải.** Hệ cho $x'$ và hệ cho $y'$ dùng chung $M$, vì một điểm góp vào cả hai toạ độ của ảnh của nó theo cùng một cách. numpy nhận tất cả các vế phải cùng lúc. Giữ các điểm rơi thành các hàng của một bảng `dst`, mỗi hàng một điểm như trong bài *Points as Rows*. Khi đó

```python
A = np.linalg.solve(M, dst).T
```

là ánh xạ của bạn. `solve` phân tích $M$ một lần, rồi chạy hai phép giải tam giác trên mỗi cột của `dst`: cột đầu chứa các $x'$, cột thứ hai các $y'$. Nó trả về $(a, b, c)$ và $(d, e, f)$ làm các cột,

$$
{{ show.table | tex }}
$$

và `.T` đặt chúng nằm xuống thành các hàng của ánh xạ.

Đôi khi các vế phải đến từng cái một. Khi đó `scipy.linalg.lu_factor` làm phép khử một lần, và `scipy.linalg.lu_solve` làm hai phép giải tam giác cho mỗi vế phải mới. Dán một mảng ảnh vào một tấm ảnh mà không lộ đường nối (Poisson blending) hoạt động như vậy: một ma trận lớn chỉ phụ thuộc vào hình dạng của mảng ảnh, và mỗi kênh màu một vế phải. Ma trận đó phần lớn là số không, nên nó được phân tích một lần bằng LU thưa (`scipy.sparse.linalg.splu`), và các thừa số dùng cho mọi kênh.

**Không dùng ma trận nghịch đảo.** Code giải bằng `np.linalg.solve(M, b)`, không phải `np.linalg.inv(M) @ b`. Một bài sau trong nhóm này cho thấy ma trận nghịch đảo là gì, và vì sao code hiếm khi tính nó.

**Đổi chỗ hàng.** Các cặp điểm ghép của bạn đến theo một thứ tự không bao giờ đặt số không vào chỗ phải là phần tử trụ (pivot). Liệt kê ba cặp đó theo thứ tự khác, và $M$, $L$, $U$ đều đổi, nhưng ánh xạ vẫn như cũ. Vì vậy code được tự do sắp lại các phương trình, và nó làm thế: `solve` và `lu_factor` đổi chỗ hàng trong lúc chạy, không chỉ khi gặp số không. Một bài sau trong nhóm này nói về điều đó.

**Nhiều hơn ba cặp điểm ghép.** Một bộ dò đặc trưng (feature detector) tìm ra hàng trăm cặp điểm ghép, và cặp nào cũng sai một chút. Khi đó có nhiều phương trình hơn số ẩn, và không ánh xạ nào thoả mãn tất cả. Ánh xạ tốt nhất được tìm bằng bình phương tối thiểu (least squares), ở một nhóm bài sau. *Homography from Point Matches* là tình huống đó, cho một ánh xạ có tám số tự do.

## Một dòng cần nhớ

$$
M = LU
$$

Khử một lần. Sau đó, mỗi vế phải chỉ tốn hai phép giải tam giác.
