{%- set sh = colour.show -%}
## Vào, tác động, ra

$P^{-1}$ dẫn vào độ sáng và sắc độ, $D$ tác động ở đó, và $P$ dẫn trở ra. Bước tác động trước đứng bên phải, sát điểm ảnh:

$$
A = P\,D\,P^{-1} = {{ sh.PD | tex }} {{ sh.T | tex }} = {{ sh.A | tex }}
$$

trong đó ma trận thứ nhất là $PD$. Hãy đi theo điểm ảnh $y$ của bạn qua ba bước:

![Các thanh màu là số RGB. Các thanh xám là toạ độ trong cơ sở của bạn: $D$ giữ nguyên toạ độ thứ nhất và nhân hai toạ độ kia với ${{ sh.s }}$.](figure:in_act_back)

Vậy $D$ và $A$ là cùng một ánh xạ, viết trong hai cơ sở: $D$ là ma trận của nó khi điểm ảnh viết theo độ sáng và sắc độ, còn $A$ là ma trận của nó khi điểm ảnh viết theo RGB. Hai ma trận liên hệ với nhau như thế, $A = P D P^{-1}$ với một $P$ khả nghịch nào đó, được gọi là **đồng dạng (similar)**.

## Thứ tự ngược lại

Lỗi hay gặp là viết $P^{-1} D P$. Tích này có đúng ba thừa số đó, nhưng nó bắt đầu bằng $P$, nên nó coi các số RGB là toạ độ. Một điểm ảnh xám cho thấy nó sai: nó đưa $(1, 1, 1)$ tới $({{ sh.reversed_grey | join(", ") }})$, còn $A$ của bạn giữ nguyên màu xám.

## Tiếp theo

Ở đây có một cơ sở đặc biệt, và một cơ sở thông thường. Ở bước sau, không cơ sở nào đặc biệt cả: hai chương trình không thống nhất với nhau về hướng các trục của máy ảnh.
