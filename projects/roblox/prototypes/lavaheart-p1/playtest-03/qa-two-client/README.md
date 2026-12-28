# Lavaheart P1 / 03 · Kiểm tra hai client

**2026-12-28 · Chưa chạy Studio.** [Bản QA](Lavaheart-P1-03-QA.rbxlx) được tạo từ [place gốc](../Lavaheart-P1-03.rbxlx) tại [bca2b52](https://github.com/duongapluc/ai-master-hub/commit/bca2b52410c811c88d45cba4b7be30859970fff0). Dùng riêng cho kiểm thử trong Studio. Không xuất bản, nhập vào dự án chính hoặc chạy khi có phiên thử khác.

## Chạy

1. Mở bản QA trong Roblox Studio trên Windows. Xác nhận có Workspace.Lavaheart và ServerScriptService.P1Diagnostics03.
2. Chọn **Server & Clients** với đúng **2 Clients**, nhấn **F7**. Giữ cả hai cửa sổ không bị thu nhỏ, không bấm điều khiển hoặc đổi kích thước khi đo. Nên ghi rõ cửa sổ đang được chọn.
3. Theo dõi thanh P1 / 03. Kịch bản chỉ điều khiển nhân vật trong phiên mô phỏng. Khi xong, sao chép bảng kết quả từ client hoặc các dòng `[P1QA]` trong Output của server. Ghi thêm `[Lavaheart]` nếu cần thời gian chờ. Không gửi log đăng nhập hay thông tin cá nhân. Chọn **End Session** và kiểm tra đã về Edit.
4. Nếu một bước không đạt, ghi bước dừng và lỗi đầu tiên. Nếu máy quá tải, dừng ngay. Hai client thật chưa được kiểm chứng tại thời điểm đóng gói.

## Nội dung

- Không sửa tệp gốc. Bản sao thêm hai script và cho phép gọi trực tiếp các hàm HUD cùng Playtest. Giữ nguyên hình học, máy chủ trò chơi, luật, bảng âm và bộ hiển thị. Dùng lệnh Humanoid và hàm xử lý của giao diện nên việc nhấp chuột thật và khả năng đọc chỉ dẫn cần được quan sát riêng.
- Chờ tối đa 85 giây để cả hai client sẵn sàng. Đo hai chế độ MODEL và AVATAR với camera cố định, khởi động 3 giây rồi lấy ba cửa sổ 5 giây mỗi chế độ trên từng client. Mỗi cụm là FPS / P95 tính bằng ms / số khung hình trên 50 ms. Không đặt ngưỡng FPS tùy ý. Kết quả có thể bị ảnh hưởng bởi chế độ nền và chính mã thử.
- Kiểm tra vai, trường gợi ý, VFX, cú nhảy vật lý, số lần yêu cầu phát tiếng, chuyển động trong 11 mẫu, ping hai chiều, chọn sai, rơi khi đang nâng cầu, giữ vai, đi qua đúng làn, lượt của Anchor ở bệ giữa, CP1 và hai phiếu chơi lại. Báo cáo C1 fall ghi số yêu cầu phát Lift và Land trong pha rơi. Dòng COMPLETE chỉ xác nhận các kiểm tra tự động trong phiên đó.
- Cần quan sát riêng độ tự nhiên, xuyên hình, độ rõ tín hiệu và nghe âm thanh bằng ID hợp lệ. Các giá trị R15/R6 trên báo cáo thuộc avatar nền. Nhân vật tùy chỉnh vẫn là lớp khối nhẹ. Bản gốc có 16 ID âm bằng 0. Tệp QA không thêm ID.
- Có tùy chọn cho người vận hành đã được phép dùng plugin Studio tại `LavaheartQA.plugin.lua`. Không tự cài. Chỉ dùng thay cho F7 trong một phiên riêng, từ Edit, bằng nút P1 / 03 × 2. Plugin yêu cầu đúng hai client và nhận báo cáo bằng StudioTestService. Chưa xác minh chế độ này trên Windows. Nếu plugin không trả kết quả, kiểm tra Output và dùng End Session. Không mở phiên thứ hai khi phiên đầu còn chạy.

## Tái tạo và kiểm chứng

Chạy trong thư mục này với Python 3, texlua và bộ P1 / 03 đã giải nén. Thay `PATH_TO_P1` bằng thư mục chứa tests và src của bộ gốc.

```text
python build_qa.py ../Lavaheart-P1-03.rbxlx
python verify_qa.py ../Lavaheart-P1-03.rbxlx
python test_flow.py PATH_TO_P1
```

Bộ mô phỏng kiểm tra luồng điều phối với máy chủ gốc, dịch vụ, thao tác, chuyển động, thời gian và âm thanh giả lập. Không sử dụng FPS của bộ mô phỏng. Kết quả kiểm tra gói và giới hạn được ghi trong [bàn giao](../../../../handoffs/2026-12-28-lavaheart-03-qa-two-client.md).

SHA-256 bản QA là `55645e4b3f078a679c222dd97587e320d7575cd0a14b05b88c75c4f015338fa8`.

Tài liệu Roblox [Multi-client simulation](https://create.roblox.com/docs/studio/testing-modes#multi-client-simulation) và [StudioTestService](https://create.roblox.com/docs/reference/engine/classes/StudioTestService).
