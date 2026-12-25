"""median-and-bilateral-filters, in short: what See why opens."""

REVIEWER = "Opus 5.6"

TITLE = {"en": "Median filter", "vi": "Bộ lọc trung vị"}
ALSO = ["rank filter", "min filter", "max filter"]

TEXT = {
    "en": r"""A **median filter** sorts the values in the window and takes the middle one.

- Extreme pixels do no harm while they fill less than half of the window, so it removes salt-and-pepper noise and keeps straight edges sharp.
- On black and white it is a majority vote: thin lines and corners go.
- Taking the **minimum** or the **maximum** instead is, on a mask, erosion or dilation.

No fixed kernel can do this: which pixel counts depends on the values.""",
    "vi": r"""**Bộ lọc trung vị (median)** sắp xếp các giá trị trong cửa sổ rồi lấy số đứng giữa.

- Các điểm cực trị không gây hại khi chúng chiếm chưa tới nửa cửa sổ, nên nó xoá nhiễu muối tiêu mà cạnh thẳng vẫn sắc.
- Với ảnh đen trắng, nó là bỏ phiếu theo đa số: đường mảnh và góc bị mất.
- Nếu lấy số **nhỏ nhất** hoặc **lớn nhất** thì trên mask, đó là phép co hoặc phép giãn.

Không kernel cố định nào làm được việc này: lấy điểm ảnh nào còn tuỳ vào các giá trị.""",
}
