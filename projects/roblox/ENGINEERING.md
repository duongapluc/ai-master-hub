# PHASE SHIFT — Engineering
Ngày 2026-12-26. Tài liệu này là định hướng kỹ thuật, không phải xác minh máy hiện tại hoặc kiến trúc đã triển khai.
## Môi trường
- Windows 11 / PowerShell, dự án game tại `D:\Project PP\RobloxGame`; Git main, Rojo 7.8.1 (port 34873 nếu dùng), Roblox Studio, Luau. Xác minh phiên bản, HEAD, trạng thái, mapping, place và quyền thực tế trước thao tác.
- Mapping đã báo cáo: src/server → ServerScriptService.Server; src/client → StarterPlayer.StarterPlayerScripts.Client; src/shared → ReplicatedStorage.Shared. Kiểm tra source thật, bảo toàn config và mọi thay đổi chưa commit; không tự di chuyển hoặc xóa.
- Hub GitHub riêng, không phải repo mã nguồn. Không có quyền suy ra trạng thái Windows từ cloud; không tự cài plugin/skill hay mở nhiều ứng dụng.
## Kiến trúc mục tiêu
- Server-owned party/session/checkpoint, role, map, health/hazard, progress, buff/debuff và reward; client presentation/input. Shared chỉ chứa định nghĩa an toàn.
- Giao thoa 2+2 cần thiết kế nhiều nhóm/phiên và quyền sở hữu chuyển trạng thái, rollback, rời nhóm, đồng bộ revision và bảo toàn tiến trình. Không giả định code hiện có phù hợp; khảo sát chỉ đọc trước mỗi thay đổi.
- Avatar editor có profile được lưu an toàn, xác nhận trước, cosmetic không ảnh hưởng khả năng. Mua hàng và DataStore sản xuất chưa được triển khai hoặc cho phép; thiết kế/kiểm tra riêng khi đến phạm vi.
- ECR là presentation layer độc lập; ưu tiên input và gameplay, không hạ sức mạnh hoặc làm thay đổi trạng thái hazard; event-driven, giới hạn effect, lifecycle cleanup, có lựa chọn giảm hiệu ứng. Không broadcast mỗi frame.
- Tái sử dụng module và kỹ thuật hiện có chỉ sau audit, không giữ workflow/gameplay cũ làm đích. Kiểm tra asset/license, tạo art nguyên bản.
## Workflow
Đọc [AGENTS.md](AGENTS.md), baseline gameplay và character design; thiết kế GDD/TDD, scope và test trước code. Tôn trọng Superpowers/Caveman nếu thực sự khả dụng; thiếu thì báo và áp dụng safeguards tương đương. Không tự cài. Chỉ 2 client thực, Luau deterministic 3–4 player cho logic, 4 client thực DEFERRED. Tối ưu tài nguyên, đóng tài nguyên do agent mở sau khi không cần; không kiểm tra RAM khả dụng đến khi user yêu cầu lại.
