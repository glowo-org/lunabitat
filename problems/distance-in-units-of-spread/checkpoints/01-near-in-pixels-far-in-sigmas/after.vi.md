## Hệ số hiện ra dưới dạng bình phương

Giả sử hai bán trục (half-axis) phải dài gấp $t$ lần thì hình elip mới tới được $p$. Khi đó một bước ngắn hơn $t$ lần, $(p - \mu) / t$, kết thúc ngay trên hình elip ban đầu. Hãy đặt nó vào phương trình của hình elip. Bước này có mặt ở đó hai lần, nên $t$ hiện ra dưới dạng bình phương:

$$
\frac{(p - \mu)^\top C^{-1} (p - \mu)}{t^2} = 1 \qquad \text{nên} \qquad d_M(p)^2 = (p - \mu)^\top C^{-1} (p - \mu)
$$

$C$ lớn ở hướng mà đám điểm trải rộng, và nghịch đảo (inverse) của nó nhỏ ở hướng đó: đi một bước dọc theo đám điểm thì khoảng cách chỉ tăng thêm ít.

## Hai phát hiện của bạn

$$
C^{-1} = {{ sh.inv }} \qquad a - \mu = {{ sh.off_a }} \qquad b - \mu = {{ sh.off_b }}
$$

$$
d_M(a)^2 = {{ sh.sum_a }} = {{ sh.m2_a }}
$$

$$
d_M(b)^2 = {{ sh.sum_b }} = {{ sh.m2_b }}
$$

![Trái: các đường tròn quanh $\mu$ đi qua $a$ (xanh dương) và qua $b$ (cam). Phải: hình elip của đám điểm của bạn (xanh lá), phóng to tới khi đi qua $b$, rồi phóng to tiếp tới khi đi qua $a$. Hình elip nét đứt là ngưỡng nói đến ở phần dưới.](figure:two_rulers)

Tính theo điểm ảnh thì $a$ gần hơn: từ $\mu$ tới nó là ${{ sh.px_a }}$ điểm ảnh, còn tới $b$ là ${{ sh.px_b }}$. Tính theo sigma thì ngược lại: $b$ cách đám điểm ${{ sh.sig_b }}$ sigma, còn $a$ cách ${{ sh.sig_a }}$. Hình elip lớn dần tới $b$ trước.

## Bộ theo dõi dùng nó để làm gì

DeepSORT, một bộ theo dõi (tracker) nổi tiếng, chỉ nhận một phát hiện (detection) khi nó nằm trong một **ngưỡng (gate)**. Với một vị trí, tức hai con số, ngưỡng là $d_M^2 < {{ sh.gate }}$. Nếu đám điểm có dạng hình chuông của phân bố Gauss (Gaussian), thì cứ 100 lần có 95 lần người cần theo dõi nằm trong ngưỡng này. (DeepSORT còn so cả hình dạng và chiều cao của khung bao, thành bốn con số, và ngưỡng của nó là 9.49.)

$b$ của bạn nằm trong ngưỡng, với ${{ sh.m2_b_dec }}$. $a$ của bạn thì không, với ${{ sh.m2_a_dec }}$, dù tính theo điểm ảnh nó gần hơn. Vậy bộ theo dõi chọn $b$.

## Lỗi hay gặp

Lỗi hay gặp là chia mỗi toạ độ cho phương sai (variance) của riêng nó, lấy từ đường chéo của $C$, rồi cộng lại. Với $p = (x, y)$:

$$
\frac{(x - \mu_x)^2}{ {{ C[0][0] }} } + \frac{(y - \mu_y)^2}{ {{ C[1][1] }} }
$$

Với $a$ của bạn, cách này cho ${{ sh.only_a }}$ thay vì ${{ sh.m2_a_dec }}$, và với $b$ của bạn nó cho ${{ sh.only_b }}$ thay vì ${{ sh.m2_b_dec }}$. Nó đúng trong ví dụ của đề, nơi $C$ là ma trận đường chéo. Đám điểm của bạn nằm nghiêng, và chỉ có con số ${{ C[0][1] }}$ bên cạnh đường chéo biết điều đó. Ma trận nghịch đảo có dùng đến nó.

## Tiếp theo

Ở đây, hình elip là cái thước. Tiếp theo, bạn giữ cái thước thường và thay đổi bức hình: bạn dời mọi vị trí sao cho đám điểm trở nên tròn.
