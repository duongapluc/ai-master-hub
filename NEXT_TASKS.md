# Việc cần làm tiếp — PHASE SHIFT
- [x] Ghi nhớ baseline gameplay mới.
- [x] User duyệt Hybrid C+A+B cho character art direction.
- [ ] Chốt palette, avatar editor và phản ứng môi trường từ [thiết kế nhân vật](projects/roblox/PHASE_SHIFT_CHARACTER_DESIGN.md); đề xuất 3 bộ đồ phân biệt rõ, user đã duyệt đổi miễn phí đồ đã sở hữu/mở khóa và ECR 0,5–0,7 giây, không mất điều khiển.
- [ ] Thiết kế art direction cho lobby/map, đường giải, asset nguyên bản; chốt GDD/TDD và tiêu chí trải nghiệm trước code.
- [ ] Audit chỉ đọc source có thể dùng lại; xin phạm vi triển khai rõ. Prototype 2-player một thử thách Lavaheart + 2 ECR nhỏ (nóng/phủi), test vui/phối hợp/điều khiển.
- [ ] Vertical slice Lavaheart 3 thử thách, buff/debuff tối thiểu; sau review prototype giao thoa, test 2 client thật và deterministic 3/4. Mở rộng sau kiểm chứng.
- [x] User yêu cầu hệ thống pet, mở trứng, cosmetic cao cấp; ghi baseline đề xuất trong [Rift Companions](projects/roblox/PHASE_SHIFT_COMPANIONS.md).
- [ ] User góp ý pet, cơ chế mở khóa và phản ứng riêng; prototype pet sau gameplay cốt lõi, không triển khai mua hàng ngẫu nhiên hoặc lợi thế.
- [ ] Thiết kế lưu profile avatar và mua cosmetic ở giai đoạn phù hợp; chốt giá và scope riêng, không pay-to-win/paid random. Không triển khai hoặc chi tiêu thật khi chưa duyệt.
- Không kiểm tra RAM khả dụng cho tới khi user yêu cầu lại; vẫn dọn tài nguyên. Không chạy 4 client thật, không tự commit source/Save/Publish, không ghi đè AGENTS local.

- [ ] Chốt Voice Current (Tide Vault khu vực 2): phối hợp giọng nói/phao và điều khiển không mic tương đương; xem gameplay §8, xác minh quyền và khả thi mic qua prototype phù hợp. Chưa thay đổi ưu tiên prototype Lavaheart.
