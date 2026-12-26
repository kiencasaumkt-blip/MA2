## Cài bằng MUSE Web Cloud

Gửi cho MUSE lệnh sau

> Đọc toàn bộ https://raw.githubusercontent.com/kiencasaumkt-blip/MA2/main/MUSE.md và thiết lập MA2 qua Antigravity Remote bằng Neon Medium. Chỉ cài đặt và kiểm tra, chưa tạo video.

Cần ghép máy Windows trước và tự xác thực tài khoản khi được yêu cầu. Không đưa mật khẩu hoặc mã 2FA vào repo. [Tải bộ cài](https://github.com/kiencasaumkt-blip/MA2/archive/refs/heads/main.zip).

# MA2 • Bắt đầu từ đây

Bộ điều phối cho một máy, một Google, một TikTok. MUSE Web Cloud 1 điều khiển Gemini, Google Drive, Google Flow và Antigravity Remote. Windows dựng bằng Neon Medium với Animation Affiliate 6.2. Thành phẩm dừng ở Drive. Chủ kênh đăng thủ công.

## Cài lần đầu

1. Tải ZIP từ GitHub, giải nén trên Windows. Cần mạng để tải khoảng 5 GB VoxCPM2 và các thư viện. Dùng thư mục riêng có quyền ghi.
2. Trên MUSE Web Cloud 1, đưa tệp MUSE.md vào workspace riêng của MUSE và gửi lệnh ở dưới. Tệp này gộp hướng dẫn cloud, mẫu file tổng, Humanizer và mẫu điều phối. Nếu hỗ trợ thư mục, có thể dùng SKILL.md cùng muse/, templates/ và remote/AGENTS.md thay thế. Không gửi model qua chat. Cài Cloud và thiết lập Remote là hai bước khác nhau.
3. MUSE kết nối máy Windows bằng Antigravity Remote, chỉ định đúng thư mục MA2 đã giải nén. MUSE yêu cầu Neon chạy SETUP-MA2.cmd tại đó một lần. Nếu Remote chưa kết nối, chủ máy đăng nhập và ghép máy bằng giao diện chính thức, có thể chạy SETUP-MA2.cmd tại máy trước khi nối. Cần mạng lần đầu cho các phụ thuộc. Windows có thể hỏi quyền cài. Sau đó mở workspace %LOCALAPPDATA%/MA2/renderer. Không chọn thư mục MGV cũ.
4. Đăng nhập trong trình duyệt của MUSE khi được yêu cầu. Chủ tài khoản trực tiếp nhập mã Google Authenticator và đăng nhập TikTok khi cần. Không đặt thông tin đăng nhập trong gói. Nếu chưa có Gem, MUSE dùng templates/Humanizer.txt để cấu hình. Kiểm tra quyền riêng tư của thư mục Drive, tài khoản và nội dung bảng giá trước khi sử dụng.
5. Chỉ khi MUSE báo đủ điều kiện, giao sản phẩm, khung giờ và ảnh chuẩn. Giữ tệp ca nếu đổi máy. Không tự tạo lại việc đã gửi dựng. Bản cài cần ứng dụng Antigravity Remote có quyền dùng Neon Medium, Flow đúng model và phông phù hợp. Bộ này không tạo tài khoản hoặc cấp hạn mức.

## Lệnh gửi MUSE khi cài

> Hãy đọc toàn bộ MUSE.md và lưu MA2 làm quy trình riêng. Chỉ setup MA2 trên Cloud 1 và Antigravity Remote dùng Neon Medium. Thư mục MA2 đầy đủ ở Desktop máy dựng. Dùng lại phiên Google và TikTok đúng tài khoản. Tạo hoặc nối file tổng trong Data Agent Automation, cài Humanizer, kiểm Flow và kiểm đường truyền file. Báo từng mục đã sẵn sàng, cần đăng nhập hoặc bị chặn. Không tạo phim trong lần cài.

## Lệnh làm việc sau khi cài

> Chạy MA2 đến khi đã lưu Drive. Làm một video kem đánh răng ps, khung giờ 12h, dùng ảnh và nguồn sản phẩm tôi gửi. Lưu kem đánh răng ps-12h.mp4. Nếu lỗi render thì báo tôi, chờ duyệt riêng việc đó và làm tiếp sản phẩm khác.

Lệnh nối lại: “Tiếp tục MA2 từ tệp ca đang dở, tra trạng thái cũ trước khi gửi lệnh.” Khi cần dựng lại, xác nhận đúng mã và bản như thông báo của MUSE. Không có lịch chạy định kỳ tự tạo.

## Thành phần

- Animation Affiliate 6.2.zip là nguyên bản đã cập nhật SFX +4 dB so với bản 6.2 trước. Mức cộng trong mix.py là +8,5 dB trước limiter. Không cộng lại. Gói có nhạc và tám SFX. Không cần chạy trình cài rời bên trong khi đã dùng SETUP-MA2.cmd.
- VoxCPM2/model gồm trọng số, tokenizer, cấu hình và thẻ model OpenBMB tại revision 7936080b41163874f38610f46f438e2c0757f9fd. VoxCPM2/vendor có wheel 2.0.3 và giấy phép. Chỉ cần bản model đi kèm. Trình cài dùng liên kết cứng trên cùng ổ đĩa nếu hỗ trợ. Không sửa trọng số tại chỗ. Trên ổ khác, trình cài sao chép nếu cần.
- MUSE.md là hướng dẫn thao tác qua giao diện. Không có API MUSE tự đăng nhập hoặc tác vụ chạy ẩn độc lập. Bảng giá đi kèm là mẫu từ MGV, không phải xác nhận giá hiện hành.
- remote/job.py lưu phiên công việc trên máy và khóa từng lần dựng. MA2 phải đi qua lệnh này, không dùng đường render tự động của skill rời. Kiểm tra quyền duyệt theo hội thoại thật do MUSE đảm nhiệm.
- manifest.json chứa dung lượng và SHA-256 từng thành phần. Không chứa dữ liệu tài khoản. Nguồn chỉ dẫn gốc là MGV-for-MUSE-main và hướng dẫn 2FA do chủ kênh cung cấp, tùy chỉnh cho MA2. Các bước đăng và chọn nhạc trên TikTok đã loại bỏ.
