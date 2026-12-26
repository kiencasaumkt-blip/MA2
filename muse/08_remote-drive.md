# 08 • B4 sản xuất và B5 giao Drive

## B4.1 • Giao việc

Dùng MUSE Web Cloud 1 vào https://antigravity.google.com/remote . Kiểm đúng máy, workspace, Neon Medium. Tạo một luồng cho mỗi mã việc, lưu ID trước thao tác. Đọc remote/AGENTS.md. Gửi đoạn dưới đã thay biến thật. Nếu đang nối việc, đọc status và hội thoại cũ trước. Một yêu cầu chuẩn bị không phải lệnh xuất.

> MA2 [mã việc] [rNN] • PREP ONLY. Mở AGENTS.md trong renderer và bộ .agents/skills/animation-affiliate-6-2. Khởi tạo job bằng lệnh init nếu chưa có. Sản phẩm [tên], giờ [giờ chủ kênh gửi]. Lời đã duyệt [lời], mức cho phép biên tập [khóa], thông tin xác thực [dữ kiện], tư liệu [tệp thật và nguồn], giới hạn [điều kiện]. Chỉ chuẩn bị giọng, mốc, danh sách ảnh cần và cảnh. Mỗi bản cần job ID riêng theo sản phẩm, rNN chỉ là bản của cùng job. Trả danh sách ảnh theo mã, cảnh, tỷ lệ, lớp, prompt, ảnh chuẩn, yêu cầu nền trong suốt và tiêu chí nhận dạng. Chưa gọi render.

## B4.2 • Cầu nối Google Flow

MUSE là bên điều khiển trình duyệt Cloud 1. Neon chuẩn bị mô tả. MUSE tìm nguồn web cho vật thể, nhân vật, nền, icon theo mô-đun mỹ thuật. Dùng đúng ảnh chủ kênh làm chuẩn SKU. Mở Google Flow và kiểm lựa chọn Nano Banana 3 theo tên khả dụng thật, dự án và hạn mức. Nếu không có lựa chọn khớp, không đổi model âm thầm. Bản nhãn, thông tin bằng chứng phải có nguồn thật. Mỗi ảnh lưu assetId, nguồn, mô tả, mã dự án, trạng thái, ID tệp, kích cỡ. Đọc lại kết quả trước khi thử lại. Kiểm chữ, logo, kích thước, màu và hình dáng hộp. Chuyển đúng ảnh cho máy dựng qua đường đã xác nhận. Yêu cầu Neon đọc và đối chiếu danh sách, lưu trong stage/media. Không gửi thông tin xác thực. Nếu Cloud không điều khiển được Flow, báo bước cần mở và giữ nguyên mã ảnh.

## B4.3 • Dựng một lần

Trước khi gửi ghi DISPATCHING. Đối chiếu máy PREP và bản dự kiến. Gửi một lần:

> MA2 [mã] [rNN] • RENDER ONCE. Dùng đúng lời đã lưu, ảnh [bảng ID], nam51, các mốc lời và scene theo 6.2. Bật music, chọn SFX thật theo hành động. Mức SFX +8,5 dB đã nằm trong mixer. Không cộng nữa. Khóa giá, điều kiện, mã, vị trí chữ và CTA. Chỉ dùng job.py render của MA2 một lần. Bất kỳ lỗi nào thì dừng việc này, trả mã, bản, bước, lý do và đường dẫn còn lại. Không tự render lại. Khi xong trả tên máy, ID việc, bản, trạng thái, MP4 và SRT nhận được, số byte, SHA-256, fps, thông số hình/âm, phông thực tế, LUFS-I, true peak, kết quả so lời và hành động, cảnh bìa. Không thực hiện đăng bài.

Nếu giao việc mới sau phê duyệt, dùng đúng luồng cũ và lệnh approve của AGENTS.md trước khi sửa. Không khai báo phê duyệt cho lần dựng đầu. Tín hiệu hoàn tất có ưu tiên. Khi cần đọc trạng thái, chờ 30 giây, 60 giây, sau đó khoảng 120 giây. Sau 10 phút không đổi, hỏi trạng thái trong chính luồng. Sau 30 phút thiếu tin mới, ghi UNKNOWN, làm bước độc lập của việc khác, không nhận máy rảnh nếu chưa xác nhận. Khi có mã lỗi thực, thông báo ngay theo 05.

## B5 • Kiểm và giao

Đối chiếu 1080×1920, 30 fps CFR, H.264 Main 4.0, BT.709 limited, AAC-LC 44,1 kHz stereo. Dùng 15 Mbps và 256 kbps làm mục tiêu. Kiểm chữ gõ theo tiếng, hình sinh từ nguồn đã chốt, nhận dạng SKU, hành động ở từng tiếng nhấn, không lấp tên, số và âm cuối. Nghe giọng, SFX và nhạc thật. Kiểm kết quả ở giữa hai chuyển cảnh. Tách kết quả máy khỏi phần chưa nghe hoặc chưa xem. Khi QC thất bại, yêu cầu Neon ghi review --reason rồi chờ chủ kênh; không tự làm rNN tiếp theo. Nếu lỗi tải file, chỉ khôi phục kênh chuyển tệp.

Dùng tên sản phẩm do chủ kênh gửi, giữ dấu, gộp khoảng trắng, dấu gạch ngang rồi giờ chủ kênh nhắn. Ví dụ kem đánh răng ps-12h.mp4 và kem đánh răng ps-12h.srt. 19:30 thành 19h30. Không thêm ngày, mã, số thứ tự hay rNN vào tên. Khi trùng tên khác mã việc trong cùng ngày, đặt bộ thứ hai trong thư mục con có tên mã việc, giữ nguyên tên file. Khi trùng cùng mã và cùng SHA, dùng lại ID; nếu bản được duyệt thay thế thì lưu phiên bản theo cùng ID có đối chiếu. Không ghi đè nhầm tệp.

Chuyển MP4 gốc và SRT vào đúng thư mục YYYY-MM-DD. Lưu lời sạch, caption, mốc bìa và nguồn trong tệp ca. Đối chiếu bản tải về theo SHA-256 khi có thể, nếu không ghi rõ đã đối chiếu tên, số byte, thời lượng, khung đầu và cuối. Drive còn xử lý preview không phải lý do upload lần hai. Ghi riêng ID, URL và trạng thái mỗi file. Sau khi đọc lại tệp ca và bảng Bản giao Drive MA2, trả link riêng và kết thúc. Không vào TikTok Studio, không tạo nháp và không đặt lịch đăng.
