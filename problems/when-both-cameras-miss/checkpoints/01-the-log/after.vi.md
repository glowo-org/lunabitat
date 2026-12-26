## B có bỏ sót cùng một tỉ lệ ở cả hai nhóm không?

![Những người đi bộ của bạn, vẽ hai lần. Trong mỗi hình, cột trái là những người mà A bỏ sót, cột phải là những người mà A thấy. Ở cột nào, phần dưới cũng là những người mà B bỏ sót.](figure:log_and_level)

A bỏ sót {{ one.a }} người đi bộ, và B cũng bỏ sót {{ one.both }} người trong số đó:

$$
P(\text{B bỏ sót} \mid \text{A bỏ sót}) = {{ one.given }} {{ one.given_is }}
$$

Trong tất cả {{ one.n }} người đi bộ, B chỉ bỏ sót {{ one.b }} người, tức tỉ lệ ${{ one.all_b }} {{ one.all_b_is }}$. Vậy trong số những người mà A bỏ sót, B bỏ sót nhiều hơn hẳn tỉ lệ thường thấy của nó. Các lần bỏ sót **không độc lập (independent)**.

Nếu chúng độc lập, B sẽ bỏ sót cùng một tỉ lệ ở cả hai nhóm, và do đó cũng là tỉ lệ ấy trong tất cả mọi người. Trong {{ one.a }} người mà A bỏ sót, số người B bỏ sót sẽ là

$$
{{ one.a }} \cdot {{ one.all_b }} = {{ one.expected }}
$$

Nhưng trong nhật ký (log) của bạn, con số đó là {{ one.both }}. Nhiều như vậy thì không thể chỉ là tình cờ.

## Khi nào bạn được nhân

Tích dọc theo một đường đi đúng với hai biến cố (event) bất kỳ:

$$
P(\text{cả hai bỏ sót}) = P(\text{A bỏ sót}) \cdot P(\text{B bỏ sót} \mid \text{A bỏ sót})
$$

Nếu các lần bỏ sót độc lập, việc A bỏ sót không cho bạn biết gì về B. Chỉ khi đó, thừa số cuối cùng mới đơn giản là tỉ lệ mà B bỏ sót trong tất cả mọi người:

$$
P(\text{cả hai bỏ sót}) = P(\text{A bỏ sót}) \cdot P(\text{B bỏ sót})
$$

Ta gọi đây là **tích rút gọn**. Phần mở đầu đã dùng nó: 10% của 10%. Lỗi hay gặp là dùng nó cho bất cứ hai thiết bị nào không ảnh hưởng đến nhau. Nhưng "độc lập" đòi hỏi nhiều hơn thế. Nó nghĩa là việc A bỏ sót không cho bạn biết gì về B, còn trong nhật ký của bạn, điều đó cho biết rất nhiều.

## Tiếp theo

Không có dây cáp nào nối camera này với camera kia. Vậy vì sao chúng bỏ sót cùng những người đó? Nhật ký của bạn không cho biết. Ở một lối sang đường khác, có người đã ghi thêm một điều: thời tiết.
