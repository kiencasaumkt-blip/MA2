# Thư viện chỉ đạo mỹ thuật 6.3 cho MUSE
Đọc theo nhiệm vụ. Các ví dụ cũ là tham khảo, không thay quy tắc 09–10, không chuyển việc tạo ảnh sang Neon. Không sao chép cảnh, thương hiệu hay lời quảng cáo mẫu. Các lệnh dựng dành riêng cho Neon.


## cartoon-art-director
> Ưu tiên 6.1. Áp dụng storyboard-5.md và voice-5.md. Không kéo cảnh minh họa qua ý khác. Nếu hướng dẫn cũ mâu thuẫn thì ưu tiên director-61.md.

# 6 · Tìm hình, dựng sân khấu, render lại trên MUSE trong chính chat

## Hai luồng nguồn đi tới cùng phong cách

**A. Hàng thật.** Dùng đúng ảnh người dùng gửi làm chuẩn duy nhất về danh tính. Lưu bản gốc chỉ đọc và bản tách nền. Render lại bằng công cụ ảnh MUSE trong chat ở công cụ tạo ảnh trong chat MUSE ngay trong cuộc trò chuyện MUSE. Hòa ánh sáng, màu môi trường, bóng đổ, viền và độ tương phản với phim. Không thay hãng, SKU, màu biến thể, tỷ lệ bao bì, chữ, dấu, dung tích, đầu vòi, nắp hay phụ kiện. Không tìm ảnh sản phẩm tương tự để thay. Không bịa mặt khuất. Nếu mô hình làm méo chữ, sửa vùng đó bằng mask và đặt lại chi tiết nguyên bản đúng tọa độ trên phần đã render, sau đó so cạnh nhau với ảnh gốc. Nếu vẫn sai thì tạo lại từ nguồn đúng hoặc báo thiếu ảnh góc cần thiết. Phải có bản qua công cụ ảnh MUSE trong chat và phải nhận ra đúng hàng.

**B. Mọi hình khác.** Nhân vật, tóc, dáng, tư thế tay, trang phục, bối cảnh, đồ vật, vật liệu, icon, chi tiết giải thích và hình trang trí đều phải có tham khảo tìm trên web rồi qua công cụ ảnh MUSE trong chat. Tra theo danh từ, hành động, hướng nhìn và góc máy, thêm từ đồng nghĩa Anh–Việt. Mở trang gốc, xem ảnh đủ lớn và trang quyền sử dụng. Chọn nguồn cho phép tái sử dụng thương mại và làm phái sinh, ưu tiên CC0 hoặc public domain, giấy phép rõ. Xem điều kiện cụ thể của từng tệp. Thay nguồn nếu giấy phép chưa rõ, NC, ND, có watermark, nhãn lạ, nhận diện người nổi tiếng hay nhân vật có bản quyền. Không gỡ watermark. Không dùng ảnh Google Images thu nhỏ làm bản gốc. Không tự cài tiện ích web. Nếu hết quyền truy cập hoặc bị chặn thì tìm nguồn khác. Lưu chứng cứ sử dụng và nghĩa vụ ghi công. Không tự tuyên bố đã tìm nếu chưa thực hiện.

Tìm icon bằng từ khóa chức năng ở Lucide hoặc thư viện có giấy phép phù hợp. Ví dụ send, shopping-cart, droplets, clock, move-horizontal, sun, moon, x, check. Lấy nguyên mẫu hợp lệ làm tham chiếu, ghi điều kiện ISC/MIT khi dùng Lucide, render bằng công cụ ảnh MUSE trong chat cho cùng nét và vật liệu. Không đưa thẳng icon web vào bản xuất. Một họ đồ họa có thể dùng lại bản chuẩn đã render nhiều lần. Tách biệt chữ động, mặt nạ, đường chuyển động, vùng cắt và bóng kỹ thuật với tranh minh họa. Chữ động và số chính xác vẽ bằng trình dựng.

## Quy trình MUSE trong chính chat

1. Đọc muse-images.md. Neon chỉ xuất yêu cầu, chờ MUSE tạo và nhận lớp ảnh, không tự dùng công cụ tạo ảnh.
2. Đọc references/bo-cuc.md. Xác định trước điểm chạm, điểm cuối, trục nhìn và khoảng trống. Bản này khóa vùng phụ đề ở x 129–951, tâm y 1452, tránh đặt mắt, logo, đầu ngón, chữ hoặc điểm chạm ở vùng y khoảng 1385–1520. Để cạnh phải và đáy tránh giao diện mạng xã hội. Nhìn ở cỡ điện thoại.
3. Thiết kế một diễn viên mới cho từng sản phẩm theo đối tượng sử dụng, bối cảnh và hành động. Khóa màu áo, tóc, tỉ lệ đầu, kiểu mắt, số ngón, tay thuận và ba dáng. Tạo bảng chuẩn từ nguồn hình được phép. Dùng lại cùng tham chiếu cho các biến thể trong một phim. Nếu nhiều SKU chung một phim, gán mã diễn viên riêng theo vai. Không dùng một mascot cố định cho tất cả.
4. Tạo bản thử 1K, tự so theo danh sách kiểm tra rồi chọn. Nền dọc và đạo cụ cận chọn 2K nếu khả dụng. Một ảnh mỗi lớp hoặc tách tối đa các lớp giao diện cho phép qua Image Extract. Kiểm tra alpha thật trên nền trắng và đen. Đừng nhầm caro bị vẽ cứng với trong suốt. Tạo thêm phần bị che sẽ lộ khi tay hay vật rời. Tách bóng, thân, tay trước, tay sau, vật cầm, nét mặt và phần biến dạng. Đặt tâm xoay ở khớp, không mặc định tâm ảnh.
5. Mỗi lần chỉ sửa một lỗi. Khi thay mắt làm đổi mũi, chỉ lấy phần mắt vừa sửa. Khi thiếu độ nét, tạo cận mới cùng tham chiếu. Không tạo lại một hình cho mỗi khung. Đóng băng nền và góc máy khi cần so sánh. Dùng SVG Editor nếu có để tinh chỉnh đường bao của bản render, không để chữ ngẫu nhiên.
6. Tải kết quả từng lượt và đối chiếu với nguồn. Ghi asset_id, role, sku, URL gốc hoặc mã ảnh người dùng, license_url, quyền và ghi công, tệp tham chiếu, prompt, model thực tế, đường dẫn render, biến thể, kích thước, pivot, layer, khung sử dụng, kết quả kiểm nhãn và màu. Không đánh dấu xong nếu còn thiếu kết quả. Tệp thực dùng trong stage để ở stage/media, không tải online lúc render.

## Mẫu chỉ đạo, thay dữ kiện thật trước khi gửi

**Nền** — “Từ các ảnh tham khảo đã chọn, dựng tranh hoạt hình 2D dọc 9:16, nhìn chính diện. Hướng sáng trên trái, mảng màu pastel, viền nâu chắc, nền ít tương phản hơn chủ thể. Đặt chi tiết nhận diện địa điểm ở hai mép. Vùng hành động [tọa độ] trống, chừa hành lang cho tay từ [A] đến [B]. Không người, chữ, logo hoặc sản phẩm. Giữ nguyên đường chân trời của bảng chuẩn.”

**Nhân vật** — “Thiết kế mới từ dáng và trang phục tham khảo, không sao chép khuôn mặt. Giữ bảng chuẩn của sản phẩm [mã]. Tư thế [mô tả], mắt nhìn [đích], hai tay không dính thân, ngón rõ. Viền và sáng như bảng đã duyệt. Nền đơn sắc tương phản. Giữ nguyên mọi đặc điểm, lần này chỉ đổi [một chi tiết].”

**Sản phẩm** — “Ảnh thứ nhất là chuẩn nhận diện bắt buộc. Ảnh thứ hai chỉ làm chuẩn ánh sáng và phong cách. Render lại cùng góc và tỷ lệ, giữ nguyên tất cả chữ, logo, màu, cấu trúc, không thêm chi tiết. Tạo độ hòa hợp bằng viền ngoài, ánh sáng hắt và bóng tiếp xúc tách được. Không thêm nhân vật, khuyến mãi, chứng nhận hay chữ mới.”

**Đạo cụ hoặc icon** — “Dựa vào tham chiếu đã chọn, làm một [vật] dễ nhận ở 64 px, cùng độ dày nét và bảng màu. Phần tiếp xúc ở [vị trí]. Không thêm chữ, bàn tay hoặc bụi. Để dư mép quanh vật cho xoay.” 

Tự chấm mỗi hình theo nhận diện, đúng góc, khoảng trống, có thể tách, đúng vai và giữ màu. Nếu không đạt, ghi lỗi cụ thể, sửa trước khi ghép.


## bo-cuc
### Dựng nền từ hành động cuối cùng

**Bước 1. Vẽ động tác bằng một câu.** Ví dụ “bàn tay bên phải kéo một viên chếch lên, những viên bên trái rơi xuống để lộ khe”. Đích cần thấy là khe. Do đó không gian phải đủ rộng về bên phải để tay tiến vào, có khoảng thấp để rơi và có lớp tối sau ngói. Nếu bắt đầu bằng yêu cầu “phố cổ đẹp”, AI có thể lấp kín cả ba vùng.

**Bước 2. Chọn đúng góc và tỉ lệ.** Khi cần đo khoảng cách, chọn chính diện hoặc từ trên như V3. Khi cần thấy lớp bên trong, dùng mặt cắt như V1/V4. Khi cần so màu, dùng mặt phẳng tối như V2. Khi cần vật cản sát tay, đặt máy gần như V6. Khi chuyển tỉ lệ, dùng một vật chung như kính lúp, đường viền, màu áo hay mái ngói. Đổi góc khi người xem cần biết điều mới.

**Bước 3. Chia khung mẫu.** Lấy gốc trên trái, x,y theo phần trăm. Dành y 0–15% cho trời hoặc chi tiết phụ, 17–30% cho thẻ ý hoặc khoảng nhìn, 30–66% cho phần diễn, 72–79% cho phụ đề cố định tâm y 1452, 76–85% cho kết quả nếu không vướng giao diện. Đây là lưới thử có thể phá khi cận cảnh. Để y dưới và mép phải ít thông tin quan trọng. Thử giao diện bán hàng trước khi cố định chỗ mũi tên.

| Nền | Đặc điểm nên giữ | Lớp cần tách | Khi nào đổi |
|---|---|---|---|
| V1 · mặt cắt | Đường biên nhấp nhô giữa khung, mô hồng dưới, trời có hạt trên | Trời, mô sâu, mặt trên, vết nứt, màng phủ, thợ, sóng | Đổi màu trời khi đổi thời điểm, giữ cao độ mặt mô |
| V2 · quán và sân khấu | Cửa sổ, tia nắng, cốc, bàn gỗ. Phần giải thích gần đen | Cửa sổ, ánh sáng, mặt bàn, cốc, hai đĩa, vùng giao | Cắt tối đúng lúc màu là thông tin chính |
| V3 · căn phòng và phép thử | Có vật làm chuẩn cỡ. Khi đo cạp, nền gạch hoa không chạy theo tay | Hoa văn lặp, hai vạch, hai tay, cạp, thân, mặt, dấu X | Đổi sang góc từ trên khi mời thử tại nhà |
| V4 · câu đố và tuýp | Bảng vạch đối xứng, hai đèn rọi. Tuýp ở nửa trái để nhãn mở sang phải | Chụp đèn và chùm sáng chung tâm, nghi phạm, lồng. Mỗi ngăn riêng | Quay lại đúng vị trí cũ lúc đưa đáp án |
| V5 · phố và tường | Mái ngói trên, gạch dưới, lồng đèn và xe ở mép | Nền vàng trống, đường bao răng, sơn, mặt, góc lật, tay và lăn | Lưu cùng camera cho trạng thái khô, ướt và bị cạo |
| V6 · mái | Nhìn xa đọc ra đôi môi, nhìn gần đọc được từng viên | Nhà, khe tối, hàng sau, viên quan trọng, hàng trước, bàn tay, bụi | Lặp đúng mô-đun ngói ở toàn cảnh và cận cảnh |

**Bước 4. Khóa phong cách.** Chọn một bảng mẫu do mình sở hữu với dáng người, kiểu mắt, nét viền, bảng màu, hướng sáng và cỡ phối cảnh. V1 phẳng hơn, V2/V5 có nhân vật đổ sáng mềm cạnh tranh vẽ viền, V3/V4/V6 nhiều đạo cụ hoạt hình có nét. Với lô đầu chọn V4/V6, nền pastel giảm tương phản, viền nâu đậm, tay và vật nhấn màu ấm. Ví dụ màu đề xuất #312329, #FFF0D2, #BFE7DB, #F4BA42, #E75C42, #10253B. Đây là bảng tái dựng, không khẳng định mã màu gốc.


## storyboard-5
# Đạo diễn 5.0 • Khóa ý trước chuyển động

## Vì sao đổi
Trong phim P/S 56,70 giây, các mốc cũ để răng chiếm sân khấu đến 36,08 giây và kéo đường chải từ 23,42 đến 32,10. Cả tên hoạt chất, mức thay đổi và thời gian bị phủ cùng một động tác. Không được dùng lại lịch này. Ví dụ răng trong examples chỉ là kiểm thử vật lý. Không đọc ví dụ trước khi chia cảnh. Không dùng một nhân vật hoặc một ảnh nền làm storyboard.

## Bước 1. Viết bản đồ ý
Đọc nguyên văn script.txt và ảnh. Tách mỗi câu thành ý độc lập khi đổi chủ thể, động từ, nguyên nhân, kết quả, con số có nghĩa, lựa chọn, giá hoặc hành động mua. Lập một dòng trên mỗi ý với các cột lời nguyên văn, người xem cần hiểu điều gì, vật chính, vật phụ, hành động nhìn thấy, hệ quả, không gian, cỡ cảnh, từ kích hoạt và dữ kiện cần xác thực. Cảnh phải trả lời ngay một câu hỏi, ví dụ “vì sao bị ố”, “loại nào cho mình”. Nếu phải đọc nhãn mới hiểu hành động, sửa hình. Hạn chế chữ giải thích. Không tạo thêm lời quảng cáo.

## Bước 2. Chọn hình theo câu hỏi
- Nỗi khó chịu cần nét mặt và nguyên nhân cùng khung. Nói ê buốt thì chạm, co mặt, nhói. Nói ít bọt thì macro hai bọt vỡ. Không kéo đau đớn qua đoạn thời gian.
- Thời gian cần trạng thái đầu, quá trình và kết cục. Lịch lật rồi cắt đối chiếu chỗ vẫn ố. Với nguyên nhân là trà, đặt người xem tại quầy đồ uống, nghiêng cốc, dòng chạm tới đâu vệt mới lan tới đó.
- Đổi lựa chọn thì cho tay đẩy vật cũ và đón vật mới. Đến tên hàng phải thấy mặt nhãn và đúng SKU. Phần cơ chế cắt vào kính phóng đại, chỉ diễn phần có cơ sở. Giới hạn cảnh chải vào cụm nói đánh hoặc chải. Nếu chỉ 0,7 giây thì lấy một lượt qua bề mặt. Không tua nhanh toàn bộ quy trình, cũng không dàn một lượt lên cả đoạn công nghệ.
- So hai biến thể thì đặt cạnh nhau để thấy điểm khác, sau đó chọn từng loại và minh họa đúng nhu cầu. Giữ mã màu nhất quán. Giá, giao hàng, số lượng, quà tặng lần lượt có cảnh riêng. Cho thấy túi khi lời tới túi, đừng cho hiện trước. Hành động cuối chỉ một hướng, đúng nền tảng và không che giỏ.
- Đừng biến mọi phim thành quảng cáo răng. Với chảo, “dính” là trứng bị kéo rách, “lau” là khăn chạm vệt dầu, “hai cỡ” là hai vành lồng nhau, “quà” là mở hộp. Với áo, “nóng” là nhân vật quạt, “thấm” là giọt lan trên sợi, “khô” là vệt co, “chọn cỡ” là thước dây chạm vải. Chỉ minh họa công dụng có trong brief.
- Mở bằng xung đột cụ thể trong khung đầu. Đặt lời hứa và trả lời trong cùng mạch. Không dùng chứng thực giả, số liệu tự chế, ưu đãi hết hạn hoặc đếm ngược giả. Nếu lời chủ dự án chưa xác minh phải ghi rõ bản thử, tách điều cần xác minh trước khi đăng. Không kết luận doanh số từ điểm thẩm mỹ.

## Bước 3. Giọng giữ vai trò đồng hồ
Đọc voice-5.md. Dùng các câu thu cuối cùng sau xử lý để kiểm âm. Đối chiếu từng tiếng, nhất là âm tiết tiếng Anh, tên thương hiệu, số và khoảng im giữa câu. Thay câu bị lặp trước khi căn cảnh. Dùng words.py trên WAV cuối, đối chiếu nguyên văn, không tự gắn checked khi chưa nghe. Thay đổi tiếng phải tính lại toàn bộ mốc sau nó.

