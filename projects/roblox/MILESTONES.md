# RobloxGame — Milestones và lịch sử Git

Import 2026-12-26. Bằng chứng là các báo cáo xuất từ hai PDF của người dùng, không phải kiểm thử mới. Không cộng các ca lịch sử thành tổng coverage toàn game.

## Nền tảng
Kết nối MCP Roblox.pdf, tr. 1–66; Kết nối MCP Roblox (2).pdf, tr. 1–23, 67.
- Experiment #1: Architect đọc repo và báo cáo; #2: QA/Reviewer song song chỉ đọc; #3: Developer tạo MathUtils.luau, QA và Reviewer kiểm tra tĩnh; #4: Rojo live sync được báo cáo PASS; #5: 10/10 Clamp/Lerp qua execute_luau trong Edit; #6: kiến trúc Server/Client/Shared được đánh giá, chưa sửa file. Không coi Edit runtime là multiplayer Playtest.

## Tiến độ gameplay (báo cáo lịch sử)
| Milestone | Trạng thái | Bằng chứng | Commit |
| --- | --- | --- | --- |
| Initial setup | Baseline | Rojo/Git project | 5b4ddfa |
| M0 Specification | Approved with conditions | GDD/TDD, 40 test ID, logic uniqueness và defensive design review; điều kiện cần runtime | 2eba5ba |
| M1 Core Puzzle Logic | PASS | 35/35 Luau Edit, 24 permutations; không phải toàn bộ 40 ca gốc | 10813bc |
| M2 Greybox Room | PASS | 20/20, Playtest 1 nhân vật, geometry và cleanup | 4703610 |
| M3 Solo Interaction | PASS phạm vi Solo | 25/25 + 31 hồi quy M1/M2, Playtest thật và cửa mở | 955cf74 |
| M3.5A Difficulty Level 2 | PASS | 18/18, 24 permutations; mỗi clue cần thiết | 7558800 |
| M3.5B Seeded Generation | PASS | 25/25; hai template/48 tổ hợp; validator & Playtest | b0efa58 |
| M3.5C Quality and Clue Shuffling | PASS | 25/25, exhaustive 1.152 tổ hợp và 10.000 stress valid/0 invalid, không lặp liên tiếp/không sai phục hồi seed | 2aa92a9 |
| M4.0 Lifecycle, Cleanup, Restart | PASS | LC01–LC30, 30/30, Start/Stop, rollback, 3 session liên tiếp trong cùng server | d3a2d7d |
| M4.1 Party & Session | PARTIALLY VERIFIED / đã commit | 28 PASS, 2 NOT RUN (SM20/SM21); Solo Play thật, Coop 2/4 chỉ Luau mô phỏng; người dùng nói ổn nhưng báo cáo thật chưa có bằng chứng gate đủ | d179499 |
| M4.2 Client Synchronization | PARTIALLY VERIFIED, chưa commit theo báo cáo cuối | Rojo build + 12/12 Edit logic, 2-client Play bị chặn đăng nhập; 4-client NOT RUN và sau đó user miễn gate vì máy yếu | HEAD vẫn d179499 |
| M4.3 Co-op Gameplay & Private Clues | Chưa bắt đầu | Chờ M4.2 và xác nhận phạm vi | — |
| M4.4 Disconnect & Respawn | Chưa bắt đầu | Kế hoạch | — |
| M4.5 Multiplayer Playtest | Chưa bắt đầu | Điều chỉnh kiểm thử thực tế 2 client theo user; không khẳng định hỗ trợ 4 đã test | — |
| M5 UI/UX | Chưa bắt đầu | Kế hoạch | — |
| M6 Integration | Chưa bắt đầu | Kế hoạch | — |
| M7 Art Direction | Chưa bắt đầu | Kế hoạch | — |
| M8 Lobby & Progression | Chưa bắt đầu | Kế hoạch | — |

Báo cáo M1–M3.5C cộng 148/148 trong phạm vi các nhóm test đó (tr. 259); không suy ra full-game coverage. M4.1 đã commit không đồng nghĩa đã xác minh multiplayer.

## Nguồn tra cứu
- PDF (2), tr. 24–83: định hướng, M0 và điều kiện.
- tr. 85–109: M1; 110–139 M2; 141–176 M3.
- tr. 178–202: M3.5A; 203–232 M3.5B; 233–261 M3.5C.
- tr. 262–288: M4.0; 290–298 M4.1 và log Git xác nhận các commit.
- tr. 299–309: AGENTS mới, M4.2, gate bị chặn, quyết định chỉ 2 client.
- Bàn giao gameplay gốc: [handoffs/2026-12-26-m4-2.md](handoffs/2026-12-26-m4-2.md).
- Bàn giao hiện tại: [khôi phục M4.2 ngày 2026-12-26](handoffs/2026-12-26-m4-2-chatgpt-resume.md). Phiên ChatGPT chỉ kiểm chứng việc đọc Hub và khả dụng công cụ; không tiếp cận source/Studio Windows hay chạy thêm test. M4.2 giữ PARTIALLY VERIFIED; real 2-client BLOCKED lịch sử, real 4-client DEFERRED, M4.3 chưa bắt đầu. Không thêm số ca PASS.

## Cập nhật M4.2 trên Codex Windows · 2026-12-26

- M4.2 **PARTIALLY VERIFIED** trên `main d179499` và working tree chưa commit. Rojo 7.8.1, ba module gameplay đã đối chiếu trong Studio. Luau deterministic 9/9 từ lượt Codex trước, Solo vào Active trên bản test.
- Hai client thật đã kết nối. Gameplay **BLOCKED** ở 94,1% RAM, test thật 4-client **DEFERRED**. M4.3 chưa bắt đầu.
- [Bàn giao Codex Windows](handoffs/2026-12-26-m4-2-codex-windows.md) ghi riêng bằng chứng spawn, HUD, review và cleanup. Các kết quả lịch sử ở trên giữ nguyên phạm vi đã ghi.
