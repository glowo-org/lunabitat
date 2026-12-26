Một bộ lọc đã gắn cờ lên một bức ảnh: ảnh đó có phải do một chương trình tạo ảnh làm ra không? Camera A đã bỏ sót một người đi bộ: camera B có bỏ sót người đó không? Trong *What a Flag Is Worth* và *When Both Cameras Miss*, bạn trả lời những câu hỏi như thế bằng tay. Nhưng lần nào cũng là cùng một câu hỏi: **điều này có khả năng bao nhiêu, khi bạn đã thấy điều kia?** Một tác nhân (agent) chỉ thấy được một phần thế giới của nó thì luôn gặp câu hỏi này.

Trong bài này bạn viết một hàm trả lời được mọi câu hỏi thuộc loại đó. Các test mẫu đủ nhỏ để kiểm tra bằng tay. Bạn cần biết [xác suất có điều kiện (conditional probability)](concept:conditional-probability) và [quy tắc Bayes (Bayes' rule)](concept:bayes-rule).

## Một câu chuyện

Sương mù và hai camera làm thành một **câu chuyện (story)** nhỏ: một danh sách những điều đúng hoặc sai, được quyết định lần lượt từng điều một.

![Mỗi chấm là một điều đúng hoặc sai. Mỗi mũi tên đi từ một nguyên nhân tới một điều phụ thuộc vào nó.](figure:story)

Xác suất để một điều là đúng chỉ phụ thuộc vào các **nguyên nhân (cause)** của nó: nhiều nhất hai điều đứng trước nó. Một câu chuyện như vậy còn gọi là một **mạng Bayes (Bayesian network)**.

## Nhiệm vụ

```python
def solve(causes: np.ndarray, chance: np.ndarray, seen: np.ndarray, ask: int) -> float
```

- `causes`, shape `(n, 2)`, $1 \le n \le 12$: hàng `i` cho biết những điều nào là nguyên nhân của điều `i`. Các điều được đánh số từ 0, và $-1$ nghĩa là "không có nguyên nhân". Nếu chỉ có một nguyên nhân thì nó đứng trước.
- `chance`, shape `(n, 2, 2)`: `chance[i, a, b]` là xác suất để điều `i` đúng khi nguyên nhân thứ nhất của nó là `a` và nguyên nhân thứ hai là `b` (1 là đúng, 0 là sai). Nguyên nhân không có thì tính là 0.
- `seen`, shape `(n,)`: 1 hoặc 0 cho một điều mà bạn đã thấy là đúng hoặc sai, $-1$ cho những điều còn lại. Tất cả những gì bạn đã thấy, gộp lại, có xác suất ít nhất là $1/10$.
- Trả về xác suất để điều `ask` đúng, khi biết những gì bạn đã thấy. Bản thân điều này thì bạn chưa thấy. Đáp án sai lệch không quá $0.02$ so với giá trị chính xác thì đạt, nên một ước lượng tốt là đủ. Mỗi test được chạy tối đa 15 giây.

## Ví dụ

```python
# 0: fog    1: camera A misses    2: camera B misses
causes = np.array([[-1, -1], [0, -1], [0, -1]])
chance = np.array([[[0.2, 0], [0, 0]],       # fog
                   [[0.05, 0], [0.6, 0]],    # A misses: without fog 0.05, in fog 0.6
                   [[0.1, 0], [0.5, 0]]])    # B misses: without fog 0.1, in fog 0.5
solve(causes, chance, np.array([-1, 1, -1]), 2)   # 0.4
```

Đây là câu chuyện trong hình: bạn đã thấy camera A bỏ sót. Bây giờ B bỏ sót với xác suất 0.4. Trước khi bạn thấy gì, xác suất đó là 0.18.

<!-- hints -->
Một **thế giới (world)** nói rõ từng điều là đúng hay sai. Những thế giới nào khớp với những gì bạn đã thấy?

<!-- hint -->
Một thế giới như vậy có xác suất bao nhiêu?
<!-- /hints -->

## Ghi chú

**Nhìn thấy khác với tự gây ra.** Hãy che ống kính của camera A, và nó sẽ bỏ sót. Việc đó không cho bạn biết gì về sương mù, nên B vẫn bỏ sót với xác suất 0.18. Nhưng ở đây không ai che ống kính: bạn đã thấy A bỏ sót.