## Bước 4. Cấu trúc thực thi
Dùng plan.json như hợp đồng gốc. Thêm shots theo examples/board.json. word bắt đầu từ 0, until loại trừ đầu ý sau. first bằng frame của word, riêng cảnh đầu bắt đầu ở 0. end bằng frame của until hoặc tổng frames. hit là lúc chạm theo anchorWord (mặc định word), sai số tối đa một khung. space, hero, action là bối cảnh, chủ thể và hành động riêng. line phải khớp đúng các tiếng. Nếu ngắn dưới 8 khung, dài trên 94 khung hoặc giữ cùng chủ thể và không gian trên 114 khung, tách lại hoặc ghi timingReason cụ thể theo nội dung. Đây là ngưỡng cảnh báo nội bộ. Đừng thay tên trường để lách. scripts/plan.py gọi shot_gate.py tự động.
Trong bản sao stage/scenes.js cài các hàm renderers theo thứ tự shots và gọi drawBoard(root,p,renderers) trong buildScenes. Mỗi hàm nhận (ctx,{f,local,sec,time,contact,shot,words}). Giữ các events để điều khiển tiếng, ảnh và mốc QC. Có thể dùng bộ dựng riêng nếu bọc bằng drawBoard. Vẽ từ thời gian tuyệt đối và tài nguyên đã tải. Cấu trúc stage giữ nguyên. Không cho renderer của cảnh cũ tự chạy ở cảnh mới. Đặt các Promise ảnh decode vào window.shotLoads trước buildScenes và chờ window.ready. Không gọi Date.now, Math.random hay setInterval. Thử scripts/shot_gate.py trên bảng đã có frame. Đọc motion-4.md khi cần vật lý. Đọc examples/board.json để xem cách chia, tuyệt đối không sao chép thời gian sang lời mới.

## Bước 5. Nhịp, màu và kiểm tra
- Cắt thẳng ở từ kích hoạt. Chuẩn bị 2–4 khung nếu động tác cần lực, chạm đúng từ, bật 2–3, ổn định 3–5. Thời gian còn lại dành cho phản ứng, mắt nhìn, trạng thái mới. Không dùng chuyển động tuyến tính suốt câu. Không bắt tất cả đồ vật nảy cùng lúc.
- Khảo sát 2 khung/giây, thu nhỏ 90×160 rồi đo trung vị (maxRGB−minRGB)/(maxRGB+1). V1–6 lần lượt 38,35,41,27,50,31%, bản Neon cũ 11%. Mục tiêu là phân tầng nền, tương phản màu nhân vật và độ rõ, không tăng saturation toàn phim. Thử quầy ấm cam, mái sọc kem đỏ, tiền cảnh gỗ, phòng xanh lam, công nghệ xanh đậm, điểm sáng trắng. Giữ bao bì trung thực, không nhuộm màu da. Đổi không gian theo ý. Chữ cần tương phản tốt trên mọi nền.
- Duyệt contact sheet tại 20%, 60%, 90% từng cảnh và ngay trước/sau từ khóa. Che chữ, tắt tiếng và mô tả ai làm gì, đã thay đổi ra sao. So mô tả với line. Nếu khác thì sửa hành động, không sửa nhãn. Xem tốc độ thực, rà cú cắt hụt, lặp tiếng, động tác kéo dài và đồ vật đến sớm. Kiểm ngược các mốc và đo MP4 sau mã hóa. Kiểm tra cấu trúc không thay thế kiểm nghĩa.
- Khi có dữ liệu thật, so hai mở đầu cùng lời và giá, xem tỷ lệ giữ 3 giây, rơi ở câu nào, lượt mở giỏ trên lượt xem và mua trên lượt mở giỏ. Phân biệt sức hút, mức hiểu và doanh thu.

## Tài liệu đã đối chiếu
- https://skills.sh/social-media-skills/skills/short-form-video-script — lập ba đường lời, chữ, hành động và trả lời mở đầu.
- https://skills.sh/melvynx/video-agent-skills/broll — lập chỉ mục tài sản theo vật thể và hành động, không tự quyết định cảnh thay người dựng.
- https://skills.sh/coreyhaines31/marketingskills/marketing-psychology — giảm số quyết định đồng thời, giải thích lý do chọn từng dòng.
- ugc-ad-scripts của mbfinotti — đối chiếu lời với bằng chứng nhìn thấy và chốt một hành động.
Các nguyên tắc đã được viết lại thành quy trình nội bộ. Không tải plugin hoặc kết nối dịch vụ ngoài để đọc các bước này.


## affiliate-story-director
> Ưu tiên 6.1. Áp dụng storyboard-5.md và voice-5.md. Không kéo cảnh minh họa qua ý khác. Nếu hướng dẫn cũ mâu thuẫn thì ưu tiên director-61.md.

# 1–3 · Đạo diễn từ kịch bản đã có

## Đầu vào

Kiểm kê ảnh theo SKU, màu, dung tích, bộ phận, mặt trước/sau, nội dung nhãn, hướng sản phẩm và hình mẫu người dùng muốn giữ. Nếu có nhiều sản phẩm và kịch bản, lập bảng ghép theo định danh trước. Mỗi mã có thư mục, diễn viên và phiên bản riêng. Không dùng số ảnh để suy ra số sản phẩm. Ghi rõ dữ kiện do người dùng nói, thông tin nhìn thấy và thông tin cần kiểm tra.

Giữ nguyên kịch bản đã giao trong script.txt. Chỉ chuẩn hóa dấu câu để đọc tự nhiên, cách phát âm số, đơn vị, chữ viết tắt và tên thương hiệu trong bản dành riêng cho giọng. Chỉ viết mới, rút gọn, thêm trò đùa hoặc thêm CTA nếu được yêu cầu. Thiếu đất để diễn thì kéo dài khoảng giữ hình hoặc đổi hình, không bớt lời. Đừng thêm lời nói ngoài kịch bản để tạo cảm xúc. Nếu một câu có vẻ là chỉ dẫn sân khấu, phân loại trước khi tổng hợp. Không đọc tiêu đề mục, mã cảnh và prompt.

## Cách suy nghĩ theo cảnh

Đọc một lượt và ghi cho từng vế: người xem hiện tin gì, điều sắp thay đổi là gì, mắt nên nhìn đâu, hành động nào làm thay đổi đó và hình cuối cần giữ là gì. Nếu hai câu cùng nói một cơ chế, giữ sân khấu và đổi trạng thái. Nếu chỉ có danh từ mới, thêm đúng vật cần thiết. Nếu động từ thay đổi cả quan hệ giữa hai vật, tách chúng thành lớp riêng. Nếu một câu khó vẽ, thử biến tính từ thành đại lượng nhìn thấy được.

- So sánh → cùng góc, cùng tỉ lệ, cùng điều kiện ánh sáng. Chỉ thay biến được so. Hai ô đối xứng nếu cần nhìn đồng thời.
- Tích lũy → dùng thước, ô, vết, lịch hoặc đường tăng dần. Giữ dấu vết cũ. Không tự gán con số khi lời không có số.
- Đảo ý → cho người xem kịp nhận ra trạng thái đầu rồi mới đổi nét mặt hay đóng dấu. Tiếng đùa phải trúng điều đối lập.
- Hành động có lực → viết rõ tác nhân, nơi chạm, chiều lực, độ trễ và biến đổi còn lại sau lực. “Tay bóp chai, thân chai lõm, giọt ra đầu vòi” cần ít nhất ba lớp và một lần đổi hình dạng.
- Khái niệm trừu tượng → chọn vật ví von có cùng quan hệ, viết rõ giới hạn. Giữ phép ví von từ nguyên nhân tới cách giải quyết. Không gán hình minh họa giả lập thành bằng chứng.
- Lợi ích → người xem phải thấy cách sử dụng hoặc thay đổi có cơ sở. Tránh chuỗi thẻ tính năng che sản phẩm. Giữ hình nhãn đủ lâu cho phép đọc ở khung 270 × 480.
- Kết → một hành động tại một thời điểm. Nếu có cả xem giỏ và gửi bạn, dùng hai đích. Không chỉ bừa góc đặt giỏ. Chỉ nối vòng khi khớp lời cuối và không mất tiếng.

## Chọn mẫu theo bài toán

Mở ảnh tham khảo V tương ứng, tra cùng hàng trong cues-6.json và phần chữ ở phan-tich-6.md. V1 cho chuỗi nguyên nhân và một lần quét. V2 cho hai đại lượng gặp nhau. V3 cho phép thử có tay và trò đùa sau khoảng chờ. V4 cho danh sách và câu hỏi có đáp án quay lại. V5 cho bề mặt đổi khi dụng cụ đi qua. V6 cho liên kết, đứt, hệ quả dây chuyền. Chọn một mẫu chính cho cấu trúc câu chuyện, mượn cơ chế phụ khi cần. Không rập khuôn nơi đưa sản phẩm hoặc số giây.

## Bản giao nội bộ

Mỗi cảnh có mã, đoạn lời nguyên văn, mục đích, vật chính, hình đầu, hành động chính, điểm nhìn, hình sau, cỡ cảnh, lý do chuyển, trạng thái nối, danh sách vật cần tìm và chứng cứ. Mỗi mục phải đủ cụ thể để một người khác có thể vẽ khung đầu và cuối. Ghi riêng các câu quảng cáo cần nguồn. Không giả tài liệu, biểu đồ, nhãn chứng nhận, xếp hạng, giá, cam kết hay kết quả y tế. Khi cần xác minh thì kiểm tài liệu chính hãng đúng mã. Nếu mâu thuẫn quan trọng không giải quyết được, nêu đúng câu còn vướng, không ngầm sửa nội dung đã giao.


## animation-choreographer
> Ưu tiên 6.1. Áp dụng storyboard-5.md và voice-5.md. Không kéo cảnh minh họa qua ý khác. Nếu hướng dẫn cũ mâu thuẫn thì ưu tiên director-61.md.

# 7 · Dàn dựng chuyển động theo voice

## Dựng từ điểm chạm trở ra

1. Dùng 1080 × 1920, 30 fps, gốc trên trái. Đọc đúng ví dụ trong references/phan-tich-6.md. Vẽ tư thế trước, tư thế ở hit và tư thế sau. Chốt vào bảng từng vật có điểm nắm ở đâu, vật đang che thứ gì và sau hành động cái gì thay đổi. Khi chưa thể chỉ ra thay đổi, bỏ hiệu ứng thừa.
2. Dựng nền xa, tiền cảnh, thân, mặt, tay sau, vật, ngón tay trước, lớp tác động, thẻ ý, cuối cùng phụ đề. Quan hệ cha–con theo cơ học. Tách camera → cơ thể → cánh tay → cẳng tay → ngón. Đặt lens và pose ở nhóm khác nhau để không ghi đè scale/rotation. Neo vai, khuỷu, cổ tay, khớp nắp đúng tọa độ. Không co giãn người như tấm cao su.
3. Canh hit theo âm nhấn, tính ngược lead và thêm tail có chủ đích. Xem ở 1× trước rồi 0,5×. Tua thẳng tới khung bất kỳ phải cho cùng kết quả như chạy từ đầu. Tắt vòng nhún mặc định. Mắt hướng đích trước tay 2–3 khung khi thích hợp. Khi nghe vấn đề, mặt phản ứng, khi tay diễn, máy đứng yên, khi chốt, thẻ mới bật.
4. Tạo nhiều pose cho hành động đổi tư thế. Tay kẹp và tay mở dùng lớp khác. Lúc cầm, vật và điểm nắm có cùng transform. Lúc thả, tính tọa độ thế giới của vật ở đúng khung đó, chuyển sang nhóm độc lập không nhảy. Kiểm tra theo khung trước, tại và sau lần thả. Không dùng tween di chuyển cả ảnh để giả vờ vật đang được bóp, lăn hoặc xé.
5. Tự dựng đoạn khó nhất trước trong bản thử nội bộ, nên có lấy đà, tác động, hệ quả và phụ đề. Nếu đoạn ngắn thì thử cả đoạn. Khi sai vì pose, sửa pose. Khi sai vì timing, chỉnh khung. Không xin duyệt hoặc lấy đoạn thử làm kết quả cuối.

## Công thức thử ở đầu ra 30 fps

| Loại | Phân bổ ban đầu | Cách kiểm |
|---|---|---|
| Nhãn V4 | Từ 28% tới khoảng 118% sau 2–3 khung, thu về 100% sau 3 khung nữa | Chỉ nhãn được gọi bật, nền ngăn sáng đồng thời. Không stagger đều |
| Lật ý | Dừng 2–4 khung trước chữ, mắt hoặc miệng đổi trước dấu khoảng 1–2 khung | Không lộ đáp án ở khung chuẩn bị |
| Ánh sáng V2 | Mỗi đèn tăng sáng trong 5–6 khung, hai tâm tiến dần, mặt nạ giao mở lớn | Bật đúng bên, vùng giao xuất hiện sau tiếp xúc |
| Kéo V3 | Kéo 12–16 khung, giữ theo cuối lời, mở ngón 2–3 khung rồi rút tay 6–9 khung | Đầu dây dính tay tới khi mở. Cạp hỏng còn võng sau thả. Hai vạch đứng yên |
| Phủ V5 | Con lăn đi nhiều dải trong khoảng 25–28 khung tùy lời. Giữ phần đã đi qua bằng hợp mask từ đầu tới thời điểm hiện tại | Không trắng trước con lăn, không xóa mắt. Lật góc bằng path và bóng riêng |
| Giật V6 | Tăng căng trước hit 4–8 khung. Tia tại hit 2–4 khung. Mảnh gần bung trước xa 1–3 khung. Bụi tan 6–12 khung | Ngói quay quanh điểm dính tới khi đứt. Giữ lỗ hổng sau khi bụi tan |
| Sóng V1 | Đường mép lượn đi qua khung khoảng 7–9 khung. Vật bị cuốn chỉ phản ứng lúc mép tới nơi | Giữ chữ ngoài nhóm sóng |
| Cận và hồi cảnh | Chốt tọa độ đích, ease chậm vào vật dẫn, match cut bằng đường bao chung | Mắt không phải tìm lại vật sau khi cắt |

Học cơ chế, không ép số khung ví dụ lên giọng mới. Khi hai nhấn gần nhau, giảm quãng đường và độ nảy, lược chi tiết trang trí. Giữ phần tiếp xúc, không làm hai kết quả trùng khi lời tách.

## GSAP, SVG và HyperFrames tích hợp

- Bản mẫu cung cấp một timeline paused duy nhất ở window.__timelines.main. Đặt tween tại F/30. Các phần phức tạp có timeline con khởi tạo không paused và chèn vào đúng offset tuyệt đối của timeline mẹ. Nhãn cue phải duy nhất. Một lớp chỉ có một bộ điều khiển cho mỗi thuộc tính tại một thời điểm.
- Dùng keys cho chuyển động có đường đi, label cho nhãn. Viết thêm nhánh xử lý cho từng tương tác cụ thể trong bản sao scenes.js. Không dùng hàm hẹn giờ, requestAnimationFrame, CSS animation tính theo đồng hồ thật, fetch lúc render, Math.random không seed hoặc hiệu ứng phụ thuộc khung đã chạy qua. Khởi tạo mọi lớp trước lúc render. Quỹ đạo từ t tuyệt đối. Dùng setter hoặc thuộc tính tween trực tiếp vì seek có thể bỏ qua callback.
- Bám tay bằng vector giữa điểm nắm và pivot của vật. Với tay dài hai đốt, nếu khoảng tới đích dài hơn tổng hai đốt thì dời vai hoặc đổi pose. Không kéo dài cánh tay. Với dây, dùng path bậc hai từ A tới B qua midpoint có độ võng. Với mảnh rơi, dùng x=x0+vx·t, y=y0+vy·t+g·t²/2 tới mặt va chạm. Tách trục xoay và bóng, chỉ nảy ở vật có tính đàn hồi.
- Đổi hướng mượt bằng sine.inOut, vào nhanh rồi hãm bằng power2.out, rơi tăng tốc bằng power2.in hoặc phương trình. Không dùng back.out chung với keyframe đã có overshoot. Đừng gắn bounce cho mọi lớp. Chuyển động phụ chỉ tồn tại nếu nó cho biết lực, hướng, kích thước hoặc thái độ.
- Lớp thẻ ý là phần minh họa, không làm thành phụ đề thứ hai. Thẻ có thể có bảng màu riêng ở cạnh chủ thể. Cấm che chữ gõ, logo, tay chạm và phần kết quả. Thẻ số liệu phải đúng tài liệu. Sử dụng nhạc nền theo director-62.md.


## director-6
# Sổ tay đạo diễn 6.2 cho Neon Medium

Đọc trước khi lập kế hoạch. Ưu tiên director-61.md khi có khác biệt. Mọi con số vị trí dưới đây tính trên khung 1080 × 1920. Không kế thừa số thứ tự từ, độ dài hay vị trí vật thể của phim mẫu sang kịch bản mới.

## 1. Lập bản đồ lời và hình

1. Đọc trọn câu. Gạch riêng vật thể, động từ, hệ quả và bằng chứng. Với mỗi cụm, viết một câu mô tả điều người xem phải chỉ ra được khi tắt tiếng. Chẳng hạn “chà sạch” cần thấy hai vùng khác nhau tại cùng thời điểm và công cụ ở biên giữa hai vùng.
2. Tách khi đổi chủ thể, cơ chế, kết quả, sản phẩm, giá hoặc hành động mua. Nếu cùng vật thể, nối trạng thái qua góc cận. Không dùng lại động tác cũ chỉ vì thiếu ảnh. Lập bảng cho từng shot gồm cụm nguyên văn, word, until loại trừ, anchorWord, khung đầu, khung chạm, hệ quả, khung cuối loại trừ, hero, space, nguồn ảnh, SFX, bằng chứng. Dựng theo words đã khóa. Lấy floor(giây × 30 + 0.5). Kiểm 100% từ thuộc đúng một cảnh, kể cả từ đệm.
3. Ở câu dài, thêm thay đổi có nghĩa trong cảnh. Ví dụ “nói thật” có phản ứng nét mặt, tới con số mới xuất hiện nhóm vật, tới từ chê thì nhóm vật đổ. Không trình bày tỷ lệ như thống kê khi chưa có nguồn. Chỉ chuyển sang cảnh chải ở động từ chải. Tới “sáng” dừng chải, cho thấy bề mặt. Tới “không ê” chuyển nét mặt. Tới “hai dòng” tách hai SKU. Tới tên từng dòng chuyển cận nhãn của đúng dòng. Giá, quà, thời hạn, người bảo chứng và tác dụng phải có căn cứ trước khi đăng.
4. Hook đầu tiên phải có hình dễ nhận ngay ở khung 0. Cho chủ thể chiếm gần trọn chiều ngang hữu dụng, lấy đà nhỏ, dừng rõ trong 4–7 khung. Đặt một cú phản lực vào đúng từ nhấn. Tránh cả màn hình chớp trắng. Giữ hình cũ đủ lâu để hình mới tiếp quản, kiểm cả giữa hai mốc. Không chờ từ khóa trên nền trống.

