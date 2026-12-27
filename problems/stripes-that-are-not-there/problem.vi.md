Một nhóm đang huấn luyện một mạng nơ-ron để vẽ người. Những chiếc áo mà nó vẽ thường có các sọc to, uốn lượn, và không ai biết vì sao. Vì vậy có người lấy một trong những bức ảnh mà mạng dùng để học, và đặt nó cạnh bức ảnh chụp đã dùng để tạo ra nó.

![Trái: ảnh chụp. Phải: ảnh huấn luyện mà một chương trình đã tạo ra từ ảnh chụp đó, có màu xám và nhỏ hơn bốn lần. Ở đây nó được vẽ to bằng ảnh chụp, để bạn thấy được từng điểm ảnh của nó.](figure:shirt)

Hãy nhìn chiếc áo. Trong ảnh chụp, nó có nhiều sọc mịn. Trong ảnh huấn luyện, nó chỉ có vài sọc to, và chúng uốn cong. Mạng không bao giờ nhìn thấy ảnh chụp. Nó học các sọc to ấy như thể đã có người mặc chúng.

Chương trình tạo ra các ảnh huấn luyện thì ngắn, và chạy mà không báo lỗi gì. Khuôn mặt, bức tường và quần đều hiện ra đúng như phải thế. Chỉ các sọc mịn là bị sai, trên áo và cả trên hàng rào.

Mục tiêu của bài này là sửa chương trình đó, sao cho ảnh nhỏ không cho thấy thứ gì không có trong ảnh chụp. Muốn vậy, bạn phải tìm ra các sọc to từ đâu mà có.

Điều này quan trọng với gần như mọi mạng làm việc với ảnh chụp, vì ảnh chụp thường được thu nhỏ trước. Nhiều mạng nhận dạng vật chỉ nhận ảnh 224×224 điểm ảnh. Nếu có gì sai ở bước đó, không có thông báo lỗi nào cho bạn biết, và mạng cứ học những gì nó nhận được.

Bạn thấy toàn bộ chương trình, và được thay đổi hai dòng của nó, nên không phải gõ nhiều. Bạn cần biết Python và numpy, và không cần biết gì về mạng nơ-ron.

**Mức xám (gray level)** là một số từ 0 (đen) đến 255 (trắng).
