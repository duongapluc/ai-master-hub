# Cooling Sanctum · Bản thử Roblox độc lập

Hai tệp place cục bộ bắt đầu từ CP1 và kết thúc tại CP2. Bản chơi là `Cooling-Sanctum-P2-Studio.rbxlx`. Bản `Cooling-Sanctum-P2-Studio-QA-R3.rbxlx` thêm kịch bản tự động cho đúng hai Studio client. Bản chơi không chứa script, remote hoặc trạng thái điều khiển của QA.

## Mở bản chơi

Mở tệp trong Roblox Studio, chọn **Server & Clients → 2 Clients**, rồi bắt đầu một lượt. Art Blender được dựng cục bộ trên mỗi client trong Play. Viewport Edit hiển thị bố cục collider, van, bệ và mốc đèn. Geometry Blender không dùng asset ID và không cần đăng tải.

- Phase quét bia, bấm lần nữa để ping rồi đứng gần cần nước khi vận hành. Anchor đối chiếu ping với ký hiệu và đồng hồ NORMAL. Nếu áp suất hoặc ký hiệu sai, cổng và van báo đỏ trước hơi xả ở mép an toàn. Cả hai tiếp tục thử tại chỗ.
- Khi phối hợp đúng, năm tấm cầu có collider trong phần còn lại của lượt. Hai người còn sống phải đứng trên hai bệ đúng vai cùng lúc để xác nhận CP2. Nếu rơi trước đó, cả đội trở về CP1 và giữ vai. Sau khi xác nhận, người rơi sẽ hồi sinh riêng tại CP2.
- Ba mẫu câu đố theo `layout_contract.py` trong Master Hub. Bản thử lấy ngẫu nhiên một mẫu ban đầu và lần reset đổi sang mẫu tiếp theo. Cần nước bật bằng tương tác và chỉ duy trì khi Phase ở cách cần tối đa 7 studs. Trạng thái hơi và vòng cổng là hình ảnh. Ba hook âm thanh `CP2Charge`, `CP2Overload`, `CP2Confirmed` chờ asset phù hợp.
- Art là các mesh đã chọn của hành lang CP1, hai phòng van/bia, Crystal Grotto, hồ lava và CP2. Dùng mặt phẳng màu và vật liệu Roblox cho mesh Blender, giữ hình học và các mảng basalt, cyan, teal, lava. Tỷ lệ là một đơn vị Blender trên một stud, xoay trục khi export. Bản Roblox dùng 7 lô mesh và 14.780 tam giác. Năm chi tiết của lần nâng cấp low-poly được giữ đủ; hình học nền được giảm từ nguồn 87.190 tam giác đã chọn. Collider, bệ, cửa và vùng rơi do server quản lý riêng. Swirl Pad và nối sang thử thách 3 nằm ngoài bản thử này.

## Dựng lại

1. Lấy [tệp Blender chuẩn của art pass](https://github.com/duongapluc/ai-master-hub/blob/133e1d54e02a37e37eca73252bb2f5d5c2e1b29b/projects/roblox/prototypes/lavaheart-cooling-sanctum/blender-08-low-poly-upgrade/Lavaheart-Cooling-Sanctum-Art-Upgrade-R2.blend). SHA-256 là `1eb9c5ca7d8d401ecb5e2fba71f5a5bc3e28d89e0564178ac992e14b545faf02`.
2. Chạy `blender -b -Y <nguon.blend> --python-exit-code 1 --python export_art.py -- <thu-muc-prototype>`. Lệnh tạo `art/` và `art-manifest.json`.
3. Chạy `python -B build_place.py`. Hai place chứa code Luau và toàn bộ dữ liệu art, nên có thể mở riêng tệp place sau khi tạo. Dùng các bản sao khi mở để thử.

## Đọc QA

Sau khi đủ hai máy khách đã tải mesh, script ghi `[COOLQA]` trong Output của server. Mỗi client ghi số khung, tổng giây và P95 của khoảng đo. Các góc đo cố định gồm hành lang CP1, vị trí nhìn về van và khoang CP2. Kịch bản tự động di chuyển đến mốc, gửi tên điểm tương tác từ hai client vào đúng hàm xử lý của ProximityPrompt trên server, rồi điều khiển Humanoid đi qua cầu. Phím K trong cửa sổ client đang hiển thị đo riêng khoảng năm giây ở CP2 sau khi hoàn thành. FPS Studio trong một máy chạy cả server và hai client dùng để đối chiếu trong môi trường này. Xem `REPORT.md` cho kết quả từng ca.

[Kiểm prompt trực tiếp trên hai client](evidence/2026-12-30-0941-manual-windows/REPORT.md).
