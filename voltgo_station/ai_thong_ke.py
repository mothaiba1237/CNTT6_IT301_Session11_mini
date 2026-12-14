
"""Phần 2 (AI-2): phân tích dữ liệu cuối ngày."""


def ai_tong_kwh(ds_phien):
    tong = 0

    for phien in ds_phien:
        tong += phien["kwh"]

    return tong


def ai_bo_phien_xong(ds_phien):
    for phien in ds_phien:
        if phien["trang_thai"] == "xong":
            ds_phien.remove(phien)

    return ds_phien


def ai_dem_luot(ds_bien_so):
    ket_qua = []

    for bs in ds_bien_so:
        if bs not in [cap[0] for cap in ket_qua]:
            ket_qua.append((
                bs,
                ds_bien_so.count(bs)
            ))

    return ket_qua


def bo_phien_xong(ds_phien):
    """Trả danh sách mới các phiên chưa xong, giữ thứ tự, O(n)."""

    ket_qua = []

    for phien in ds_phien:
        if phien["trang_thai"] != "xong":
            ket_qua.append(phien)

    return ket_qua
