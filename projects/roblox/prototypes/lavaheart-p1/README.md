# PHASE SHIFT · Lavaheart Cavern P1

Bản thử độc lập từ cổng Obsidian tới CP1, nhánh Giữ. Cập nhật ngày 2026-12-27. Chưa đồng bộ sang RobloxGame trên Windows hay phát hành trên Roblox.

## Bản thử 02 ngày 2026-12-28

[Mở bản thử có mẫu 02 và bảng đo khung hình](playtest-02/). Chưa xác minh trong Studio. Bản bên dưới được giữ nguyên để đối chiếu.

## Bản đối chứng ngày 2026-12-27

- [Mở bản Studio](Lavaheart-P1.rbxlx) hoặc tải [bộ đầy đủ](Lavaheart-P1.zip) gồm mã nguồn, kiểm tra, mô hình Blender, năm WAV và hướng dẫn. Cần điền ID âm thanh có quyền sử dụng để nghe trong Studio.
- [Xem video có tiếng](Lavaheart-P1.mp4). Đây là bản xem nhẹ 24 giây, 1280 × 720, giữ nguyên luồng âm thanh. Hình dựng ngoài Studio chỉ minh họa môi trường.

Khi đủ hai người, máy chủ chọn đều một trong hai vị trí làm Phase. Người còn lại là Anchor. Ai vào trước cũng có 50% cơ hội nhận mỗi vai. Người chơi không chọn vai. Trang phục độc lập với vai.

Trong bản thử, rơi, hồi sinh và kết nối lại hợp lệ tại CP1 giữ nguyên vai. Hai phiếu **Chơi lại** tại CP1 bắt đầu lượt mới với một lần bốc thăm độc lập, vì thế vai cũ có thể lặp lại. Đây là cách áp dụng cho P1, không thay cơ chế đảo vai bắt buộc ở Rift Engine.

## Kiểm chứng

- Đã kiểm tra 144 tình huống xác định trước gồm 36 tổ hợp manh mối nhân với hai kết quả phân vai ban đầu và hai kết quả chơi lại. Có 9.648 phép kiểm tra trong bộ luật. Kiểm tra cả hai kết quả của phép bốc thăm, chưa đo tần suất thực tế trong Studio.
- Đã kiểm tra XML, các tệp WAV và mô phỏng phiên máy chủ, giao diện, quyền người thứ ba và thứ tư bằng Lua 5.3. Đây là mô phỏng dịch vụ.
- Tiếp theo, chạy Server & Clients với đúng 2 client trong Studio. Kiểm tra lúc chờ, gợi ý riêng, ping, hồi sinh, kết nối lại, CP1 và chơi lại. Ghi phản hồi hai người chơi. Playtest 2 client NOT RUN, 4 client DEFERRED.

## Bản gốc bàn giao

[Studio gốc](original/Lavaheart-P1.rbxlx) · [ZIP gốc](original/Lavaheart-P1.zip) · [Dữ liệu MP4 gốc](original/video/)

Bản cũ gán Phase cho người vào trước và đảo vai cố định. Chỉ dùng để đối chiếu. Vì giới hạn truyền dữ liệu, bản MP4 gốc lưu theo tám phần liên tiếp, đủ 24.867.931 byte. Sau khi tải cả thư mục, mở PowerShell tại thư mục chứa README này và chạy đoạn dưới để tạo lại tệp gốc. Lệnh dừng nếu tệp đích đã tồn tại hoặc mã kiểm tra không khớp.

```powershell
$ErrorActionPreference = 'Stop'
$folder = (Resolve-Path -LiteralPath '.\original\video').Path
$dest = Join-Path $folder 'Lavaheart-P1.mp4'
$stream = [System.IO.MemoryStream]::new()
try {
    foreach ($index in 0..7) {
        $part = Join-Path $folder ('Lavaheart-P1.mp4.part{0:D2}' -f $index)
        $bytes = [System.IO.File]::ReadAllBytes($part)
        $stream.Write($bytes, 0, $bytes.Length)
    }
    $stream.Position = 0
    $digest = (Get-FileHash -InputStream $stream -Algorithm SHA256).Hash
    if ($digest -ne 'd1716132a1e37cde2ea91c53036f41c6fb5e7364745c452b89500f5b081ee9a4') { throw 'SHA-256 mismatch' }
    $stream.Position = 0
    $outFile = [System.IO.File]::Open($dest, [System.IO.FileMode]::CreateNew)
    try { $stream.CopyTo($outFile) } finally { $outFile.Dispose() }
    Get-FileHash -LiteralPath $dest -Algorithm SHA256
} finally { $stream.Dispose() }
```

| Tệp gốc | SHA-256 |
| --- | --- |
| MP4 | d1716132a1e37cde2ea91c53036f41c6fb5e7364745c452b89500f5b081ee9a4 |
| RBXLX | 0cf4e56ae1701a4547952fee368b653a548ecc8b06b119f995c2591db2a859cb |
| ZIP | 6fe4880b578a6d9c4a2f2c336b296795b9605717d40258c45bca4486226cc378 |
