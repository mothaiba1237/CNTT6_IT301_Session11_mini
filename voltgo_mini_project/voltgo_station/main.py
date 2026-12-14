
"""Phần 2 (AI-1): giao diện menu VoltGo Station."""

from ss11.voltgo_mini_project.voltgo_station.tram_sac import TramSac, chuan_hoa_bien_so
from ss11.voltgo_mini_project.voltgo_station.lich_sac import LichSac
from ss11.voltgo_mini_project.voltgo_station.tien_sac import tien_sac, dinh_dang_tien
from ss11.voltgo_mini_project.voltgo_station.do_hieu_nang import do_goi_het


MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    return ", ".join(ds) if ds else "trống"


def main():
    tram = TramSac()
    lich = LichSac()

    print(MENU)

    while True:
        print("Chọn chức năng (0-10): ", end="")

        try:
            lua_chon = input().strip()

            if not lua_chon.isdigit():
                print(
                    "Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10."
                )
                print()
                continue

            lua_chon = int(lua_chon)

            if lua_chon == 0:
                print("Tạm biệt!")
                break

            elif lua_chon == 1:
                bien_so = input("Biển số: ")
                pin = input("Phần trăm pin: ")

                loai, bs = tram.xe_den(bien_so, pin)

                if loai == "uu_tien":
                    print(f"Đã xếp {bs} vào hàng ưu tiên.")
                else:
                    print(f"Đã xếp {bs} vào hàng thường.")

            elif lua_chon == 2:
                xe = tram.goi_xe()

                if xe is None:
                    print("Không có xe đang chờ.")
                else:
                    print(f"Mời xe {xe} vào trụ sạc.")

            elif lua_chon == 3:
                bien_so = input("Biển số: ")

                if tram.roi_hang(bien_so):
                    bs = chuan_hoa_bien_so(bien_so)
                    print(f"Xe {bs} đã rời hàng chờ.")
                else:
                    print(
                        "Lỗi: Không tìm thấy xe trong hàng chờ"
                    )

            elif lua_chon == 4:
                uu_tien = tram.hang_uu_tien.to_list()
                thuong = tram.hang_thuong.to_list()
                gan_day = list(tram.gan_day)

                print(
                    f"Ưu tiên ({len(uu_tien)}): {noi(uu_tien)}"
                )
                print(
                    f"Thường ({len(thuong)}): {noi(thuong)}"
                )
                print(f"Vừa gọi: {noi(gan_day)}")

            elif lua_chon == 5:
                bien_so = chuan_hoa_bien_so(
                    input("Biển số: ")
                )

                lich.dat_lich(bien_so)

                print(f"Đã đặt lịch cho {bien_so}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif lua_chon == 6:
                bien_so = chuan_hoa_bien_so(
                    input("Biển số: ")
                )

                if lich.huy_lich(bien_so):
                    print(f"Đã huỷ lịch của {bien_so}.")
                else:
                    print("Lỗi: Không có lịch của xe này")

                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif lua_chon == 7:
                bien_so = lich.hoan_tac()

                if bien_so is None:
                    print("Không có thao tác để hoàn tác.")
                else:
                    print(
                        f"Đã hoàn tác thao tác của {bien_so}."
                    )

                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif lua_chon == 8:
                bien_so = lich.lam_lai()

                if bien_so is None:
                    print("Không có thao tác để làm lại.")
                else:
                    print(
                        f"Đã làm lại thao tác của {bien_so}."
                    )

                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif lua_chon == 9:
                kwh_text = input("Số kWh: ")

                try:
                    if not kwh_text.isdigit():
                        raise ValueError

                    kwh = int(kwh_text)

                    if not 1 <= kwh <= 200:
                        raise ValueError

                    tien = tien_sac(kwh)

                    print(
                        f"Tiền sạc {kwh} kWh: "
                        f"{dinh_dang_tien(tien)}"
                    )

                except ValueError:
                    print(
                        "Lỗi: Số kWh phải là số nguyên từ 1 đến 200"
                    )

            elif lua_chon == 10:
                bang = do_goi_het([20000, 40000, 80000])

                print(
                    "n | list.pop(0) (ms) | "
                    "LinkedQueue (ms) | deque (ms)"
                )

                for dong in bang:
                    print(
                        f"{dong[0]} | {dong[1]} | "
                        f"{dong[2]} | {dong[3]}"
                    )

            else:
                print(
                    "Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10."
                )

        except ValueError as e:
            print(f"Lỗi: {e}")

        except EOFError:
            break

        print()


if __name__ == "__main__":
    main()
