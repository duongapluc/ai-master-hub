# Bối cảnh tổng thể

Cập nhật: 2026-12-26

## Mục tiêu
- Dùng một kho GitHub riêng tư làm bộ nhớ chung giữa hai tài khoản ChatGPT và Codex.
- Khi đổi tài khoản, AI đọc phiên bản mới nhất và tiếp tục đúng kế hoạch, quyết định và bước dang dở.
- Dữ liệu có lịch sử phiên bản, dễ xác minh và khôi phục.

## Cấu trúc
- Kho bộ nhớ: `duongapluc/ai-master-hub`, nhánh mặc định `main`.
- Tài khoản AI A: tài khoản ChatGPT cũ.
- Tài khoản AI B: tài khoản ChatGPT hiện tại.
- Codex: công cụ làm việc với mã nguồn, có thể sử dụng GitHub MCP.
- Dự án khởi đầu: phát triển game Roblox với Roblox Studio, Codex và MCP. Xem `projects/roblox/README.md`.

## Điều đã biết và giới hạn
- GitHub connector của tài khoản hiện tại đã đọc được repo riêng tư và file thử nghiệm.
- Người dùng báo cáo đã kết nối GitHub MCP trên Codex.
- Cần kiểm tra độc lập luồng đọc và ghi của tài khoản cũ và xác minh MCP chạy thật trong Codex.
- Chưa nhập toàn bộ kế hoạch, tài liệu, lịch sử từ tài khoản cũ. Không suy đoán dữ liệu thiếu.
- GitHub không tự sao chép Memory cá nhân, lịch sử chat hay credit. Chỉ dữ liệu đã được lưu hoặc tham chiếu có quyền truy cập mới được dùng chung.
