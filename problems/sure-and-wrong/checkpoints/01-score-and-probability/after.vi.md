## Điểm số là logarit của tỉ lệ cược

Để đi từ $p$ về $z$, hãy lật ngược hai vế của $p = \frac{1}{1 + e^{-z}}$, rồi bớt 1:

$$
1 + e^{-z} = \frac{1}{p} \quad\Longrightarrow\quad e^{-z} = \frac{1 - p}{p} \quad\Longrightarrow\quad e^z = \frac{p}{1 - p}
$$

Số $\frac{p}{1 - p}$ gọi là **tỉ lệ cược (odds)**: khả năng có chim, chia cho khả năng không có chim. Ảnh thứ nhất của bạn có $p = {{ show.p0 }}$, nên tỉ lệ cược của nó là ${{ show.a }}$ trên ${{ show.rest }}$. Logarit đưa điểm số (score) từ số mũ xuống:

$$
z = \ln\frac{p}{1 - p} = {{ show.z }} \approx {{ show.z_dec }}
$$

## Cộng vào điểm số, nhân tỉ lệ cược

![Khả năng của ảnh thứ nhất, không có chim (xám) và có chim (xanh dương), trước và sau khi điểm số của nó tăng thêm $\ln {{ k0 }}$.](figure:odds)

Khi điểm số tăng thêm $\ln {{ k0 }}$, tỉ lệ cược được nhân với ${{ k0 }}$:

$$
e^{z + \ln {{ k0 }}} = e^z \cdot e^{\ln {{ k0 }}} = {{ k0 }} \cdot e^z
$$

Vậy số {{ show.a }} ở phía có chim trở thành {{ show.ka }}, còn số {{ show.rest }} ở phía không có chim giữ nguyên. Xác suất mới là

$$
p = {{ show.p2_sum }} = {{ show.p2 }}
$$

Ảnh thứ hai của bạn phải đi từ tỉ lệ cược ${{ show.start_odds }}$ đến tỉ lệ cược ${{ show.goal_odds }}$. Tức là gấp ${{ show.times }}$ lần, nên điểm số của nó phải tăng thêm ${{ show.grow }} \approx {{ show.grow_dec }}$.

Lỗi hay gặp là nhân chính xác suất: ${{ k0 }} \cdot {{ show.p0 }} = {{ show.kp }}$. {% if show.above %}Không xác suất nào lớn hơn 1.{% elif show.one %}Khi đó mạng sẽ hoàn toàn chắc chắn chỉ sau một bước nhỏ.{% else %}Làm thêm vài lần như vậy, bạn sẽ vượt quá 1, mà không xác suất nào lớn hơn 1.{% endif %} Tỉ lệ cược có thể tăng mãi, còn xác suất thì không.

## Tiếp theo

Cùng một bước của điểm số không làm mọi xác suất thay đổi như nhau. Tại một điểm số cho trước, nó làm xác suất thay đổi bao nhiêu?
