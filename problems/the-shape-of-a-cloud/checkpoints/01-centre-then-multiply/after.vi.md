## Ma trận này chứa gì

$$
\mu = {{ mean | tex }} \qquad X = {{ X | tex }} \qquad C = \frac{1}{ {{ n }} } {{ S | tex }} = {{ C | tex }}
$$

![Các hàng của $X$ là các mũi tên từ trung bình $\mu$ (xanh lá) tới các điểm đặc trưng của bạn.](figure:centred)

Mỗi phần tử của $X^\top X$ là tích vô hướng (dot product) của một cột của $X$ với một cột của $X$. Vậy các góc của $C$ là các trung bình lấy trên {{ n }} điểm của bạn:

- **góc trên bên trái**, ${{ C[0][0] }}$: trung bình của $(x - \mu_x)^2$. Đó là phương sai (variance) của các $x$ của các điểm.
- **góc dưới bên phải**, ${{ C[1][1] }}$: trung bình của $(y - \mu_y)^2$, tức phương sai của các $y$.
- **hai góc còn lại**, hai lần số ${{ C[0][1] }}$: trung bình của các tích $(x - \mu_x)(y - \mu_y)$. Số này là **hiệp phương sai (covariance)** của $x$ và $y$.

{% if lean == "down" -%}
Hiệp phương sai của bạn dương. Tích dương khi điểm nằm bên phải và phía dưới trung bình, hoặc bên trái và phía trên trung bình, và {% if sh.all_agree %}mọi điểm của bạn đều thuộc loại này{% else %}các tích này lấn át những tích còn lại{% endif %}. Trên màn hình, đám điểm của bạn chạy từ góc trên bên trái xuống góc dưới bên phải.
{%- else -%}
Hiệp phương sai của bạn âm. Tích âm khi điểm nằm bên phải và phía trên trung bình, hoặc bên trái và phía dưới trung bình, và {% if sh.all_agree %}mọi điểm của bạn đều thuộc loại này{% else %}các tích này lấn át những tích còn lại{% endif %}. Trên màn hình, đám điểm của bạn chạy từ góc dưới bên trái lên góc trên bên phải.
{%- endif %}

Đây là năm con số ở phần mở đầu: hai số trong $\mu$ và ba số trong $C$, vì hai góc còn lại của $C$ là cùng một số.

`np.cov` chia cho $N - 1$, trừ khi bạn truyền `ddof=0`, nên nó cho những con số khác với đám điểm của bạn.

## Vì sao phải trung tâm hoá trước

$C$ phải cho biết đám điểm trải ra thế nào, chứ không phải nó ở đâu. Dời cả vật đi thì $\mu$ dời theo, còn $X$ và $C$ giữ nguyên.

Nếu không trung tâm hoá, tích là

$$
\frac{1}{ {{ n }} } P^\top P = {{ sh.raw | tex }}
$$

Các số này lớn vì đám điểm của bạn nằm xa góc của bức ảnh. Mỗi lần vật di chuyển, chúng lại thay đổi.

## Tiếp theo

Đường chéo của $C$ cho biết đám điểm trải rộng bao nhiêu dọc theo $x$ và dọc theo $y$. Nhưng đám điểm của bạn nằm nghiêng. Dọc theo một hướng khác, nó trải rộng bao nhiêu?
