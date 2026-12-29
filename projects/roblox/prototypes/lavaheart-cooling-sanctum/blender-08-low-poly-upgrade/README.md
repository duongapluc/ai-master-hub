# Lavaheart Cooling Sanctum — Nâng hình ảnh và tích hợp Roblox

Bộ công cụ này thêm ánh sáng, vật liệu và chi tiết low-poly vào cảnh từ CP1 tới CP2. Nguồn tham chiếu là `Lavaheart-Cooling-Sanctum-CP1-Passage.blend`. Bản Roblox của bộ hiệu ứng này ở trạng thái đặc tả.

## Dựng bản xem trong Blender

Chạy từ thư mục `RobloxGame` bằng PowerShell. Đặt `$source` thành đường dẫn tệp Blender đang dùng. Đường dẫn output cần là tên mới.

```powershell
$blender = 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'
$source = 'D:\path\to\Lavaheart-Cooling-Sanctum-CP1-Passage.blend'
$output = Join-Path (Split-Path -Parent $source) 'Lavaheart-Art-Preview.blend'
$env:PYTHONDONTWRITEBYTECODE = '1'
& $blender -b -Y $source --python-use-system-env --python-exit-code 1 --python .\scripts\blender\lavaheart_common.py -- --save-copy $output
```

- Mở bản xem và bật **Material Preview** hoặc **Rendered**. Các mục tạo mới nằm dưới **PS | Lavaheart Art**. Tắt từng collection để đối chiếu hiệu ứng. Pass mặc định dùng khối sương có rìa mờ và giới hạn quanh hồ lava. Dùng `--world-haze` khi thực sự cần sương World trên cảnh chạy Cycles. World được sao chép. Nếu World đã có volume, script giữ cấu hình đó. EEVEE dùng khối sương cục bộ.
- Vật liệu đá dùng tọa độ 3D để tránh vệt kéo dọc do UV. Thêm `--basalt-texture 'D:\path\basalt.png'` nếu muốn chiếu ảnh theo ba trục bằng Box Projection. Dùng ảnh có quyền sử dụng. Sửa vật liệu qua slot cấp Object. `--restore-materials` trả các slot đó về DATA. Shading gốc, mesh dùng chung và UV gốc vẫn có thể đối chiếu từ dữ liệu nguồn.
- Chọn một `PS_State_*` rồi đổi **Object Properties → Custom Properties → ps_state**. Giá trị 0 bật cyan, 1 bật vàng, 2 bật đỏ. Tất cả marker chia sẻ một vật liệu. Riêng hiệu ứng nhấp nháy và âm thanh là hành vi Roblox ở phần dưới.
- Chạy từng pass bằng cách thay tên script bằng `upgrade_lighting_atmosphere.py`, `upgrade_materials.py`, `upgrade_geo_modular.py` hoặc `validate_scene.py`. Bản kiểm tra in JSON ra console. Thêm `--strict` cho cảnh đã đặt tên và khai báo collider theo hợp đồng. Ngưỡng mặc định cho art mới là 3.200 tam giác sau modifier.

### Định vị theo tên

Bản CP1 cũ dùng tên như `Lore altar`, `Valve A pedestal` và `Crossing basalt lock 1`. Script tự nhận chính xác các tên cũ khi nhận ra cảnh Cooling Sanctum. `validate_scene.py` vẫn báo thiếu các tiền tố gốc `LAVA_`, `CP2_`, `DIAL_`, `RIFT_`, `BRIDGE_`, `CORRIDOR_` để phân biệt tên trong nguồn với bảng ánh xạ. Tên đã tồn tại được giữ nguyên.

Nếu dùng bản sửa khác, truyền `--anchors <mapping.json>` với tên chính xác. Ví dụ:

```json
{
  "lava": "LAVA_LAKE",
  "gate": "CP2_GATE",
  "rift": "RIFT_PEDESTAL",
  "swirl": "RIFT_SWIRL_PAD",
  "bridge": ["BRIDGE_DECK.001", "BRIDGE_DECK.002"],
  "corridor": ["CORRIDOR_ARCH.001", "CORRIDOR_ARCH.002"]
}
```

