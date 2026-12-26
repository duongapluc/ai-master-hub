# PHASE SHIFT — Lavaheart Cavern: thiết kế chi tiết V1.0 (draft)
Ngày: 2026-12-26. Phương án B (Semi-open) đã tạm được duyệt cho 6 map. Tài liệu này lưu bản đề xuất Lavaheart đã trình bày: chủ dự án xác nhận hiểu cách chơi, bố cục và muốn chuyển sang map tiếp theo. Không suy diễn rằng từng thông số/chi tiết đã được duyệt cuối cùng. Đây là concept, chưa phải GDD/TDD đã chốt, source hoặc proof playtest. Đọc baseline [gameplay §2.0, §2.1, §3](PHASE_SHIFT_GAMEPLAY_V1.md).

## 1. Mục tiêu và bản sắc
- Hai nhà thám hiểm tiến vào hang núi lửa chứa tàn tích cổ, dòng dung nham, đá basalt, tinh thể, cơ cấu cổ; stylized low-poly nguyên bản phù hợp PC/mobile. Cảm giác: khám phá → hiểu quy luật → phối hợp → hiểm nguy/cao trào → thoát hiểm.
- Semi-open: tuyến chính 3 thử thách, nhánh phụ tùy chọn, bí mật, sự kiện môi trường. Không chỉ là Obby tuyến tính, không phải open world rộng lớn. Phase/Anchor bổ trợ, cả hai có nhiệm vụ/chủ động di chuyển; không bắt một người đứng chờ lâu.
- Mục tiêu thời lượng tuyến chính 8–12 phút theo baseline. Ước lượng lần trình bày: vào hang 1 phút, thử thách 1 2–3 phút, thử thách 2 3–4 phút, thử thách 3 2–3 phút, tổng 8–11 phút; chưa đo, nhánh phụ có thể thêm thời gian.

## 2. Sơ đồ bố cục đề xuất
```mermaid
flowchart TD
    S[Obsidian Gate - lối vào] --> A[1. The Molten Crossing - sông dung nham]
    A --> CP1[Checkpoint 1]
    CP1 --> B[2. Cooling Sanctum - đền và van làm nguội]
    B --> CP2[Checkpoint 2]
    CP2 --> C[3. The Awakening - núi lửa thức giấc]
    C --> E[Cổng thoát]
    A -. nhánh phụ .-> G[Hang dơi]
    G -. quay lại tuyến chính .-> A
    B -. khám phá .-> K[Phòng tinh thể]
    K -. quay lại .-> B
    C -. lối phụ .-> V[Gác đá cổ]
    V -. quay lại tuyến chính .-> C
```
Sơ đồ khái niệm; không theo kích thước Roblox studs. Các nhánh phụ không được bỏ qua thử thách bắt buộc; lối và điểm nối thực tế cần được thiết kế lại lúc greybox để tránh softlock.

## 3. Thử thách 1 — The Molten Crossing (vượt sông dung nham)
- Dòng dung nham có cụm đá basalt di chuyển/chìm; không phải hàng bệ nhảy đơn điệu. Phase nhìn ký hiệu lệch pha, phát hiện viên đá sắp chìm và chỉ đường ổn định; Anchor nhìn/tiếp cận điểm neo, cố định đá, tạo cầu nối tạm.
- Ví dụ: Phase thấy ba viên đá, xác định viên ổn định và báo cho Anchor. Anchor cố định đá và tạo đường; cả hai cùng chuyển sang cụm kế trước khi năng lượng hết. Dẫn tới CP1; có điểm đứng an toàn để phối hợp và thử lại. Ping là đề xuất giúp không cần voice chat.
- Dung nham phun tại vị trí có dấu hiệu báo trước; các cụm đá có thể thay đổi bố cục giữa lượt chơi trong tập phương án đã kiểm chứng. Dơi bay ngang tạo bất ngờ nhưng không gây hại. Hang dơi là nhánh khám phá.
- Kỹ năng chính: quan sát, chọn đường, phối hợp thời gian. Đây là thử thách ưu tiên prototype P1; thời gian cố định, kích thước đá, nhịp di chuyển và ping chưa chốt.

