BANG_GIA = [
    (10, 3500),
    (20, 4000),
    (None, 4500)
]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tính tiền sạc bằng đệ quy."""

    if isinstance(kwh, bool) or not isinstance(kwh, int) or kwh < 0:
        raise ValueError("Số kWh phải là số nguyên không âm")

    if not bang_gia or bang_gia[-1][0] is not None:
        raise ValueError("Bảng giá không hợp lệ")

    def tinh_tien(con_lai, vi_tri):
        if con_lai == 0:
            return 0

        gioi_han, don_gia = bang_gia[vi_tri]

        # Bậc cuối cùng không giới hạn số kWh.
        if gioi_han is None:
            return con_lai * don_gia

        if gioi_han <= 0:
            raise ValueError("Bảng giá không hợp lệ")

        # Tính số kWh sử dụng trong bậc hiện tại.
        so_kwh = min(con_lai, gioi_han)

        tien = so_kwh * don_gia

        # Chuyển sang bậc tiếp theo.
        return tien + tinh_tien(
            con_lai - so_kwh,
            vi_tri + 1
        )

    return tinh_tien(kwh, 0)


def dinh_dang_tien(so_tien):
    return f"{so_tien:,}".replace(",", ".") + "đ"