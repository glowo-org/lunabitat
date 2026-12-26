## Mỗi nguyên nhân một đường đi

Có ba đường đi dẫn tới nhãn (label) "cáo", mỗi con vật một đường:

$$
{{ four.fox_sum }} = {{ four.fox_products }} = {{ four.labelled }}
$$

Chỉ đường cuối cùng bắt đầu từ một con cáo. Hãy chia nó cho tổng của cả ba:

$$
P(\text{cáo} \mid \text{nhãn cáo}) = \frac{ {{- four.right -}} }{ {{- four.labelled -}} } = {{ four.trust }} {{ four.trust_is }}
$$

Vậy quy tắc Bayes (Bayes' rule) dùng được với bao nhiêu nguyên nhân (cause) cũng được. Mẫu số có một tích cho mỗi nguyên nhân.

![Tất cả các ảnh, vẽ hai lần, mỗi con vật một cột. Trái: các ảnh có nhãn “cáo”. Phải: các ảnh có nhãn sai.](figure:fox_labels)

Với các nhãn sai, hãy cộng hai tỉ lệ sai trong mỗi hàng. Ở hàng của mèo là ${{ four.cat_wrong }}$:

$$
{{ four.wrong_sum }} = {{ four.mislabelled }}
$$

Bây giờ hãy so sánh. Trong tất cả các nhãn, chỉ {{ four.mislabelled_pct }}% là sai, nhưng trong các nhãn "cáo" thì khoảng {{ four.doubt_pct }}% là sai. Mèo và chó nhiều đến mức chỉ cần nhầm vài ảnh trong mỗi 100 ảnh của chúng là đã đủ làm hỏng nhãn của con vật hiếm. Một mạng học từ các nhãn này sẽ học về cáo một phần từ ảnh mèo và ảnh chó. Vì vậy, nếu chỉ kiểm tra lại được một số nhãn, hãy bắt đầu từ những ảnh mang nhãn của một lớp hiếm.

## Các hàng không quan trọng như nhau

Lỗi hay gặp là lấy trung bình của ba tỉ lệ sai: $({{ four.errors }})/3 {{ four.mean_is }}$. Cách này tính số cáo ít ỏi ngang với tất cả số mèo. Trước hết, hãy nhân mỗi tỉ lệ sai với tỉ lệ ảnh của con vật đó.

## Ba câu hỏi cho mọi dấu hiệu

Khi thấy một dấu hiệu (sign), hãy hỏi ba điều. Khi có nguyên nhân, nó hay xuất hiện đến mức nào? Khi không có nguyên nhân, nó hay xuất hiện đến mức nào? Và nguyên nhân đó phổ biến đến đâu?

## Tiếp theo

Một dấu hiệu vẫn có thể khiến bạn chưa chắc chắn. Luyện tiếp trong *Which Machine Pays?*, nơi bạn thấy hết dấu hiệu này đến dấu hiệu khác, và mỗi dấu hiệu làm thay đổi điều bạn tin.
