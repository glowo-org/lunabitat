---
title: Từ con số đến hộp
---
Có một điều thay đổi, và từ đây đến cuối bài vẫn vậy: một ảnh không còn có đúng một ký hiệu nữa. Nó có **từ không đến sáu** ký hiệu. Các ký hiệu được vẽ như trước, hộp của chúng không bao giờ chồng lên nhau, và hai hộp luôn cách nhau ít nhất một điểm ảnh.

## Một hộp là không đủ

Mạng ở checkpoint 1 kết thúc bằng một lớp và bốn toạ độ. Nó không có cách nào nói "có ba ký hiệu", cũng không có cách nào nói "không có gì".

Bạn có thể cho nó sáu hộp, mỗi hộp kèm một dấu báo "hộp này có dùng". Nhưng đầu ra nào trong sáu đầu ra phải mô tả ký hiệu nào? Chẳng hạn, ta xếp các ký hiệu từ trái sang phải. Khi đó, hai ký hiệu nằm gần như thẳng hàng trên dưới sẽ đổi đầu ra cho nhau chỉ vì một trong hai dịch đi một điểm ảnh, và hàm mất mát (loss) phạt một câu trả lời đúng chỉ vì nó khác thứ tự.

Các mô hình phát hiện vật không hỏi cả bức ảnh để lấy một danh sách. Chúng hỏi mọi vị trí trong ảnh cùng một câu hỏi nhỏ.

## Câu trả lời giờ trông thế nào

Câu trả lời cho một tập ảnh là một danh sách các **phát hiện (detection)**, bao nhiêu tuỳ bạn, trong một mảng kích thước `(K, 7)`, mỗi phát hiện một hàng

```
[picture, class, score, x1, y1, x2, y2]
```

gồm: chỉ số của ảnh chứa nó, lớp, một **điểm tin cậy (score)** cho biết bạn chắc đến đâu, và hộp. Một ảnh có thể có nhiều hàng hoặc không có hàng nào.

Danh sách như thế được đo bằng [average precision (AP)](concept:average-precision), theo các quy tắc của *Average Precision*. Với một lớp và một ngưỡng IoU $t$:

1. **Xếp hạng.** Xếp chung các phát hiện của lớp đó, từ mọi ảnh, theo điểm tin cậy, cao nhất trước. Các phát hiện bằng điểm giữ nguyên thứ tự hàng.
2. **Ghép.** Đi từ đầu bảng xếp hạng xuống. Mỗi phát hiện xét những ký hiệu cùng lớp, trong ảnh của chính nó, mà chưa phát hiện nào đứng trước lấy mất, rồi chọn ký hiệu có IoU cao nhất (nếu bằng nhau, chọn ký hiệu đứng trước trong danh sách). Nếu IoU đó ít nhất là $t$, phát hiện này là một **dương tính thật (true positive)** và lấy ký hiệu đó. Nếu không, nó là một **dương tính giả (false positive)**. Phát hiện thứ hai của một ký hiệu đã bị lấy là dương tính giả.
3. **Diện tích.** AP là diện tích dưới đường cong [precision theo recall](concept:precision-and-recall), trong đó precision ở mức recall $r$ là precision tốt nhất đạt được ở mức recall từ $r$ trở lên, và bằng 0 khi không có mức recall nào cao đến thế. Lớp không có phát hiện nào thì AP bằng 0.

**mAP** ở ngưỡng $t$ là trung bình của AP trên năm lớp. Từ đây trở đi, **điểm của một test** là trung bình của mAP ở $t = 0.5$ và mAP ở $t = 0.75$: mỗi ký hiệu được tìm thấy đúng một lần, với một hộp khít, và không báo thêm thứ gì khác với điểm tin cậy cao.

<!-- page -->

## Mỗi ô một câu trả lời

Đặt lên ảnh một lưới 12×12 **ô (cell)**, mỗi ô 8×8 điểm ảnh. Ô ở hàng $i$ và cột $j$ phủ $x$ từ $8j$ đến $8j + 8$ và $y$ từ $8i$ đến $8i + 8$. Mỗi ô trả lời: *tâm của một ký hiệu có nằm trong tôi không? Nếu có, đó là ký hiệu nào, và hộp của nó là gì?*

![Trái: ba ký hiệu, và ba ô chứa tâm của chúng. Phải: ô trong Ví dụ bên dưới. Nó cho biết vị trí của tâm theo tỉ lệ so với cạnh ô.](figure:cells)

Gộp (pooling) một ảnh 96×96 ba lần thì được bản đồ đặc trưng (feature map) 12×12: vừa khớp, mỗi ô của lưới có một ô trên bản đồ. Một phép tích chập (convolution) 1×1 biến các đặc trưng của mỗi ô thành câu trả lời của ô đó, với cùng những trọng số ở mọi ô. Một mạng đi từ ảnh đến câu trả lời của mọi ô trong một lượt gọi là **mô hình phát hiện một giai đoạn (one-stage detector)**.

Câu trả lời của một ô là mười con số: $t_o, t_x, t_y, t_w, t_h$ và năm điểm số của các lớp $c_0, \dots, c_4$. Chúng là số **thô (raw)**: chưa qua hàm kích hoạt nào. Với $\sigma(t) = 1 / (1 + e^{-t})$, các số của ô ở hàng $i$ và cột $j$ có nghĩa như sau:

$$o = \sigma(t_o)$$

là **objectness** (độ chắc chắn có vật): ô này chắc đến đâu rằng tâm của một ký hiệu nằm trong nó;

