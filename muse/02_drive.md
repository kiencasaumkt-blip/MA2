---
name: ma2-setup-02-drive-du-lieu
description: "Thiết lập Drive, bảng giá và nhật ký MGV một lần, bảo toàn lịch sử cũ."
---

# Drive làm nơi lưu kết quả và điểm tiếp tục

- Dùng ID đã lưu của thư mục Data Agent Automation. Lần đầu, tìm đúng thư mục thuộc tài khoản đã chọn, ưu tiên bản có dữ liệu đang hoạt động. Nếu có nhiều thư mục trùng tên, đối chiếu liên kết dự án và lịch sử. Chỉ tạo khi chắc chắn chưa tồn tại. Không công khai Drive, không đổi quyền chia sẻ.
- Ở thư mục gốc giữ bang-gia-muse-ai.md và lich-su-tin.md cùng các thư mục ngày YYYY-MM-DD. Khởi tạo từ mẫu chỉ nếu thiếu. Nếu chủ kênh chỉ định bảng giá .docx mới hơn, dùng nó làm nguồn giá duy nhất và ghi ID nguồn đang dùng. Không ghi đè bảng giá hoặc gộp giá từ hai phiên bản.
- Nếu nhật ký cũ có năm cột, giữ nguyên toàn bộ hàng cũ. Nối phần “Cấu hình MGV” và bảng “Bài đã xác minh” từ mẫu mới một lần nếu thiếu. Bỏ qua dữ liệu nhạc cũ và dòng trống. Khi bảng mới rỗng, lấy gói từ bài cũ có URL thật gần nhất, phân biệt gói tài khoản với nâng token theo tên và giá lịch sử. Nếu không thể nhận ra, bắt đầu từ gói 1 và ghi chú một lần. Không lặp lại bước chuyển đổi ở mỗi ca.
- Dùng đúng ID tệp để cập nhật. Nếu giao diện chỉ cho tải xuống, sửa bản vừa tải rồi dùng cập nhật phiên bản của chính tệp hoặc công cụ ghi được cấp quyền. Trước khi ghi so phiên bản, hợp nhất phần thay đổi theo mã việc và ID tệp, đọc lại sau ghi. Không tạo nhiều bản cùng tên. Nếu không ghi được, lưu tiến độ trong workspace bền vững và xử lý quyền Drive trước khi giao. Chuyển 03.

## Phần bổ sung MA2

Dùng lich-su-tin.md làm file tổng, giữ Cấu hình MGV và Bài đã xác minh, nối hai mục MA2 từ mẫu nếu thiếu. Không đổi tên hoặc phá cấu trúc cũ. Thư mục ngày chứa đúng một tệp mgv-<kênh>-<mã_ca>.md cho mỗi ca, MP4 và SRT đã duyệt kỹ thuật. Trong tệp ca đặt khối JSON theo templates/ca.json. Gắn link đầu vào và nguồn, kịch bản, caption, gợi ý bìa, trạng thái, ID Remote và kết quả. Không tải cache model, thư viện, tài khoản, bí mật, bản nháp hoặc dự án lỗi lên Drive. Khi cần trung chuyển ảnh, dùng vùng riêng tư của job theo ID. Không đưa file chuyển tạm vào danh sách bàn giao.

Bảng giá mẫu chỉ dùng thiết lập ban đầu cho Muse AI. Xác minh giá hiện hành trước khi nêu. Với sản phẩm khác dùng đúng nguồn sản phẩm và ảnh người dùng giao. Nếu thiếu giá, bỏ tuyên bố giá chưa có căn cứ. Không gắn gói Muse vào sản phẩm vật lý. Nếu Drive không hỗ trợ cập nhật nội dung tại chỗ, dùng quản lý phiên bản của cùng ID, không giả định tạo bản khác cùng tên là đã cập nhật.