Các khóa còn lại gồm `ceiling`, `floor`, `wet`, `dial_A` đến `dial_C` và `pipe_A` đến `pipe_C`. Các giá trị là tên đối tượng đang render trong scene. Dùng sàn thật cho `floor` và kích thước toàn bộ vòm cho `corridor`. Validator nhận collider theo thuộc tính `ps_collider_for` (giá trị `LAVA`, `BRIDGE`, `CP2`, `CORRIDOR` hoặc `SWIRL`) hoặc quy ước tên như `COL_BRIDGE_01` và `CP2_COLLIDER`. Thiếu khai báo trong Blender yêu cầu đối chiếu lại collider hoặc trigger Roblox.

### Xuất art sang Roblox

Xuất FBX từ selection của các mesh `PS_*_Batched*` trong **Static decor by zone**. Bật **Selected Objects** và **Apply Modifiers** ở trình xuất FBX. Mỗi mesh gộp detail tĩnh theo khu và dùng tối đa ba slot vật liệu. Đặt chung palette hoặc atlas, và giữ phần phát sáng cần đổi trạng thái trên một mesh nhỏ riêng. Với vật liệu 3D procedural, bake ra UV/ảnh của bản sao export nếu muốn giữ vân đá trong Roblox. Chỉ map màu/emission đã bake hoặc dùng `Neon` trên chi tiết cần đổi màu trong lúc chơi.

Đặt art nhập vào nhóm trang trí riêng. Dùng các part cố định, đặt `Anchored = true` và `CanCollide = false`, rồi tắt `CanTouch` và `CanQuery`. Giữ các collider và trigger đang dùng trong gameplay. Lấy vị trí Empty `PS_EmberEmitter_*` làm mốc đặt `Attachment`. Dựng lại sương, đèn và hạt bằng công cụ phía Roblox. Khối sương và hạt xem trước trong Blender có `ps_export_geometry = false`.

## Đặc tả trình bày phía Roblox

Server hiện có tiếp tục xác nhận checkpoint theo quy tắc đang dùng. Adapter đọc một snapshot trình bày đã kiểm tra, gồm `attemptId`, `revision`, `A`, `B`, `C`, `padState` và `cp2Confirmed`. Client đọc trạng thái, đổi vật liệu và phát hiệu ứng. Khi nhận snapshot đầu hoặc vừa quay lại, client dựng trạng thái hiện hành. Khi nhận revision mới cùng lượt, client bỏ bản cũ hoặc trùng và phát một hiệu ứng chuyển trạng thái nếu có. Khi đổi lượt, client dọn tween/nhấp nháy cũ và dựng trạng thái của lượt mới.

### CP2 gate, A/B/C và ống

Mỗi van và đoạn ống phản ánh trạng thái của kênh tương ứng. Vòng tín hiệu chung trên cổng ưu tiên **OVERLOAD > HIGH > NORMAL**. Quy tắc ưu tiên này dùng cho phản hồi hình ảnh. Việc mở cổng vẫn đọc kết quả CP2 đã xác nhận bởi server.

| Trạng thái | Vòng cổng, van, ống | Tín hiệu lúc chuyển |
| --- | --- | --- |
| NORMAL | Cyan `#7FE7FF`, nét sáng đều | Tắt cảnh báo trước đó và giữ âm nền |
| HIGH | Vàng `#FFD447`, dấu hiệu một nhịp rõ | Gọi `CP2Charge` một lần, phát 6–8 hạt tại vòng tín hiệu |
| OVERLOAD | Đỏ `#FF3226`, nhịp sáng chậm | Gọi `CP2Overload` một lần, phát 8–12 hạt trong một đợt |
| CP2 đã xác nhận | Dấu khóa cổng chuyển sang cyan sáng ổn định | Gọi `CP2Confirmed` và phát một đợt tối đa 12 hạt |

Các tên âm thanh là hook cho asset hợp lệ. Thiếu asset thì tín hiệu màu và hạt tiếp tục hoạt động. Đặt ParticleEmitter tại Attachment, giữ `Rate = 0` cho burst và gọi `Emit(n)` ở client. Đặt neo âm thanh/vòng hiệu ứng trên cổng hoặc trụ trang trí theo map. Nếu một revision vừa báo quá tải vừa xác nhận CP2, ưu tiên tín hiệu xác nhận trên cổng và vẫn biểu diễn các kênh van độc lập. [ParticleEmitter API](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter)

