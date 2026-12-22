"""rank-filter, in short: what See why opens."""

TITLE = {"en": "Rank filter", "vi": "Bộ lọc thứ hạng"}
ALSO = ["median filter", "min filter", "max filter"]

TEXT = {
    "en": r"""A rank filter sorts the values in the window and takes one of them.

- **Median**: the middle one. Extreme pixels do no harm while they fill less than half of the window, so it removes salt-and-pepper noise and keeps straight edges sharp. On black and white it is a majority vote: thin lines and corners go.
- **Minimum and maximum**: on a mask, erosion and dilation.

No fixed kernel can do this: which pixel counts depends on the values.""",
    "vi": r"""Bộ lọc thứ hạng sắp xếp các giá trị trong cửa sổ rồi lấy một trong số đó.

- **Trung vị (median)**: số đứng giữa. Các điểm cực trị không gây hại khi chúng chiếm chưa tới nửa cửa sổ, nên nó xoá nhiễu muối tiêu mà cạnh thẳng vẫn sắc. Với ảnh đen trắng, nó là bỏ phiếu theo đa số: đường mảnh và góc bị mất.
- **Nhỏ nhất và lớn nhất**: trên mask, đó là phép co và phép giãn.

Không kernel cố định nào làm được việc này: lấy điểm ảnh nào còn tuỳ vào các giá trị.""",
}
