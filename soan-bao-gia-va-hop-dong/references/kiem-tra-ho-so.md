# Kiểm tra báo giá và hợp đồng

## Tính và đối chiếu giá

- Ghi tỷ lệ theo đúng đơn vị, ví dụ 10 nghĩa là 10% với script, còn Excel lưu tỷ lệ dạng 0,10. Mức thuế nhập vào là thông tin giao dịch cần xác nhận khi phát hành.
- Thành tiền trước thuế = số lượng × đơn giá, sau điều chỉnh từng dòng. Cộng tiền thuế theo dòng với quy tắc làm tròn đúng cho bảng đang dùng. Hiển thị riêng tiền trước thuế, thuế và tổng thanh toán. Dùng đồng Việt Nam nếu giao dịch quy định VND.
- Chạy `python scripts/kiem_tra_bao_gia.py du-lieu.json` từ thư mục Skill khi cần đối chiếu độc lập. Ví dụ tệp đầu vào dùng dữ liệu giả:

```json
{
  "items": [
    {"id": "HM-01", "quantity": 2, "unit_price": 750000, "net_amount": 1400000, "vat_percent": 10},
    {"id": "HM-02", "quantity": 1, "unit_price": 500000, "vat_percent": 10}
  ],
  "declared": {"subtotal": 1900000, "vat": 190000, "total": 2090000}
}
```

`net_amount` là thành tiền do người dùng cho. `adjustment` là số giảm dương hoặc số tăng âm nếu đã xác nhận. Có thể dùng riêng một trường hoặc nhập cả hai để kiểm tra chéo. `declared` là các tổng cần so sánh. Script trả mã 1 nếu số liệu không khớp. Nếu mẫu tính thuế theo cách khác, đối chiếu theo quy tắc của mẫu và yêu cầu áp dụng.

## Kiểm tra nội dung hợp đồng

- Ghi Bên A và Bên B theo nguồn đã xác nhận. Tách mã hồ sơ tham chiếu với số hợp đồng chính thức. Ghi tên pháp lý đúng dữ liệu đăng ký khi có xác nhận.
- Đối chiếu phạm vi, đầu ra, hạng mục, kế hoạch, điều kiện khởi động, lịch thanh toán, tiêu chí nghiệm thu, quy trình duyệt phát sinh và nghĩa vụ khi kết thúc. Phụ lục và biên bản dùng cùng mã hạng mục để truy ngược hợp đồng.
- Mức phạt, thời hạn, tỷ lệ thanh toán, căn cứ pháp lý và thông tin đấu thầu ở giao dịch cũ cần xác nhận trước khi đem sang giao dịch mới. Đánh dấu chờ xác nhận khi tài liệu đang ở bước dự thảo.

## Kiểm tra tệp giao

Mở workbook trong Excel hoặc công cụ tính tương đương và đối chiếu công thức với giá đã xác nhận. Rà soát vùng in, dòng và cột ẩn, giá trị hiển thị và liên kết ngoài. Với Word, kết xuất bản xem trước và xem từng trang để bảo đảm tiêu đề, bảng, chữ ký và số trang đọc được. Kiểm tra không sót thông tin bên cũ trong cả nội dung và metadata. Chỉ lưu bản xem trước khi người dùng yêu cầu.