## 2. Giọng và nhịp

- Nếu đã có take được duyệt, lấy nguồn voice khô của dự án. Không đổi reference, không tạo lại cả đoạn khi chỉ cần tăng âm. Với câu mới dùng VoxCPM2 và references/nam51.wav. Nam Bắc trẻ, nói gần mic, rõ phụ âm, trêu nhẹ. Tăng lực ở tiếng đầu và động từ, hạ cao độ cuối câu. Không hét đều. Ví dụ cách diễn “Đánh thì Ê BUỐT” có nhịp chuẩn bị ngắn, dồn vào “ê”, nhả gọn “buốt”. Chỉ ghi chú ở bảng diễn, không cho TTS đọc ký hiệu.
- Nếu lặp âm, nuốt âm, sai dấu hoặc vấp tên, thử lại riêng cụm với 2–3 seed và cùng reference, giữ vế trước/sau làm ngữ cảnh. Nghe hai đầu chỗ nối. Chọn theo độ rõ trước, sau đó mới đến độ gắt. Nếu chỉ có im lặng thừa, đo silencedetect=n=-41dB:d=0.16 trên voice khô. Duyệt từng khoảng, chừa khoảng thở tự nhiên, chỉ cắt phần giữa, fade 2–5 ms ở biên im. Cấm xén đầu chữ nhỏ hoặc cắt hàng loạt theo ngưỡng. Chạy lại words.py, nghe và cập nhật toàn bộ lời, events, shots, SRT sau cắt. Không đánh dấu checked chỉ vì ASR đã chạy.
- Đưa voice.wav đồng bộ vào audio. Lệnh mix.py không đối số chuẩn bị độ dài, mix.py effects mới xử lý giọng và ghép lần cuối. Lọc trầm, giảm đục 290 Hz, tăng nét 2,9 kHz, nén 3:1 rồi giới hạn đỉnh ở tần số lấy mẫu gấp bốn. Không xử lý lại master đã nén. Khi tái dùng mức SFX 6.2, script cộng 8,5 dB trước giới hạn. Đặt transient theo giây trong tệp gốc. Dùng cue theo id sự kiện hoặc word theo chỉ số tiếng, chọn đúng một trường. Ví dụ {"word":4,"file":"audio/pop.wav","transient":0.012,"gain_db":-15}. Từ nhấn ưu tiên giọng, hạ riêng hiệu ứng nếu che tiếng. Chỉ dùng file có quyền sử dụng, có nhạc nền đi kèm.
- Kiểm MP4 đã mã hóa bằng scripts/audio_check.py. Mục tiêu tham khảo −11,5 đến −9,3 LUFS-I, đỉnh thật ≤ −1 dBTP. Nếu quá cao giảm limit trong bản sao mix.py, nếu phụ âm vỡ quay về nguồn trước compressor. Luôn nghe trên loa nhỏ và tai nghe, đối chiếu các tên và số. Phân biệt lệch âm khi mã hóa với vấp trong câu gốc.

## 3. Dàn cảnh và màu

- Xây ba lớp theo nội dung. Nền cho biết nơi xảy ra hành động, trung cảnh chứa vật chịu lực và dụng cụ, tiền cảnh chỉ giữ các giọt hoặc mảnh cần thiết. Lấy màu từ nhãn. Chọn cặp nóng/lạnh cho hai trạng thái, thay cả sáng tối. Giữ màu da, răng và SKU trung tính. Ví dụ cảnh bực dùng nền cam đỏ với bóng mận và điểm vàng. Cảnh sạch dùng chàm, lam sáng, bọt trắng, vài điểm vàng. So ở kích thước điện thoại và ảnh xám. Nếu mất biên, đổi độ sáng phía sau vật trước khi tăng bão hòa.
- Tiêu đề Poppins Black 900, x=540, y=414, rộng tối đa 916. Phần bóng rộng 0,37 em và bóng gần 0,13 em. Không stroke. Không đặt từ có nghĩa lên khu vực thanh tìm kiếm. Kiểm preview TikTok thực nếu có, giao diện thay đổi theo máy. Phụ đề giữ tâm 1452, rộng tối đa 822, không phóng cùng máy quay.
- Với bố cục cũ lấy tâm (540,760), thử zoom6=1.18, down6=85 trên shot. Nếu có hai sản phẩm thử 1.09. Với cận cảnh tự vẽ dùng zoom6=1, down6=0. Kiểm hình chính trong vùng x=60–1020, y=500–1360, không cắt nắp, mặt hay giá. Điều chỉnh theo hình thật. Tách nền bằng save, resetTransform, vẽ nền phủ khung rồi restore. Vẽ chữ sau khi restore. Giữ khoảng trống bên phải cho nút nền tảng. Đặt CTA ngoài phụ đề và cách mép dưới.

## 4. Mô phỏng tương tác

Mọi hiệu ứng phải trả lời được ba câu. Vật nào tác dụng lực, điểm chạm ở đâu, điều gì còn lại sau khi dụng cụ rời đi? Viết một hàm điểm chạm theo thời gian chuẩn hóa. Dùng chính hàm ấy cho đầu công cụ, vùng biến đổi, hạt và mốc âm. Không tính đường đi riêng cho mặt nạ. Chặn vào biên vật và thời gian tiếp xúc.

| Trường hợp | Trước chạm | Tại chạm | Sau chạm và lỗi phải loại |
|---|---|---|---|
| Chải, lau | Vết bám rõ, chổi đúng chiều | Đầu lông nén, chà hai lượt, vài vụn và bọt văng theo tiếp tuyến | Vệt sạch tồn tại, vùng xa còn nguyên. Cấm trắng toàn bộ theo đồng hồ |
| Rót | Miệng cốc quay quanh tay cầm | Tia rơi từ miệng, giọt đầu chạm mới loang | Vệt theo trọng lực, dừng rót còn giọt cuối. Không cho màu đổi trước tia |
| Va đập | Lấy đà ngược hướng | Chùng 1–2 khung theo trục lực, tiếng chạm đúng khung | Bật lại yếu dần, bóng đổ đi cùng vật. Không rung phụ đề |
| Cơ chế phóng đại | Giữ bối cảnh và vật thật | Vòng kính theo điểm cần xem | Hình cận giải thích đúng cơ chế, quay lại vật thật. Không dùng ảnh tĩnh thay toàn đoạn |
| Thay SKU, giá và quà | Vật cũ đang hiện | Vật mới đẩy vật cũ, nhãn mới rõ ở từ neo | Quà chỉ bật khi được nhắc, ổn định đủ đọc. Không tự tạo mã giảm giá |

Xem examples/brush6.js và hook6.js cùng assets/impact6.js. Đây là đoạn trích để đọc cùng hàm vẽ của dự án. Thay words theo chỉ số thật. AA6.trail(ctx,point,p,width,color) dựng lại vệt từ đầu tới p mỗi lần tua. AA6.spray(ctx,point,sec,duration,count) sinh hạt xác định theo vị trí trước đó, chỉ trong thời gian có lực. AA6.shock(contact,amp) trả chuyển vị giảm dần, áp vào vật hoặc camera cục bộ. Biên độ tham khảo 10–24 px cho cú mạnh, không cộng dồn qua các cảnh. Bọt nhỏ, viền tương phản, rơi trong khoảng 0,2–0,43 giây. Kiểm lại hạt không xuyên qua vật tiền cảnh.

## 5. Render và nghiệm thu

1. Tạo job mới để tránh setup giữ bản JS cũ. Đọc references/van-hanh.md. Lấy thời lượng thực từ PCM, 1470 mẫu stereo mỗi khung 30 fps. Chạy render.py trong job bằng Neon Medium. Không tự nhận đã chạy model dựa trên tên tệp.
2. seek2mp4 dùng --seek custom --subframes 8 --shutter 0.44 --atlas --workers 1 --preset fast --qp 11. Đây là tám mẫu thời gian. Runtime vẽ đúng một lần cho mỗi mẫu. Không lồng vòng 4× cũ. Giữ tọa độ thập phân, chỉ làm tròn chỉ số khung đổi chữ và cảnh. Cache nền tĩnh, decode ảnh trước. Nếu atlas lỗi, thử lại bỏ riêng --atlas, giữ x8. HyperFrames chỉ dùng chẩn đoán khi cần, không ghi nhận là bản đạt x8.
3. Đo riêng thời gian render hình và toàn quy trình. Duyệt các khung trước, đúng, sau chạm một khung và sau 9 khung, thêm 25%, 50%, 75% khoảng giữa các cú. Tua ngược. Nếu khu vực chính chỉ còn nền, kéo vật cũ đến gần lúc vào của vật mới. Nếu vệt đi trước lông, sửa point và bề rộng chổi. Nếu giật, kiểm giá trị liên tục và hướng vận tốc lúc nối trước khi tăng blur.
4. So ảnh trình duyệt với MP4, nghe lại âm đã nén, kiểm tiêu đề ở tâm và phụ đề không tràn. Nếu đổi voice, làm lại mốc từ. Nếu chỉ đổi gain không làm thay đổi số mẫu thì giữ mốc. Giao MP4 và SRT gõ chữ. Báo model, phông thực tế, số khung, LUFS-I, true peak, sai lệch do mã hóa và phần chưa kiểm. Không suy ra hiệu quả bán hàng từ kiểm kỹ thuật.


## director-61
# 6.2 • Cách đạo diễn theo âm thanh và vật liệu

Đọc sau director-62.md. Khi được giao cập nhật skill, chỉ sửa tệp. Không mở Antigravity, không gọi model hoặc dựng thử nếu chưa có yêu cầu làm video. Khi người dùng tự dựng trong Antigravity, để Neon Medium thực hiện quy trình bên dưới.

## 1. Giữ đúng người, thay lực diễn
Khóa VoxCPM2 với references/nam51.wav. Nam Hà Nội trẻ, đối thoại trực diện, lớn tiếng, bức xúc như đang cãi nhau, có duyên, không đều giọng. Chĩa lời cà khịa vào tình huống. Một cú bật mạnh phải có khoảng dịu ngay trước hoặc sau. Bắt đầu gần như lập tức, nhấn mạnh nguyên âm mang nghĩa, giữ dấu, cắt gọn đuôi nhưng không xén âm cuối. Không dùng tăng gain để thay cho diễn xuất. Nếu mở câu vẫn lờ đờ, thu lại chính vế đó với cùng mẫu, không đổi người nói.

| Nhịp | Hướng diễn | Điều xảy ra trên hình |
|---|---|---|
| Mở, chất vấn | Vào thẳng, bật phụ âm, lấy một tiếng làm đỉnh, hạ ngắn ở đuôi | Người và vật hiện sẵn, cú dừng trúng âm nhấn |
| Kể khó chịu | Dồn hai vế ngắn, vế cuối bật cao rồi hạ nhanh | Mỗi vế đổi trạng thái hoặc đối tượng |
| Đảo ý | Nén giọng nửa nhịp rồi sáng giọng, bất ngờ thật | Vật cũ bị đẩy đi khi vật mới đến, không để trống |
| Tên, số và điều kiện | Hãm ngay trước tên, phát rõ từng âm, nhấn đơn vị | Số, giá và quà tách riêng theo lúc đọc |
| Trình diễn | Dứt động từ, sáng giọng khi ra kết quả, nhẹ ở phản ứng | Chạm, biến đổi cục bộ, phản quang, nét mặt đúng trình tự |
| Chốt | Dồn lực vào động từ, cuối câu quyết đoán, không hụt hơi | Nhấn nút đúng lời, không rung chữ |

Dùng examples/take.json cho câu mới. Nếu có giọng khô tốt, không cần tổng hợp lại. Chọn điểm nhấn theo văn cảnh trong plan.json, ví dụ "accents61":[{"word":1,"st":1.1,"db":3},{"word":2,"st":-0.65,"db":-1}]. word tính từ 0 theo bản lời hiện tại. st là nửa cung, db là mức tăng cục bộ. Bắt đầu 0,5–1,2 nửa cung và 2–3 dB, từ móc câu tối đa 1,8 và 5. Đặt vế nghỉ thấp hơn một chút. Không đổi thanh điệu tiếng Việt. Nếu cảm giác máy hoặc sai dấu, bỏ chỉnh st của từ đó, giữ diễn gốc hoặc thu lại. Không chép số thứ tự từ của dự án mẫu.

Trong môi trường giọng đã chạy setup.py --voice, đặt WAV khô 44.100 Hz hai kênh giống nhau tại audio/dry.wav. Lập plan bằng bản khô rồi chạy ở thư mục job:
~~~powershell
& $Vox -B -X utf8 "$S/scripts/direct61.py" audio/dry.wav plan.json audio/voice.wav
~~~
Chỉ chạy khi có accents61, đầu ra phải là tên mới. Nếu không cần chỉnh cao độ, dùng giọng đã duyệt trực tiếp làm audio/voice.wav. Praat PSOLA chỉ uốn phần hữu thanh và cân lực theo từ, giữ nguyên số mẫu. Không chạy hai lần. Khi thiếu thư viện, cài praat-parselmouth==0.4.7 trong môi trường .vox. Kiểm phát âm, không dùng ASR để tự ý đổi chữ. Nếu vấp, thu lại vế lỗi. Nếu chỉ nghỉ dài, cắt giữa khoảng im, giữ đầu cuối và đo lại tất cả mốc.

Mix.py ưu tiên độ rõ giọng, tăng mức SFX có kiểm soát. Mốc tham khảo −10,5 LUFS-I, true peak sau AAC không quá −1 dBTP. Script đo AAC thử và hạ cục bộ đỉnh vượt ngưỡng trước khi xuất master. Không nén lặp. Nếu tiếng rách, xì hoặc hụt, giảm đầu vào, không ép tới chỉ số. Đo lại file cuối bằng audio_check.py. Nguồn tham khảo cho chỉnh giọng https://www.fon.hum.uva.nl/praat/manual/Manipulation.html

## 2. Mốc ảnh người dùng

Trên ảnh 720 × 1280, tâm vạch xanh khoảng y=276 và đỏ y=968. Nhân 1,5 cho khung 1080 × 1920. Tiêu đề Poppins Black tâm mực chữ (540,414), kể cả dấu, chiều rộng tối đa 916, hai bóng lớn, không stroke. Phụ đề máy đánh chữ tâm hộp (540,1452), rộng tối đa 822. Cấm dịch đáy cũ thêm lần nữa. Không vẽ vạch. Giữ góc nghiêng và tốc độ gõ như trước. Khi đổi kích cỡ khung 9:16, dùng cùng tỉ lệ cho ảnh và chữ. Tách hai lớp chữ khỏi rung và camera. Không đặt logo, ánh lóe, CTA hoặc vùng chạm trong dải 340–490 và 1385–1520. Điều chỉnh vật, không tự dời chữ. Cảnh có hai thông tin dùng headline.text và headline.word cho vế đầu, headline.thenText và headline.thenWord cho vế tiếp. Ví dụ giá xuất trước, chỉ bổ sung freeship khi đọc tới freeship.

## 3. Ánh sáng có nguyên nhân

Đọc assets/light61.js, examples/brush6.js và examples/material61.js. Cả ba lớp phải được dàn riêng. Nền xa có nguồn sáng lệch, khối mờ và bokeh ngoài vùng nhìn. Chủ thể nét có vùng sáng chính, cạnh phản xạ và vùng khuất. Hiệu ứng tiền cảnh chỉ xuất hiện từ một hành động. Chọn hướng đèn xuyên suốt cùng bối cảnh. Không phủ một màu lên toàn phim.