### Swirl pad và hành lang

- **Idle** phát cyan đều. **Active** chuyển vàng. **Overload** chuyển đỏ với cường độ lên xuống nhẹ, tối đa một nhịp mỗi giây. Giữ biểu tượng trạng thái để phân biệt khi người chơi giảm chuyển động hoặc khó phân biệt màu. Gắn hiệu ứng vào pad được xác nhận bằng mapping.
- Đèn chỉ hướng đặt sát mép hành lang, cách lối đi chính. Giữ đèn cam ấm ở đầu hành lang rồi chuyển sang teal ở phía CP2. Lặp ký hiệu mũi hướng theo tuyến. Chỉ đèn gắn cờ `BrokenLight` nhấp nhẹ, giảm khoảng 10–15% cường độ trong mỗi nhịp, lệch pha giữa các đoạn. Đèn chỉ hướng giữ sáng đều. Khi bật chế độ giảm hiệu ứng, giữ các đèn hỏng ở mức sáng thấp ổn định.

### Kiểm tra ở lần tích hợp

1. Dùng đúng hai client Studio. So màu của từng van, ống và vòng CP2 khi thay A/B/C theo các trạng thái trong bảng. Đếm burst/hook theo revision. Kiểm lại khi gửi bản trùng, đến muộn hoặc bắt đầu lượt mới.
2. Kiểm một người chạm CP2 trước, người thứ hai chạm sau, và tình huống quá tải. Xác minh kết quả checkpoint theo quy tắc cũ và collider có cùng đường đi.
3. Kiểm Swirl Pad với đủ ba trạng thái. So độ đọc của hành lang với chế độ giảm hiệu ứng và đi hết tuyến trên PC lẫn khung nhìn mobile. Ghi FPS và số tam giác ở khoang lava sau khi nhập.

## Kết quả kiểm tra bản xem

- Blender 5.3.1 tạo bản sao và render ba góc. FBX xuất và nhập lại đủ năm mesh trang trí, giữ tên và khớp giới hạn hình học với sai lệch dưới 0,08 đơn vị Blender. Bản xem thêm 1.992 tam giác sau modifier, gồm cả proxy xem trước. Nguồn có 251.782 tam giác cơ sở theo số lượt dùng mesh, chưa tính modifier.
- Đối chiếu 5.920 đối tượng ở năm khung hình và chữ ký của 2.156 mesh nguồn. Bộ kiểm tra hành lang xác nhận 1.260 mẫu mặt sàn và 35 tia khoảng trống đi qua trên dải rộng 6,3 đơn vị tới độ cao 4,25.
- Chạy lại hai lần giữ nguyên 19 đối tượng được tạo. Thử đủ ba giá trị màu trên marker van mẫu và khôi phục 17 slot vật liệu trong phiên kiểm tra. Fixture có Swirl Pad và collider mẫu chạy qua kiểm tra nghiêm ngặt. Bỏ khai báo collider Swirl làm kiểm tra này báo lỗi.
- Bản CP1 thực tế chưa có đối tượng Swirl Pad đã định danh và chưa khai báo collider theo quy ước của bộ kiểm tra. Tổng 3.534 scale khác 1 được giữ nguyên. Chưa chạy lại bằng Blender 3.6/4.x hay trên Roblox Studio. API vật liệu đã đối chiếu với tài liệu Blender 3.6. [Object Info](https://docs.blender.org/manual/en/3.6/render/shader_nodes/input/object_info.html), [Principled Volume](https://docs.blender.org/manual/en/3.6/render/shader_nodes/shader/volume_principled.html)

## Tệp xem và dữ liệu kiểm tra

- [Bản Blender](Lavaheart-Cooling-Sanctum-Art-Upgrade-R2.blend)
- [FBX trang trí tĩnh](Lavaheart-Cooling-Sanctum-Static-Art.fbx)
- [Cầu và CP2](Lavaheart-Bridge-CP2-Preview.png)
- [Hang Rift](Lavaheart-Rift-Grotto-Preview.png)
- [Hành lang CP1](Lavaheart-CP1-Corridor-Preview.png)
- [Kiểm tra khoảng trống và mặt sàn](corridor-clearance.json)
- [Tóm tắt log](verification.log)
- [SHA-256 của các bản xuất](SHA256SUMS)
