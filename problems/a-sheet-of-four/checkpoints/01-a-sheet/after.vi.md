## Một tờ, và mọi tờ giống như nó

Lấy một tờ có đúng {{ k }} ảnh đạt: {% if k == 1 %}ảnh đầu tiên đạt, ba ảnh còn lại hỏng{% elif k == 2 %}hai ảnh đầu tiên đạt, hai ảnh còn lại hỏng{% else %}ba ảnh đầu tiên đạt, ảnh cuối cùng hỏng{% endif %}. Các lần thử độc lập (independent), nên bạn nhân dọc theo đường đi:

$$
{{ show.along }} = {{ show.one }}
$$

Nhưng {% if k == 3 %}ảnh hỏng{% elif k == 2 %}hai ảnh đạt{% else %}ảnh đạt{% endif %} cũng có thể nằm ở {% if k == 2 %}những chỗ khác{% else %}chỗ khác{% endif %}:

![Tất cả 16 tờ có thể xuất hiện, xếp theo số ảnh đạt (xanh lá). Bên dưới: xác suất của mỗi cột, đã làm tròn.](figure:sixteen)

Cột của bạn có {{ show.ways }} tờ. Các tờ này có cùng khả năng, vì khả năng của tờ nào cũng là tích của cùng bốn thừa số đó, chỉ khác thứ tự. Vậy khả năng của {{ show.ways }} trường hợp bằng nhau cộng lại là

$$
{{ show.ways }} \cdot {{ show.short }} = {{ show.sheet }}
$$

Ở đây mỗi lần thử là một ảnh, và một lần thử thành công nếu ảnh đó đạt. Số lần thử đã cố định, và bạn đếm **có bao nhiêu lần thành công**. Các xác suất của năm cột gọi là **phân phối nhị thức (binomial distribution)**. Với $n$ lần thử độc lập, mỗi lần thành công với xác suất $p$, đó là

$$
P(k \text{ lần thành công}) = \binom{n}{k}\, p^k\, (1 - p)^{n - k}
$$

Trong đó $\binom{n}{k}$ là số cách chọn ra $k$ lần thử thành công. Python đếm giúp bạn: `math.comb(4, {{ k }})` bằng {{ show.ways }}.

## Con số đứng trước

Lỗi hay gặp là dừng lại ở {{ show.one }}. Đó là khả năng của riêng một tờ, với từng ảnh đạt và từng ảnh hỏng ở một chỗ cố định. Nhưng câu hỏi là có bao nhiêu ảnh đạt, chứ không phải chúng nằm ở đâu.

## Tiếp theo

Bốn ảnh cùng lúc có thể là quá nhiều, hoặc quá ít. Nếu tiệm chỉ tạo một ảnh, xem nó, rồi mới quyết định thì sao?
