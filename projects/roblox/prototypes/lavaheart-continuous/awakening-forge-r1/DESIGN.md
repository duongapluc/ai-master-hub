# The Awakening · Forge R1

## Bố cục

Hai tuyến bắt đầu ở Tầng nghỉ 1 và kết thúc ở Tầng nghỉ 2. Chúng dùng chung sân vào từ CP2 và phần lên cổng cuối. Nguồn hình ảnh gồm các cột basalt nứt theo khối, mảng vỏ nguội trôi trên mặt hồ, thác dung nham có vách đỡ, và vụ bắn magma theo nhịp đá rơi. Tầng thấp mang ánh cam. Đèn cyan đánh dấu hốc né và điểm thao tác của Phase. Đèn hổ phách đánh dấu đối trọng Anchor. Nghiên cứu vật liệu và ánh sáng dựa trên [USGS về hồ lava Kīlauea](https://pubs.usgs.gov/sir/2018/5008/sir20185008.pdf) và [NPS về địa hình Lava Beds](https://www.nps.gov/labe/learn/nature/geology.htm).

Bố cục theo nhịp quan sát ở bờ, thử một hốc, lặp lại trong tầm nhìn ngắn, rồi xả áp lực ở bệ hợp lưu. Hai tuyến tăng độ khó bằng các hành động khác nhau. [Tham khảo nhịp màn chơi](https://book.leveldesignbook.com/process/preproduction/pacing).

## Đường vòng

Dốc đá có đoạn nối từ bệ nghỉ và đoạn thoát riêng ở đỉnh. Đá xuất phát phía trên và lăn ngược hướng người chơi. Chu kỳ khởi điểm **3,0 giây**. Viên đá có khoảng **2,18 giây** trên dốc và **0,60 giây** rơi đến mặt lava. Sau va chạm, hai vòng gợn tỏa trên mặt hồ, giọt magma đi theo cung và khói nóng bốc lên. Gợn và hạt chỉ phục vụ hình ảnh. Server dùng cùng đồng hồ và hình dạng nguy hiểm để xử lý va chạm.

Bốn hốc né ở z = 173, 184, 195, 206 theo tọa độ The Awakening. Ước tính đường chạy giữa hai hốc khoảng **0,93 giây** ở 16 stud/giây trước khi tính thao tác đổi hướng. Giữ bốn hốc cho bản đầu. Nên chấm nhịp bằng thời gian phản ứng thấy đá, lượt vào hốc đầu và số lần chờ quá hai chu kỳ. Nếu người chơi thấy đá quá muộn, sửa góc nhìn hoặc tín hiệu trước khi đổi khoảng cách hốc. Dùng thử 3,0 và 3,4 giây nếu người chơi trên cảm ứng thường xuyên thiếu khoảng né, rồi so thời gian vượt và số lần rơi.

## Đường tắt

1. Anchor đứng trên đối trọng A. Phase chạy qua cầu xuất hiện tới đảo trung gian và gài chốt A. Anchor rời đối trọng để sang đảo.
2. Anchor giữ đối trọng B. Phase tới van xả. Áp suất dùng chu kỳ **5,0 giây**, cửa cho phép xả từ giây **1,65 đến 4,55** và có nhãn trạng thái.
3. Sau khi xả thành công, Phase có **3,25 giây** để chạy qua khe và đặt chân lên bàn đạp B. Khi hết giờ, có thể thử lại ở cửa xả. Khi gài xong, Anchor chạy sang. Cả hai theo lối nối tới cabin và lên Tầng nghỉ 2.

Khó hơn đường vòng vì hai vai cùng phải giữ đúng vị trí và đọc cùng một nhịp. Đội thành thạo có thể đi nhanh hơn vì bớt số lần chờ trong hốc né. Không tính cabin là toàn bộ thử thách. Nếu một vai ngã, hồi sinh theo CP2 hiện có và reset cơ cấu cầu để tránh dùng chốt của lượt cũ.

## Nhân vật

Phase có tóc vuốt lệch, gáy thuôn, thiết bị dò cyan và túi gọn sát vai. Anchor có tóc chải ngược, hai bình áp hai bên và khóa eo hổ phách. Tóc được tạo bằng một lớp tóc nền và các dải đa giác thuôn từ đỉnh xuống gáy. Hai vai có nhịp chuyển hông, tay đối trọng, khuỷu và bàn chân khác nhau khi tăng tốc. Nhảy chuyển từ bật sang co gối, duỗi chân khi rơi, hạ trọng tâm lúc tiếp đất. Hình thể chạy trên lớp trình bày hiện hữu và không điều khiển collider nhân vật.

Tài liệu đối chiếu cho động tác và dạng tóc gồm [Quaternius Universal Animation Library, CC0](https://quaternius.itch.io/universal-animation-library) và [Universal Base Characters](https://quaternius.com/packs/universalbasecharacters). Bản này dùng hình học và động tác tự dựng. Các tệp bên ngoài chưa được nhập vào place.

## Tệp và cách xem

- `Lavaheart-The-Awakening-Forge-R1.blend` có bốn camera và timeline đá rơi. Khung 84–106 minh họa va chạm. Camera 01 thấy hai tuyến, camera 02 thấy đường vòng, camera 03 nhìn từ đối trọng vào đường tắt và camera 04 nhìn vệt bắn ở khung 94.
- `Lavaheart-The-Awakening-Forge-R1.rbxlx` là thử thách tích hợp trong place Lavaheart liền mạch. Chạy **Server & Clients → 2 Clients** trên Windows. Qua CP1 và CP2 bằng hành động hiện có trước khi thử hai hướng.
- `build_forge.py` đọc bản liền mạch có SHA đã định, xuất place riêng và `forge-layout.json`. `render_forge.py` tạo cảnh Blender từ cùng phần bố cục. Material, đèn và cách hiển thị dung nham được thiết kế riêng theo renderer.
- `ForgeRules.luau`, `ForgeServer.luau`, `ForgePresentation.luau`, `ForgeCharacter.luau` chứa nhịp chung, kiểm tra phía server, hiệu ứng và nhân vật.
- `verify_forge.py` kiểm SHA bản đối chiếu, 10 script cũ, 4 hốc né và collider tĩnh dự kiến.

## Nghiệm thu hai client

Kiểm hai vai đứng trong hốc qua ít nhất một chu kỳ, một người cố ý trúng đá và về CP2, rồi cả hai qua tuyến bình thường. Thử giữ A bằng Anchor, từ chối xả B khi áp suất cao, mở B đúng nhịp, hết giờ rồi thử lại, gài B cho Anchor qua, lên cabin và xác nhận cổng cuối. Ghi lần hoàn thành đầu tiên và ba lần lặp cho mỗi tuyến trước khi chốt nhịp. Quan sát phía sau hai nhân vật khi đứng, chuyển đi/chạy, nhảy và tiếp đất. Dừng phiên và về Edit.
