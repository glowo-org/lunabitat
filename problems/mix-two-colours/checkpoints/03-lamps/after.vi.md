## Những màu hai đèn có thể tạo ra

![Đèn U ở công suất {{ la | num }}, đèn V ở công suất {{ lb | num }}, và bức tường. Ở mỗi kênh, cột của bức tường bằng cột của hai đèn cộng lại.](figure:the_mix)

Bạn đã chọn hai số đo của bức tường, và số đo thứ ba đi kèm theo: $t = {{ t | num }}$ ở kênh {{ ct }}. Bạn không có lựa chọn nào ở đó. Hai công suất cho bạn hai con số tự do, còn camera đo ba con số.

Hãy yêu cầu cùng các số đo {{ c1 }} và {{ c2 }} đó, nhưng thêm một đơn vị ở kênh {{ ct }}:

$$
w' = {{ w_off | tex }}
$$

Phương trình của kênh {{ c1 }} và kênh {{ c2 }} không đổi, nên chúng lại cho $a = {{ la | num }}$ và $b = {{ lb | num }}$. Các công suất đó tạo ra {{ t | num }} ở kênh {{ ct }}, chứ không phải {{ (t + 1) | num }}. Không có cách chọn công suất nào tạo ra $w'$: nó không nằm trong bao tuyến tính (span) của $u$ và $v$.

Ở checkpoint 2, hai mũi tên trong mặt phẳng tới được mọi điểm. Ở đây các vectơ có ba phần tử, và hai vectơ tới được ít hơn nhiều. Mọi tổ hợp $a\,u + b\,v$ đều nằm trên một tấm phẳng: **mặt phẳng đi qua gốc toạ độ và chứa $u$ và $v$**. Gốc toạ độ là bức tường tối, khi cả hai đèn đều tắt. Mặt phẳng đó là bao tuyến tính.

![Không gian màu, với các số đo {{ c1 }} và {{ c2 }} của bạn trên mặt sàn và {{ ct }} hướng lên trên. Mảng nhạt là một phần của mặt phẳng chứa $u$ và $v$; hình nêm đậm hơn nằm giữa chúng chứa các công suất bạn đặt được, tới hơn công suất của bạn một chút. Đường nét đứt chứa mọi màu có số đo {{ c1 }} và {{ c2 }} như của bạn, và mặt phẳng chỉ cắt nó tại $w$. Mọi màu khác trên đường đó, cả $w'$, đều nằm ngoài mặt phẳng.](figure:colour_plane)

{% if lamps_alike %}Hai đèn của bạn có màu gần như giống nhau, nên $u$ và $v$ hướng gần như về cùng một phía, và hình nêm giữa chúng rất hẹp. Mặt phẳng vẫn chứa cả hai.

{% endif %}Không gian màu có ba chiều, và một mặt phẳng là rất mỏng trong đó: gần như mọi màu đều nằm ngoài mặt phẳng. Một đèn thứ ba, với màu nằm ngoài mặt phẳng, làm cho bao tuyến tính thành cả không gian màu. Đó là lý do một màn hình có ba loại điểm ảnh con (subpixel), chứ không phải hai.

Hai nhận xét về các công suất.

- **Chúng không cộng lại thành 1.** Các công suất của bạn cộng lại bằng {{ (la + lb) | num }}. Chữ "pha trộn" khiến bạn nghĩ tới các phần của một tổng thể, như hai loại sơn cùng đổ đầy một cái thùng. Tổ hợp tuyến tính không có quy tắc như vậy. Khi các hệ số cộng lại bằng 1 và không hệ số nào âm, phép pha là một **hỗn hợp (blend)**, và nó nằm trên đoạn thẳng từ $u$ tới $v$: một phần nhỏ của mặt phẳng.
- **Một đèn không thể có công suất âm.** Nên hai đèn thật chỉ tạo ra được hình nêm của mặt phẳng nằm giữa hướng của $u$ và hướng của $v$; đó là hình nêm đậm hơn trong hình. Bao tuyến tính là cả mặt phẳng, kể cả với hệ số âm, như ở checkpoint 1.

<!-- page -->

## Chỗ thị giác máy tính gặp điều này

"Tổ hợp nào của vài vectơ đã biết này là vectơ tôi vừa đo được?" Hai bài toán kinh điển hỏi câu này cho từng điểm ảnh.

**Tách nền alpha (alpha matting).** Hãy nhìn mép một sợi tóc trong một bức ảnh. Một điểm ảnh ở đó thấy một phần là tóc và một phần là bức tường phía sau. Giả sử tóc có màu $F$, tường có màu $B$, và tóc che phần $\alpha$ của điểm ảnh. Khi đó camera đo được hỗn hợp

$$
C = \alpha F + (1 - \alpha) B
$$

![Các hỗn hợp của màu tường $B$ và màu tóc $F$, với $\alpha$ từ 0 tới 1.](figure:matting)

Để cắt một người ra khỏi ảnh và dán vào một nền khác, bạn tìm $\alpha$ cho từng điểm ảnh. Khi đã biết $F$ và $B$, đây chính là checkpoint 3 với các hệ số cộng lại bằng 1. $C$ phải nằm trên đoạn thẳng từ $B$ tới $F$, và ba kênh cho ba phương trình cho một ẩn $\alpha$.

**Tách thuốc nhuộm (stain unmixing).** Một tiêu bản mô trong phòng xét nghiệm của bệnh viện được nhuộm bằng hai loại thuốc nhuộm, thường là hematoxylin (xanh tím, trong nhân tế bào) và eosin (hồng, ở phần lớn chỗ còn lại). Mỗi thuốc nhuộm hấp thụ ánh sáng theo một dấu hiệu màu riêng. Lấy logarit âm của phần ánh sáng đi xuyên qua (gọi là **mật độ quang (optical density)**), và các độ hấp thụ cộng lại với nhau:

$$
d = a\,h + b\,e
$$

Ở đây $d$ là điểm ảnh, $h$ và $e$ là dấu hiệu màu của hai thuốc nhuộm, còn $a$ và $b$ cho biết có bao nhiêu thuốc nhuộm mỗi loại ở chỗ đó. Giải chúng ở từng điểm ảnh, và một bức ảnh trở thành hai ảnh, mỗi thuốc nhuộm một ảnh. Đây là **giải chập màu (colour deconvolution)**: checkpoint 3, làm một lần cho mỗi điểm ảnh.

Ở cả hai bài toán, màu đo được không bao giờ nằm đúng trên mặt phẳng hay trên đoạn thẳng: có nhiễu, và mô hình hơi sai một chút. $t$ của bạn là số đo duy nhất làm ba phương trình với hai ẩn khớp với nhau. Khi chúng không khớp, bạn hỏi điểm nào của bao tuyến tính *gần nhất* với số đo. Việc đó cần độ dài và góc, thứ mà tích vô hướng (dot product) mang tới ở bài tiếp theo, và nó dẫn tới bình phương tối thiểu (least squares).
