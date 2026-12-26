---
title: "Quy tắc đạo hàm: điểm số chia cho độ dài"
label_parts: "Độ dốc của $z$ tại $w = {{ w0 }}$ nếu chỉ tử số thay đổi theo $w$ (ô trên), và nếu chỉ độ dài thay đổi theo $w$ (ô dưới), mỗi số kèm dấu"
---
Trọng số (weight) của bạn góp vào một **điểm số (score)** $z$, con số mà mạng tính ra cho một mẫu (example). Bên cạnh nó, một trọng số khác cũng góp vào, tên là $m$, và trọng số này bị đóng băng (freeze). Mỗi trọng số nhân với một **đặc trưng (feature)**, con số mà các lớp phía trước đã tính ra cho mẫu này.

Chỉ cần trọng số lớn là điểm số có thể lớn. Để ngăn điều này, một số mạng chia điểm số cho độ dài của các trọng số:

$$
z = \frac{x_1 w + x_2 m}{\sqrt{w^2 + m^2}}
$$

Với mẫu của bạn, hai đặc trưng là $x_1 = {{ x1 }}$ và $x_2 = {{ x2 }}$. Hai trọng số là $w = {{ w0 }}$ và $m = {{ m }}$.

![Hai đặc trưng, hai trọng số, một điểm số. Đường đậm là trọng số mà bạn vặn được.](figure:one_score)

Khi bạn vặn $w$, hai thứ trong công thức này thay đổi: tử số, và độ dài ở dưới dấu gạch. Mỗi thứ tác động thế nào đến điểm số?

## Cần nộp

Hai độ dốc (slope), đều tại $w = {{ w0 }}$ và kèm dấu:

- độ dốc mà $z$ sẽ có nếu chỉ tử số thay đổi theo $w$, còn độ dài giữ nguyên như bây giờ (ô trên);
- độ dốc mà $z$ sẽ có nếu chỉ độ dài thay đổi theo $w$, còn tử số giữ nguyên như bây giờ (ô dưới).
