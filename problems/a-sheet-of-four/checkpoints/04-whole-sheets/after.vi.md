## Mỗi lần thử là một tờ

Tiệm làm đi làm lại việc gì? Tiệm mua một tờ. Vậy bây giờ mỗi lần thử là cả một tờ, và nó thành công nếu tờ đó có ít nhất một ảnh đạt. Nó chỉ thất bại khi cả bốn ảnh đều hỏng:

$$
P(\text{một tờ thành công}) = 1 - {{ show.q }}^4 {{ show.some_is }}
$$

Các tờ độc lập (independent) với nhau, và tờ nào cũng thành công với xác suất này. Vậy trung bình tiệm cần $1/(1 - {{ show.q }}^4) \approx {{ show.sheets }}$ tờ, và tốn

$$
\frac{ {{- price -}} }{1 - {{ show.q }}^4} {{ show.cost_is }} \text{ xu}
$$

## Không phải bốn lần thử, mỗi lần một ảnh

Lỗi hay gặp là vẫn đếm từng ảnh: trung bình cần $1/{{ show.c }}$ ảnh mới có một ảnh đạt, và mỗi ảnh giá bằng một phần tư tờ, tức {{ show.single }} xu. Như vậy được

$$
\frac{ {{- show.single -}} }{ {{- show.c -}} } {{ show.singles }} \text{ xu}
$$

Đó sẽ là số tiền phải trả nếu tiệm mua được từng ảnh một và dừng ở ảnh đạt đầu tiên.

![Một ví dụ, mua theo cả hai cách. Xanh lá: ảnh đạt đầu tiên. Cam: các ảnh nằm sau nó trên cùng tờ, mà tiệm cũng phải trả tiền.](figure:sheets_and_singles)

Khi mua cả tờ, tiệm trả tiền cho cả những ảnh nằm sau ảnh đạt đầu tiên. Vì vậy mua cả tờ tốn hơn mua lẻ từng ảnh với giá bằng một phần tư tờ.

## Hai câu hỏi trước khi tính

Bạn chỉ dùng một chương trình tạo ảnh (image generator) với một xác suất, vậy mà mỗi bước lại có một đáp án riêng. **Trước khi tính, hãy nói rõ mỗi lần thử là gì, và bạn đếm cái gì**: trong một số lần thử cố định có bao nhiêu lần thành công, hay phải thử bao nhiêu lần mới có lần thành công đầu tiên.

## Tiếp theo

Bài để luyện tiếp theo là *Better Twice, Worse Together*. Ở đó có hai chương trình, mỗi chương trình được đánh giá bằng một con số, và con số lớn hơn có thể là của chương trình kém hơn.
