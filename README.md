# MA2 2.0 (muse)

[Hướng dẫn cài trực tiếp cho MUSE](MUSE.md) · [Giao nhận ảnh](muse/09_muse-images.md) · [Bản dự phòng 6.2](https://github.com/kiencasaumkt-blip/MA2/tree/8ac20c0be138b82aea17a9cfe62460b86107bfd8). Cài sang %LOCALAPPDATA%/MA2-muse, tách khỏi bản cũ. Không chuyển job đang dựng giữa hai phiên bản.

## Cài bằng MUSE Web Cloud

Gửi cho MUSE lệnh sau

> Đọc toàn bộ https://raw.githubusercontent.com/kiencasaumkt-blip/MA2/main/MUSE.md và thiết lập MA2 qua Antigravity Remote bằng Neon Medium. Chỉ cài đặt và kiểm tra, chưa tạo video.

Cần ghép máy Windows trước và tự xác thực tài khoản khi được yêu cầu. Không đưa mật khẩu hoặc mã 2FA vào repo. [Tải bộ cài](https://github.com/kiencasaumkt-blip/MA2/archive/refs/heads/main.zip).

# MA2 2.0 (muse) • Bắt đầu từ đây

Bộ điều phối cho một máy, một Google, một TikTok. MUSE Web Cloud 1 điều khiển Gemini, Google Drive, công cụ tạo ảnh trong chat MUSE và Antigravity Remote. Windows dựng bằng Neon Medium với Animation Affiliate 6.3. Thành phẩm dừng ở Drive. Chủ kênh đăng thủ công.

## Cài lần đầu

1. Tải ZIP từ GitHub, giải nén trên Windows. Cần mạng để tải khoảng 5 GB VoxCPM2 và các thư viện. Dùng thư mục riêng có quyền ghi.
2. Trên MUSE Web Cloud 1, đưa tệp MUSE.md vào workspace riêng của MUSE và gửi lệnh ở dưới. Tệp này gộp hướng dẫn cloud, mẫu file tổng, Humanizer và mẫu điều phối. Nếu hỗ trợ thư mục, có thể dùng SKILL.md cùng muse/, templates/ và remote/AGENTS.md thay thế. Không gửi model qua chat. Cài Cloud và thiết lập Remote là hai bước khác nhau.
3. MUSE kết nối máy Windows bằng Antigravity Remote, chỉ định đúng thư mục MA2 đã giải nén. MUSE yêu cầu Neon chạy SETUP-MA2.cmd tại đó một lần. Nếu Remote chưa kết nối, chủ máy đăng nhập và ghép máy bằng giao diện chính thức, có thể chạy SETUP-MA2.cmd tại máy trước khi nối. Cần mạng lần đầu cho các phụ thuộc. Windows có thể hỏi quyền cài. Sau đó mở workspace %LOCALAPPDATA%/MA2-muse/renderer. Không chọn thư mục MGV cũ.
4. Đăng nhập trong trình duyệt của MUSE khi được yêu cầu. Chủ tài khoản trực tiếp nhập mã Google Authenticator và đăng nhập TikTok khi cần. Không đặt thông tin đăng nhập trong gói. Nếu chưa có Gem, MUSE dùng templates/Humanizer.txt để cấu hình. Kiểm tra quyền riêng tư của thư mục Drive, tài khoản và nội dung bảng giá trước khi sử dụng.
5. Chỉ khi MUSE báo đủ điều kiện, giao sản phẩm, khung giờ và ảnh chuẩn. Giữ tệp ca nếu đổi máy. Không tự tạo lại việc đã gửi dựng. Bản cài cần ứng dụng Antigravity Remote có quyền dùng Neon Medium, công cụ ảnh MUSE trong chat và phông phù hợp. Bộ này không tạo tài khoản hoặc cấp hạn mức.

## Lệnh gửi MUSE khi cài

> Hãy đọc toàn bộ MUSE.md và lưu MA2 làm quy trình riêng. Chỉ setup MA2 trên Cloud 1 và Antigravity Remote dùng Neon Medium. Dùng gói 2.0 (muse) mới từ repo. Dùng lại phiên Google và TikTok đúng tài khoản. Tạo hoặc nối file tổng trong Data Agent Automation, cài Humanizer, kiểm MUSE trong chính chat và kiểm đường truyền file. Báo từng mục đã sẵn sàng, cần đăng nhập hoặc bị chặn. Không tạo phim trong lần cài.

## Lệnh làm việc sau khi cài

> Chạy MA2 đến khi đã lưu Drive. Làm một video kem đánh răng ps, khung giờ 12h, dùng ảnh và nguồn sản phẩm tôi gửi. Lưu kem đánh răng ps-12h.mp4. Nếu lỗi render thì báo tôi, chờ duyệt riêng việc đó và làm tiếp sản phẩm khác.

Lệnh nối lại: “Tiếp tục MA2 từ tệp ca đang dở, tra trạng thái cũ trước khi gửi lệnh.” Khi cần dựng lại, xác nhận đúng mã và bản như thông báo của MUSE. Không có lịch chạy định kỳ tự tạo.

## Thành phần

- Animation Affiliate 6.3.zip kế thừa mức SFX +4 dB so với bản 6.2 trước. Mức cộng trong mix.py là +8,5 dB trước limiter. Không cộng lại. Gói có nhạc và tám SFX. Không cần chạy trình cài rời bên trong khi đã dùng SETUP-MA2.cmd.
- VoxCPM2/model gồm trọng số, tokenizer, cấu hình và thẻ model OpenBMB tại revision 7936080b41163874f38610f46f438e2c0757f9fd. VoxCPM2/vendor có wheel 2.0.3 và giấy phép. Chỉ cần bản model đi kèm. Trình cài dùng liên kết cứng trên cùng ổ đĩa nếu hỗ trợ. Không sửa trọng số tại chỗ. Trên ổ khác, trình cài sao chép nếu cần.
- MUSE.md là hướng dẫn thao tác qua giao diện. Không có API MUSE tự đăng nhập hoặc tác vụ chạy ẩn độc lập. Bảng giá đi kèm là mẫu từ MGV, không phải xác nhận giá hiện hành.
- remote/job.py lưu phiên công việc trên máy và khóa từng lần dựng. MA2 phải đi qua lệnh này, không dùng đường render tự động của skill rời. Kiểm tra quyền duyệt theo hội thoại thật do MUSE đảm nhiệm.
- manifest.json chứa dung lượng và SHA-256 từng thành phần. Không chứa dữ liệu tài khoản. Nguồn chỉ dẫn gốc là MGV-for-MUSE-main và hướng dẫn 2FA do chủ kênh cung cấp, tùy chỉnh cho MA2. Các bước đăng và chọn nhạc trên TikTok đã loại bỏ.


# 09 • Hình ảnh MA2 2.0 (muse) — hợp đồng giao nhận

**Chỉ MUSE tạo ảnh, bằng công cụ tạo ảnh tích hợp ngay trong cuộc trò chuyện nhận lệnh.** Giữ nguyên chat MUSE và đúng luồng Remote theo mã việc. Không mở chat tạo ảnh riêng, không dùng Google Flow, Nano Banana, Gemini Image API hoặc model ảnh của Antigravity. Gemini Humanizer vẫn chỉ xử lý chữ. Lúc setup xác minh quyền tạo ảnh trong chat, đọc ảnh tham chiếu, tải ảnh gốc và chuyển tệp riêng. Nếu thiếu quyền báo BLOCKED_MUSE_IMAGE kèm ID và lưu tiến độ. Không tự đổi nhà cung cấp. Không tạo ảnh/video thử trong lúc chỉ cài đặt.

## A. Neon lập kế hoạch trước khi MUSE tạo ảnh
- MUSE gửi kịch bản đã khóa, thông tin SKU, ảnh có quyền, nguồn, hướng sáng và điều cấm vào đúng Remote Neon Medium. Neon chạy init, voice, words theo AGENTS. Nghe và sửa mốc thật, lưu audio/voice.wav. Không chia đều thời gian. Mỗi danh từ chính có đối tượng đọc được, mỗi động từ có vùng chạm, thời điểm tác động, biến đổi và kết quả. Tạo storyboard với khung hình bắt đầu, đỉnh hành động, kết thúc, lớp trước/sau và chuyển cảnh. Không kéo một động tác qua câu khác chủ đề.
- Neon tạo image_requests.json tại gốc job theo templates/image_requests.json. Thay dữ liệu ví dụ bằng mã việc thật, revision r01, SHA256 của WAV đã khóa. Mỗi id chỉ xuất hiện một lần, nhiều beat có thể tham chiếu cùng id. Kích thước là kích thước PNG cuối sau chuẩn hóa. Ghi hướng nhìn, lề an toàn, điểm neo theo tỉ lệ x/y, camera, màu, khoảng trống, tham chiếu SKU, quyền sử dụng và prompt hoàn chỉnh. BG dọc, nhân vật tách tay nếu cần, sản phẩm riêng, phần thay đổi tách lớp. Phần sáng, hạt, rung, bóng, che khuất, nước bắn và chuyển động do code dựng. Ví dụ chải răng cần răng sạch, mặt nạ vết bám trùng hệ tọa độ và bàn chải với neo ở lông bàn chải. Vết sạch chỉ hiện nơi đã chạm, tránh minh họa sai công dụng.
- Từ PowerShell dùng biến $P và $R như AGENTS, chạy & $P -B "$R/job.py" request-images JOB_ID . Trả WAITING_FOR_MUSE_IMAGES, checksum và tệp JSON nguyên bản cho MUSE. Không gọi render. Nếu thay WAV, prompt, kích thước, danh sách hoặc revision, xuất yêu cầu mới và vô hiệu bảng ảnh trước. Không ghi đè ảnh đã duyệt của job khác.

## B. MUSE tạo trong chat hiện tại
1. Lưu job, revision, ID luồng, request_sha256 và ID Drive của từng nguồn trong tệp ca. Dùng thư mục riêng MA2 Assets/<job>/<revision>/ cho requests, refs, originals, accepted và manifest, không đưa tệp phụ vào thư mục ngày giao phim. Dùng cùng kênh chuyển tệp riêng đã kiểm ở 03. Không công khai link, không lấy ảnh preview thay file gốc.
2. Tìm nguồn có quyền cho từng yếu tố ngoài sản phẩm, lưu URL, giấy phép, nghĩa vụ ghi công. Ảnh gốc chủ kênh là chuẩn duy nhất cho danh tính sản phẩm. Tạo trước một hình khóa phong cách cho mỗi nhân vật, cố định mắt, tóc, quần áo, màu da, tỉ lệ, nét viền, hướng sáng và góc máy. Dùng ảnh đã duyệt làm tham chiếu các tư thế sau. Không viết chữ nổi và phụ đề lên hình. Với SKU, không thay dung tích, nắp, logo, chữ và biến thể. Nếu chữ sai, giữ nguyên vùng nhãn thật bằng ghép lớp hoặc dùng ảnh thật đã được phép. Không tự sáng tác mặt khuất.
3. Tra thư viện Drive riêng MA2 Assets/Library theo SKU, quyền, phong cách, góc nhìn, alpha, độ phân giải và hash. Dùng lại khi khớp thật, ghi MUSE_LIBRARY. Nếu thiếu, chính MUSE gọi công cụ ảnh ngay trong chat hiện tại với prompt và ảnh tham chiếu, yêu cầu một lớp độc lập, đủ lề, PNG, không watermark. Tránh ghép các vật sẽ chuyển động độc lập vào một ảnh. Ghi MUSE_CHAT cho ảnh mới, APPROVED_ORIGINAL chỉ dùng cho tư liệu gốc đã được phép. Không dùng ảnh tìm kiếm thô thay minh họa cần tạo.
4. Kiểm từng ảnh trên nền sáng và tối, soi viền, alpha, ngón tay, bóng, nhận diện, khoảng trống cho chữ và điểm tiếp xúc. Chỉ sửa ID lỗi, nêu lỗi cụ thể, giữ nguyên tham chiếu. Tối đa hai lượt sửa tự động mỗi ID trong một vòng rồi HOLD_IMAGE và báo lý do, không lặp vô hạn. Khi phản hồi bị đứt, kiểm lịch sử và Drive trước khi tạo lại. Lưu file gốc và ID sau mỗi lượt, không chỉ lưu trong chat. Không coi ảnh AI là minh chứng kết quả thật.
5. Chuyển các tệp và danh sách nhận dạng cho đúng luồng Neon. Neon chỉ được tách nền, chuẩn hóa PNG, căn/cắt an toàn, kiểm tra và ghép lớp, không tạo ảnh. Không kéo méo ảnh. Mỗi file cuối ở media/<id>.png. Neon tính SHA256 trên byte cuối bằng Get-FileHash -Algorithm SHA256, dùng chữ thường. MUSE xác nhận QC trước khi Neon khóa image_manifest.json theo mẫu, giữ nguồn và quyền. SHA request lấy từ lệnh request-images, không tính lại trên bản JSON đổi xuống dòng. Không tự gán qc=true khi chưa nhìn ảnh.

## C. Xác nhận và dựng
- Neon chạy & $P -B "$R/job.py" accept-images JOB_ID . Nếu không đạt, trả từng ID và lý do. MUSE sửa trong chính chat, tiếp tục ở phiên bản đang chờ, không khởi tạo job mới. MUSE chỉ ghi DISPATCHING sau khi job.py status báo IMAGES_READY, đã kiểm storyboard, mapping và mọi điều kiện B4.3. Kiểm tự động chỉ kiểm tệp, không xác nhận độ giống SKU, bản quyền hoặc chất lượng mỹ thuật.
- Neon liên kết từng id vào stage/scenes.js theo beat, kế thừa GSAP, motion, VoxCPM2 nam51, phụ đề, nhạc, SFX +4 dB đã có, x8 và QC từ 6.2. Lệnh render xác minh lại manifest, ảnh và WAV trước khi dựng. Thay đổi sau khi chốt thì chạy lại request-images và accept-images trước render. Sau khi RENDERING đã bắt đầu, mọi lỗi dựng vẫn phải chờ chủ kênh duyệt render lại. Khi duyệt rNN mới cần lập lại manifest đúng revision, được dùng lại lớp hợp lệ.
- Có thể chuẩn bị ảnh việc B trong lúc Neon dựng A nếu hai tác vụ độc lập. Tách ID, luồng, thư mục, trạng thái và báo cáo. Chỉ một tác nhân ghi tệp ca. Không tự chạy hai render cạnh tranh GPU. Thiếu khả năng chạy nền thì làm tuần tự. Không đăng TikTok, chỉ giao Drive. Không chạy lại ca cũ đang dựng bằng bộ mới.
