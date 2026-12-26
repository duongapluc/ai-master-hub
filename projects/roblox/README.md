# RobloxGame — Co-op Puzzle Party / The Four Switches

Cập nhật: 2026-12-26. Bản nhập bối cảnh từ hai PDF người dùng cung cấp (66 + 309 trang, phần văn bản). Không phải trạng thái máy đã xác minh hiện tại.

## Định hướng hiện hành — PHASE SHIFT
- [PHASE_SHIFT_GAMEPLAY_V1.md](PHASE_SHIFT_GAMEPLAY_V1.md): baseline gameplay mà user yêu cầu lưu ngày 2026-12-26. 6 map chính, 3 khu vực giao thoa, 27 thử thách; Phase/Anchor, World Convergence, Phase Fracture 30–60s, Rift Secrets. Đang thảo luận ngoại hình, chưa chốt art hoặc triển khai. Four Switches là nền tảng lịch sử tạm dừng tại M4.2 PARTIALLY VERIFIED; không xóa source, không tự mở M4.3. Các tài liệu dưới đây giữ lại bối cảnh cũ.

## Tài liệu cần đọc
0. [AGENTS.md hiện hành](AGENTS.md) — toàn bộ engineering contract gốc cùng chỉ dẫn Superpowers/Caveman; đọc trước khi phân vai/triển khai. [Bản nguyên văn đã kiểm chứng](https://github.com/duongapluc/ai-master-hub/blob/c2bea15778b4dd91694b1e051e9d0a59f068a318/projects/roblox/AGENTS.md).
1. [Bàn giao mới nhất: khôi phục M4.2](handoffs/2026-12-26-m4-2-chatgpt-resume.md) — bắt đầu tại đây; [bàn giao gameplay gốc](handoffs/2026-12-26-m4-2.md) giữ nguyên.
2. [Game design](GAME_DESIGN.md) — thiết kế, luật gameplay và quyết định.
3. [Milestones](MILESTONES.md) — tiến độ, kiểm thử, Git checkpoints.
4. [Engineering](ENGINEERING.md) — kiến trúc, môi trường, workflow và AGENTS.

## Trạng thái gần nhất đã báo cáo
Game repo `D:\Project PP\RobloxGame`, main, HEAD d179499. M4.2 PARTIALLY VERIFIED (12/12 logic trong Edit; 2 client thực tế bị chặn màn hình đăng nhập). Người dùng chốt chỉ chạy 2 client, không chạy 4 vì giới hạn máy. Chưa commit M4.2, M4.3 chưa bắt đầu. Bảo toàn bốn file đang sửa được ghi trong handoff.
 
Phiên ChatGPT ngày 2026-12-26 đã xác minh việc đọc bộ nhớ Hub và kiểm tra khả năng công cụ; không truy cập được game repo hay Studio trên Windows. Không có kiểm thử gameplay mới. M4.2 vẫn PARTIALLY VERIFIED theo lịch sử; bước tiếp theo là preflight trên Codex Windows và gate 2 client, không chạy 4 client thật.

## Nguồn và giới hạn
- Kết nối MCP Roblox.pdf — 66 trang, quá trình thiết lập, hệ thống agent và thử nghiệm #1–#4.
- Kết nối MCP Roblox (2).pdf — 309 trang, kiến trúc, milestone M0–M4.2, cập nhật Adaptive AI Orchestration và yêu cầu cuối cùng về 2 client.
- Hai PDF đã được đọc theo phần văn bản và tổng hợp, không sao chép toàn bộ cuộc chat hoặc các ảnh nhúng. Không nhập file game, token, cấu hình xác thực hoặc GDD/TDD nguyên văn khi chưa có đúng nguồn.
- Đã lưu nguyên vẹn [bản AGENTS.md người dùng tải lên từ máy](https://github.com/duongapluc/ai-master-hub/blob/c2bea15778b4dd91694b1e051e9d0a59f068a318/projects/roblox/AGENTS.md) (31.742 byte, 235 dòng); nội dung GitHub được đọc lại đúng với nguồn. File hiện hành bảo toàn toàn bộ bản gốc, chứa quản lý RAM tại §1.5 và chính sách multiplayer tại §4.2, thêm chỉ dẫn skill được duyệt.
- Tài liệu game gốc được báo cáo ở `docs/The-Four-Switches-GDD-TDD-v1.0.md` và `AGENTS.md` trong game repo. Đọc bản thực tế khi có quyền; đối chiếu phiên bản cục bộ mới hơn với bản AGENTS.md trên hub, không ghi đè tự động. Chưa biết Git remote của game repo. Không thay đổi code game chỉ dựa trên bản ghi này.
