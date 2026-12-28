Một số mô hình ngôn ngữ (language model) học viết bằng cách điền từ. Một chương trình lấy một đoạn văn rồi che đi một số từ, và mô hình phải nói đó là những từ nào.

Đây là hai đoạn văn cho một mô hình như vậy. Bạn hãy thử tự điền xem:

![Mỗi đoạn văn có 12 từ, và 4 từ trong đó bị che (xanh dương). Đoạn trên: "Cô ấy … cửa rồi … trong mưa mà không có ô". Đoạn dưới: "Sau bữa trưa, anh trai tôi … vì tiếng ồn".](figure:two_texts)

Đoạn thứ nhất thì dễ. Ở đoạn thứ hai, không ai biết được người anh trai đã làm gì. Vậy mà số từ bị che ở hai đoạn bằng nhau. Như vậy, quan trọng không chỉ là có bao nhiêu từ bị che, mà còn là chúng nằm ở đâu.

Không ai chọn chỗ để che. Người ta chỉ định trước mỗi từ dễ bị che đến mức nào, phần còn lại là ngẫu nhiên. Các chỗ bị che mà ta nhận được tạo thành **mặt nạ (mask)** của đoạn văn. Cùng một đoạn văn có thể nhận một mặt nạ dễ hoặc một mặt nạ khó.

Mục tiêu của bài này là nói được một đoạn văn sẽ khó điền đến mức nào, tính trung bình, khi chưa có từ nào bị che.

Người ta cần điều này khi quyết định nên che bao nhiêu, trong đoạn văn hay trong ảnh. Nếu che quá ít, mô hình học được ít. Nếu che quá nhiều, mô hình chỉ còn cách đoán mò.

Bạn cần biết [tích của hai xác suất](concept:conditional-probability), và cần biết **độc lập (independent)** nghĩa là gì, từ *When Both Cameras Miss*. Bạn cũng cần trung bình trên rất nhiều lần thử, từ *A Sheet of Four*, và trung bình có trọng số (weighted average), từ *Better Twice, Worse Together*. Bạn tính bằng tay, có máy tính bỏ túi thì đỡ công hơn, rồi gõ các con số vào một biểu mẫu. Mỗi lượt làm bài nhận một chương trình khác.

**Xác suất (probability)** là một số từ 0 đến 1. Bạn có thể gõ phép tính thay cho kết quả, như `3*0.5^2`, hoặc gõ phân số như `3/8`. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân.
