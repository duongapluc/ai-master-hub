# PHASE SHIFT • Lavaheart Cavern

**P1 • The Molten Crossing**  
Bản dựng thử độc lập cho hai người, ngày 28/12/2026. Chặng đầu đi từ cổng Obsidian đến sân đền CP1. Khi đủ hai người, máy chủ bốc thăm đúng một lần để xác định ai là Phase. Xác suất mỗi người là 50%. Người kia nhận Anchor. Không có màn hình chọn vai.

![Góc nhìn từ cổng Obsidian, dựng từ mô hình 3D](SourceArt/Preview.jpg)

## Bản kiểm tra trong Studio · P1 / 02

Mở tệp .rbxlx đi kèm. Các nút kiểm tra chỉ xuất hiện khi chơi trong Studio. Hai người dùng avatar Roblox thật để điều khiển và va chạm. Mỗi client vẽ thêm mẫu trình diễn bằng các khối nhẹ theo bộ 02, bám vào nhân vật. Đây là mô hình gần đúng, chưa phải mesh GLB được gắn xương R15. Mẫu A và B theo chỗ trong cặp, thiết bị theo vai. Bật lại AVATAR để xem nhân vật gốc. Không phát hành bản thử.

- **MẪU 02 / AVATAR** đổi hình hiển thị trên riêng cửa sổ đó. So sánh cùng góc camera ở đầu cầu và bệ giữa, sau khi tải xong. Xem ít nhất ba lần đo cho mỗi chế độ. Giữ cùng lựa chọn VFX, ghi riêng cửa sổ đang được chọn và cửa sổ chạy nền. Không dùng số từ cửa sổ bị thu nhỏ để kết luận.
- **› Tên động tác** chuyển qua 11 đoạn. **XEM THỬ** minh họa cùng động tác trên cả hai mẫu ở riêng client này trong 3 giây. Thử lúc bắt đầu chặng 1 hoặc sau CP1. Không gửi thao tác cho server, không di chuyển hitbox và không áp sát thương. Chạy và nhảy thực tế vẫn dùng điều khiển Roblox. Phản ứng nóng xuất hiện khi đủ cặp ở bệ giữa, thử quay camera để nhìn trán. Nút giảm VFX tắt giọt và hạt.
- **Mỗi 5 giây** bảng bên dưới hiển thị FPS trung bình, P95 thời gian khung hình và số khung dài hơn 50 ms. P95 càng thấp càng tốt ở cùng điều kiện. Âm x/15 chỉ đếm số ID đã điền. Hãy xác nhận riêng việc nghe được tiếng.
- **Output** có [P1][rules] từ mô phỏng độc lập khi khởi động Studio, [P1][server] cho bước và phiên bản, [P1][state] của mỗi cửa sổ và [P1][client] cho số đo. Đối chiếu epoch, serial, leg và stage ở cả hai màn hình khi đã ổn định. Số đo khung hình của client không phải độ trễ mạng. Nếu gặp Visual fallback, giữ lỗi đầu tiên và chơi tiếp bằng avatar.

## Mở bản thử

1. Giải nén vào một thư mục riêng. Giữ nguyên thư mục RobloxGame trên máy. Không cần mở Blender hoặc bật Rojo để xem bản này.
2. Trong Roblox Studio, mở tệp cục bộ `Lavaheart-P1-02.rbxlx`. Kiểm tra Explorer có `Workspace → Lavaheart`, `ServerScriptService → LavaheartServer` và `ReplicatedStorage → AudioIds`.
3. Chọn **Server & Clients**, đặt **2 clients**, rồi khởi chạy. Mỗi cửa sổ người chơi phải thấy một vai khác nhau. Chế độ một người chỉ chờ đồng đội. Nếu một cửa sổ không hiện giao diện, mở Output và giữ lại lỗi đầu tiên cùng tên script.
4. Thử một lượt không mic. Dùng **Chờ** và **Đi ngay**. Để người chơi tự tìm cách qua sông trước khi đọc phần lời giải.
5. Khi xong, dừng toàn bộ phiên thử bằng công cụ Stop hoặc End Session của Studio. Kiểm tra đã trở về Edit. Không cần xuất bản trò chơi.

Các bước trên là hướng dẫn kiểm chứng. Tệp đã qua kiểm tra XML và mô phỏng Lua, chưa được mở trong Roblox Studio ở môi trường tạo gói. Hình và video là bản dựng ngoài Studio dùng chung hình học. Ánh sáng, hạt, chuyển động và âm lượng thực tế cần đối chiếu trực tiếp.

## Âm thanh

Trong Studio, 15 ID đang bằng 0 nên bản thử im lặng ở các kênh này. Bạn có thể nghe từng WAV trực tiếp trong thư mục `Audio`. Để ghép vào trải nghiệm của bạn khi có quyền tải lên, nhập từng tệp qua Asset Manager, chờ duyệt, kiểm tra quyền dùng âm thanh trong trải nghiệm và sao chép ID. Tại `ReplicatedStorage → AudioIds`, thay số 0 của mỗi khóa bằng ID dạng số rồi thử lại. Không nhập cả chuỗi rbxassetid. Nếu dựng lại từ nguồn, điền ID tương ứng trong `src/shared/AudioIds.lua` trước khi build.

