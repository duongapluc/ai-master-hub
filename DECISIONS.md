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

## 2026-12-26 — MASTER PROJECT và gate Roblox
- User xác nhận tạo MASTER PROJECT và thêm chỉ dẫn ở cả hai tài khoản ChatGPT.
- Trong Kết nối MCP Roblox (2).pdf, tr. 309, user yêu cầu chỉ 2 client vì máy không chịu được 4. Giữ thiết kế Co-op linh hoạt, không tự hạ giới hạn gameplay; miễn test 4 client thực tế, ghi NOT RUN/waived, không tuyên bố PASS.
- M4.2 vẫn cần gate 2 client thật; M4.3 chưa bắt đầu. Nguồn: báo cáo tr. 307–309.
