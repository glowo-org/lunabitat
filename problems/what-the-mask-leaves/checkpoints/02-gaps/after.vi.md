## Hỏi về chỗ bắt đầu

Một khoảng trống có thể chỉ dài một từ, hoặc dài bằng cả đoạn văn. Vậy bạn hỏi mỗi từ điều gì? "Bạn có bị che không?" thì chưa được: một khoảng trống dài năm từ sẽ trả lời "có" năm lần. Hãy tìm một câu hỏi mà **mỗi khoảng trống trả lời "có" đúng một lần**.

Khoảng trống nào cũng có đúng một từ đầu tiên. Vậy hãy hỏi: có khoảng trống nào bắt đầu ở đây không?

![Bốn đoạn văn đầu tiên trong mười đoạn văn trước. Xanh lá: từ đầu tiên của mỗi khoảng trống.](figure:first_words)

Từ đầu tiên của đoạn văn bắt đầu một khoảng trống mỗi khi nó bị che, tức là với xác suất {{ show.c }}. Mỗi từ khác bắt đầu một khoảng trống nếu nó bị che và từ ngay trước nó còn nhìn thấy. Hai điều này độc lập (independent), nên xác suất là

$$
{{ show.c }} \cdot {{ show.q }} = {{ show.start }}
$$

Có {{ show.n1 }} từ như vậy, và bạn cộng các trung bình của chúng:

$$
{{ show.c }} + {{ show.n1 }} \cdot {{ show.start }} = {{ show.gaps }}
$$

Trung bình, chương trình của bạn che {{ show.hidden }} từ trong một đoạn văn, nằm trong {{ show.gaps }} khoảng trống. Vậy trung bình, một khoảng trống dài {{ show.gap_long }} từ.

Các câu trả lời lại phụ thuộc vào nhau: nếu một khoảng trống bắt đầu ở từ thứ 4, thì không khoảng trống nào bắt đầu được ở từ thứ 5. Và bạn vẫn được cộng.

## Để một chương trình đếm

Chương trình này đếm theo cách khác. Nó viết `_` cho mỗi từ bị che và một dấu cách cho mỗi từ còn nhìn thấy, rồi đếm các mẩu nằm giữa những dấu cách:

```python
import random

def gaps():
    text = "".join("_" if random.random() < {{ show.c }} else " " for _ in range({{ words }}))
    return len(text.split())

print(sum(gaps() for _ in range(100_000)) / 100_000)
```

Nó in ra một số chỉ cách đáp án của bạn chưa tới 0.02.

## Không có từ nào trước từ đầu tiên

Lỗi hay gặp là hỏi cả {{ words }} từ cùng một câu: ${{ words }} \cdot {{ show.start }} = {{ show.all_start }}$. Nhưng không có từ nào đứng trước từ đầu tiên, nên ở đó không cần nhìn thấy từ nào cả. Chỉ cần từ đầu tiên bị che là đủ.

## Tiếp theo

Đến giờ, các từ của mọi đoạn văn đều bị che với cùng một xác suất. Một mô hình học viết cần nhiều hơn thế.
