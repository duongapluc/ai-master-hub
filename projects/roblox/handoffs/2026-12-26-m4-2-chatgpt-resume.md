# Bàn giao — Khôi phục bộ nhớ và tiếp tục M4.2

- Ngày (giờ Việt Nam): 2026-12-26.
- Dự án: RobloxGame — Co-op Puzzle Party / The Four Switches.
- Phiên: ChatGPT hiện tại, dùng GitHub connector; không xác minh độc lập danh tính A/B. Không phải Codex trên Windows.
- Mục tiêu người dùng: đọc bộ nhớ mới nhất trong AI Master Hub, tiếp tục dự án đang thực hiện; sau đó đồng bộ tiến độ, quyết định, kết quả kiểm thử và việc tiếp theo theo AGENTS.md.
- Baseline Hub: main, commit [4850d601090504de9c9f1c230ed9097170a982d7](https://github.com/duongapluc/ai-master-hub/commit/4850d601090504de9c9f1c230ed9097170a982d7) trước khi đồng bộ. Handoff gameplay gốc: [2026-12-26-m4-2.md](2026-12-26-m4-2.md), bảo toàn nguyên văn.

## Trạng thái trước khi bắt đầu (báo cáo lịch sử, chưa xác minh máy)

- Milestone M4.2 Client Synchronization: PARTIALLY VERIFIED; M4.3 chưa bắt đầu.
- Repo game lịch sử `D:\Project PP\RobloxGame`, main HEAD `d179499` (M4.1). Bốn file sửa chưa commit, staging rỗng theo bàn giao:
  - `AGENTS.md`
  - `src/client/Controllers/PuzzleController.luau`
  - `src/server/Services/PuzzleRoomService.luau`
  - `src/server/Services/PuzzleSessionService.luau`
- Rojo 7.8.1, port 34873; Place1 ở Edit cuối báo cáo; phải xác minh lại.
- Giữ thiết kế server authoritative, 1–4 player, Solo ARM 25 giây, Co-op ARM 8 giây, reset 1,5 giây; không mở rộng phạm vi gameplay.

## Việc đã làm và bằng chứng quan sát được trong phiên ChatGPT

- Đọc thành công qua GitHub connector: README.md, AGENTS.md, MASTER_CONTEXT.md, PROJECT_STATUS.md, NEXT_TASKS.md, DECISIONS.md; README, AGENTS.md, GAME_DESIGN.md, MILESTONES.md, ENGINEERING.md và handoff M4.2 trong projects/roblox. Đọc lại bản hiện hành trước khi đồng bộ, gồm CHANGELOG.md và templates/HANDOFF.md.
- Kiểm tra chỉ dẫn: Superpowers/Caveman, bảo toàn AGENTS cục bộ, RAM/next-step resource cleanup, tối đa 2 client thật, mô phỏng Luau 3–4 player khi áp dụng, M4.2 gate và quyền Git/Studio.
- Kiểm tra danh sách skill/công cụ phiên hiện tại và thư mục làm việc Linux riêng: không tìm thấy Superpowers hoặc Caveman cơ bản trong các skill/công cụ khả dụng đã kiểm tra; không có Roblox Studio MCP, Rojo hay Luau trong môi trường đã kiểm tra; thư mục làm việc không có game repo. Connector liệt kê repo được truy cập của owner và chỉ trả về Hub. Không suy ra game repo không tồn tại ở nơi khác, hoặc skill không có trên Windows/tài khoản khác.
- Fallback: áp dụng các safeguard tương đương (scope, preflight, bảo toàn dữ liệu, phân biệt bằng chứng lịch sử/quan sát, kiểm chứng trước kết luận); không cài skill, không đổi cấu hình. Một agent chính, không spawn specialist; model/effort cụ thể không xác minh độc lập, không có independent code review mới.
- Hướng dẫn user mở Codex trên Windows tại `D:\Project PP\RobloxGame`, đọc Hub, đối chiếu AGENTS.md local và preflight. Không kết luận người dùng đã thực hiện bước này.
- Không sửa game source, AGENTS.md cục bộ, Studio, cấu hình, Git game, hoặc chạy playtest. Phiên này không mở/tạo client hoặc Studio; không đo được RAM Windows. Không giữ tiến trình test do agent tạo.

## Kiểm tra và kết quả

| Kiểm tra | Trạng thái | Loại bằng chứng |
| --- | --- | --- |
| Đọc Hub và chỉ dẫn dự án | PASS | Quan sát GitHub connector phiên hiện tại |
| Skill Superpowers/Caveman | Không tìm thấy trong phiên này | Kiểm tra danh sách khả dụng và đường dẫn skill cục bộ; chưa xác định trên Windows/tài khoản khác |
| Git game/source/GDD-TDD, Rojo sync, Place, MCP trên Windows | BLOCKED / chưa kiểm tra | Không có quyền truy cập workspace Windows hoặc Studio trong phiên này |
| Rojo build, diff --check, 12/12 regression Luau Edit | PASS theo báo cáo cũ | Handoff gốc; không chạy lại, không phải Play thật |
| Real 2-client | BLOCKED lịch sử (Sign in); NOT RUN phiên này | Chưa quan sát kết nối/thao tác hai client; còn gate bắt buộc |
| Real 4-client | DEFERRED / NOT RUN | Giới hạn phần cứng do user quyết định; không tính PASS |
| Deterministic 3–4 player cho M4.2 | Cần xác minh coverage | Không có bằng chứng đủ để chốt gate riêng; chưa chạy phiên này |
| Solo Play lượt M4.2 | NOT RUN | 12 ca Edit không thay thế Solo Play thật |
| HUD stale prompt tối đa 5 giây | Chưa xác minh / chưa sửa | Nhận xét advisor trong handoff gốc; vị trí dòng cũ cần tra lại |
| Clue riêng và snapshot outsider thật | Chưa xác minh | Logic Edit lịch sử đạt, chưa chứng minh luồng mạng live |

Kết luận: **M4.2 PARTIALLY VERIFIED theo bằng chứng lịch sử; thực thi tiếp hiện BLOCKED bởi thiếu môi trường game.** Không có kết quả gameplay mới, không có thay đổi HEAD game được xác minh. Không nâng milestone.

## Quyết định đã được xác nhận

- Giữ tất cả quyết định trong DECISIONS.md, đặc biệt 2 real clients, Luau deterministic 3–4 player, RAM/đóng tài nguyên, Superpowers/Caveman theo khả dụng, bảo toàn AGENTS.md, không tự commit/push/save/publish game.
- User yêu cầu đồng bộ toàn bộ tiến độ liên quan vào Hub. Quyền ghi lần này chỉ cho tài liệu Hub liên quan, không phải quyền sửa/commit/push repo game, hoặc chạy Studio. Không có quyết định gameplay mới.

## Bước tiếp theo cụ thể

1. Trên Codex Windows, mở đúng `D:\Project PP\RobloxGame`; kiểm chứng GitHub MCP đọc được Hub qua hành động thật. Kiểm tra skill thực sự khả dụng; đối chiếu AGENTS.md/override cục bộ với Hub, không ghi đè.
2. Đọc GDD/TDD và source liên quan; kiểm tra branch, HEAD, status, staged/unstaged diff, `git diff --check`, bảo toàn thay đổi dở và đối chiếu 4 file lịch sử. Xác nhận Rojo version/listener port 34873, đúng Place và sync thật, Studio MCP, RAM trước tác vụ nặng. Không khởi động tài nguyên trùng.
3. Nếu cửa sổ Studio yêu cầu Sign in, user đăng nhập trực tiếp qua UI chính thức; không đưa mật khẩu cho AI. Khi được phép chạy đúng một lượt Server & Clients với 2 clients.
4. Quan sát host/Create/Join/Ready/Start, teleport, session identity/revision, clue theo recipient, ARM của A và Activate của B, HUD cập nhật/hết hạn/reset/solved, outsider nếu có thể kiểm tra an toàn với 2 client. Kiểm tra stale HUD và chỉ sửa tối thiểu khi tái hiện + được phép; chạy lại hồi quy. Chạy Luau deterministic 3–4 player cho membership, host/ready, outsider/clue private và ordering khi áp dụng. Tách log thực tế, mô phỏng và Solo regression; ghi NOT RUN/BLOCKED khi thiếu bằng chứng.
5. Stop/End Session, xác minh về Edit và dọn tài nguyên do agent mở. Báo kết quả từng gate, diff, Git và giới hạn. Chỉ sau khi các gate cần thiết đạt và user duyệt mới chốt M4.2 rồi mở M4.3; không tự stage/commit/push/save/publish game.

## File/link thay đổi và nguồn cần đọc lại

- Bản đồng bộ tài liệu Hub: PROJECT_STATUS.md, NEXT_TASKS.md, DECISIONS.md, CHANGELOG.md, MASTER_CONTEXT.md, projects/roblox/README.md, projects/roblox/MILESTONES.md và handoff mới này. Không sửa AGENTS.md hoặc handoff cũ.
- Bản gốc: [handoff gameplay](2026-12-26-m4-2.md); [AGENTS Hub](../../../AGENTS.md), [AGENTS Roblox](../AGENTS.md), [README dự án](../README.md), [MILESTONES](../MILESTONES.md), [ENGINEERING](../ENGINEERING.md), [GAME_DESIGN](../GAME_DESIGN.md), [NEXT_TASKS](../../../NEXT_TASKS.md).
- GDD/TDD nguyên văn: `docs/The-Four-Switches-GDD-TDD-v1.0.md` (chỉ tồn tại theo báo cáo, cần đọc trên máy game).