| Tệp | Khóa | Cách nghe thử |
| --- | --- | --- |
| Cavern.wav | Cavern | Nền hang 24 giây nối vòng. Nghe kỹ chỗ nối khi đứng ở bờ. |
| Phase.wav | Phase | Âm tinh thể khi báo dấu. Hai cao độ phân biệt Chờ và Đi ngay. |
| Anchor.wav | Anchor | Móc kim loại khóa ở đầu cầu vừa chọn. |
| Rise.wav | Rise | Tiếng đá trầm tiếp sau tiếng khóa. Đi xa cầu để thử độ suy giảm. |
| Gate.wav | Gate | Tiếng cộng hưởng khi cả hai đã vào CP1. |

- Roll dùng chung bốn hướng. Lift, Effort, Land ứng với bật lên, lấy sức và tiếp đất. Heat ứng với giọt mồ hôi ở bệ giữa. Stun, Weak, Poison, Frost và Static dùng trong xem thử. Các âm nhảy / đáp theo sự kiện của người chơi cục bộ. Tiếng mặc định của Roblox có thể trùng với âm thử, cần kiểm tra sau khi gán ID.
- Thư mục Audio có đủ WAV gốc. Tệp .rbxlx không nhúng WAV. Ở trạng thái mặc định chỉ có thể nghe riêng ngoài Studio.

Âm thanh stereo PCM 16-bit, 48 kHz. Mục tiêu là nghe rõ dấu khi nền dung nham đang chạy. Nút Âm chỉ điều chỉnh nhóm tiếng của P1. Nút VFX cho phép giảm chuyển động trang trí, tắt tàn lửa và hơi nóng, giữ các tín hiệu cần thiết để qua cầu.

## Cách chơi và những thông số đang thử

- Đi qua cổng, đứng gần mép cầu trong vùng giữa hai cột. Ba làn I, II và III có số vạch tương ứng.
- **Chặng 1**. Phase thấy tam giác trên đá nứt và bấm số làn để đánh dấu nguy hiểm. Anchor thấy vòng neo kẹt riêng. Loại hai đường đó rồi bấm làn còn lại để khóa neo.
- Chờ cầu nhô lên trong 1,4 giây. Cả hai đi trên làn có đường viền sáng và cùng vào vòng bệ giữa. Cầu cũ tự hạ. Phản ứng hơi nóng kéo dài tối đa 0,6 giây và không khóa di chuyển.
- **Chặng 2**. Anchor báo vòng kẹt trước. Phase ghép thông tin với dấu nứt riêng, chọn đường còn tốt. Anchor bấm số đó để khóa, sau đó hai người qua cầu đến vòng CP1 trước cổng lớn. Tổ trứng rồng ở bên phải.
- **Thử lại**. Trước CP1, một người rơi thì cả hai quay về bờ, giữ nhánh Giữ và làm mới manh mối. Sau CP1, người rơi được đưa lại sân đền. Rơi, hồi sinh hoặc kết nối lại hợp lệ trong cùng lượt vẫn giữ vai. Tại CP1, cả hai đứng trong vòng và bấm Chơi lại để mở lượt mới. Bản thử bốc thăm lại, nên có thể nhận vai cũ. Cách xếp dấu được chọn lại ngẫu nhiên nên có thể trùng.
- **Rời máy chủ**. Trước CP1, thay người sẽ tạo cặp mới. Sau CP1, bản thử giữ chỗ cho đúng tài khoản tối đa 60 giây nếu người kia còn trong cùng máy chủ. Hết hạn hoặc cả hai rời đi thì lượt kết thúc. Chưa có lưu lâu dài, tìm lại server tự động hay dịch chuyển giữa các máy chủ.
- Các thông số trên và cách chia manh mối là phương án thử. Bè nhánh Chuyển, đền Cooling Sanctum, The Awakening và hang phụ thuộc các vòng sau. Lượt mới vẫn đi cầu đá.

## Kiểm chứng bằng hai người thật

| Tình huống | Điều cần quan sát |
| --- | --- |
| Hai màn hình trước khi báo | Người chơi nhìn thấy dấu theo vai. Sau khi báo, cả hai thấy chung dấu vừa gửi. Thử cả khi giảm màu màn hình. |
| Chọn sai, đi sớm, rơi khi đang nâng | Sai dấu cho phép chọn lại. Rơi trước CP1 đưa cả hai về bờ. Không còn cầu nổi hoặc dây cũ. |
| Một người vào vòng rồi rời đi trước khi bạn tới | Không mở CP1. Khi cả hai đã qua cầu và cùng đứng trong vòng, chỉ phát âm CP1 một lần. |
| Hồi sinh, rời máy chủ, chơi lại | Hồi sinh sau CP1 phải giữ vai. Một phiếu chưa đủ. Hai phiếu mở một lượt với một lần bốc thăm. |
| Thử trên màn hình hẹp | Nút số, ping, biểu tượng và vùng nhảy không che nhau. Xem đường đi được khi đang đọc dấu. |

