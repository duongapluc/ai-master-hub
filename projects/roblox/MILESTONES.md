# PHASE SHIFT — Lộ trình phát triển (đề xuất)
Ngày 2026-12-26. Mọi milestone dưới đây là mới, không kế thừa test PASS hoặc phần trăm từ dự án cũ. Chỉ chuyển pha khi có phê duyệt và bằng chứng tương ứng.
| Giai đoạn | Nội dung | Gate |
| --- | --- | --- |
| D0 | Gameplay baseline 6 map, 3 giao thoa, 27 thử thách | User đã yêu cầu lưu thiết kế |
| D1 | Hybrid avatar, palette, avatar editor, ECR, pet design, map/lobby art direction | Hybrid, đổi đồ đã sở hữu miễn phí và ECR 0,5–0,7 giây đã duyệt; pet được yêu cầu, details còn thảo luận |
| D2 | GDD/TDD, an toàn trải nghiệm, kế hoạch thử thách Lavaheart | User duyệt spec, prototype trước khi triển khai rộng |
| P1 | Greybox 2 người: một thử thách Lavaheart, Phase/Anchor, checkpoint, một phản ứng môi trường | Test phối hợp, điều khiển, UX, vui/hiểu; kiểm tra 2 client thực |
| P2 | Vertical slice Lavaheart 3 thử thách, tối thiểu 2 debuff/3 buff | Test gameplay, vòng đời, UX, điều khiển, PC/mobile khi có điều kiện |
| P3 | Prototype giao thoa 4 người Emberroot | Kiểm thử 2 client thật + deterministic 3/4 người, 4 client thực DEFERRED |
| P4 | Mở rộng map, thử thách, lobby, avatar, pet cosmetic và tiến trình | Mở rộng theo phản hồi; kiểm thử từng feature |
| P5 | Tối ưu và beta | Gate chất lượng/bảo mật/hiệu năng theo phạm vi, không tự publish |
Không chạy 4 client thật. Không yêu cầu kiểm tra RAM khả dụng cho đến khi user yêu cầu lại. Giá Robux và triển khai mua hàng, DataStore, phát hành đều cần phạm vi phê duyệt riêng.
