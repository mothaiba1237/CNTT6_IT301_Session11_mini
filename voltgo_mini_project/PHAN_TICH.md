
# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Võ Thanh Nguyên
- **Lớp:** Điền lớp của bạn
- **Link repository:** Điền link GitHub sau khi tạo repository
- **Máy đo:** Điền CPU, hệ điều hành và phiên bản Python

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | LinkedQueue | enqueue O(1), dequeue O(1), roi_hang O(n) | Phù hợp FIFO, thêm cuối và lấy đầu nhanh | List vì pop(0) có O(n) |
| Gọi xe ưu tiên/thường (FR-06) | Hai LinkedQueue | goi_xe O(1) | Tách hai loại xe, xử lý ưu tiên | Một danh sách chung khó quản lý hai hàng |
| Xe rời hàng (FR-07) | LinkedQueue | O(n) | Tìm và xóa node trực tiếp | List vì phải dịch chuyển phần tử |
| Lịch sạc (FR-03) | List và hai LinkedStack | Đặt O(n), hủy O(n), hoàn tác O(n) | List giữ thứ tự, Stack lưu lịch sử | Queue không phù hợp với Undo/Redo |
| Danh sách 5 xe vừa gọi | deque | append O(1) | Giới hạn tự động 5 phần tử gần nhất | List cần tự xóa phần tử cũ |
| Tính tiền theo bậc (FR-08) | Đệ quy | O(b), b là số bậc giá | Xử lý lần lượt từng bậc | Vòng lặp không đáp ứng yêu cầu |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Thêm node bằng tail |
| LinkedQueue.dequeue | O(1) | Lấy node bằng head |
| LinkedQueue.roi_hang | O(n) | Có thể phải duyệt toàn bộ hàng |
| LichSac.huy_lich | O(n) | Tìm biển số và xóa trong list |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Chèn lại biển số vào vị trí cũ trong list |
| TramSac.xe_den | O(n) | Kiểm tra xe đã tồn tại trong hai hàng |
| TramSac.goi_xe | O(1) | Lấy xe từ đầu hàng đợi |

## 3. Số đo hiệu năng

Dán bảng kết quả thực tế từ chức năng 10 tại đây.

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
```

### Nhận xét

Khi số lượng phần tử tăng gấp đôi, thời gian của list.pop(0) thường tăng nhanh do phải dịch chuyển các phần tử còn lại. LinkedQueue lấy phần tử đầu bằng cách thay đổi con trỏ head nên mỗi lần dequeue có độ phức tạp O(1). deque cũng hỗ trợ lấy phần tử đầu với O(1). Vì vậy, LinkedQueue và deque phù hợp hơn list.pop(0) khi quản lý hàng chờ có số lượng xe lớn.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt qua các phiên và cộng tổng kWh |
| ai_bo_phien_xong | Sai | O(n²) trong trường hợp xấu nhất | Xóa phần tử trực tiếp khi đang duyệt list, có thể bỏ sót phần tử liên tiếp và làm thay đổi dữ liệu gốc |
| ai_dem_luot | Đúng kết quả | O(n²) trong trường hợp xấu nhất | Đếm số lượt từng biển số, giữ thứ tự xuất hiện đầu tiên |

### Bản sửa ai_bo_phien_xong

Hàm bo_phien_xong tạo danh sách mới, chỉ giữ những phiên có trạng thái khác "xong".

- Không thay đổi danh sách đầu vào.
- Giữ nguyên thứ tự các phiên.
- Độ phức tạp thời gian O(n).
- Sử dụng một danh sách kết quả để lọc dữ liệu.
