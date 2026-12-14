
"""Phần 2 (AI-1): tính tiền sạc bằng đệ quy."""

BANG_GIA = [
    (10, 3500),
    (20, 4000),
    (None, 4500)
]


def tien_sac(kwh, bang_gia=BANG_GIA):
    if (
        not isinstance(kwh, int)
        or isinstance(kwh, bool)
        or kwh < 0
    ):
        raise ValueError("Số kWh phải là số nguyên không âm")

    if kwh == 0:
        return 0

    if not bang_gia:
        raise ValueError("Bảng giá không hợp lệ")

    gioi_han, don_gia = bang_gia[0]

    if gioi_han is None:
        return kwh * don_gia

    if kwh <= gioi_han:
        return kwh * don_gia

    tien_bac = gioi_han * don_gia
    kwh_con_lai = kwh - gioi_han

    return tien_bac + tien_sac(
        kwh_con_lai,
        bang_gia[1:]
    )


def dinh_dang_tien(so_tien):
    return f"{so_tien:,}".replace(",", ".") + "đ"
