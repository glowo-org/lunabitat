## Những màu hai đèn tạo được

Bạn chọn hai số đo của bức tường, và số đo thứ ba đi kèm theo: $t = {{ t | num }}$ ở kênh {{ ct }}. Số này bạn không được chọn. Hai công suất cho bạn hai con số tự do, còn camera đo tới ba con số.

Giữ nguyên số đo ở kênh {{ c1 }} và kênh {{ c2 }}, và thử đòi thêm một đơn vị ở kênh {{ ct }}:

$$
w' = {{ w_off | tex }}
$$

Phương trình của kênh {{ c1 }} và của kênh {{ c2 }} không đổi, nên vẫn cho $a = {{ la | num }}$ và $b = {{ lb | num }}$. Hai công suất đó tạo ra {{ t | num }} ở kênh {{ ct }}, không phải {{ (t + 1) | num }}. Không có cặp công suất nào tạo được $w'$.

Trong mặt phẳng, hai mũi tên tới được mọi điểm. Còn ở đây, mọi tổ hợp $a\,u + b\,v$ đều nằm trên một tấm phẳng: **mặt phẳng đi qua gốc toạ độ và chứa $u$ và $v$**. Mặt phẳng đó là bao tuyến tính (span) của chúng, còn gốc toạ độ là bức tường tối, khi cả hai đèn đều tắt.

![Không gian màu, với trục {{ ct }} hướng lên trên. Đường nét đứt chứa mọi màu có cùng số đo {{ c1 }} và {{ c2 }} như của bạn, kể cả $w'$, và nó chỉ gặp mặt phẳng của $u$ và $v$ tại $w$. Công suất không âm, nên hai đèn chỉ tới được phần mặt phẳng nằm giữa $u$ và $v$ (đậm hơn).{% if lamps_alike %} Hai đèn của bạn gần như cùng màu, nên phần đó rất hẹp.{% endif %}](figure:colour_plane)

Gần như mọi màu đều nằm ngoài mặt phẳng đó, và hai đèn không bao giờ tạo được chúng. Thêm một đèn thứ ba, có màu nằm ngoài mặt phẳng, thì bao tuyến tính là cả không gian màu. Đó là lý do màn hình có ba loại điểm ảnh con (subpixel), chứ không phải hai.
