# Thiết lập kỹ thuật

## GitHub
- Repository: https://github.com/duongapluc/ai-master-hub
- Visibility: Private
- Nhánh: main
- ChatGPT: kết nối plugin GitHub, chọn đúng repo và cấp quyền phù hợp. Khả năng ghi phụ thuộc quyền và chính sách.

## Codex CLI + GitHub MCP
- Nền tảng người dùng: Windows/PowerShell.
- Endpoint chính thức: `https://api.githubcopilot.com/mcp/`
- Tên biến môi trường: `GITHUB_PAT_TOKEN` (chỉ tên, không lưu giá trị).
- Tài liệu: https://github.com/github/github-mcp-server/blob/main/docs/installation-guides/install-codex.md

Trong PowerShell, nhập token bằng đầu vào ẩn; không dán token vào câu lệnh có thể vào lịch sử:
```powershell
$env:GITHUB_PAT_TOKEN = [System.Net.NetworkCredential]::new("", (Read-Host "Enter GitHub Token" -AsSecureString)).Password
```

Cấu hình (chỉ chạy nếu chưa có server github):
```powershell
codex mcp add github --url https://api.githubcopilot.com/mcp/ --bearer-token-env-var GITHUB_PAT_TOKEN
codex mcp list
codex
```

Phiên PowerShell mới cần nhập lại biến nếu chưa có cách lưu trữ bí mật an toàn. Không commit token. Nếu dùng Codex Desktop/IDE, cần kiểm tra tiến trình đó nhận được biến môi trường và cấu hình phù hợp, không giả định giống phiên CLI.

## Kiểm tra
Trong Codex, yêu cầu đọc AGENTS.md và PROJECT_STATUS.md của repo trung tâm bằng GitHub MCP; báo nguồn và nội dung thực tế. Danh sách server enabled chỉ xác nhận cấu hình, không chứng minh kết nối đọc/ghi thành công.
