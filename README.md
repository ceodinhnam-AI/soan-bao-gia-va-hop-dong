# Soạn báo giá và hợp đồng

Skill cho Codex để soạn báo giá, hợp đồng và hồ sơ dịch vụ dựa trên tài liệu người dùng cung cấp. Gói gồm [hướng dẫn Skill](soan-bao-gia-va-hop-dong/SKILL.md), [quy trình Second Brain](soan-bao-gia-va-hop-dong/references/second-brain.md), [danh mục biểu mẫu](soan-bao-gia-va-hop-dong/references/bieu-mau.md) và công cụ đối chiếu tiền trước thuế, thuế và tổng thanh toán.

## Tải Skill

- [Tải ZIP v1.0.0 trực tiếp](https://github.com/ceodinhnam-AI/soan-bao-gia-va-hop-dong/releases/download/v1.0.0/soan-bao-gia-va-hop-dong-v1.0.0.zip)
- [Mở tệp ZIP trên tab Code](./soan-bao-gia-va-hop-dong-v1.0.0.zip)
- [Bản phát hành và Git bundle](https://github.com/ceodinhnam-AI/soan-bao-gia-va-hop-dong/releases/tag/v1.0.0)

## Sử dụng

Mở Codex và gọi `$soan-bao-gia-va-hop-dong`, rồi cung cấp thông tin Bên B, hạng mục, giá và đường dẫn tệp mẫu. Skill dùng chính tài liệu được chỉ định khi soạn. Bộ mẫu dự phòng gồm năm loại hồ sơ và hai bố cục thay thế từ mẫu gốc đã thay dữ liệu giao dịch bằng trường điền.

## Cài đặt từ repo

Clone repo và sao chép thư mục `soan-bao-gia-va-hop-dong` vào `$CODEX_HOME/skills` hoặc `~/.codex/skills`. Giữ `SKILL.md`, `agents`, `assets`, `references` và `scripts` cùng thư mục. Với bộ cài Skill Installer, chọn thư mục `soan-bao-gia-va-hop-dong` trong repo.

Trong một phiên Codex mới, kiểm tra Skill hiển thị với tên **soạn báo giá và hợp đồng**. Tự động nhận diện được bật. Để lưu vào Notion và Drive, phiên Codex cần có quyền truy cập đúng hồ sơ và thư mục đích.

## Kiểm tra tiền

Dùng Python 3 để chạy `python soan-bao-gia-va-hop-dong/scripts/kiem_tra_bao_gia.py du-lieu.json`. Xem [định dạng dữ liệu](./soan-bao-gia-va-hop-dong/references/kiem-tra-ho-so.md).