- Lớp xa vẽ một lần lên canvas dư biên 40–60 px, làm mờ 8–14 px trên canvas đích rồi cache. Tách vật và chữ trước khi làm mờ. Nền dịch chậm khoảng 1/5 vận tốc camera. Gọi L61.light(g,time,strength) sau nền và trước nhân vật. WebGL2 tính tấm ánh sáng bằng fragment shader ở 360 × 640, tái sử dụng giữa các lần seek. Xem L61.backend. Nếu trình duyệt chỉ chạy 2d thì ghi rõ là fallback và kiểm lại ánh sáng. Không tạo context mới mỗi frame.
- Đoạn khó chịu dùng ấm, bóng nâu tím, cường độ khoảng 0,25–0,35. Đoạn công nghệ dùng xanh lạnh 0,4–0,55. Cảm giác sạch dùng viền lam sáng, giữ màu trắng có vùng xám xanh để thấy vệt phản quang. Giá có nền đậm và ít hạt. Không đổi màu bao bì. Thử tắt lớp ánh sáng, nếu chủ thể dễ đọc hơn thì giảm lớp ấy.
- Bề mặt bóng như men, kim loại, chai dùng dải sáng chéo chạy một lần trong 6–11 khung, cắt đúng silhouette. Hướng chạy theo hướng vật hoặc đèn. Vải, giấy, da dùng bóng tiếp xúc mềm, không quét như kim loại. Nước có giọt tách theo vận tốc, không phát sáng cả màn hình. L61.enamel(g) dùng sau khi vẽ đường bao răng ở hệ tọa độ cục bộ ví dụ, trước khi beginPath khác. L61.gloss(g,path,x,y,w,h,u) nhận mặt nạ Path2D và u tăng 0–1 theo thời gian liên tục. L61.star chỉ lóe ở cạnh nhận sáng rồi tắt. Không che nhãn, không lặp vô hạn. Nguồn https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/Tutorial/Lighting_in_WebGL
- Ví dụ chải răng, ở “đánh” đầu lông chạm, vệt sạch theo dấu tích lũy trên bề mặt. Tới “sáng” kết thúc chà, bắt đầu phản quang. Tới “bóng” lóe cạnh. Tới “không ê” nhân vật giãn mặt. Không dùng lớp sáng thay cho việc làm sạch. Tái dùng nguyên tắc cho đồ gia dụng, mỹ phẩm hoặc vải theo vật liệu thực tế.

## 4. Sai số và quy trình sửa

Khóa giọng trước. Tạo bảng cụm lời, tiếng neo, mốc phát âm, frame, vật tác động, vật nhận, biến đổi thấy được, âm chạm, kết quả lưu lại. Lấy frame=floor(t×30+0,5). Mỗi khung có 1470 mẫu ở 44,1 kHz. Chọn neo là thời điểm phát âm đã nghe kiểm, không suy ra theo độ dài chữ. Tách lấy đà khỏi va chạm, để kết quả kéo dài tự nhiên. Không để chậm vài khung do tween bắt đầu từ tỷ lệ 0 ngay tại điểm phải thấy. Đưa trạng thái nhận diện được đến đúng khung neo. Dùng contact=(moment-hit)/30, cùng tọa độ cho mask, công cụ và hạt. Giữ motion x8 như cấu hình đã tích hợp.

scripts/sync61.py kiểm toàn bộ khung từ, sự kiện, tiêu đề hai nhịp và shot. Sai một khung ở neo thì dừng. Nếu cần độ trễ vật lý, mã hóa ở đuôi chuyển động, không bù trễ mốc lời. Sau render do người dùng giao, xem frame −1, 0, +1, +3, +9 đối với mỗi động từ và xem ngược. Đo lệch bằng khung thực nhìn thấy trừ khung đích. Sửa từng sai lệch ở hàm chuyển động, không dịch cả clip. Kiểm thêm khoảng giữa hai động tác, phụ đề không che vật, ảnh không hở nền khi zoom. Nếu đổi voice thì tính lại các mốc theo tiếng mới. Số khung chuẩn không chứng minh lời được hiểu đúng. Chỉ xác nhận 100% số mốc đã kiểm khi có bằng chứng đủ, luôn báo riêng mốc chưa nghe hoặc chưa xem.


## director-62
# Animation Affiliate 6.2 • Sổ tay cho Neon Medium

Đây là tài liệu ưu tiên về lực, âm và nhạc. Các mô-đun 6.1 tiếp tục quy định mốc chữ, giọng nam, ánh sáng và cách kiểm. Yêu cầu cập nhật bộ skill không kích hoạt sản xuất. Chỉ thực hiện dựng khi người dùng giao dự án video. Không gọi dịch vụ trả phí. Không đưa nhạc của clip tham khảo vào phim mới.

## 1. Bắt đầu một dự án

1. Dùng thư mục job mới. Chạy setup.py JOB --prepare theo references/van-hanh.md. Kiểm stage có impact62.js, light61.js, shot_runtime.js, layout.htm và audio có tám WAV. Giữ music/ bên cạnh scripts/ trong thư mục cài. Mọi đường dẫn căn theo bộ skill và job, không phụ thuộc ổ đĩa hay tên tài khoản.
2. Khóa lời và nam51. Tách từng câu thành điều người xem cần hiểu, tiếng nhấn, vật nhận lực, dấu vết và phản ứng. Mỗi ý phải có hình giải thích. Ghi trước âm nào mang tên, giá, số, điều kiện, phủ định. Không để cú nổ hoặc nhạc che chúng.
3. Chốt voice.wav khô. Căn thời gian thực rồi tạo plan.json và effects.json. Khi chỉnh tốc độ hay cắt lặng, đo lại toàn bộ mốc. Giữ 30 fps, 1470 mẫu/kênh/khung, x8 và shutter 0,44. Giọng là đồng hồ, nhạc là lớp đệm. Không dịch chữ, va chạm hoặc phụ đề để chạy theo trống.
4. Thêm trường minh họa bên dưới vào đúng đối tượng. Đổi chỉ số theo lời thật. Tài liệu examples/board.json cho cấu trúc. examples/sfx-library62.json là danh mục nguồn, chưa phải danh sách cue.
5. Mỗi hàm vẽ nhận contact theo giây từ khung chạm, sec từ đầu cảnh và time tuyệt đối. Gọi AA62.backdrop hoặc nền tự thiết kế trước vật. Shot runtime tự thêm chuyển động máy. Chính hàm vẽ phải tạo tương tác, không chỉ dựa vào zoom.
6. Khi có lệnh dựng, render.py gọi mix tạm lấy độ dài, plan, sync61, mix có SFX và nhạc, kiểm sân khấu, xuất hình, xuất MP4, đối chiếu, đo âm và tạo SRT. Không dùng bản mix tạm làm file giao.

## 2. Quyết định mức lực

Đọc câu bằng giọng đã khóa rồi chọn một thay đổi chính cho mỗi cụm. Cú mạnh cần thấy rõ vị trí trước, va chạm và hậu quả. Nếu bỏ âm mà chỉ thấy cả khung rung, hãy sửa vật trước. Nếu mọi từ đều được nhấn, hạ các nhịp nối để cú chính nổi lên.

| Mục đích | power | Cách diễn | Âm |
|---|---|---|---|
| Mở bất ngờ | 1,05–1,25 | Vật đã thấy ở khung đầu, lao ngắn, chặn ở từ móc câu, phản lực trái hướng | Thud hoặc zap, tránh chồng cả hai |
| Phản bác, lỗi bất ngờ | 0,8–1,05 | Vật bật ngược, mảnh văng từ chỗ chạm, gương mặt phản ứng sau 1–3 khung | Pop hoặc zap |
| Chà, rót, kéo | 0,35–0,65 | Chuyển động liên tục, dấu tích lũy, nước theo quán tính | Scrape, splash theo đúng vật liệu |
| Giới thiệu sản phẩm | 0,65–0,9 | Đổi vật bằng chuyển động có hướng, nhãn rõ, phản sáng trên cạnh | Whoosh dừng tại lúc vào vị trí |
| Cơ chế, so sánh, tên | 0–0,35 | Dừng máy để đọc, nhấn vùng nhỏ, khóa chữ và tỷ lệ | Click nhỏ hoặc im |
| Kết quả | 0,65–0,95 | Hành động dừng, ánh sáng chạy một lượt rồi lóe sát biên | Shimmer trúng chữ chỉ kết quả |
| Giá và quà | 0,55–0,85 | Tách giá, phí vận chuyển và quà theo tiếng. Một nhịp một ý | Thud cho giá, pop cho quà |
| Chốt | 0,7–1,0 | Một lần nhấn, nhả, giữ nút rõ và chừa vùng phụ đề | Click, không lặp dồn |

### Cấu hình từng shot

~~~json
{"impact62":{"x":540,"y":820,"power":1.12},"musicRole":"hook"}
~~~

x,y nằm trong hệ tọa độ vật trước biến đổi máy. Dùng điểm va chạm, không mặc định tâm màn hình nếu vật lệch. Mặc định power 1,16 ở cảnh đầu, 0,54 ở cảnh sau. Khoảng hợp lệ 0–1,35. Chọn 0 cho cảnh đã có máy quay riêng. Tắt cú máy nếu rung làm mất nét chữ hoặc nhãn. Không lồng thêm một cú AA6.shock toàn cảnh vào cùng thời điểm.

- Khung −4 đến −2, vật lùi nhẹ 3–6% ngược hướng, giữ điểm tựa. Không cho kết quả xuất hiện trước từ. Nếu mốc ở đầu shot, bắt đầu ngay tư thế chạm.
- Khung −1 đến 0, tăng vận tốc, đầu dụng cụ chạm chính xác biên vật. Khung 0 phải nhận biết được hành động. Có thể kéo dài đường di chuyển trước cú chạm nhưng không dịch mốc.
- Khung 0 đến +2, nén theo trục lực và nở ngang ở vật mềm. Vật cứng giữ tỷ lệ, chỉ truyền phản lực sang giá đỡ, camera hoặc mảnh vụn. Không bóp méo vỏ hộp, logo và mặt người.
- Khung +2 đến +6, bật ngược yếu dần. Hạt xuất phát từ chỗ chạm, đi theo hướng lực và chịu trọng lực. Khung +7 đến +12, giữ kết quả để mắt nhận ra. Nếu vế tiếp đến sớm, bớt đuôi và hạt, giữ điểm chạm.
- Dùng AA62.body(g,x,y,contact,power,draw) bọc hàm vẽ vật mềm. AA62.burst(g,x,y,contact,power,color,angle,spread) dùng radian, không phát trước contact. Xem examples/action62.js. Chỉ dùng tia ở tác động thích hợp. Chà răng dùng AA6.trail và AA6.spray theo một hàm điểm chạm, bóng men dùng L61.gloss và L61.star. Với vải chỉ uốn và đổ bóng. Với nước dùng tia và giọt. Với bột dùng đám nhỏ rơi nhanh. Không lấy một vụ nổ thay cho mọi phản ứng.

## 3. Chiều sâu và nhịp thị giác

Nền phải trả lời được bối cảnh sử dụng. Ví dụ nhà tắm dùng gạch và mặt gương mờ, nhà bếp có mặt bàn và bóng ở chân sản phẩm. Dùng ảnh phù hợp theo mô-đun mỹ thuật. Khi cần phông đồ họa gọi AA62.backdrop(g,time,true) cho ấm hoặc false cho lạnh. Nền riêng phải g.save(), g.resetTransform(), vẽ phủ toàn khung có dư biên, g.restore(). Đặt lớp xa mờ 8–14 px một lần rồi cache, chuyển chậm bằng khoảng 1/5 lớp chính. Tạo bóng sát chỗ đặt vật và bóng rộng phía xa. Để trống vùng chuyển động. Vật tâm nét, tiền cảnh rất ít, không để hạt che chỗ chạm.

Dùng nóng cho vấn đề, lạnh sạch cho giải pháp nếu hợp màu hàng. Chọn một hướng đèn và giữ nó khi cắt cận. Hạn chế halo trên nền trắng. Nếu tắt hiệu ứng mà đọc nhãn dễ hơn, giảm cường độ. Giữ tâm chữ chính (540,414), tâm phụ đề (540,1452). Không rung, dịch hoặc làm nhòe hai lớp đó. Kiểm khung co nhỏ nhất và nở lớn nhất, nhất là khi đưa tâm cú máy sang một cạnh.

## 4. Giọng và hiệu ứng

Giữ VoxCPM2 và references/nam51.wav. Mở nhanh, ngực chắc, dứt âm đầu, có đoạn gắt như tranh luận rồi hạ ngắn để lấy đà. Từ bực chuyển sang thích thú khi giải pháp xuất hiện, chuyển sang rõ ràng ở giá và điều kiện. Đừng để mọi âm tiết cùng biến thành hét. Với bản khô tốt, giữ người nói, xử lý từng cụm bằng direct61.py như tài liệu 6.1. Không lạm dụng cao độ, không xén dấu, không dùng nhạc để che vấp.

Giọng được tăng thêm 1,6 dB trước giới hạn so với 6.1. SFX được cộng 8,5 dB vào gain_db, tăng thêm đúng 4 dB so với cấu hình 6.2 trước khi sửa (+4,5 dB). Đây là thay đổi đầu vào. Không hứa mức âm cuối tăng bằng đúng số đó. Không cộng thêm cùng mức bằng tay. Nếu nguồn đã nén, lấy lại stem khô. Nếu chữ bị vỡ hoặc chói, sửa take và mức đầu vào, không ép limiter.

~~~json
[{"word":1,"file":"audio/sfx_thud.wav","transient":0.0054,"gain_db":-12}]
~~~

Chọn đúng một word hoặc cue. Dùng chỉ số tiếng bắt đầu từ 0 hoặc id trong events. Đặt đầu file tại hit × 1470 trừ transient × 44100 đã làm tròn. Khóa phần tiếng rõ nhất, không khóa khoảng im đầu file. Nếu tràn trước 0 chỉ cắt phần thừa. Không kéo cả timeline. Kiểm âm cọ có kéo qua câu sau không. Hạ 2–4 dB riêng cue nếu chữ bị lấp. Không tăng toàn bộ nhạc để sửa một tiếng nhỏ. Để khoảng trống sau cú mạnh. Không gắn click vào từng chữ phụ đề.

## 5. Nhạc nền hỗ trợ lời nói và niềm tin

Nhạc gốc 32 giây trong music/ tạo riêng bằng Sound. Brief hướng tới funk-pop không lời 120 BPM, bass gọn, guitar ngắt, phím điện và nhịp nhẹ. Đây là định hướng sáng tác. Không tự kết luận từng phách trong WAV chính xác 120 BPM. Giữ file .dat đi cùng WAV. Không cần tài khoản nhạc hay cài skill nhạc khác để trộn tệp này.

