## Kết quả cho thấy gì

$R$ là một phép quay. Các cột của nó dài 1 và vuông góc với nhau, nên $R^\top R = I$: ma trận chuyển vị (transpose) của $R$ là nghịch đảo của nó. $R$ dẫn từ toạ độ tấm đánh dấu (marker) sang toạ độ máy ảnh, và $R^\top$ dẫn ngược lại. Không có gì phải giải.

$$
R^\top = \frac{1}{ {{ k4.den }} } {{ k4.Nt | tex }}
$$

{% if pose.mode == "into" -%}
**Máy ảnh.** Nó là điểm có toạ độ máy ảnh $(0, 0, 0)$. Đưa điểm đó vào tư thế (pose): $R\,C + t = 0$, nên $R\,C = -t$ và

$$
C = -R^\top t
$$

Mỗi phần tử của $R^\top t$ là tích vô hướng của một **cột** của $R$ với $t$. Hãy để $\tfrac{1}{ {{ k4.den }} }$ lại đến cuối:

$$
\begin{aligned} {{ k4.origin_work[0] }} \\ {{ k4.origin_work[1] }} \\ {{ k4.origin_work[2] }} \end{aligned}
$$

$$
C = -\frac{1}{ {{ k4.den }} } {{ k4.origin_sum | tex }} = {{ k4.origin | tex }}
$$

**Điểm $P$.** Tư thế đã làm hai bước: trước là $R$, sau là phép tịnh tiến $t$. Đường quay về hoàn tác chúng theo thứ tự ngược lại. Bỏ $t$ đi, rồi quay ngược lại:

$$
X_m = R^\top (P - t) \qquad P - t = {{ k4.moved | tex }}
$$

$$
\begin{aligned} {{ k4.point_work[0] }} \\ {{ k4.point_work[1] }} \\ {{ k4.point_work[2] }} \end{aligned}
$$

$$
X_m = \frac{1}{ {{ k4.den }} } {{ k4.point_sum | tex }} = {{ k4.point | tex }}
$$

![Cùng cảnh đó trong toạ độ tấm đánh dấu. Hình vuông sẫm là tấm đánh dấu, với đỉnh $o$ ở gốc và ba trục của nó được tô màu. Mũi tên nét đứt $C$ dẫn tới máy ảnh. Điểm xanh lục là $P$, và đường nét đứt xanh lục hạ thẳng góc từ nó xuống mặt phẳng của tờ giấy.](figure:other_side)

Một phép quay giữ nguyên độ dài, nên $C$ dài bằng $t$: ${{ k4.len_origin }}$, và ${{ k4.len_v }}$. Cả hai mũi tên nối máy ảnh với đỉnh $o$, từ hai đầu ngược nhau và trong hai hệ toạ độ.

## Hai đáp án trông có vẻ đúng

**Phép tịnh tiến với các dấu bị đổi**, $-t = ({{ k4.minus_v | join(", ") }})$. Nó có độ dài đúng. Nhưng ba số của nó được đếm dọc theo các trục của máy ảnh, còn đáp án phải được đếm dọc theo các trục của tấm đánh dấu.

**Ma trận không chuyển vị**, $-R\,t = \left({{ k4.swapped | join(", ") }}\right)$. Ở đây $R$ dẫn sai chiều: nó nhận toạ độ tấm đánh dấu, mà $t$ thì đã ở trong toạ độ máy ảnh rồi. {% if k4.swapped_whole %}Với các số của bạn, nó thậm chí còn ra số nguyên và cũng có độ dài đúng, nên không có gì báo cho bạn biết.{% else %}Các phân số là một lời cảnh báo: tư thế của bạn được tạo ra sao cho đáp án đúng là số nguyên.{% endif %}
{%- else -%}
**Đỉnh của tấm đánh dấu.** Nó là điểm có toạ độ tấm đánh dấu $(0, 0, 0)$. Đưa điểm đó vào tư thế (pose):

$$
t = R\,(0 - C) = -R\,C
$$

Ở đây $R$ được dùng nguyên như vậy: $C$ ở trong toạ độ tấm đánh dấu, và $R$ dẫn từ đó vào máy ảnh. Mỗi phần tử của $R\,C$ là tích vô hướng của một **hàng** của $R$ với $C$. Hãy để $\tfrac{1}{ {{ k4.den }} }$ lại đến cuối:

$$
\begin{aligned} {{ k4.origin_work[0] }} \\ {{ k4.origin_work[1] }} \\ {{ k4.origin_work[2] }} \end{aligned}
$$

$$
t = -\frac{1}{ {{ k4.den }} } {{ k4.origin_sum | tex }} = {{ k4.origin | tex }}
$$

**Điểm $P$.** Nó đi theo chiều kia, từ máy ảnh về tấm đánh dấu. Tư thế đã làm hai bước: trước tiên nó bỏ $C$ đi, rồi nó quay bằng $R$. Đường quay về hoàn tác chúng theo thứ tự ngược lại. Quay ngược lại bằng $R^\top$, rồi cộng $C$:

$$
X_m = R^\top P + C
$$

Mỗi phần tử của $R^\top P$ là tích vô hướng của một **cột** của $R$ với $P$:

$$
\begin{aligned} {{ k4.point_work[0] }} \\ {{ k4.point_work[1] }} \\ {{ k4.point_work[2] }} \end{aligned}
$$

