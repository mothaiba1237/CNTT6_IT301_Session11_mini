from collections import deque
from ctdl import LinkedQueue

NGUONG_UU_TIEN = 20
TOI_DA_UU_TIEN_LIEN_TIEP = 3
SO_XE_GAN_DAY = 5


def chuan_hoa_bien_so(text):
    """Kiểm tra và chuẩn hóa biển số xe."""
    if not isinstance(text, str):
        raise ValueError("Biển số không hợp lệ")

    bien_so = text.strip().upper()

    hop_le = (
        len(bien_so) == 10
        and bien_so[:2].isdigit()
        and bien_so[2].isalpha()
        and bien_so[2].isascii()
        and bien_so[3] == "-"
        and bien_so[4:7].isdigit()
        and bien_so[7] == "."
        and bien_so[8:].isdigit()
    )

    if not hop_le:
        raise ValueError("Biển số không hợp lệ")

    return bien_so


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self._lien_tiep = 0
        self.gan_day = deque(maxlen=SO_XE_GAN_DAY)

    def xe_den(self, bien_so_text, pin_text):
        bien_so = chuan_hoa_bien_so(bien_so_text)

        # Kiểm tra phần trăm pin.
        try:
            pin_text = str(pin_text).strip()

            if not pin_text or not pin_text.lstrip("+-").isdigit():
                raise ValueError

            pin = int(pin_text)

        except (ValueError, TypeError):
            raise ValueError(
                "Pin phải là số nguyên từ 0 đến 100"
            )

        if pin < 0 or pin > 100:
            raise ValueError(
                "Pin phải là số nguyên từ 0 đến 100"
            )

        # Không cho phép một xe xuất hiện ở cả hai hàng.
        if (
            bien_so in self.hang_uu_tien.to_list()
            or bien_so in self.hang_thuong.to_list()
        ):
            raise ValueError("Xe đã có trong hàng chờ")

        # Pin dưới 20% được vào hàng ưu tiên.
        if pin < NGUONG_UU_TIEN:
            self.hang_uu_tien.enqueue(bien_so)
            return ("uu_tien", bien_so)

        self.hang_thuong.enqueue(bien_so)
        return ("thuong", bien_so)

    def goi_xe(self):
        # Nếu đã gọi 3 xe ưu tiên liên tiếp thì nhường một lượt
        # cho xe ở hàng thường nếu hàng thường còn xe.
        if (
            not self.hang_thuong.is_empty()
            and (
                self.hang_uu_tien.is_empty()
                or self._lien_tiep >= TOI_DA_UU_TIEN_LIEN_TIEP
            )
        ):
            bien_so = self.hang_thuong.dequeue()
            self._lien_tiep = 0

        elif not self.hang_uu_tien.is_empty():
            bien_so = self.hang_uu_tien.dequeue()
            self._lien_tiep += 1

        elif not self.hang_thuong.is_empty():
            bien_so = self.hang_thuong.dequeue()
            self._lien_tiep = 0

        else:
            return None

        # Lưu 5 xe vừa gọi gần nhất.
        self.gan_day.append(bien_so)

        return bien_so

    def roi_hang(self, bien_so_text):
        bien_so = chuan_hoa_bien_so(bien_so_text)

        if self.hang_uu_tien.roi_hang(bien_so):
            return True

        return self.hang_thuong.roi_hang(bien_so)

    def so_xe_cho(self):
        return (
            self.hang_uu_tien.size(),
            self.hang_thuong.size()
        )