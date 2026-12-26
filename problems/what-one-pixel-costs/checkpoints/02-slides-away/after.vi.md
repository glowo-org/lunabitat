## Mỗi lần một cạnh

Tại $t = {{ t }}$, phần giao (intersection) rộng ${{ w }} - {{ show.ut }} = {{ show.a }}$ điểm ảnh và cao ${{ h }} - {{ show.vt }} = {{ show.b }}$ điểm ảnh.

Bề rộng của nó giảm {{ u }} điểm ảnh mỗi khung hình (frame). Dải bị mất ở đó dài bằng cạnh *kia*, tức là {{ show.b }}. Tương tự, chiều cao của nó giảm {{ v }} điểm ảnh mỗi khung hình, và dải đó dài {{ show.a }}:

$$
{{ u }} \cdot {{ show.b }} = {{ show.side_loss }} \qquad\qquad {{ v }} \cdot {{ show.a }} = {{ show.end_loss }}
$$

![Phần giao tại $t = {{ t }}$, và hai dải bị mất trong khung hình kế tiếp (đỏ). Góc sẫm màu nằm trong cả hai dải.](figure:two_strips)

Cả hai dải đều bị mất, nên độ dốc (slope) là $-{{ show.side_loss }} - {{ show.end_loss }} = -{{ show.loss }}$.

Cách này đúng với hai số $a$ và $b$ bất kỳ thay đổi theo thời gian. Viết $a'$ và $b'$ cho độ dốc của chúng. Độ dốc của tích là

$$
(a\,b)' = a'\,b + a\,b'
$$

Đây gọi là **quy tắc tích (product rule)**. Từng số lần lượt thay đổi, trong khi số kia giữ nguyên giá trị ở thời điểm này. Ở đây $a' = -{{ u }}$ và $b' = -{{ v }}$.

## Góc chung

Góc này nằm trong cả hai dải, nên bạn đếm nó hai lần. Điều đó không làm thay đổi độ dốc. Trong một thời gian ngắn $h$, hai dải rộng ${{ u }}h$ và ${{ v }}h$, còn góc có diện tích ${{ show.slopes }}h^2$. Chia cho thời gian, nó còn lại ${{ show.slopes }}h$, và số này nhỏ dần về 0.

Lỗi hay gặp là nhân hai độ dốc với nhau: $(-{{ u }}) \cdot (-{{ v }}) = {{ show.slopes }}$. Đó chỉ là cái góc. Nó còn là số dương, như thể phần giao đang lớn lên.

## Tiếp theo

Bạn sẽ quay lại với IoU của lần trượt này. Trước hết là con số kia: khoảng cách giữa hai tâm. Trong nó không có tích nào, mà có một căn bậc hai.