$$x_c = 8\,(j + \sigma(t_x)) \qquad y_c = 8\,(i + \sigma(t_y))$$

là tâm của hộp, tính bằng điểm ảnh: $\sigma(t_x)$ cho biết tâm nằm ở bao nhiêu phần bề ngang của ô, tính từ trái, và $\sigma(t_y)$ ở bao nhiêu phần chiều cao, tính từ trên;

$$w = 24\, e^{t_w} \qquad h = 24\, e^{t_h}$$

là chiều rộng và chiều cao của hộp, viết thành bội của một **anchor** (kích thước mốc) 24 điểm ảnh, một cỡ thường gặp của ký hiệu;

$$p_k = \frac{e^{c_k}}{\sum_m e^{c_m}}$$

là xác suất của mỗi lớp, khi đã biết có ký hiệu.

Phát hiện của ô này có hộp $[x_c - w/2,\; y_c - h/2,\; x_c + w/2,\; y_c + h/2]$, lớp $k$ có $p_k$ lớn nhất, và điểm tin cậy $o \cdot p_k$.

## Mô hình phát hiện bạn được cho

Ở checkpoint này, mạng đã có sẵn và bạn nhận được đầu ra thô của nó. Việc của bạn là biến đầu ra đó thành các phát hiện.

Các con số do một chương trình mô phỏng viết ra, theo thói quen của những mô hình huấn luyện nhiều ô quanh mỗi vật cùng trả lời, như nhiều mô hình phát hiện vẫn làm:

- ô chứa tâm của một ký hiệu báo ký hiệu đó, với một hộp hơi lệch. Các ô bên cạnh thường cũng báo cùng ký hiệu đó, với tâm nằm trong chính chúng và objectness trung bình thấp hơn;
- thỉnh thoảng một ký hiệu bị nhận nhầm sang lớp khác, và có ô phản hồi với nét nhiễu;
- ở những ô mà objectness cho biết không có gì, hộp và lớp chỉ là nhiễu.

## Nhiệm vụ

```python
def solve(raw: np.ndarray) -> np.ndarray
```

- `raw` có kích thước `(M, 10, 12, 12)`, kiểu `float32`, với `200 ≤ M ≤ 1500`: `raw[m, :, i, j]` chứa `[t_o, t_x, t_y, t_w, t_h, c_0, c_1, c_2, c_3, c_4]` của ô ở hàng `i` và cột `j` trong ảnh `m`.
- Trả về các phát hiện của cả `M` ảnh trong một mảng số thực kích thước `(K, 7)`, mỗi hàng là `[picture, class, score, x1, y1, x2, y2]`, theo thứ tự nào cũng được.
- Mỗi ảnh được có nhiều nhất **100** phát hiện. Chỉ cần một ảnh có nhiều hơn là cả câu trả lời không được chấm điểm (WA); bộ chấm không tự cắt bớt giúp bạn. Điểm tin cậy có thể là số thực bất kỳ: chỉ thứ tự của chúng có ý nghĩa.

Chỉ có thể dùng numpy.

## Cách chấm

Một test đạt khi điểm của nó, tức trung bình của mAP ở IoU 0.5 và ở IoU 0.75, ít nhất là **0.85**. Có 4 test.

Trang kết quả ghi điểm của mỗi test theo phần nghìn, như thể đó là một số đếm: 0.929 hiện thành 929/1000 "right".

Tệp `.npz` của test mẫu có cả các hộp thật (`_boxes`, `_classes` và `_image`, ảnh chứa mỗi hộp) và các ảnh để bạn xem (`_images`). Với `solve` của bạn trong *Average Precision*, bạn có thể tự chấm điểm trước khi nộp.

## Ví dụ

Một ô: hàng `i = 2`, cột `j = 5`, với các số thô

```python
[2.0, 0.0, -1.0986, 0.0, -0.6931,   0.0, 3.0, 0.0, 0.0, 0.0]
```

- $o = \sigma(2) = 0.8808$;
- $x_c = 8\,(5 + \sigma(0)) = 8 \cdot 5.5 = 44$ và $y_c = 8\,(2 + \sigma(-1.0986)) = 8 \cdot 2.25 = 18$;
- $w = 24\, e^{0} = 24$ và $h = 24\, e^{-0.6931} = 12$;
- $p_1 = e^3 / (e^3 + 4) = 0.8339$.

Phát hiện này là một dấu nhân (lớp 1) với hộp `[32, 12, 56, 24]` và điểm tin cậy $0.8808 \cdot 0.8339 = 0.7345$.

## Ghi chú

- Mỗi ảnh có 144 ô trả lời mà chỉ có nhiều nhất sáu ký hiệu. Phải bỏ phần lớn các câu trả lời, và objectness cho biết nên bỏ những câu nào.
- Một ký hiệu được ba ô báo thì một lần là tìm thấy, còn hai lần là dương tính giả, lần nào điểm tin cậy cũng cao. Cách chữa là [NMS](concept:non-maximum-suppression). Các hộp khác lớp không nên loại nhau, và các hộp ở hai ảnh khác nhau thì không bao giờ loại nhau.
- Hãy bỏ các ô có điểm tin cậy quá thấp trước NMS, đừng để sau: nhờ vậy mỗi ảnh cũng không vượt quá 100 phát hiện. Nhưng đừng bỏ quá tay: một phát hiện có điểm thấp thì cùng lắm cũng chỉ đứng cuối bảng xếp hạng.
- Trang kết quả vẽ những ảnh mà bạn sai nhiều nhất.
