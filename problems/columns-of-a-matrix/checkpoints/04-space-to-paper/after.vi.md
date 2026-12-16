## Kích thước (shape) cho biết cái gì đi vào và cái gì đi ra

$$
P = {{ P | tex }}
$$

$P$ có **ba cột**, mỗi cột cho một toạ độ đi vào. Gọi chúng là $p_1$, $p_2$ và $p_3$: mỗi cột là chỗ một vectơ cơ sở của không gian được vẽ. $P$ có **hai hàng**, mỗi hàng cho một toạ độ đi ra: hàng thứ nhất là thứ mà $x$ trên giấy lắng nghe, và hàng thứ hai là thứ mà $y$ lắng nghe. Mọi ma trận đều hoạt động như vậy: một ma trận có $m$ hàng và $n$ cột nhận vectơ có $n$ phần tử và cho ra vectơ có $m$ phần tử.

Nếu bạn viết ba điểm rơi thành hàng thay vào đó, bạn được

$$
{{ P_rows | tex }}
$$

một ma trận ba hàng hai cột. Nó nhận hai số và cho ra ba: một ánh xạ từ tờ giấy vào không gian, ngược với thứ bạn muốn. Ở checkpoint 2, cùng lỗi này cho ra một ma trận trông cũng ổn y như ma trận đúng. Ở đây kích thước để lộ ra lỗi. Vì thế, với mọi ma trận bạn gặp, hãy hỏi: bao nhiêu số đi vào, và bao nhiêu số đi ra?

## Chiếc hộp trên giấy

Đỉnh của bạn là ${{ corner_on_basis }}$. Hình vẽ giữ nguyên đường đi và thay các mũi tên, như mọi ma trận vẫn làm:

$$
{{ corner_on_basis | replace("e_", "p_") }} = {{ corner_on_columns }} = {{ drawn | tex }}
$$

![Trái: đường đi tới đỉnh xa trong không gian, dọc theo ba cạnh của hộp. Phải: cũng đường đi đó trên giấy, dọc theo ba cột của $P$, và cả chiếc hộp như hình vẽ của bạn thể hiện.](figure:box_drawn)

Bạn tìm các đỉnh khác theo cùng cách, nên ba cột là đủ để vẽ cả chiếc hộp. Hình chiếc hộp trong không gian, ở bên trái, cũng được làm theo cách đó: nó cũng là một hình vẽ trên trang giấy phẳng, với ma trận riêng của nó.

## Hình vẽ làm mất gì

Ba số đi vào và chỉ hai số đi ra. Hai mũi tên bất kỳ trong ba mũi tên của bạn đã đủ để tới mọi điểm của tờ giấy, giống như hai mũi tên của *Mixing Two Colours* tới được mọi điểm của mặt phẳng. Vì vậy mũi tên thứ ba không thêm chỗ nào mới: nó là một tổ hợp của hai mũi tên kia.

Điều này có cái giá của nó. Bắt đầu ở đỉnh $({{ corner | join(", ") }})$ của bạn và đi một bước $({{ lost | join(", ") }})$ trong không gian. Bạn tới $({{ lost_end | join(", ") }})$, và hình vẽ của bạn cũng đặt điểm này ở $({{ drawn | join(", ") }})$: hãy tính thử mà xem. Điều tương tự đúng với mọi điểm trên đường thẳng đi qua đỉnh của bạn theo hướng đó.

![Trái: đường nét đứt đi qua đỉnh của bạn. Phải: hình vẽ của bạn đặt mọi điểm của đường đó vào cùng một điểm trên giấy.](figure:same_point)

Vậy là nhiều điểm trong không gian được vẽ vào cùng một điểm trên giấy, và hình vẽ không cho biết ý muốn nói điểm nào. Bạn không thể đảo ngược một hình vẽ. Một bức ảnh chụp cũng mất đúng thứ đó: chỉ từ một bức ảnh, bạn không thể biết một vật ở xa bao nhiêu.

<!-- page -->

## Thị giác máy tính đọc ma trận theo cách này ở đâu

**Máy ảnh.** Hình vẽ của bạn là một *phép chiếu song song (parallel projection)*. Một máy ảnh nhìn một vật nhỏ từ rất xa, qua ống kính tiêu cự dài, vẽ vật đó gần như y hệt thế này. Thị giác máy tính khi đó mô tả cả máy ảnh bằng một ma trận hai hàng ba cột (*máy ảnh affine*, affine camera), cộng thêm một phép dịch của bức ảnh. Các cột của nó cho biết một bước dọc theo mỗi trục của cảnh hiện ra ở đâu trong ảnh. Một máy ảnh ở gần cảnh thì vẽ vật ở xa nhỏ hơn. Muốn vậy bạn phải chia cho độ sâu, mà ma trận nhân vectơ thì không chia được. *Pinhole Camera Projection* cho thấy người ta làm việc đó thế nào.

**Màu.** Mọi bức ảnh từ điện thoại hay máy ảnh đều đã đi qua một ma trận như ma trận của checkpoint 3, một lần cho mỗi điểm ảnh. Các cột của nó là thứ mà ba màu thô của cảm biến trở thành. Các hàng của nó là thứ mà mỗi kênh của màn hình lắng nghe.

**Ảnh xám.** *RGB to Grayscale* biến một màu thành một con số với các trọng số $0.299$, $0.587$ và $0.114$. Đây là một ma trận chỉ có một hàng:

$$
\begin{bmatrix} 0.299 & 0.587 & 0.114 \end{bmatrix}
$$

Ba số đi vào và một số đi ra. Hàng của nó là thứ mà giá trị xám lắng nghe. Xanh lục được tính nhiều nhất, vì mắt người nhạy nhất với màu xanh lục. Ba cột của nó mỗi cột có một phần tử: chúng cho biết đỏ thuần, xanh lục thuần và xanh lam thuần sáng ra sao khi đi ra. Các trọng số có tổng bằng 1, nên một điểm ảnh vốn đã xám giữ nguyên giá trị, như ở checkpoint 3.

**Các lớp của mạng nơ-ron.** Một lớp kết nối đầy đủ (fully connected layer) nhân đầu vào của nó với một ma trận các trọng số đã học. Mỗi đầu ra là tích vô hướng của một hàng trọng số với đầu vào. Hàng đó là một mẫu (pattern), và tích vô hướng đo xem đầu vào khớp với mẫu đến đâu, như nó đã làm với các bộ mô tả (descriptor).

Với mọi ma trận, hai câu hỏi đều như nhau. Các cột của nó là chỗ các vectơ cơ sở đi tới, và các hàng của nó là thứ mà mỗi đầu ra lắng nghe.