## 4. Thử thách 2 — Cooling Sanctum (bí mật hệ thống làm nguội)
- Đền cổ trong núi lửa, lối ra bị dòng dung nham lớn chặn. Phase đi các hành lang tìm ký hiệu cổ/đường năng lượng ẩn; Anchor theo dõi đường ống, áp suất và vận hành van. Hai người trao đổi để chuyển hướng dòng dung nham đúng khoang; dòng được làm nguội tạo đường đá mới.
- Ví dụ sơ đồ có 3 van A/B/C và ký hiệu ◇, ○, △ như minh họa một cấu hình câu đố, không phải lời giải cố định. Sai van có thể xả hơi nóng có dấu hiệu; được sửa không reset toàn khu.
- Phòng tinh thể/nhánh khám phá: tinh thể, ký hiệu lore, Rift Secrets, đồ vật cổ, nhện/mạng nhện. Không yêu cầu phần thưởng để giải thử thách.
- Kỹ năng chính: khám phá, trao đổi thông tin, puzzle thủy-nhiệt. Cần xác minh cả hai role đều chủ động, tránh chuỗi công tắc vô nghĩa.

## 5. Thử thách 3 — The Awakening (núi lửa thức giấc)
- Sau khi vận hành hệ làm nguội, lõi núi lửa bất ổn. Rung nhẹ, thay ánh sáng, âm thanh báo trước; lava dâng từng đợt, phải lên cao.
- Phase thấy lối ổn định; Anchor thấy và kích hoạt bệ/thang nâng/cầu có thể cố định. Cả hai di chuyển đến các tầng nghỉ an toàn rồi tới cổng; phối hợp ổn định cổng cuối.
- Đề xuất hai hướng: đường tắt có bệ di chuyển và đòi hỏi phối hợp chính xác; đường an toàn dài hơn, nhiều điểm dừng, ít chướng ngại. Cả đội lựa chọn. Gác đá cổ là nhánh khám phá.
- Kỹ năng chính: ra quyết định, sinh tồn, thích nghi và hỗ trợ đồng đội. Không bắt buộc reset cả map vì thất bại.

## 6. Sinh vật, môi trường và phản ứng
- Dơi hang động: đàn dơi thỉnh thoảng bay qua, âm thanh vỗ cánh/kêu tạo giật mình; không sát thương, không khóa input. Nhện/mạng nhện trang trí tường đá, góc đền; không biến thành chiến đấu. Không lạm dụng giật mình, tùy chọn giảm VFX/âm thanh là đề xuất.
- ECR Lavaheart đã chốt nguyên tắc: thở nóng/phủi trang bị/giật mình nhỏ 0,5–0,7s, không khóa input hoặc ảnh hưởng gameplay; phân biệt hazard thực và Phase Fracture 30–60s theo baseline. Phản ứng/hiệu ứng không trở thành thử thách thứ tư.
- World Convergence: dung nham chảy ngược thành rồng năng lượng, chuyển hai người qua vết nứt, gặp nhóm từ Verdant Paradox tại Emberroot rồi quay lại tiến trình; đề xuất chọn thời điểm phù hợp/checkpoint để bảo toàn tiến trình. Mục tiêu 35% tổng lượt map/ngày của hệ thống, không phải tỷ lệ riêng Lavaheart, không báo trước; chi tiết denominator/điều phối chưa chốt.

## 7. Gate và việc còn mở
- Hoàn thiện layout/điều kiện giải từ greybox; không triển khai khi chưa có phạm vi được duyệt. Ưu tiên thử nghiệm thử thách 1 trước khi mở rộng, kiểm tra có cần phối hợp hai role thật, đường giải công bằng, dễ hiểu, có giá trị chơi lại, checkpoint không softlock, hiệu ứng không phá điều khiển. Mục tiêu 2 client thật, mô phỏng 3–4 player khi áp dụng; 4-client thật DEFERRED.
- Kích thước, timing, lực/di chuyển, tần suất/dấu hiệu/bố cục biến thể, chi tiết nhánh phụ, điều kiện kết thúc, tiêu chí định lượng và art chưa chốt. Không sử dụng hình tham khảo từ web làm asset chính thức; chỉ tạo/ dùng asset có quyền.
- Người dùng muốn tiếp tục Tide Vault. Giữ Lavaheart làm draft tham khảo và ưu tiên prototype, không đánh dấu đã hoàn tất thiết kế chính thức hay được kiểm thử.
