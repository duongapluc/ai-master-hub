# Các quyết định

## 2026-12-26 — Chọn kiến trúc chung
- Người dùng chọn GitHub + MCP để chia sẻ bối cảnh giữa hai tài khoản ChatGPT.
- Kho trung tâm: `duongapluc/ai-master-hub`, chế độ Private.
- Cùng truy cập một repo thay vì tạo hai repo.
- Dùng GitHub connector cho ChatGPT và GitHub MCP cho Codex.

## 2026-12-26 — Phạm vi token
- Người dùng đã cấu hình fine-grained token cho đúng kho hub, Contents: Read and write, Metadata: Read-only.
- Thời hạn hiển thị trong cấu hình: 90 ngày.
- Không lưu giá trị token vào repo.

## Quy ước nền tảng (được đề xuất khi khởi tạo; có thể điều chỉnh)
- Bối cảnh ngắn gọn ở hub, nội dung chi tiết theo thư mục dự án; không nhập dữ liệu chưa xác minh.
- Lưu thay đổi quan trọng kèm nguồn và trạng thái kiểm chứng.
- Dùng lịch sử commit thay vì ghi đè hoặc xóa lịch sử bàn giao.