$$
X_m = \frac{1}{ {{ k4.den }} } {{ k4.point_sum | tex }} + C = {{ k4.turned | tex }} + {{ pose.v | tex }} = {{ k4.point | tex }}
$$

![Cùng cảnh đó trong toạ độ máy ảnh. Máy ảnh ở gốc và nhìn dọc theo $z_c$. Mũi tên nét đứt $t$ dẫn tới đỉnh $o$ của tấm đánh dấu, và các mũi tên màu là ba trục của tấm đánh dấu. Điểm xanh lục là $P$, và đường nét đứt xanh lục hạ thẳng góc từ nó xuống mặt phẳng của tờ giấy.](figure:other_side)

Một phép quay giữ nguyên độ dài, nên $t$ dài bằng $C$: ${{ k4.len_origin }}$, và ${{ k4.len_v }}$. Cả hai mũi tên nối máy ảnh với đỉnh $o$, từ hai đầu ngược nhau và trong hai hệ toạ độ.

## Hai đáp án trông có vẻ đúng

**Vị trí của máy ảnh với các dấu bị đổi**, $-C = ({{ k4.minus_v | join(", ") }})$. Nó có độ dài đúng. Nhưng ba số của nó được đếm dọc theo các trục của tấm đánh dấu, còn đáp án phải được đếm dọc theo các trục của máy ảnh.

**Chuyển vị ở chỗ không cần chuyển vị**, $-R^\top C = \left({{ k4.swapped | join(", ") }}\right)$. Ma trận chuyển vị dẫn từ máy ảnh về tấm đánh dấu, mà $C$ thì đã ở trong toạ độ tấm đánh dấu rồi. {% if k4.swapped_whole %}Với các số của bạn, nó thậm chí còn ra số nguyên và cũng có độ dài đúng, nên không có gì báo cho bạn biết.{% else %}Các phân số là một lời cảnh báo: tư thế của bạn được tạo ra sao cho đáp án đúng là số nguyên.{% endif %}
{%- endif %}

Hãy đọc hai kết quả như hai vị trí. Máy ảnh ở phía trên tờ giấy, cách nó ${{ k4.C[2] }}$ lần cạnh của tấm đánh dấu: phần tử thứ ba của $C = ({{ k4.C | join(", ") }})$ đếm dọc theo pháp tuyến (normal) của mặt tấm đánh dấu. Đầu của dụng cụ cũng ở phía trên tờ giấy, cách nó ${{ k4.point[2] }}$ lần cạnh đó.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *The Transpose Leads Back*.

<!-- page -->

## Một tấm đánh dấu, bốn câu hỏi

Bạn đã nhìn một tấm đánh dấu (marker) theo bốn cách, và mỗi cách dùng một ý của khối này.

- **Một cơ sở (basis).** Trong ảnh, hai cạnh của tấm đánh dấu là một cơ sở. Một điểm ảnh có toạ độ trong cơ sở đó, và bạn tìm chúng bằng cách giải một hệ phương trình, vì ở đó hai cạnh không vuông góc với nhau.
- **Một phép đổi cơ sở (change of basis).** Một ánh xạ đơn giản trên tấm đánh dấu có một ma trận khác khi tính bằng điểm ảnh, $E\,D\,E^{-1}$. Và một vectơ có toạ độ khác nhau trên mỗi tấm đánh dấu.
- **Gram–Schmidt.** Hai hướng cạnh thô của không gian đã trở thành một phép quay chính xác, và thừa số $T$ giữ lại những gì quá trình đó bỏ đi.
- **Một ma trận trực giao (orthogonal matrix).** Với một phép quay, đường quay về chỉ là ma trận chuyển vị. Cơ sở của ảnh thì cần một ma trận nghịch đảo, có một định thức để chia. Cơ sở của không gian thì không cần.

Khác biệt cuối cùng này là ý chính của cả khối. Hai vectơ bất kỳ không nằm trên cùng một đường thẳng đều tạo thành một cơ sở. Một cơ sở gồm các vectơ đơn vị vuông góc với nhau là cơ sở mà trong đó toạ độ là tích vô hướng, độ dài được giữ nguyên, và nghịch đảo chỉ là ma trận chuyển vị.

Các thư viện làm những bước này cho bạn. Trong OpenCV, `cv2.aruco.ArucoDetector.detectMarkers` tìm các đỉnh của các tấm đánh dấu trong một bức ảnh, và `cv2.solvePnP` biến các đỉnh của một tấm đánh dấu, cùng với kích thước của nó và thông số hiệu chuẩn (calibration) của máy ảnh, thành tư thế của nó. Hàm này trả về một phép quay và một phép tịnh tiến dẫn vào máy ảnh, $X_c = R\,X_m + t$, với phép quay được nén thành ba con số; `cv2.Rodrigues` mở chúng ra thành ma trận $R$. Code đọc tư thế từ một phép biến đổi xạ ảnh (homography) thì phải tự sửa phép quay, như bạn đã làm với Gram–Schmidt. Và mỗi thư viện lưu tư thế theo cách riêng: trước khi dùng một tư thế, hãy hỏi xem nó dẫn theo chiều nào.

## Xong khối này

Khi bài kiểm tra cuối khối này được chấp nhận, khối *Bases, change of basis and orthogonality* đã xong.

Khối tiếp theo là *Least squares*. Nó bắt đầu bằng *The Line Nobody Is On*, và thừa số $T$ của bài kiểm tra này quay lại trong *What a Fit Can Reach*.