Trong Output máy chủ, tìm `[Lavaheart]`. Trường `elapsed` tính từ đầu lượt. Trường `firstWait` tính từ khi có người vào vòng đến khi đủ cặp, đặt lại nếu cả hai cùng ra khỏi vòng. Đây là hai chỉ số cục bộ của bản thử. Thời gian trong mô phỏng không đại diện cho thời gian chơi thật.

Sau khi qua sông, hỏi riêng từng người “Bạn nhìn thấy gì mà đồng đội không thấy?”, “Lúc nào bạn phải đợi mà không có việc làm?” và “Bạn có muốn chơi lại để thử góc nhìn khác không?”. Ghi lại phản ứng tự nhiên trước khi hướng dẫn cách chơi lại. Chưa thể kết luận mức độ thú vị bằng kiểm tra mã.

## Gói dành cho người chỉnh sửa

| Đường dẫn trong gói | Công dụng |
| --- | --- |
| `Lavaheart-P1-02.rbxlx` | Bản địa điểm độc lập, có cảnh, ánh sáng, các script và giao diện. |
| `World/Lavaheart.rbxmx` | Mô hình tĩnh của cảnh kèm nguồn sáng và điểm sinh. Không chứa script. Không nhập đè vào bản địa điểm đã có. |
| `SourceArt/Lavaheart.blend` | Bản chỉnh hình trong Blender 4.3.2. Có bốn camera, nhóm vật thể tách riêng và hai chuyển động nâng cầu mẫu. Không cần mở cùng lúc với Studio. |
| `SourceArt/scene.json` | Tọa độ chung. Trục X sang phải, Y về phía đền, Z lên trên. Bản Studio lần lượt dùng X, −Z và Y cho ba hướng đó. |
| `src` | Luật và điều khiển máy chủ, HUD và hiệu ứng cục bộ, bảng ID âm thanh. |
| `build.py` | Dựng lại bản địa điểm, mô hình và cấu hình Rojo độc lập từ dữ liệu cảnh và mã nguồn. |
| `p1.project.json` | Cấu hình Rojo tùy chọn cho bản thử riêng. Chưa kiểm chứng bằng Rojo. |
| `tests` | Kiểm tra cấu trúc, luật và mô phỏng phiên bằng đối tượng thay thế các dịch vụ Roblox. |

Khi cần chỉnh, dùng một bản sao của thư mục đã giải nén. `python build.py` cần Python 3.9+ và sẽ ghi lại ba đầu ra nói trên trong chính thư mục này. `python tests/verify.py` kiểm tra XML, mô hình, mã và định dạng âm thanh. `lua tests/rules.lua` và `lua tests/session.lua` chạy trên Lua 5.3. Môi trường đóng gói dùng texlua. Tùy chọn tái tạo cảnh qua `SourceArt/scene.py` cần NumPy. Thay đổi trực tiếp trong Blender chưa tự đồng bộ về Studio.

Có thể kiểm tra khớp và thống kê bằng texlua tests/looks.lua và texlua tests/window.lua. Tất cả số FPS trong thử nghiệm Lua là dữ liệu tổng hợp. Tools/bake.py dùng NumPy để sinh lại sáu mô-đun Look từ bộ 02. Không cần chạy khi mở place. Xem LOCAL_CODEX.md để kiểm tra thực tế.

**Kết quả khi đóng gói**. Đã kiểm tra 144 trường hợp gồm 36 cấu hình đường đi và cả bốn kết hợp phân vai ban đầu và chơi lại, 9.648 phép kiểm tra logic, luồng máy chủ và HUD qua mô phỏng, tách quyền người thứ ba và thứ tư, khôi phục sau lỗi, kiểm tra dữ liệu 11 đoạn mỗi nhân vật và số liệu khung hình tổng hợp. Không có số đo FPS, độ trễ mạng hoặc phản hồi người chơi. Playtest đúng 2 client Studio là NOT RUN. Kiểm thử 4 client thật là DEFERRED. Chưa đồng bộ với dự án Windows hoặc Roblox.

**Thiết kế và hướng dẫn liên quan**. [Đề cương P1](https://github.com/duongapluc/ai-master-hub/blob/76480309b6ed89fe3ef3a6791b96a6ef5ee130f8/projects/roblox/PHASE_SHIFT_LAVAHEART_P1_BRIEF.md) · [Chế độ thử trong Studio](https://create.roblox.com/docs/studio/testing-modes) · [Âm thanh Roblox](https://create.roblox.com/docs/audio/assets)
