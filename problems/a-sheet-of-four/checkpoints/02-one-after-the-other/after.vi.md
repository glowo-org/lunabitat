## Chỉ một đường đi dẫn tới đó

Nếu ảnh thứ {{ n }} là ảnh đạt đầu tiên, thì mọi ảnh trước nó đều hỏng. Vậy chỉ có một đường đi, và bạn nhân dọc theo nó:

$$
{{ show.path }} = {{ show.first }}
$$

Lần này không có con số nào đứng trước. Ảnh đạt chỉ có thể nằm ở một chỗ: chỗ cuối cùng.

![Mỗi cột cao bằng tỉ lệ khách cần đến ảnh đó. Xanh lá: tỉ lệ khách có ảnh đó là ảnh đạt đầu tiên.](figure:still_waiting)

Hãy đi theo các cột từ trái sang phải. Khách nào cũng cần ảnh đầu tiên. Trong số những khách cần đến một ảnh, tỉ lệ khách gặp ảnh hỏng và cần ảnh tiếp theo là {{ show.q }}. Vậy mỗi cột cao bằng {{ show.q }} lần cột trước nó. Các phần màu xanh lá cũng nhỏ dần theo đúng cách đó.

Mỗi lần thử vẫn là một ảnh. Nhưng bây giờ bạn đếm một thứ khác: **phải thử bao nhiêu lần mới có lần thành công đầu tiên**. Các xác suất màu xanh lá gọi là **phân phối hình học (geometric distribution)**. Nếu mỗi lần thử thành công với xác suất $p$ thì

$$
P(\text{lần thành công đầu tiên là lần thử thứ } n) = (1 - p)^{n - 1}\, p
$$

## Không phải xác suất của riêng một ảnh

Lỗi hay gặp là trả lời {{ show.c }}, vì ảnh nào cũng có xác suất đạt như vậy. Điều đó đúng với một khách đã cần đến ảnh thứ {{ n }}. Nhưng trong tất cả các khách, tỉ lệ khách cần đến ảnh này chỉ là {{ show.need }}.

## Tiếp theo

Các cột thấp dần, nhưng không bao giờ hết. Một số ít khách cần rất nhiều ảnh, và tiệm không muốn trả tiền cho tất cả những ảnh đó.
