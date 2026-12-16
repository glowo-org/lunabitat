## Một cột: một đầu vào đi đâu

{{ colour_name | capitalize }} thuần là vectơ cơ sở $e_{{ j + 1 }}$: một bước dọc theo trục {{ colour_name }} và không bước nào dọc theo các trục còn lại. Vậy màu sau hiệu chỉnh của nó là cột {{ j + 1 }} của $M$, và không có gì phải tính:

$$
M e_{{ j + 1 }} = {{ column | tex }}
$$

Một cột cho bạn biết một đầu vào đi đâu: kênh {{ colour_name }} thô được chia ra ba kênh sau hiệu chỉnh như thế nào.

![Kênh {{ colour_name }} thô đi ra trên ba sợi dây. Các số trên dây là cột {{ j + 1 }} của $M$. Bên phải: màu đi ra.](figure:column_fan)

{{ "Các phần tử" if negative_names | length > 1 else "Phần tử" }} ở kênh {{ negative_names | join(" và kênh ") }} của cột này là số âm. Như vậy nghĩa là ít hơn cả không có ánh sáng, điều mà không màn hình nào hiển thị được, nên sau đó máy ảnh đặt những giá trị như vậy về 0. Nhưng một cảm biến thật hầu như không bao giờ báo về một màu thô thuần. Ba dải ánh sáng chồng lên nhau, nên ánh sáng tới được các điểm ảnh {{ colour_name }} cũng để lại một ít trên các điểm ảnh khác. Các phần tử âm của $M$ loại bỏ phần thừa đó.

## Một hàng: một đầu ra lắng nghe những gì

Giờ nhìn từ đầu kia của các sợi dây. Lấy phần tử {{ channel_name }} của $x_1\,m_1 + x_2\,m_2 + x_3\,m_3$. Nó gom phần tử {{ channel_name }} của từng cột:

$$
\text{kênh {{ channel_name }} sau hiệu chỉnh} = {{ entry_i }}
$$

Trong $M$, ba số này đứng cạnh nhau: chúng là hàng {{ i + 1 }}. Chúng chính là các trọng số của bạn: $({{ row | join(", ") }})$. Một hàng cho bạn biết một đầu ra lắng nghe những gì: kênh {{ channel_name }} sau hiệu chỉnh lấy bao nhiêu từ mỗi kênh thô.

![Ba sợi dây đi vào kênh {{ channel_name }} sau hiệu chỉnh. Các số trên dây là hàng {{ i + 1 }} của $M$. Sợi dây màu tím cũng thuộc về cột ở trên.](figure:row_fan)

Cột và hàng của bạn gặp nhau tại một phần tử của $M$: số ${{ shared }}$ ở hàng {{ i + 1 }}, cột {{ j + 1 }}. Nó cho biết bao nhiêu phần của kênh {{ colour_name }} thô đi vào kênh {{ channel_name }} sau hiệu chỉnh{% if shared == 0 %} (không chút nào, với máy ảnh của bạn){% endif %}. Hai đáp án chỉ chung nhau đúng một số này. Nếu bạn nhầm hàng với cột, {{ colour_name }} thuần sẽ đi ra thành hàng {{ j + 1 }}, $({{ row_of_colour | join(", ") }})$, và đó không phải là thứ máy ảnh tạo ra.

## Hàng nhân vectơ là một tích vô hướng

Với điểm ảnh thô của bạn, kênh {{ channel_name }} sau hiệu chỉnh là

$$
({{ row | join(", ") }}) \cdot ({{ raw | join(", ") }}) = {{ row_dot_raw }} = {{ value }}
$$

Bạn đã gặp cái này rồi. Đó là tích vô hướng (dot product) của bài *Nearest by Distance, Nearest by Angle*, giữa một hàng của ma trận và vectơ. Vậy có hai cách tính ma trận nhân vectơ, và chúng luôn cho cùng một kết quả:

- **theo cột**: một tổ hợp tuyến tính của các vectơ nguyên vẹn, $x_1\,m_1 + x_2\,m_2 + x_3\,m_3$;
- **theo hàng**: một tích vô hướng cho mỗi phần tử của kết quả.

Với điểm ảnh của bạn, cả hai cách đều cho

$$
M \begin{bmatrix} {{ raw | join(" \\\\ ") }} \end{bmatrix} = {{ raw_on_columns }} = {{ M_raw | tex }}
$$

![Điểm ảnh thô của bạn trước và sau khi hiệu chỉnh. Các thanh chung một thang đo, và mỗi ô màu được hiển thị ở độ sáng tối đa. Ba con số cách xa nhau hơn trước, nên màu bớt nhợt nhạt.](figure:corrected_pixel)

Cả hai cách cộng cùng chín tích, chỉ khác thứ tự. Cột là cách tốt hơn để thấy ma trận làm gì. Hàng là cách người ta thường dùng để tính.

## Vì sao màu xám vẫn là màu xám

Cộng các số trong một hàng bất kỳ của $M$: tổng bằng 1. Giờ đưa vào một điểm ảnh xám $(g, g, g)$. Mỗi giá trị sau hiệu chỉnh là $g$ nhân với tổng của một hàng, nên nó lại bằng $g$. Màu xám đi ra vẫn là màu xám.

![Một điểm ảnh xám trước và sau $M$ của bạn: không có gì thay đổi.](figure:grey_stays)

Ma trận của máy ảnh thật cũng được dựng theo cách này. Đầu tiên bước cân bằng trắng (white balance) làm cho một bề mặt trung tính có cùng giá trị ở cả ba kênh thô. Sau đó các hàng của ma trận hiệu chỉnh màu có tổng bằng 1, nên phép hiệu chỉnh có thể đổi màu nhưng không bao giờ thêm màu vào một màu xám. Bạn thấy ngay điều này khi đọc ma trận theo hàng.

## Tiếp theo

$M$ có ba hàng và ba cột: ba số đi vào, và ba số đi ra. Nhưng hai cách đọc ma trận không cần hai số đếm này bằng nhau.
