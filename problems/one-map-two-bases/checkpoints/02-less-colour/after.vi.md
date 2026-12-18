{%- set sh = colour.show -%}
## Vào, tác động, ra

Ba bước là ba ma trận. $P^{-1}$ dẫn vào độ sáng và sắc độ, $D$ tác động ở đó, và $P$ dẫn trở lại:

$$
A = P\,D\,P^{-1}
$$

Đọc tích này từ phải sang trái, theo thứ tự mà một điểm ảnh gặp các ma trận, như trong *Order of Composition*. Với các số của bạn:

$$
P D = {{ sh.PD | tex }} \qquad A = P D \cdot P^{-1} = {{ sh.A | tex }}
$$

Hãy theo điểm ảnh của bạn qua ba bước:

$$
y = {{ colour.y | tex }} \ \xrightarrow{\ P^{-1}\ }\ {{ sh.cy | tex }} \ \xrightarrow{\ D\ }\ {{ sh.dcy | tex }} \ \xrightarrow{\ P\ }\ {{ sh.out | tex }}
$$

![Điểm ảnh của bạn qua ba bước. Các thanh màu là số RGB. Các thanh xám là toạ độ trong cơ sở của bạn: $D$ giữ nguyên toạ độ thứ nhất và nhân hai toạ độ kia với ${{ sh.s }}$.](figure:in_act_back)

## Một ánh xạ, hai ma trận

$D$ và $A$ không phải là hai ánh xạ. Chúng là cùng một ánh xạ, viết trong hai cơ sở. $D$ là ma trận của nó khi điểm ảnh được viết theo độ sáng và sắc độ. $A$ là ma trận của nó khi điểm ảnh được viết theo RGB. Hai ma trận liên hệ với nhau như vậy, $A = P D P^{-1}$ với một $P$ khả nghịch nào đó, được gọi là **đồng dạng (similar)**.

Thứ tự của ba thừa số là quan trọng. Tích $P^{-1} D P$ có cùng ba ma trận, nhưng nó là một ánh xạ khác:

$$
P^{-1} D P = {{ sh.reversed | tex }}
$$

Nó coi các số RGB là toạ độ, rồi nhân giá trị xanh lục và xanh lam với ${{ sh.s }}$ như thể chúng là sắc độ. Điểm ảnh xám cho thấy nó sai. Nó đưa $(1, 1, 1)$ về $({{ sh.reversed_grey | join(", ") }})$, còn $A$ của bạn giữ nguyên màu xám.

## Ma trận làm gì với các thanh

Hãy nhìn các hàng của $A$ của bạn. Mỗi hàng có tổng bằng 1, đúng như phép thử ở phần ghi chú cần. Và $A$ có thể viết ra mà không cần trục sắc độ nào:

$$
A x = {{ sh.blend }} \qquad \text{với} \quad \ell = {{ sh.luma_formula }} \quad \text{là độ sáng của } x
$$

Để thấy vì sao, hãy tách $x$ thành phần xám $\ell\,p_1$ và phần còn lại, $x - \ell\,p_1$, là sắc độ thuần. Ánh xạ giữ nguyên phần thứ nhất và nhân phần thứ hai với $s$. Tổng của chúng là $s\,x + (1 - s)\,\ell\,p_1$.

Điểm ảnh của bạn có độ sáng $\ell = {{ sh.luma_y }}$:

![Điểm ảnh của bạn trước và sau. Đường nét đứt là độ sáng của nó, như nhau ở cả hai hình. Khoảng cách từ mỗi thanh tới đường đó được nhân với ${{ sh.s }}${% if sh.s_negative %}, nên một thanh ở trên đường sẽ xuống dưới, và một thanh ở dưới sẽ lên trên{% endif %}.](figure:before_after)

torchvision làm đúng như vậy: `adjust_saturation` trộn mỗi điểm ảnh với phiên bản xám của nó, $s$ lần điểm ảnh và $1 - s$ lần màu xám. Nó không bao giờ tạo ra một toạ độ sắc độ. Công thức chỉ cần trục xám và các trọng số của độ sáng, nên hai trục sắc độ của bạn không xuất hiện trong $A$. Hai trục bất kỳ khác trong cùng mặt phẳng cũng sẽ cho cùng ma trận đó. Cơ sở chỉ là một công cụ để tìm ánh xạ, và ánh xạ không phụ thuộc vào công cụ.

{% if not sh.s_half -%}
Với một hệ số nằm ngoài khoảng từ 0 đến 1, một kênh có thể ra khỏi khoảng mà màn hình hiển thị được. Khi đó thư viện cắt các giá trị ở hai đầu của khoảng.
{%- endif %}

## Tiếp theo

Ở đây bạn biết ánh xạ trong một cơ sở đặc biệt và muốn có nó trong cơ sở thông thường. Ở checkpoint tiếp theo, không cơ sở nào đặc biệt cả: hai chương trình không thống nhất với nhau về hướng các trục của một máy ảnh.