Nghiên cứu [Kellaris, Cox và Cox](https://journals.sagepub.com/doi/10.1177/002224299305700409) cho thấy độ thu hút của nhạc và mức phù hợp với thông điệp cùng ảnh hưởng đến cách người xem tiếp nhận quảng cáo. [Nghiên cứu trên Acta Psychologica](https://www.sciencedirect.com/science/article/pii/S0001691824002105) ghi nhận ý định mua cao hơn với nhạc vui trong thí nghiệm, trong khi một số thước đo ghi nhớ lại tốt hơn với nhạc buồn. Không suy diễn thành một BPM bảo đảm uy tín hoặc đơn hàng. Cách áp dụng ở đây là để nhạc tạo đà rồi nhường chỗ cho bằng chứng, tên và giá.

~~~json
{"sound62":{"music":true,"bedDb":-25,"dips":[{"word":1,"db":5}]}}
~~~

Đây là trường cấp gốc của plan.json. Nếu bỏ trống, nhạc vẫn bật. bedDb là mức RMS của giường nhạc trước khi hạ theo lời, cho phép −36 đến −20. Bắt đầu −25. Khi nói dày, dùng −27 đến −29. Chỉ tắt bằng music=false nếu chủ dự án yêu cầu. Script lọc trầm dưới 65 Hz và nhường dải quanh 2,4 kHz cho phụ âm. Tự nối theo độ dài lời, làm mềm hai biên, vào 65 ms và ra 290 ms, không kéo dài video. Kiểm chỗ nối ở giây 32, 64 nếu có. Nếu thấy chỗ đổi vòng rõ, ưu tiên đặt đoạn đó vào nhịp chuyển cảnh bằng cách chọn điểm bắt đầu nhạc phù hợp trong bản sao làm việc. Không sửa thời điểm lời.

| musicRole trên shot | Mức tương đối | Dùng khi |
|---|---|---|
| hook | −2 dB | Câu đầu mạnh, nhạc không giành tiếng đầu |
| body | 0 | Kể vấn đề, tạo đà |
| proof | −2,5 dB | Cơ chế, thử thật, tên sản phẩm, bằng chứng |
| lift | +1,4 dB | Cú chuyển sang kết quả vui, không che nhãn |
| price | −3 dB | Đọc số, điều kiện, phạm vi ưu đãi |
| cta | −1,2 dB | Hành động cuối, giữ âm kết gọn |

Nhạc tự hạ thêm tối đa 5 dB khi có giọng và 2,2 dB khi có SFX. Dùng dips 3–6 dB cho từ cần nghe tuyệt đối rõ, tối đa 9 dB, trong khoảng năm khung mỗi phía. Không phủ dips lên mọi chữ. Với mỹ phẩm cao cấp hoặc giải thích kỹ thuật nghiêm túc, dùng proof và mức thấp, giảm tia và cú máy. Với hàng gia dụng vui, dùng lift lúc cho thấy kết quả. Không dùng nhạc hào hùng hoặc tiếng đếm ngược để tạo cảm giác bằng chứng hay khan hiếm giả. Không tự thêm chứng nhận, công dụng, giá và quà chưa được cung cấp.

## 6. Kiểm tra khi người dùng cho phép dựng

- Tắt âm, xem người xem có nhận ra tác nhân, hướng lực và kết quả không. Nếu thiếu, tăng tương phản trước/sau hoặc thay động tác. Đừng chỉ tăng rung.
- Chỉ nghe giọng. Tên, giá, số, âm cuối và lời phủ định phải trọn. Sau đó bật SFX, rồi nhạc. Nếu không nhắc lại đúng nội dung, hạ lớp vừa bật tại điểm đó.
- So ảnh ở khung −1, 0, +1, +3, +9. Đặt khung quan sát trừ khung neo bằng 0 cho cú chính. Nếu chậm vì easing, bắt đầu lấy đà sớm hơn. Nếu lệch tăng dần, kiểm fps, số mẫu và lần thay voice cuối. Nếu chạm đúng mà âm sai, đo lại transient. Mốc số học đúng không thay cho việc xem động tác.
- Đo MP4 thật sau AAC. Đích thử khoảng −10,5 LUFS-I, khoảng kiểm −11,5 đến −9,3, đỉnh thật ≤ −1 dBTP. Nếu tiếng bơm, méo hoặc phụ âm đau tai, ưu tiên sạch và rõ. Không lấy giá trị RMS từng bus làm LUFS cuối. Báo mốc chưa kiểm. Không khẳng định tỷ lệ mua nếu chưa có dữ liệu thật.
- Khi có lưu lượng đủ, so hai bản chỉ khác mức nhạc, giữ cùng nội dung, khung hình và đối tượng. Xem tỷ lệ giữ 3 giây, xem tới đoạn chứng minh, bấm giỏ và đơn xác nhận. Nếu giữ chân tăng nhưng người xem không nhớ tên hoặc giá, hạ nhạc ở proof và price trước khi đổi cả bài.

Đã tra Find Skills với motion effects và audio mixing. Những kết quả dựa trên After Effects, DaVinci và công cụ khác không khớp quy trình Canvas/seek2mp4 hiện có. Các hàm 6.2 được viết trực tiếp cho bộ này. Không cần cài plugin bên ngoài để chạy cú máy, nền, ducking hoặc phát tám SFX. Thư viện nền và model giọng của 6.1 vẫn cần môi trường như hướng dẫn vận hành.


## motion-51
# 6.2 • Chuyển động nhanh, đọc rõ, màu có chủ đích

## Quy trình bắt buộc
1. Tạo job mới, giữ script và nhãn đúng SKU. Chốt âm thanh nam trước, chia ý, ánh xạ mỗi ý thành một shot theo storyboard-5.md. Không lấy thời lượng từ phim P/S mẫu. Mỗi thay đổi giọng buộc căn lại tiếng, cắt, phụ đề, điểm chạm và SFX.
2. Đọc tài liệu tích hợp ở references/motion-design/director/choreography.md và references/motion-design/patterns/entrance-exit.md cho thứ tự diễn. Dùng references/algorithmic-color-palette/guide.md để phát triển màu từ nhãn sản phẩm. Chỉ tham khảo màu và chuyển động phù hợp phim. Không chạy dịch vụ dựng phụ, không cần cài công cụ web của tác giả. Các mô-đun được cài kèm. Nếu đã có Better Colors, dùng thêm để đo tương phản. GSAP Timeline tổ chức khung vào, chạm, dừng. GSAP Performance hướng dẫn gộp thao tác đọc/ghi. Hệ dựng đầu ra vẫn là seek2mp4 và FFmpeg 30 CFR.
3. Mỗi shot cài đúng một hàm trong window.shotRenderers ở stage/scenes.js, khai báo trước buildScenes được gọi. Mọi tác vụ tải ảnh đưa vào window.shotLoads trước đó. Đầu vào (g,{time,sec,local,contact,f,shot,words}). time tuyệt đối giây liên tục, sec giây từ đầu cảnh, local số khung có phần lẻ. contact bằng 0 khi chạm. f là khung nguyên để đổi ý. Mọi hình chuyển động dùng time, local, sec hoặc contact. Không dùng Math.round(time*30) để tính vị trí. Không thay đổi dữ liệu qua từng lần gọi, không dùng Date.now, Math.random, setInterval. Tua ngược phải giống tua xuôi.
4. seek2mp4 lấy 8 mẫu thời gian với shutter 0.44. Runtime chỉ vẽ một lần mỗi mẫu. Khóa chữ theo khung nguyên. Mở trong 3–5 khung, ổn định 2–3 khung. Xem director-6.md.
5. Xóa phông chỉ ở lớp xa. Vẽ nền vào một canvas riêng, mở rộng biên 2–3%, lọc blur 5–9 px một lần trên canvas đích rồi lưu để dùng lại. Dùng dịch chuyển nền chậm bằng khoảng 1/5 chủ thể khi có chuyển động máy. Tách chủ thể nét, không nhòe logo, mắt, điểm tiếp xúc hay phụ đề. Đừng đo DOM mỗi lần vẽ. Mọi tiêu đề và phụ đề vẽ sau khi vẽ chủ thể, giữ nguyên trong tám mẫu.

## Phối màu
- Chọn màu nhận diện từ bao bì, giữ đúng bản gốc dưới ánh sáng trung tính. Giảm sáng nền sau vùng chữ và sau sản phẩm trắng. Tạo chiều sâu bằng chênh lệch độ sáng. Không phủ màn xám trắng lên cả cảnh. Đánh giá màu trên MP4 BT.709 nén thực, không quyết định chỉ dựa thanh saturation.
- Ví dụ quầy hàng dùng cam #FF7B0A và đỏ #F22D29, bóng tím nâu #32122D. Công nghệ dùng xanh chàm #14204D và cyan #56FAFF. Hai dòng đối chiếu tím #4716B9 và xanh ngọc #006568. Ưu đãi đỏ #D72541, điểm nhấn vàng #FFED29. Mỗi cảnh một tông chủ đạo, một màu phụ và một điểm nhấn. Với sản phẩm khác xây bảng riêng. Phân biệt màu bằng giá trị sáng cả khi xem thang xám.
- Chữ lớn theo trường headline từng cảnh. Ví dụ {"text":"2 DÒNG","word":117,"y":414,"size":104,"color":"#FFF135","shadow":"#230940"}. word là chỉ số tiếng thật trong cảnh, không phải mốc cứng giữa các video. Nếu không cần tiêu đề thì bỏ trường này. Đặt hình và chữ sao cho không che mặt. Dùng Poppins Black 900 từ font cài hợp pháp trên máy. assets/headline51.js thử Fz Poppins Black và Poppins Black. Không vẽ strokeText, không dùng viền đen hoặc bản sao lệch bốn phía. Hai bóng đậm cùng chiều tạo độ nổi. Chữ trắng hoặc vàng trên nền tối, đỏ trên vàng sáng, cyan trên chàm. Nếu nền không đủ tương phản hãy đổi nền hoặc đổi màu chữ, không tăng viền.
- Phụ đề là lớp độc lập. Đọc modules/phu-de-may-danh-chu.md nguyên bản. Không áp Poppins hay màu tiêu đề làm phụ đề. Khi thiếu ThanMD, báo đúng Manrope 460 ở bản thử và giao SRT gõ chữ qua node scripts/type_srt.cjs stage/data.js ten.srt. Không thay tài liệu gốc.

## Duyệt
Dùng Neon Medium chạy lệnh dựng dự án. Kiểm tên model trong nhật ký, thông tin font, frame đầu và cuối mỗi cảnh, từ khóa, số khung, tiếng, tái tạo khi tua ngược và xuất MP4. So các khung liên tiếp ở đoạn nhanh, loại điểm nhảy đột ngột trong cùng động tác và bóng kép rõ. Đối chiếu tốc độ thật. Không lấy đồng bộ AAC làm bằng chứng mọi từ đã đúng. Nếu câu bị vấp hoặc tên đọc sai, thu lại chính câu ấy, dựng lại các mốc phụ thuộc. Không đăng tự động.


## motion-4
## Ưu tiên bắt buộc sau khi so phim P/S với V2, V3, V5 và V6
Loại bản diễn bằng các thẻ, bảng, icon nổi, nhân vật đứng nhìn, chỉ zoom, wipe ngang, đổi ảnh trước sau. Ở đoạn thao tác, vật chính rộng 65–85% khung. Dàn cảnh cận, trung, cận cực độ theo hành động. Cứ mỗi động từ phải chỉ ra cơ quan chuyển động, điểm va chạm, lực, cơ chế thay đổi, nét mặt đáp lại và dấu vết còn lại. Không duyệt nếu tắt chữ mà không hiểu. Tay, dụng cụ, mắt, miệng và bề mặt phải điều khiển riêng. Đầu tiên lập trình tương tác rồi mới thêm nhãn nếu cần. Không giới hạn vào keys và label trong scenes.js.
Với chải răng, dựng một silhouette duy nhất, men trắng dưới, màu vàng trên. Tính quỹ đạo đầu bàn chải trong hệ tọa độ răng. Tại từng bước thời gian, nếu lông chạm mặt, cộng vệt đầu lông vào mask tích lũy giới hạn trong silhouette. Lông ép rồi bật, bọt phát sinh tại mép tiếp xúc rồi vỡ, mảng chưa chạm còn nguyên. Dùng hàm thuần dựng lại mask tới t khi tua. Dừng bàn chải thì diện tích sáng phải dừng. Khi rút bàn chải vệt vẫn còn. Mắt dõi, co người lúc chà mạnh, đổi mặt nhẹ nhõm sau khi rút. Nhãn mô phỏng, không hứa hiệu quả lâm sàng. Camera đi theo điểm chạm. Không đặt nhân vật nhỏ giữa nền trống. Đo trước/trong/sau, kiểm 3 lần tua ngược. Tự sửa nếu không đạt.
## Quy trình kiểm thử bắt buộc ở phiên bản 3.0
1. Chọn cơ chế từ động từ, đừng chọn hiệu ứng theo tên đồ vật. Đọc mốc V1 cho luồng nước, V2 cho bọt, V3 cho bàn tay, V4 cho thứ tự nhãn, V5 cho vệt chải, V6 cho va chạm. Chọn một cơ chế chính mỗi cảnh. Ví dụ cầm thì ngón sau nằm dưới vật, ngón trước che mép, vật theo cổ tay tới khi buông. Va đập thì nén trước, chạm, lóe 1–2 khung, văng theo hướng lực rồi rơi có trọng lực. Bọt phải có nơi sinh, tuổi, vận tốc và điểm vỡ. Neo mắt và tay trong hệ tọa độ thân. Không diễn lại mọi sản phẩm bằng răng.
2. Với thao tác để lại vệt, nạp contact.js trước scenes.js trong stage/layout.htm. Tạo track một lần trong buildScenes. Ví dụ const track=contactTrack({width:800,height:900,outline:path2D,pose:brushAt,start:t0,end:t1}). Hàm brushAt(t) trả x,y tâm đầu lông chạm, rx,ry bán kính, angle radian, touch boolean và pressure 0..1. Đặt cả dụng cụ và lớp màu bằng cùng hàm. Trong update sau khi tính f, gọi window.drawAction?.(f/30). Khai báo window.drawAction trong buildScenes. Vẽ lớp bẩn mới vào canvas phụ mỗi khung, đặt globalCompositeOperation='destination-out', drawImage(track.draw(t),0,0), trả về source-over rồi chồng lên men sạch. Giới hạn bên trong path2D. Vẽ mặt, dụng cụ, bọt sau cùng. Khi nhấc, touch=false. Thử track.test(trước,giữa,hết,sau) và kiểm thêm diện tích ở đầu/cuối lúc nghỉ bằng nhau. Nếu tua lùi làm vệt thay đổi, bỏ bộ đếm phụ thuộc khung trước. Khi quay cận phải giữ được chính điểm tiếp xúc trong hình.
Xem modules/director-6.md, assets/impact6.js và examples/brush6.js. Kiểm ở đầu, giữa, cuối từng lượt chà rồi tua ngược trong dự án mới.
5. Duyệt từng hành động ở khung ngay trước, tại, sau, rồi 0,3 giây sau. Xem toàn cảnh ở tốc độ thật. Đánh trượt nếu miệng bị bàn chải che suốt, nền nuốt nhân vật, lông chải tách vệt, bọt xóa mảng chưa chạm hoặc lộ ảnh giả. Đọc tắt tiếng để đo mức hiểu. Chạy lại sau mọi chỉnh sửa. Tách kiểm thời gian mã hóa khỏi kiểm nghĩa lời-hình. Không tuyên bố bán được nếu chưa có người xem thật. Phân biệt hiệu ứng mô phỏng với kết quả sử dụng. Khi thiếu căn cứ chỉ diễn cơ chế hoặc trải nghiệm, không hứa trắng tức thì.
## 4.0 • Tác động theo vật liệu
Xem modules/director-6.md, assets/impact6.js và examples/brush6.js. Kiểm ở đầu, giữa, cuối từng lượt chà rồi tua ngược trong dự án mới.
- Trước khi dựng lập bảng cho từng hành động gồm vật gây lực, bề mặt nhận lực, vật liệu, độ ướt, hướng, thời điểm, vận tốc tương đối, phản ứng, dấu vết, cơ chế dừng và tiếng đi kèm. Tắt toàn bộ hạt nếu chưa thấy rõ hành động chính. Hiệu ứng phụ chỉ củng cố điều đã xảy ra.
- Tính vị trí thật của mép lông sau khi uốn và nén. Trong cùng một bước lấy mẫu, đọc mảng bẩn cũ ở mép rồi mới cập nhật vệt. Chỉ nhả vụn ở vùng còn bẩn. Không cho vùng sạch sinh thêm vụn. Nước chỉ xuất hiện khi có ẩm và đủ vận tốc. Lúc đầu lông nhấc lên ngừng sinh hạt, hạt đã rời tiếp tục bay. Lưu vị trí lúc tách sau biến đổi thân, vận tốc theo hướng lực có độ phân tán nhỏ, quỹ đạo x=x0+vx*t, y=y0+vy*t+g*t*t/2. Hạt rơi không chạy theo tay. Hạn chế số hạt, ưu tiên nhìn rõ mặt và bao bì. Hạt nhỏ, thưa, tồn tại ngắn. Khóa seed. Không phát một tiếng cho mỗi hạt.
- Nước trên kính tụ giọt, bị gạt thành vệt theo mép cao su, giọt dư dồn xuống nhờ trọng lực. Kem đặc kéo sợi ngắn, đứt và đọng thành gờ. Vải mềm bị kéo căng theo điểm cầm, có nếp trễ, trả hình dần. Da bị ấn lõm nhẹ, không nứt. Vỏ cứng nhận xung lực thì lăn hoặc rung tắt dần, chỉ vỡ khi câu chuyện và vật liệu cho phép. Phấn khô vỡ vụn, bụi nhẹ trôi chậm hơn hạt to. Không thêm nước cho cảnh khô. Khi rót, nghiêng đủ mới chảy, mực trong bình nguồn giảm, dòng chạm đáy mới bắn, mực nhận tăng. Khi dán, giữ điểm neo và chạy mép dính theo tay. Khi kéo, lực dừng thì phần đàn hồi mới bật về.
- Kiểm hình tại thời điểm chưa chạm, giữa vệt, nghỉ giữa hai lượt, vừa rút và sau khi hạt cuối rơi. Đo diện tích bằng maskArea trong ví dụ. Đọc lại từ cuối về đầu. Canvas đo pixel cần willReadFrequently ngay lần tạo để tránh sai khác raster khi chuyển GPU/CPU. Buộc kiểm từng nguồn phát bằng dữ liệu sự kiện. Kiểm cả kết quả MP4. Chỉ chấm đạt từng phần có dữ kiện.


## voice-animation-sync
> Ưu tiên 6.1. Áp dụng storyboard-5.md và voice-5.md. Không kéo cảnh minh họa qua ý khác. Nếu hướng dẫn cũ mâu thuẫn thì ưu tiên director-61.md.

# 5 · Đồng hồ duy nhất và quy trình căn tiếng

## Từ WAV tới mốc tin cậy

1. audio/voice.wav là bản đọc cuối chưa SFX. Giữ cả khoảng đầu và cuối. Đo trên đúng tệp, không trim sau căn. Nhận dạng song song với kịch bản nguyên văn. words.py xuất tiếng, start, end, xác suất và một số cảnh báo. Đây là mốc sơ bộ.
2. Căn tuần tự với script.txt. Chuẩn hóa Unicode NFC, so tạm không phân biệt hoa thường, bỏ dấu câu khi so, giữ dấu thanh. Dùng khớp chuỗi theo thứ tự, không dùng thao tác tìm từ đầu cho mỗi tiếng vì từ lặp có thể bị gắn vào lần đầu. So những đoạn chèn, xóa, đổi. Luôn kiểm tên hàng, số, phủ định, từ đệm, âm gần nhau, tiếng rất ngắn, mốc 0 giây, câu cuối.
3. Xem sóng và phổ trong cửa sổ ±150–250 ms quanh mốc khó. Dùng ô âm 5–10 ms để định vị chỗ bắt đầu có tiếng, giữ phụ âm nhẹ trước nguyên âm. Nghe chậm khi có chức năng nghe. Ghi đầu âm, vùng có lực và cuối âm riêng. Một đỉnh biên độ có thể là tiếng bật hơi. Không dời mọi chữ tới đỉnh RMS. Có nghi ngờ thì so lại với ASR cửa sổ ngắn có giữ ngữ cảnh, cộng lại offset đoạn. Nếu giọng sai, sửa giọng. Nếu ASR sai, chỉ sửa mốc và chữ theo tiếng thật. Không tự đặt checked=true hàng loạt.
4. Gắn phần hiển thị theo đơn vị cách nhau bởi khoảng trắng. Ví dụ một số trên nhãn đọc thành ba tiếng có thể gộp thời lượng từ âm đầu đến hết âm cuối của cụm, giữ bảng ánh xạ. Cụm hãng nhiều tiếng đi cùng nhau. Không tách dấu khỏi chữ. Nếu mất âm thực, không lấy phụ đề che lỗi.
5. Toàn bộ thời gian lấy từ đầu WAV. Đặt F(t)=floor(t×30+0,5). Một khung 33,333 ms, một khung audio đúng 1.470 mẫu ở 44.100 Hz. Mốc âm liên tục khi làm tròn tới khung gần nhất có sai số lượng tử tối đa khoảng 16,67 ms. Không tuyên bố khớp tuyệt đối dưới một khung. Không cộng số khung đã làm tròn của các đoạn ngắn.
6. Mỗi cue có word là chỉ số từ 0, anchor là thời điểm âm cần nhấn trong khoảng tiếng đã kiểm, hit là F(anchor). Chỉ offset khi có chủ đích giải thích được, ví dụ phản ứng sau va chạm. Mục tiêu khi render là sai lệch **0 khung so với hit đã khóa**. Không chữa lệch bằng cách dời anchor cho giống hình đã dựng.

## Chọn loại mốc

- Gọi tên → icon bắt đầu xuất hiện ở đầu tên, đỉnh nở có thể sau 2–3 khung. Nếu định nghĩa hit là đỉnh, ghi offset và lý do. Không nảy lại với từng tiếng của tên dài.
- “Đụng, bật, bung, khép, mở” → đặt điểm thay đổi quan trọng ở phần nghe có lực. Tay di chuyển từ trước đó. “Giật ... bung” là hai cue riêng và dùng chung đường lực.
- “Không, nhưng, sai” → nếu bác bỏ, tín hiệu phủ định phải đọc được đúng lúc đổi ý. Nếu cần quan sát một phép thử thất bại, giữ phản ứng qua khoảng nghỉ. Không bật X khi tay còn đang kéo.
- “Một, hai, ba” → một thay đổi tương ứng một mục. Trạng thái cũ giữ lại làm thước đo trừ khi ý mới thay thế ý cũ.
- Kết quả → chừa thời gian nhìn. Nếu câu kế rất gần, bỏ động tác trang trí và rút đoạn settle trước, không làm tốc độ voice tăng.

Ví dụ đỉnh va chạm 8,420 s → F253 tức 8,433 s. Tay mất 6 khung thì bắt đầu F247. Giọt tách ở F254. Chữ vẫn bắt đầu từ đầu tiếng, không đợi giọt. V4 gốc có bốn mốc vào F3030, 3057, 3094, 3138 ở 60 fps. Khi quy sang 30 fps tương ứng F1515, 1529, 1547, 1569. Chỉ dùng để học khoảng cách không đều. Phim mới dùng mốc mới.

## Giữ đúng qua sửa đổi

Gắn phiên bản hoặc mã kiểm file của voice.wav vào trạng thái. Đổi một câu → đo lại câu và điểm nối, tính lại mọi mốc tuyệt đối sau đó, kiểm tra đầu/giữa/cuối, tái tạo captions, dời SFX và đổi thời lượng stage. Đổi ảnh → giữ clock và cue, kiểm lại pivot/va chạm. Đổi phông → chia lại dòng, đo dấu và chỗ che. Khác thời lượng WAV và video quá một khung → không dùng shortest để cắt, sửa gốc.


## animation-quality-control
> Ưu tiên 6.1. Áp dụng storyboard-5.md và voice-5.md. Không kéo cảnh minh họa qua ý khác. Nếu hướng dẫn cũ mâu thuẫn thì ưu tiên director-61.md.

# 9 · Kiểm bản xuất, tự sửa tối đa ba vòng

Chạy kiểm lần đầu, sau đó tối đa ba vòng sửa nếu cần. Không coi một lần chạy FFmpeg thành công là đã kiểm phần diễn. Lưu trong qc bảng gồm mã lỗi, file, cue, khung đích, khung thấy thực, độ lệch, nguyên nhân, sửa gì, kết quả kiểm lại. Không tạo thêm bản giao để người dùng tự chọn.

## A. Trước khi kết xuất

- Đối chiếu script, display và WAV. Không mất tiếng phủ định, tên hàng, số, CTA hoặc âm đuôi. Kiểm giọng nam Bắc có tương phản, không cà khịa quá mức hay lạc người. Nếu không có khả năng nghe, nêu rõ phần chỉ kiểm bằng đo máy.
- Đối chiếu SKU gốc và ảnh đã render ở mức 100%. Kiểm chữ, tem, nhãn, nắp, vật phụ, phản chiếu. Kiểm nguồn và Nano Banana 3 cho từng hình. Một asset thiếu quyền sử dụng hoặc sai tên là lỗi chặn.
- Đọc toàn bộ mốc. Không lời nào cần diễn bị bỏ, không hình kết quả đi trước nguyên nhân. Với trạng thái giữ yên có chủ đích ghi rõ vì sao. Kiểm tự động plan.py, inspect_scene.py, kiểm bằng mắt các tư thế. Khi xem không tiếng phải phân biệt được ai làm gì và cái gì thay đổi.
- Đọc toàn dòng ở từng lần đổi chữ, so grapheme, dấu, độ rộng có nghiêng, đáy cố định và khoảng im. Dòng sáng trên nền sáng cần chỉnh nền hoặc vị trí vật phía sau, không thêm box phụ đề. Kiểm trên bản thu nhỏ 270 × 480 và nguyên cỡ.

## B. Sau khi kết xuất

1. Chạy export.py và compare.py theo vận hành. Kiểm MP4, moov trước mdat, 1080×1920, SAR 1:1, progressive, từng PTS cách 1/30 s, H.264 Main 4.0 yuv420p, BT.709 TV, AAC-LC 44.100 stereo. Bitrate là mục tiêu VBR, không loại clip chỉ vì bitrate đo thấp khi hình tĩnh. NVENC có maxrate 20M, CPU không thêm giới hạn đó.
2. Mở bản giải mã, không chỉ xem preview. Kiểm đầu, giữa, cuối và điểm nối. Dùng tương quan giọng bản trộn so AAC đã giải mã để tìm offset. Ở từng cue, trích khung hit−1, hit, hit+1. Khi cần, mở rộng ±5, kiểm cận vùng tiếp xúc và đúng chữ. Ví dụ nếu hit là lúc vỡ, tia không được có ở hit−1, phải có ở hit, mảnh phải tiếp tục đi sau hit. Với chuyển động liên tục, theo dõi dấu mốc như mép màu vượt vạch hay tâm vật qua ngưỡng. Không lấy đỉnh sai khác pixel toàn ảnh làm thời điểm ngữ nghĩa.
3. Đo lệch thực tế F_thấy−F_đích. Mục tiêu 0 khung. Nếu lệch 1 khung cũng kiểm và sửa. Không dịch cả bài khi chỉ một layer trễ. Nếu đầu đúng cuối sai, tìm fps, sample rate, số khung bị tròn cộng dồn, khoảng im bị cắt hoặc file audio khác. Nếu chỉ bản render sai, kiểm seek, font, tài sản nạp trễ, clip boundaries. compare.py chỉ phát hiện khác biệt thị giác, không thể xác nhận nghĩa hay âm sắc.
4. Nghe ở tốc độ thường và giảm tốc khi cần. SFX phải đánh đúng transient, không lấn tiếng. Đo true peak của bản mã hóa bằng ffmpeg -i FILE -vn -af ebur128=peak=true -f null - rồi xem summary. Hạ gain nếu có clipping. Không cắt lời hoặc dùng nhạc để che lỗi.

## C. Chiến lược ba vòng

Ưu tiên sai nguồn, giọng và clock trước, hình và chạm sau, chữ và hoàn thiện cuối. Mỗi vòng giải quyết tất cả lỗi có thể, không bắt buộc chạy đủ ba vòng nếu đã đạt. Lưu phiên bản mới trong job và giữ bản tốt nhất. Thay WAV thì đo và tạo lại mọi mốc chịu ảnh hưởng. Thay hình thì kiểm lại khung bị ảnh hưởng và vài khung nối. Đổi encoder thì chạy lại kiểm MP4 và A/V. Dùng lại dữ liệu đúng, không tiêu quota vô ích. Hết ba vòng vẫn lỗi chặn thì không tuyên bố đạt, báo mã cảnh, giây, lỗi và việc còn cần. Không tự phát hành. Không đưa file trung gian tới thư mục giao.


## phan-tich-6
# Tư liệu gốc ở 60 fps • chỉ để nghiên cứu

Không áp dụng fps hoặc bố cục phụ đề mẫu vào đầu ra. Mọi mốc giây của phim mới lấy từ audio mới. Đổi khoảng n khung mẫu thành n/60 giây rồi làm tròn vị trí tuyệt đối ở 30 fps.

## 01 · Sáu phim dùng chung những gì?

| Mẫu | Giây hình / khung | Đơn vị lời/giây¹ | F0 P10 / giữa / P90 (Hz)² | LUFS-I | Khung đổi mạnh³ | Mốc giới thiệu riêng |
|---|---:|---:|---:|---:|---:|---|
| V1 · Son, ngày và đêm | 68,87 / 4.132 | 3,80 | 179 / 241 / 313 | −13,0 | 4,8% | ≈51–52 s · người và huy hiệu |
| V2 · Kem tím, quang học | 48,20 / 2.892 | 4,00 | 177 / 225 / 308 | −21,1 | 10,5% | 26,78 s · hộp và tuýp |
| V3 · Cạp thun | 58,12 / 3.487 | 3,75 | 173 / 225 / 323 | −21,1 | 30,7% | ≈37 s · từ ngăn kéo sang dưa |
| V4 · Dầu gội | 66,87 / 4.012 | 3,59 | 176 / 228 / 300 | −21,2 | 25,3% | ≈42–43 s · ghép khuôn |
| V5 · Tường sơn | 60,18 / 3.611 | 3,92 | 183 / 235 / 304 | −21,2 | 21,8% | 37,72 s · khởi động mở màn |
| V6 · Mái ngói | 69,77 / 4.186 | 3,61 | 176 / 230 / 314 | −21,1 | 22,9% | 49,62 s · người chỉ sản phẩm |

¹ Số đơn vị do faster-whisper small tách chia cho giây hình, gồm khoảng nghỉ. Trong tiếng Việt thường gần số tiếng, tên ngoại ngữ và số có thể bị gộp hoặc tách sai. Tổng 1.401 đơn vị, xấp xỉ 3,77/giây. Đừng dùng con số này để chia đều thời gian.

² Praat qua Parselmouth, mono 16 kHz, cửa sổ phân tích cao độ tự động, bước 10 ms, tìm 75–430 Hz. Chỉ lấy mẫu có F0 và mức RMS trên phân vị 32 của từng file. Đây là bản trộn. Thanh điệu, hiệu ứng và lỗi bắt quãng tám có thể làm lệch F0. Không thể suy ra chính xác giới tính, vùng miền, người nói, giọng AI hay tốc độ chỉnh hậu kỳ từ bảng này.

³ FFmpeg giải mã toàn bộ hình, thu về 144 × 256. Đếm khung có hơn 5% điểm ảnh đổi trên 25/255 ở ít nhất một kênh RGB so với khung trước. Chỉ số gồm cả chữ, chuyển máy và cắt cảnh. Không phải số keyframe hay số cú cắt. Từng mốc cảnh ở phụ lục có thể là điểm kể chuyện trong một cú máy. Thời điểm đưa sản phẩm lên riêng khác với lần đầu thấy thoáng qua.

**Điểm then chốt.** V1 có mật độ thay đổi hình thấp nhất, nhưng bát, ly, khói và khăn vẫn khớp chặt với lời. V3 có mật độ cao gấp khoảng 6,4 lần V1, do bàn tay, biến dạng vải, chuyển góc và nhiều đạo cụ. Vì vậy cần chọn mức vận động phù hợp câu chuyện. Tăng số hiệu ứng đồng loạt sẽ làm mất dấu vật chính.

**Cùng một sản phẩm, hai cách kể.** V1 lấy thời điểm sử dụng làm câu hỏi nên ngày và đêm là hai trạng thái của cùng không gian. V6 lấy hành vi bóc làm câu hỏi nên bàn tay có tính cách và mái có chỗ bám. V2 cần nhìn thấy hai nguồn sáng nên nền gần đen. V5 cần một bề mặt có thể quét và bóc nên cả phố xoay quanh tường vàng. Bắt đầu bằng điều người xem có thể đang hiểu nhầm, sau đó mới chọn cảnh.

## 02 · Cách khóa hình vào từng nhịp

**Có bốn đồng hồ.** (1) Tiếng bắt đầu phát âm. (2) Chữ trên màn hình bắt đầu rõ. (3) Vật bắt đầu chuyển động. (4) Khoảnh khắc người xem hiểu chuyện vừa xảy ra. Với tên đồ vật, 3 và 4 gần nhau. Với động tác cần lấy đà, 3 có thể sớm hơn nhiều. Với kết quả, 4 có thể đến sau câu. Cần đánh dấu cả bốn trong bản dựng thử.

| Tín hiệu lời | Câu hỏi của đạo diễn | Chuyển động hợp lý | Chỗ để yên |
|---|---|---|---|
| Một danh từ mới | Có cần nhận ra ngay vật nào? | Cho vật vào đúng ô, tăng cỡ rồi thu nhẹ | Giữ những ô cũ nếu đang liệt kê |
| Một động từ có lực | Cái gì chạm cái gì và theo hướng nào? | Chuẩn bị, tiếp xúc, sinh lực, biến dạng, thả | Giữ nền và vật đo đứng yên |
| “Nhưng”, “hóa ra”, “sai” | Người xem vừa tin điều gì? | Dừng, đổi mắt, phủ dấu hoặc đảo trạng thái | Để người xem nhìn được điều bị bác |
| Từ chỉ mức độ | Đại lượng nào biến đổi được? | Tăng chiều dài, số ô, độ căng hoặc diện tích | Cố định mốc xuất phát và điểm cuối |
| Một chuỗi nguyên nhân | Mất mắt xích nào sẽ khó hiểu? | Tác nhân chạm trước, phản ứng sau, giữ hậu quả | Không cắt giữa tiếp xúc và phản ứng |
| Hướng dẫn hoặc CTA | Tay phải làm gì tiếp? | Mắt nhìn đích, tay đi tới, vật đổi chỗ, nhãn chốt | Mỗi lúc một đích, bỏ động tác phụ |

### Ba phép đo dùng được ngay

**V4 • Cùng cách bật, khác khoảng cách.** Ngưỡng màu vàng trên từng vùng nhãn cho chuỗi sau. Mốc tiếng là ASR ước lượng, mốc ảnh là khung mẫu nhìn thấy ở bản thu nhỏ. Δ lấy hình trừ lời. Dấu âm là hình đi trước. Không diễn giải 10 ms chênh lệch như sai số phòng thu.

| Tiếng/cụm | ASR (s) | Thấy nhãn | Đỉnh diện tích vàng | Δ gần đúng | Cách mốc trước |
|---|---:|---:|---:|---:|---:|
| Gừng | 50,40 | F3030 · 50,500 | F3035 | +100 ms | — |
| Nhân sâm | 51,00 | F3057 · 50,950 | F3062 | −50 ms | 27 khung |
| Hà thủ ô | 51,62 | F3094 · 51,567 | F3099 | −53 ms | 37 khung |
| Gạo lên men | 52,28 | F3138 · 52,300 | F3143 | +20 ms | 44 khung |

Bốn đỉnh cùng cách lúc mới hiện khoảng **5 khung**. Với gừng, diện tích vàng đếm được từ F3030 tới F3040 lần lượt khoảng 72, 281, 506, 641, 699, 716, 687, 606, 556, 524, 511 điểm. Tỉ lệ căn bậc hai của 716/511 xấp xỉ 1,18. Nếu cùng hình và phóng đều, có thể thử cỡ đỉnh 118%. Đây là ước lượng từ màu, chịu ảnh hưởng của chữ, bóng, nén và góc xoay. Không phải thông số trích từ dự án gốc.

**V3 • Buông tay là cả một chuỗi.** Vùng đỏ của vải trên bản rộng 144 px có bề ngang xấp xỉ 60, 68, 82, 92 px lần lượt ở F1800, 1812, 1824, 1830. Đến F1861 vẫn xấp xỉ 94 px. F1862 đổi ngón tay, F1880 nhìn rõ tay đã rời nhưng vải vẫn rộng khoảng 88 px. F1898 có dấu X. Lời “thả” được nhận ở 30,80 s, sớm hơn đổi ngón khoảng 0,23 s. Chừa thời gian nhìn thấy sự thất bại là một phần của nhịp.

**V6 • Nhấn bằng cao độ và va chạm.** Mức tín hiệu thấp từ khoảng 19,67 đến 20,14 s. Tay vào F1214, kẹp khoảng F1220, kéo lên, tia ở F1263 tức 21,05 s, gần “bung” 20,98 s. F1265 có 43,9% điểm ảnh đổi mạnh. F0 trung vị trong các ô 100 ms có tiếng quanh 20,20 / 21,00 / 21,20 / 21,60 s lần lượt xấp xỉ 222 / 319 / 353 / 150 Hz. Cú nhấn nằm trên cả cụm rồi hạ xuống. Không ép từng âm tiết theo đường cao độ này vì tiếng Việt còn có thanh điệu.

### Thư viện động tác đề xuất cho 60 fps

Các số dưới đây dùng để bắt đầu thử. F là khung địa phương, F0 trong bảng động tác là khung đầu hiệu ứng. Mỗi giây có 60 khung. Một khung dài khoảng 16,67 ms.

| Động tác | Cách làm sau khi nghe giọng | Lỗi làm mất cảm giác |
|---|---|---|
| Nhãn nguyên liệu V4 | Lấy mốc riêng từng tên. F0 cỡ 25–35%, F2 khoảng 85–95%, F5 khoảng 115–118%, F10–12 về 100%. Giữ đến hết danh sách. Đặt tâm gần đầu đường dẫn. | Dùng một khoảng trễ cố định cho cả hàng hoặc cho cả 4 hàng nảy lại |
| Bật đèn V2 | Ghim hai tâm trước. Tăng sáng trong 9–12 khung. Từ F1208 đến F1220, vùng nhỏ bên trái tăng trung bình khoảng 55 lên 209/255. Khi hợp nhất, cho giao điểm trắng mở rộng, rồi mới ra nhãn. | Vừa phóng vừa xoay vừa di chuyển đèn, che quan hệ hai màu |
| Kéo dây V3 | Tạo đường cong cạp giữa hai tay. Kéo 24–32 khung, giữ tới cuối mệnh lệnh, mở ngón 3–5 khung, tay rời 12–18 khung. Cạp hỏng còn võng. | Co giãn toàn ảnh làm mắt, họa tiết và nền biến dạng. Tay trượt khỏi vải |
| Lăn sơn V5 | Động tác khoảng 50–55 khung trong ví dụ. Mặt nạ tích lũy theo đường đi của con lăn. Lượt lên, xuống, lên, xuống phủ các dải kế tiếp. Giữ mặt trên lớp sơn. | Lớp sơn thay hết một lần khi dụng cụ vẫn ở mép |
| Kéo đứt V6 | Tạo điểm neo ở đầu còn dính. Trước đỉnh 8–15 khung tăng căng. Tia ngắn 3–7 khung, mảnh gần rời trước, mảnh xa trễ 2–5 khung, bụi tan sau 12–24 khung. | Cho mái rơi trước khi tay chạm hoặc cho mọi mảnh đi song song |
| Sóng cuốn V1 | Dùng một đường mép lượn và phần màu bán trong suốt. Qua gần hết khung trong 14–18 khung. Các vật nghiêng theo hướng lực, khỏi màn hình trước khi đổi đêm. | Nước và nhân vật đi ngược logic hoặc nước phủ cả phụ đề |
| Nhân vật phản ứng | Mắt đổi hướng trước 3–6 khung, đầu xoay nhẹ, tay theo sau. Dùng 2–3 trạng thái mắt và miệng. Đang giải thích thì đứng yên. | Áp một vòng nhún vô hạn cho toàn bộ cơ thể, môi luôn mấp máy |
| Máy quay và kết vòng | Phóng vào đúng vật dẫn như lỗ quần, màn hình, viên ngói. Hạ tốc khi đích đã đọc được. Giữ đường nhìn rồi cắt về tư thế đầu. | Phóng giữa màn hình trong khi điểm kể chuyện nằm lệch |

**Điều khiển bằng tọa độ.** Mỗi hành động có đối tượng, điểm nắm, đích, đường đi và trạng thái sau cùng. Điểm nắm cổ tay và điểm nắm vật phải dùng cùng phép biến đổi trong lúc tiếp xúc. Với cạp, dùng hai đầu A, B theo tay và một điểm giữa thấp hơn để tạo độ võng. Khi buông, lưu vị trí A, B rồi tách khỏi tay. Với ngói, quay quanh mép bám trước khi chuyển sang rơi. Với mảnh vỡ, vận tốc ngang khác nhau, trục dọc có gia tốc, va vào vật cản thì ngừng hoặc bật yếu. Với sơn, vùng trắng tại khung n là hợp các vệt từ đầu đến n, giới hạn bởi đường bao chiếc răng.

**Cách dùng GSAP.** Một timeline chính tạm dừng, mỗi cảnh một timeline con, mỗi mốc từ là nhãn có thời gian tuyệt đối. Đổi giây thành khung bằng round(t × 60), rồi dùng khung/60 làm vị trí chèn. Tính lại từ thời điểm tuyệt đối sau mỗi lần sửa giọng. Đặt quỹ đạo trượt bằng power2.out, đổi hướng mềm bằng sine.inOut, cú rơi bằng power2.in, điểm nảy quan trọng bằng các cỡ tự đặt. Không vừa dùng back.out vừa tự cộng đỉnh 118%. Tách nhóm điều khiển máy, nhóm tư thế và nhóm nhấn để chúng không cùng ghi thuộc tính scale. Tránh bộ đếm chạy theo thời gian thật, chuyển động ngẫu nhiên khi render lại và lớp phụ thuộc khung trước. Khi tua từ cuối về giữa, ảnh phải giống lúc đi từ đầu.


## 09 · Phương pháp và giới hạn

Sáu file được đánh số theo thứ tự người dùng gửi. Video Understanding xác nhận thông tin cả sáu và cung cấp khung kiểm tra mở đầu. REA CLI 7.0.0 trả unsupported binary format khi mở trực tiếp từng MP4. Để xác nhận bộ nguồn, sáu file nguyên trạng được đóng tạm trong ZIP không nén. REA inspect-artifact kiểm kê sáu mục, hash_status verified. Mã bản ghi kiểm kê là `ev_ea70551245b13fca6f10cddd96448a587820fd53c4fda1b230f69027fd718fee`. REA không khôi phục được layer, phần mềm hay prompt từ MP4.

FFprobe cho thấy cả sáu bắt đầu ở 0, video HEVC 60/1, âm AAC 44,1 kHz. Tổng thời lượng riêng đường hình đúng 372,00 s. Âm có thể dài hoặc ngắn hơn đôi chút. Đã đo biến đổi ở toàn bộ 22.320 khung thu nhỏ, xem bảng ảnh theo giây suốt từng clip, soi dày hơn ở sáu đoạn và đối chiếu phụ đề với ASR, RMS, F0 và độ lớn EBU R128. Khung đánh số từ 0. Các mốc đầu âm tiết là ước lượng, không có bản giọng tách riêng hay kiểm thính thủ công toàn bộ. Không gắn nhãn mốc từng tiếng là chính xác tuyệt đối.

**Chắc chắn** gồm bố cục nhìn thấy, ảnh chụp tại khung, kích thước, thời gian và mức đo đã nêu. **Suy luận có thể kiểm tra** gồm tách lớp, mặt nạ, điểm xoay, quy tắc lựa chọn nền và các đường chuyển động đề xuất. **Chưa xác định** gồm họ lấy ảnh ở đâu, có dùng Nano Banana 3 hay phần mềm nào, giọng người hay model gì, thông số easing gốc và nguồn âm phụ. Thẻ encoder của bản phát hành không xác định công cụ dựng. Mọi lời về hiệu quả sản phẩm trong phần mô tả là nội dung được quan sát, chưa được kiểm chứng.

# Phụ lục · Bản đồ từng video

## V1 · Son dưỡng • Buổi tối khác gì ban ngày?

`chamdacungtom_7720702367745821972.mp4` · 4,132 khung

Một dải môi cố định là sân khấu. Mỗi nguyên nhân chiếm một ô, mỗi hoạt chất có nghề riêng. Khi sóng cuốn cả đội đi, chỉ một chuyển động đã giải thích vì sao bốn việc trước đó quan trọng. Clip này hữu ích nhất để học cách làm ít hình mà vẫn theo kịp lời.

| Từ giây | Ý chính | Dấu hiệu hình và cách tái dựng |
|---:|---|---|
| 0.00 | Thoa ban ngày đã đủ? | Cận miệng, tay đã cầm tuýp. Tách cổ tay khỏi thân để thoa qua lại. Bảng hỏi vàng đứng yên, mảng môi đổi màu. Khi tay rút, mắt mở và con dấu đỏ thay câu trả lời. |
| 6.12 | Vậy buổi tối thì sao? | Giữ nguyên mái nhà, đổi trời, đèn cửa sổ và trăng. Dấu hỏi hai bên đầu dành chỗ cho phản biện của người xem. Đổi trạng thái ánh sáng thay cho việc dựng bối cảnh mới. |
| 10.85 | Khói, cà phê, máy lạnh | Cắt sang mặt cắt môi. Cụm khói, cốc, máy lạnh lần lượt chiếm ba vị trí sát bề mặt. Chỉ sau khi nguyên nhân đủ mới cho vết nứt xuất hiện, phóng gần rồi hạ độ sáng. |
| 16.92 | Sáp và cả một đội | Màu trời chuyển tím. Một nhân vật nằm trên lớp phủ ở trái, tuýp xanh ở phải mở nắp, các thành viên đi ra. Giữ lớp mô ở đáy để người xem tự so sánh. |
| 23.72 | Giữ nước, phủ, làm phẳng, bảo vệ | Nền xanh. Giọt nước vào trước, cặp hạt và dầu trải màng, thợ đội mũ dùng bàn xoa, khiên E đỡ vật bắn tới. Đổi dụng cụ và kết quả tại cùng tọa độ thay vì chỉ đổi tên thành phần. |
| 36.12 | Ban ngày dễ trôi | Trở về xanh nhạt, mặt trời bên phải. Bốn biểu tượng cộng dồn phía trên bốn nhân vật. Đợt nước từ phải qua trái đẩy cả nhóm. Bảng tiêu đề vẫn ở trên mặt nước. |
| 40.80 | Đêm nằm yên, sáng đổi kết quả | Mặt trăng, mắt khép, đường phủ liền lại. Đổi sang vàng sáng, hai thẻ kết quả lên nối tiếp. Cố ý giảm chuyển động để diễn tả trạng thái nghỉ. |
| 47.30 | Chỉnh lại cách hiểu | Trở về người kể bên gương. Tay giơ lên chặn ý hiểu sai. Hai nhãn nhỏ xuất hiện khi tách vấn đề thời điểm và loại sản phẩm. |
| 51.20 | Cho xem đúng tuýp | Người lùi trái, sản phẩm vào huy hiệu tròn bên phải. Tên ở thanh xanh, từng dòng thuộc tính xếp dưới. Sau đó tay quay lại minh họa ban ngày và buổi tối. |
| 64.00 | Giỏ hàng rồi gửi bạn | Thẻ thông tin dạng giấy dán, tay trỏ giỏ. 65,95 giây đổi sang điện thoại với người kể. Hai yêu cầu dùng hai đạo cụ riêng. |

### Soi gần · Tích lũy rồi quét sạch

| Đầu tiếng ASR (s) | Khung hình | Giây hình | Mốc | Quan sát |
|---:|---:|---:|---|---|
| 36.98 | 2215 | 36.917 | Ăn • bát bắt đầu nở | Khoảng F2221 đạt cỡ lớn, sau đó thu lại. |
| 37.44 | 2244 | 37.400 | Uống • ly xuất hiện rõ | Dịch điểm chú ý một ô sang phải, không dọn bát. |
| 37.84 | 2265 | 37.750 | Hút • búi khói hiện rõ | Hình tròn rối có thể nhận ra trước khi đọc hết cụm. |
| 38.38 | 2302 | 38.367 | Lau • khăn hiện rõ | Hoàn tất hàng. Vị trí cuối cạnh mặt trời, tương phản nhờ mảng trắng. |
| 39.66 | 2382 | 39.700 | Trôi • mép sóng vào hình | Nhân vật đã bắt đầu nghiêng và rời chỗ. So thêm F2378. |
| 39.90 | 2396 | 39.933 | Giữa chừng • phủ gần kín | Một đường quét đi qua gần trọn bề ngang trong khoảng 14 khung. |

## V2 · Kem đánh răng • Hai màu gặp nhau

`chamdacungtom_7719919274285894933.mp4` · 2,892 khung

Cùng bán kem tím như V5 nhưng lập luận đi theo hướng khác. V2 loại dần các giả thuyết rồi biểu diễn quan hệ màu sắc. Nền tối xuất hiện đúng lúc cần đọc vùng giao nhau. Đây là mô phỏng trực quan, không tự chứng minh hiệu quả của kem.

| Từ giây | Ý chính | Dấu hiệu hình và cách tái dựng |
|---:|---|---|
| 0.00 | Đánh hai lần vẫn vàng | Mở sát khuôn mặt, bàn chải quét ngang, nhãn số lần nằm trên má. Lùi ra để thấy cốc và dấu bác bỏ. Chuyển từ hành vi sang nguyên nhân bằng một vật có sẵn trong cảnh. |
| 3.77 | Vết màu đến từ đâu? | Răng có mặt đứng trên đĩa. Kính lúp che thân răng, lộ lưới ô. Cốc nghiêng và đồ uống đi vào, các ô tối dần, số ngày tăng. Bàn chải đi qua mà màu còn nguyên. |
| 10.85 | Hai phương án chưa thuyết phục | Bảng phấn lần lượt đánh dấu từng dòng. 13,28 giây sang nền xanh, hóa đơn dài dần cạnh lịch. Độ dài hóa đơn gánh ý tốn kém. |
| 16.22 | Mấu chốt nằm ở màu | Quạt màu mở quanh một chốt. Làm mờ các lá khác, nâng riêng lá tím. Động tác tách lá báo trước màu sắp xuất hiện ở cảnh sau. |
| 19.20 | Tím đối diện vàng | Sân khấu gần đen. Vòng màu nhỏ phía trên chỉ vị trí, hai chùm sáng ở dưới diễn giải. Cho hai đĩa chồng vào nhau rồi chốt chữ, giữ vòng tham chiếu. |
| 23.25 | Ví dụ tóc nhuộm | Gương tròn giữ nguyên. Chai nghiêng, hạt tím rơi, đổi màu tóc sau khi hạt chạm. Cùng logic màu nhưng chuyển sang một vật quen thuộc. |
| 26.78 | Sản phẩm nối ví dụ | Tuýp và hộp trên nền quán cũ phủ tím. Một cốc ở trái nhắc lại nguyên nhân mở đầu. Tránh lồng thêm một bối cảnh mới khi cần đọc nhãn. |
| 29.78 | Thao tác và giới hạn | Bọt tím phủ miệng. Con trỏ chạy trên dải màu dưới cằm. 33,62 giây quay lại bảng phấn, gạch một cách hiểu và đánh dấu hai điều còn lại. |
| 37.50 | Các lợi ích bổ sung | Giọt tím mang khiên quanh răng, rồi lá xanh bay qua. Mỗi nhóm có một hướng và chức năng riêng, chủ thể giữa khung vẫn cố định. |
| 41.82 | Bằng chứng rồi mua và chia sẻ | Số tăng cùng các tuýp rơi. 43,42 giây trở lại người dùng, nút mua và máy bay giấy. Kết bằng cốc cà phê. Chỉ dùng số bán nếu có dữ liệu thật. |

### Soi gần · Đưa hai vật vào rồi hợp nhất

| Đầu tiếng ASR (s) | Khung hình | Giây hình | Mốc | Quan sát |
|---:|---:|---:|---|---|
| 20.16 | 1209 | 20.150 | Tím • đèn trái bắt đầu | Độ sáng tăng dần qua nhiều khung, vị trí gần như cố định. |
| 20.34 | 1220 | 20.333 | Tím đã sáng | Gần 0,18 giây để đạt độ sáng ổn định. |
| 21.00 | 1265 | 21.083 | Vàng • đèn phải vào | Lúc nhắc quan hệ đối diện, hai hình nằm ở hai phía. |
| 21.66 | 1314 | 21.900 | Hai màu • vùng giao mở | Hai tâm tiến vào giữa. Quan sát phần trắng giữa hai cung. |
| 22.30 | 1338 | 22.300 | Tiêu • hai hình gần trùng | Đỉnh chuyển động nằm ở kết quả của động từ. |
| 22.48 | 1356 | 22.600 | Nhau • hiện dòng chốt | Giữ hình đã hợp nhất để người xem đọc kết luận. |

## V3 · Quần nam • Cạp thun xin nghỉ hưu

`chamdacungtom_7722302912319278342.mp4` · 3,487 khung

Mẫu tốt nhất để học chuyển động có lực. Đặt thước đo trước khi kéo, cho thun biến dạng ngay dưới tay và giữ độ giãn sau khi buông. Câu đùa có tác dụng vì người xem vừa nhìn thấy phép thử thất bại.

| Từ giây | Ý chính | Dấu hiệu hình và cách tái dựng |
|---:|---|---|
| 0.00 | Vì sao thủng vẫn giữ? | Vào thẳng tư thế căng quần trên thùng rác. Đổi nét mặt, thêm bong bóng thoại. Đặt vật sắp bị vứt sát miệng thùng nhưng trì hoãn hành động. |
| 3.00 | Áo một lỗ và quần ba lỗ | Áo bay đi, quần được đặt lên bục. Đèn rọi và tủ kính nâng một món cũ thành báu vật. Cười nhờ đảo địa vị của vật. |
| 7.50 | Tiếc tiền hay sợ ai thấy? | Heo đất đặt giả thuyết. 9,50 giây ra phố đông, đám đông phản ứng rồi biến mất. Kính đen và ổ khóa chuyển ý sang bí mật. |
| 13.00 | Ngoại lệ khi phơi đồ | Ban công có các ô cửa cho hàng xóm thò đầu ra. Cắt gần vào quần. Lật năm, giảm chất lượng vải, giữ nguyên đường cạp. |
| 18.10 | Vì sao hỏng từ từ? | Phóng cạp thành nhiều dây lượn sóng có mặt. Kéo, nước và ánh sáng tác động vào sợi. Sợi rũ xuống và mệt mỏi thay cho một biểu đồ. |
| 22.05 | Mỗi ngày một chút | Lịch lật, cửa sổ đổi màu, quần rộng dần nhưng tay vẫn cầm đúng mép. 26,18 giây cắt sang chạy theo xe, sau đó đặc tả chân để lộ hậu quả. |
| 29.17 | Một phép thử tại nhà | Nền hoa văn nhìn từ trên xuống, hai vạch cố định. Kéo, giữ, mở ngón, tách tay, để cạp chùng rồi mới hiện dấu X. Kính, mũ, gậy, đơn nghỉ hưu vào cuối câu. |
| 34.03 | Mở ngăn kéo | Đổi trạng thái cảm xúc bằng hai tay ôm đồ mới và trái tim. Quần cũ còn trong ngăn có phản ứng riêng. Tên sản phẩm đã thấp thoáng trước khi được giới thiệu riêng. |
| 36.57 | Mát, co giãn, không siết | Dưa hấu làm mẫu trên ghế. Cảnh nóng đổi sang lạnh khi mặc, bốn mũi tên bung hướng, tay kéo mép vải. Dùng một vật thay cho ba cảnh tính năng. |
| 41.83 | Tổ ong, kích cỡ | Phóng vào lưới tổ ong và ong thợ. 44,97 giây chuyển ra cân ngoài chợ, kim cân và các cỡ là hai lớp tách biệt. |
| 47.62 | Giao hàng và giỏ | Nhân viên giao hàng vào cạnh thùng, nhãn phí và mũi tên hướng góc dưới. Kiểm tra lại vị trí giao diện đăng thực tế. |
| 50.60 | Đám tiệc và vòng lặp | Trở về trò đùa nghỉ hưu, đóng dấu quá hạn. 54,42 giây chuyển sang người bạn. Phóng xuyên lỗ quần về tư thế đầu từ khoảng 57,50 giây. |

### Soi gần · Kéo, giữ, thả và chờ phản ứng

| Đầu tiếng ASR (s) | Khung hình | Giây hình | Mốc | Quan sát |
|---:|---:|---:|---|---|
| 30.08 | 1806 | 30.100 | Kéo • bắt đầu mở rộng | Đối chiếu F1800. Mép vải đi cùng tay. |
| 30.36 | 1830 | 30.500 | Ra • gần đạt độ căng | Dải đỏ rộng thêm khoảng một nửa so với ban đầu. |
| 30.80 | 1848 | 30.800 | Thả • giữ một nhịp | Chữ đã ra nhưng hai bàn tay vẫn kẹp cạp. |
| 30.92 | 1862 | 31.033 | Tay • ngón bắt đầu mở | Mốc thay tư thế, không phải lúc đã rời hẳn. |
| 31.58 | 1880 | 31.333 | Khoảng chờ • tay tách khỏi cạp | Cạp vẫn rộng và võng. Mốc này minh họa phần chờ trước câu phủ định. |
| 31.58 | 1898 | 31.633 | Không • dấu X hai bên | Đánh dấu sau khi khán giả có thời gian thấy vải không hồi. |
| 32.84 | 1980 | 33.000 | Nghỉ hưu • hóa trang | Dồn kính, mũ, gậy và lá đơn vào câu đùa, không che phép thử trước đó. |

## V4 · Dầu gội • Ai là thủ phạm?

`chamdacungtom_7722375359538220308.mp4` · 4,012 khung

Mẫu cho sản phẩm có nhiều thông tin. Ba hệ thống giữ người xem khỏi lạc gồm câu đố A/B, huy hiệu bước và một tuýp chia bốn tầng. Cùng một bố cục được giữ qua cả danh sách. Chỉ ngăn được gọi tên mới sáng.

| Từ giây | Ý chính | Dấu hiệu hình và cách tái dựng |
|---:|---|---|
| 0.00 | Đổ lỗi rồi bác bỏ | Trên vai áo tối có vảy sáng, tay gãi, khung máy ảnh thu lại. Con dấu đỏ phản bác. 2,65 giây đổi sang gội với lịch đủ tuần rồi cận vai có người tuyết. |
| 5.98 | Nghi phạm A và B | Hai bóng đứng trước vạch đo. Đèn bàn xoay để chuyển sự chú ý. B có mũ che rồi lộ nhân vật nấm. Chưa đóng dấu đáp án ở đây. |
| 11.97 | Phóng vào da đầu | Kính lúp thành lối vào cận cảnh. Cờ số nối sang huy hiệu. Nhân vật nấm được lặp trên nhiều đầu người để thể hiện phạm vi. |
| 16.67 | Bước một, bữa ăn | Nang tóc làm cột, bàn dài chạy ngang. Giọt dầu rơi xuống đĩa, nấm ăn và lớn lên. Trò đùa buffet chỉ cần sửa miệng, bụng và đạo cụ. |
| 20.20 | Bước hai, phản ứng | Giữ cùng bố cục, đổi số. Chấm gai đỏ xuất hiện, da chuyển đỏ và nhăn mặt, vảy bật lên. Mỗi hậu quả có một dấu hiệu riêng. |
| 25.82 | Bước ba, vòng lặp gãi | Trong phòng họp, một rồi hai tay lên đầu. Lửa lớn dần và hai bảng xếp tầng. Cường độ thể hiện qua kích thước và số tay. |
| 29.92 | Mô phỏng thí nghiệm | Chuột, vùng phóng đại não, giọt rơi, thước mức tăng. Từng lớp đi sau lời. Cần đối chiếu nghiên cứu độc lập nếu viết nội dung mới, không suy kết quả trên người từ tranh. |
| 36.95 | Trở lại câu đố | Giữ nguyên hai vị trí đầu cảnh, lồng hạ và đáp án bật lên. 38,55 giây trở lại tờ lịch và ô trống hình tuýp. Cho chai khác đi qua trước khi ghép đúng dáng. |
| 42.20 | Lộ sản phẩm và tác động | Tuýp thật đi xuống vừa khuôn rồi có tia nhấn. 45,37 giây quay lại tóc, bọt quét ngang, sau đó hiện da và nhãn kết quả. |
| 49.88 | Bốn nguyên liệu | Mở mặt cắt tuýp. Bốn hàng tối chuyển sáng từ trên xuống cùng nhân vật và nhãn vàng. Ngăn cũ giữ sáng. Chuyển cảnh sau khoảng trống cuối danh sách. |
| 53.28 | Chỉ số và cách dùng | Kim chạy trên thước pH rồi dừng. 55,72 giây về phòng tắm. Nước, bọt, vòng xoay hai tay và xả sạch có thẻ bước đồng vị trí. |
| 59.62 | Kích cỡ, gửi bạn, xem giỏ | Tuýp vào cốc cạnh bàn chải làm thước đo. 62,27 giây tủ áo nhắc lại áo đen. 64,15 giây quay về khung chụp đầu phim với biểu cảm đổi và tay cầm hàng. |

### Soi gần · Mở bốn ngăn theo tên thành phần

| Đầu tiếng ASR (s) | Khung hình | Giây hình | Mốc | Quan sát |
|---:|---:|---:|---|---|
| 49.86 | 2993 | 49.883 | Bên trong • sang tuýp | Mặt tuýp còn nguyên trước khi mở lớp cắt. |
| 50.40 | 3030 | 50.500 | Gừng • nhãn số 1 | Đỉnh diện tích vàng ở F3035, rồi thu về cỡ đọc. |
| 51.00 | 3057 | 50.950 | Nhân sâm • nhãn số 2 | Hàng đầu còn sáng. Đạt đỉnh gần F3062. |
| 51.62 | 3094 | 51.567 | Hà thủ ô • nhãn số 3 | Một tên ba tiếng chỉ tạo một lần bật. |
| 52.28 | 3138 | 52.300 | Gạo lên men • nhãn số 4 | Đỉnh gần F3143. Các hàng trên không bật lần nữa. |
| 52.60 | 3174 | 52.900 | Men • giữ đủ bốn hàng | Giữ bố cục tới lần cắt F3197, nhường khoảng nghỉ cho người đọc. |

## V5 · Kem đánh răng • Bức tường sơn ướt

`chamdacungtom_7722378467848867093.mp4` · 3,611 khung

Đây là bài học về mặt nạ và tính liên tục. Hình răng, tường, lớp sơn và mảng bị cạo đều có cùng đường bao. Thay đổi lớp nhìn thấy cho cảm giác hành động có nguyên nhân. Mẫu này đặt nền vàng từ đầu để chuẩn bị cho màu tím về sau.

| Từ giây | Ý chính | Dấu hiệu hình và cách tái dựng |
|---:|---|---|
| 0.00 | Cạo hay đánh? | Bay cạo đã chạm bề mặt, mảnh trắng văng, răng hốt hoảng. Lùi ra lộ người cầm bàn chải. Cắt sang quán cơm, sau đó răng lao lên ngăn. |
| 6.33 | Đặt luật của phép ví von | Răng trắng đứng trước tường rồi thành mảng vàng cùng hình. Mép mái, lồng đèn, xe và nền gạch giữ vị trí để khán giả đọc đúng biến đổi. |
| 8.45 | Quét sơn trắng | Thợ đi vào từ trái, tay đưa con lăn qua nhiều lượt lên xuống. Phần vừa đi qua giữ trắng, hai mắt và miệng nằm trên lớp sơn nên không bị phủ. |
| 10.40 | Chỉ tên hai lớp | Tay chuyển sang pose chỉ. Nhãn thứ nhất trỏ vào trắng. Gần 12 giây mép phải cuộn lên có bóng, lộ lớp vàng, mũi tên thứ hai chỉ đúng phần vừa mở. |
| 13.82 | Bình thường và khi bị ướt | Trở lại tổng cảnh. Chải nhẹ đi qua, răng cười. Xoài và đồ uống rơi vào, vệt sơn chảy xuống và biển cảnh báo xuất hiện. |
| 20.50 | Chải lúc này | Bàn chải tiến gần, răng nhìn về phía đó. Dừng ở phản ứng rồi quét chéo. Mỗi lượt trừ thêm một phần trắng. Sáng tối luân phiên biểu thị nhiều ngày. |
| 27.03 | Quầy sơn | Hai vật đặt cạnh nhau để so sánh khả năng sửa. 30,68 giây về quán ăn với dấu hỏi, nối lại vấn đề ban đầu. |
| 32.47 | Ba thao tác | Giữ răng trước cây xanh. Nước vào, đồng hồ chạy, quạt quay rồi bàn chải đến. Thẻ dưới thay nội dung theo từng động tác. Đây là mô tả phim, không phải hướng dẫn chăm sóc răng. |
| 37.72 | Mở màn cho tuýp tím | Màn kẻ sọc rút xuống, hộp và tuýp đứng ở trung tâm trên nền vàng tia. Tên và ghi chú ở dưới, tách khỏi ảnh bao bì. |
| 41.02 | Hai màu đối diện | Khác V2, vòng màu tự làm sân khấu. Hạ sáng màu phụ, nối hai nút tím và vàng, kết luận nằm ở tâm. |
| 44.57 | Cửa hàng rửa xe | Hạt, bàn chải, bọt tròn tím phủ kín rồi rút để lộ răng cười. 49,88 giây sang sông nước với lá, quả và sản phẩm. |
| 52.18 | Giỏ rồi biển báo | Giỏ vào tay, mũi tên hướng xuống. 54,33 giây điện thoại mời gửi bạn. Biển sơn ướt quay lại rồi cắt cận bay cạo khoảng 59,72 giây để nối về đầu. |

### Soi gần · Tay lăn đến đâu, màu đổi đến đó

| Đầu tiếng ASR (s) | Khung hình | Giây hình | Mốc | Quan sát |
|---:|---:|---:|---|---|
| 8.92 | 546 | 9.100 | Quét • con lăn lên | Đạo cụ đã được đưa vào từ trước, bắt đầu đọc được vệt trắng. |
| 9.16 | 551 | 9.183 | Một • lên sát đỉnh | Vệt dọc trái còn nguyên trong lúc đổi hướng. |
| 9.34 | 563 | 9.383 | Lớp • giữa đường | Lượt xuống mở thêm phần giữa, mắt cười vẫn nằm trên lớp mới. |
| 9.66 | 580 | 9.667 | Trắng • lượt phải | Tăng độ phủ sau bước đi của con lăn. |
| 9.84 | 596 | 9.933 | Mỏng • bề mặt trắng | Mắt mở khi hành động hoàn tất. Dành khoảng lặng trước khi gắn nhãn. |
| 11.14 | 671 | 11.183 | Men • mũi tên thứ nhất | Định danh sau khi nhìn thấy thao tác. |
| 12.06 | 732 | 12.200 | Bức tường • lật góc | Góc phải bong lên, mép sáng và bóng tối tạo độ dày. |
| 12.90 | 774 | 12.900 | Ngà • mũi tên thứ hai | Chốt tên ở khoảng vàng đã lộ, tránh đè lên vùng trắng. |

## V6 · Son dưỡng • Mái ngói hình đôi môi

`chamdacungtom_7722671749195762945.mp4` · 4,186 khung

Mẫu mạnh nhất để học cách kiểm soát AI qua một quy luật hình ảnh duy nhất. Viên ngói vừa là da bong vừa là nhân vật. Một sợi liên kết nhỏ chuẩn bị cho phản ứng lớn. Sau đó chính mái hở ấy cho đội thợ một việc cụ thể để làm.

| Từ giây | Ý chính | Dấu hiệu hình và cách tái dựng |
|---:|---|---|
| 0.00 | Môi thành mái nhà | Cận người ngồi trên ngói, lùi ra mới đọc được toàn bộ hình môi. Bảng nhận định bị bác bỏ. Mái đổi từ sẫm nguyên vẹn sang có vảy vểnh để phân biệt hai ý. |
| 7.72 | Thói quen vô thức | Bàn tay có mặt, tự tiến lên. Hai khung họp và đèn đỏ minh họa cùng hành vi. Trở lại cận mặt, tay có lời thoại và người nhún vai. |
| 14.68 | Giới thiệu lại mái | Kéo người xem từ toàn cảnh vào một viên. F970 gần chỗ thay tỉ lệ mạnh. Cho mép ngói xoay quanh một đầu, để lộ phần bám và mũi tên. |
| 19.67 | Giật và bung | Giữ yên để thấy chỗ dính. Tay vào, kẹp, kéo căng, tia va chạm xuất hiện, ngói lân cận rơi theo. Bụi ngắn rồi khoảng hở còn lại cho câu sau. |
| 23.38 | Hậu quả và vòng lặp | Từ đúng lỗ hổng, giọt nước bay lên. 25,27 giây đổi sang vòng mũi tên ba nút, từng từ khóa khô, bong, bóc được gọi sáng riêng. |
| 27.70 | Phiên bản xử lý khác | Trở về viên cũ. Chặn tay bằng biển cấm, phủ mềm rồi cho một viên rời nhẹ. Phân biệt chủ động giật và tự rơi bằng gia tốc cùng số vật rơi. |
| 30.83 | Tấm bạt và đội thợ | Thỏi sáp vào cạnh mái. Tấm bạt kẻ sọc trùm từ trên. 34,50 giây chuyển sang hàng thợ trên sống mái. Mỗi thợ phải có đường đi vào và chỗ đứng. |
| 36.00 | Nước, trám, lăn và chắn | Xô nước, hai bay, con lăn, khiên E. Các dụng cụ cùng tác động vào một mép mái. Cho hai thợ phối hợp khi lời nối hai nguyên liệu chung tác dụng. |
| 44.00 | Thứ đội thợ sợ nhất | Cả nhóm ngừng việc, trời tối, bàn tay lớn đi xuống. Tạm hoãn để lộ đối thủ đúng lúc gọi tên. 46,83 giây chuyển sang mẹo đổi thứ bàn tay đang cầm. |
| 49.62 | Giới thiệu riêng sản phẩm | Tuýp đã vào tay trước cảnh giới thiệu. Người kể chỉ sang phải, tia xanh làm nền. 53,02 giây chuyển sang thẻ ảnh thật kèm vệt màu, tích lần lượt hai thuộc tính. |
| 55.42 | Đời thường và giấy tờ | Cắt về cuộc họp. 56,92 giây hiện tài liệu, phóng vùng bảng, nhãn kết quả và từng mục. Chỉ dùng tài liệu kiểm chứng được của đúng mã hàng. |
| 60.05 | Khép lại nhận định | Trở về mái, sửa bảng bằng dấu gạch rồi thay dòng kết luận. 64,07 giây cho tuýp vào giỏ. 66,72 giây người bạn cầm điện thoại, phóng vào màn hình trở về cậu bé trên mái. |

### Soi gần · Giật một viên, bung cả mảng

| Đầu tiếng ASR (s) | Khung hình | Giây hình | Mốc | Quan sát |
|---:|---:|---:|---|---|
| 20.20 | 1214 | 20.233 | Giật • tay vào từ phải | Mạnh về hướng nhưng chưa làm cả mái đổ. |
| 20.32 | 1220 | 20.333 | Một • kẹp viên ngói | Giữ tiếp xúc giữa ngón tay và mép ngói. |
| 20.46 | 1254 | 20.900 | Viên • kéo căng | Khung này ở cuối giai đoạn lấy đà, sau mốc đầu tiếng. So với F1220 để thấy lực tích lũy. |
| 20.98 | 1263 | 21.050 | Bung • tia vàng đầu tiên | Tia đánh dấu lúc đứt liên kết. Đây là điểm nên canh khi chỉnh nhịp. |
| 21.08 | 1265 | 21.083 | Luôn • hình biến đổi mạnh | Bụi và cả hàng bắt đầu phản ứng. Gần 44% điểm ảnh đổi hơn ngưỡng ở khung này. |
| 21.46 | 1288 | 21.467 | Mảng • mảnh rơi lan rộng | Vật chính đã lên cao, mảnh phía dưới tiếp tục rơi. |
| 22.00 | 1320 | 22.000 | Môi • đọc khoảng hở | Cho bụi tan, giữ lỗ hổng sang nguyên nhân tiếp theo. |
