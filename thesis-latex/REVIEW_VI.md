# Rà soát đồ án Giai đoạn 1

Bản ngày 18/12/2026 có 119 trang A4 gồm 12 trang đầu, 58 trang nội dung chính, 4 trang tài liệu tham khảo và 45 trang phụ lục. Báo cáo tiếng Anh có 5 chương, 24 hình, 63 bảng và 54 tài liệu tham khảo. Số trang PDF bên dưới tính từ trang bìa. Nếu thay phiếu nhiệm vụ bằng nhiều trang, hãy dùng số hình và số bảng để tìm.

## Phạm vi theo đề xuất của nhóm

Mục (4) của đề xuất quy định sáu nhiệm vụ. Mục (7) quy định năm chương. Các kết quả mô phỏng FedAvg và phản hồi có người duyệt được lưu để tham khảo ở Phụ lục E. Chuyển mô hình sang FL phân tán, IPS tự động và đánh giá toàn hệ thống nằm ở mục (5) của đề xuất, thuộc Giai đoạn 2.

Mở [báo cáo](main.pdf), [bộ hình](figure-atlas.pdf) và [hướng dẫn đối chiếu bằng chứng](evidence/REVIEW_EVIDENCE_VI.md).

| Nhiệm vụ | Vị trí trong PDF | Điều cần đối chiếu |
|---|---|---|
| 1. Lý thuyết ZTA và SDN | Chương 2, tr. 18–30 | Phân biệt chủ thể, thiết bị, tài nguyên, nơi ra quyết định và nơi thực thi. |
| 2. Phân tích IoT và Edge | Chương 3, tr. 31–37 | DDoS có đánh giá định lượng. Ransomware và botnet được phân tích theo dấu hiệu và giới hạn quan sát. |
| 3. Mô phỏng mạng trên EVE-NG | Mục 4.1, tr. 38–40, Bảng và Hình 4.1, tr. 39 | Hai tệp .unl thể hiện mạng campus và lab thu gọn. Khi demo, đối chiếu cổng, VLAN và cấu hình đang chạy trên thiết bị. |
| 4. Thiết kế FL-IDS | Hình 4.8, tr. 54 | Kiểm tra đặc trưng, cách cập nhật, số mẫu, phiên bản và dữ liệu được giữ ở biên. |
| 5. Vi phân đoạn và xác thực liên tục | Bảng 4.2, tr. 41 và Hình 5.4, tr. 64 | Đã kiểm tra ứng dụng và OVS cục bộ. Đo thời gian thu hồi quyền trên lab EVE-NG và kiểm tra máy đối chứng vẫn đến được gateway. |
| 6. Baseline học sâu tập trung | Hình 4.5, tr. 48, Hình 4.7, tr. 53 và Hình 5.3, tr. 62 | Tách benchmark từng nguồn khỏi lần chạy TON theo nhóm. Tập kiểm thử 21.011 dòng, accuracy 97,87%, recall DDoS 93,65%, F1 DDoS 0,9548. |

## Vì sao nhóm chuyển từ Mininet sang EVE-NG?

Nhóm chọn EVE-NG làm nền tảng duy nhất sau khi phân tích yêu cầu của mạng bệnh viện. Nhóm cần đối chiếu cấu hình vIOS L2 với cổng thật trong sơ đồ. Ví dụ, trên switch tòa A, Gi0/1 và Gi0/2 nối đến hai core khác nhau. Một mô hình chỉ mô phỏng đường đi sẽ cần thêm bước đối chiếu với cấu hình thiết bị. Lab EVE-NG giữ được cả tên cổng lẫn image để nhóm kiểm tra cấu hình. Không cần dựng thêm Mininet.

Mininet có lợi thế khi cần lặp nhiều kịch bản OpenFlow bằng Python với ít RAM. Với EVE-NG, nhóm chọn lab sáu máy để giảm mức RAM khai báo xuống 5.888 MB. Chưa đo hiệu năng so sánh hai nền tảng. Quyết định này thuộc nhóm, không hàm ý đã có văn bản phê duyệt thay đổi đề cương.

EVE-NG mô phỏng hạ tầng. Cổng dịch vụ xét quyền, chương trình điều phối áp luật đã duyệt và OVS thực thi luật. Khi demo, phân biệt quyền in và quyền tới gateway. Sinh viên có thể tới gateway nhưng vẫn bị từ chối in.

## Khi trình bày

1. Bắt đầu ở Hình 1.1, trang PDF 15. Giới thiệu phạm vi hai nhánh. Mục 1.6 trang PDF 16–17 ghi phần chung và phần từng người.
2. Theo dõi 69.876 luồng TON_IoT qua 36.740 mẫu train, 12.125 mẫu validation và 21.011 mẫu test. Trên validation, MLP 6 trường chọn ngưỡng 0,502826 theo F1 lớp DDoS. Nhóm theo vectơ vẫn để 37 địa chỉ nguồn xuất hiện ở cả train và test.
3. Đối chiếu khóa `central_mlp_base` trong `integrated-20261214/final/metrics.json` với Hình 5.3. Đếm 15.831 âm đúng, 127 dương giả, 321 âm giả và 4.732 dương đúng. Mốc trên 95% áp dụng cho accuracy của phép thử này. Không gán con số đó cho recall hoặc toàn hệ thống.
4. Kết thúc bằng Bảng 5.8 trang PDF 69 và kết luận trang 70. Chuẩn bị minh chứng cho nhiệm vụ 3 và 5 trước khi xác nhận hoàn thành. Phụ lục E từ trang 92 ghi thử nghiệm thăm dò, Phụ lục F từ trang 112 nêu kế hoạch tiếp theo.

## Trước khi nộp

- [ ] Đối chiếu với phiếu đề tài và thông báo của khoa. Bìa đang dùng Graduation Project – Phase 1 và Computer Networks and Information Security. Đề xuất gọi giai đoạn này là Đồ án chuyên ngành. Hỏi lại giảng viên về học phần, chương trình tiếng Anh, chức danh người hướng dẫn và mẫu bìa chính thức. Giữ nguyên tên tiếng Việt do nhóm trưởng cung cấp trên phiếu nháp. Xác nhận bản dịch tiếng Anh với giảng viên.
- [ ] Điền hội đồng và tháng/năm ở `metadata.tex`. Thay phiếu nháp bằng bản có chữ ký của giảng viên hướng dẫn theo hướng dẫn khoa. Đặt `signed-mission.pdf` cùng thư mục với `main.tex`. Biên dịch và xem lại mọi trang. Tránh đẩy phiếu có chữ ký lên kho công khai.
- [ ] Xác nhận họ tên, MSSV và phân công theo thực tế. Bản này ghi Trường phụ trách tích hợp và phối hợp nhóm, Hào phụ trách AI, Toàn phụ trách mạng. Phần này dựa trên mô tả điều phối, chưa phải xác nhận đóng góp có chữ ký.
- [ ] Nhóm tự đọc lại lời cam đoan, phần ghi nhận hỗ trợ AI, lời cảm ơn và quy định liêm chính học thuật trước khi ký. Không có chữ ký tự tạo.
- [ ] Đối chiếu bảng benchmark với kết quả chạy gốc. Báo cáo AI tổng hợp ghi macro-F1 bằng 0,9988 cho CICIDS2017 với CNN–BiLSTM bỏ cổng. Tài liệu Day 13 có giá trị 0,9991 của lần chạy khác. Luận văn dùng 0,9988, ghi rõ chênh lệch ở Chương 5. Cần bổ sung mã lần chạy, seed, tệp kết quả và phiên bản dữ liệu để chốt.
- [ ] Đóng băng các phiên bản dùng khi bảo vệ. Bằng chứng thiết kế cũ gắn với `hospital-zta-sdn-fl` ở a870d74. Phần đọc mã FastAPI và RADIUS được đối chiếu tại 4da5cd7. Mô hình tích hợp trong `hospital-integrated` ở be0cea1 thuộc nhánh `feat/integrated-eve-review`. Phải kiểm tra lại khi hợp nhất thay đổi. Bản báo cáo này không tự hợp nhất hai kho.
- [ ] Kiểm tra số liệu đã vẽ lại từ báo cáo AI của nhóm. Các mục nội bộ trong danh mục tham khảo cần được nhóm lưu kèm mã nguồn và kết quả để hội đồng có thể đối chiếu. Các tài liệu ngoài gồm tiêu chuẩn, bài báo, tài liệu kỹ thuật và mô tả bộ dữ liệu.

## Các kết quả có thể kiểm tra lại

Thư mục `analysis` giữ chương trình và kết quả tổng hợp dạng JSON cùng tên. Lệnh chạy lại nằm trong [README.md](README.md). Chương trình cần đúng thư mục dữ liệu chạy hoặc bản mã tích hợp ghi trong hướng dẫn. Không cần thư mục này để đọc PDF. Khi biên dịch LaTeX phải giữ `analysis/pipeline_note.tex`.

| Tệp | Phạm vi |
|---|---|
| `recheck` | Kiểm tra 5 phần dữ liệu, 2 mô hình 60 vòng, chấm lại 21.011 dòng test và bootstrap theo nhóm. Không huấn luyện lại toàn bộ benchmark. |
| `ambiguity` | Đếm các vectơ lặp, xung đột nhãn và trùng sau khi giảm số đặc trưng. 5 mẫu đầu vào thường gặp nhất chiếm 9.009 dòng. Với 3 vectơ mang hai nhãn, mọi luật phân loại nhị phân cố định trên 6 trường đều sai tối thiểu 71 dòng trên tập này. |
| `score_profile` | Thời gian gọi hàm score trên máy Windows sau khi làm nóng. Không bao gồm thời gian gom luồng, truyền, xét duyệt và áp luật. |
| `check_portal` | 16 kiểm tra với tài khoản tạm, thời gian giả lập và cơ sở dữ liệu tạm. Hai công việc in mô phỏng được chấp nhận cho giảng viên. Không gọi Google hay máy in. |
| `check_policy` | 236 đối chiếu trong 7 trạng thái. 20 trường hợp chuyển đúng cổng và 216 trường hợp loại bỏ. Đây là kiểm tra luật trong bộ diễn giải giới hạn. Không có 236 gói tin thực gửi lên switch. |

## Bằng chứng còn cần bổ sung

1. **Trường và Toàn** lưu sơ đồ EVE-NG chạy thật, cấu hình đã triển khai, phiên bản switch, trạng thái trước và sau cập nhật cùng kết quả kiểm tra khi một switch chưa nhận thay đổi. Phải có máy đối chứng vẫn dùng dịch vụ được. Bổ sung kiểm tra ARP khi bộ nhớ đệm trống, DNS, đồng bộ giờ, đường quản trị và khôi phục khi hết hạn.
2. **Trường** đối chiếu đăng nhập qua nhà cung cấp danh tính với danh sách vai trò do trường quản lý nếu được cấp môi trường thử. Kiểm tra kịch bản sinh viên bị từ chối, giảng viên được phép và người vận hành không mặc nhiên có quyền in. Chỉ lưu bằng chứng đã ẩn thông tin cá nhân. Không đưa token, mật khẩu hoặc mã xác thực vào phụ lục.
3. **Hào** tách kết quả offline và đo trên luồng mới. Trong thí nghiệm thăm dò ở Phụ lục E, mô hình FedAvg 6 trường đạt accuracy 97,48%, recall DDoS 91,45% và F1 lớp DDoS 94,59%. Ở ngưỡng chuyển duyệt 0,80 của mô hình 10 trường, không có mẫu UDP DDoS nào trong 1.261 mẫu được chuyển duyệt. Không diễn giải thành kết luận mọi mô hình đều không phát hiện UDP. Cả hai mô hình đều bỏ sót 212 dòng DDoS không ghi nhận phản hồi.
4. **Cả nhóm** đo một chuỗi có cùng mã sự kiện từ quan sát đến quyết định, phê duyệt, kiểm tra bảng luật, thiết bị đối chứng và phục hồi. Đo riêng thời gian của từng chặng. So sánh kết quả thực với giao thức ở Phụ lục C.
5. **Mở rộng dữ liệu** ưu tiên CIC-DDoS2019 cho UDP và CICIoT2023 cho tính đa dạng thiết bị. Dùng Bot-IoT, IoT-23, UNSW-NB15 theo đúng phạm vi nhãn. Các nguồn này chưa được ghép hay huấn luyện trong những kết quả đã báo cáo. Phụ lục D nêu cách kiểm tra đơn vị đo, ánh xạ nhãn, chia theo sự kiện và giữ riêng nguồn ngoài để đánh giá.

## Hồ sơ của bản này

Bản trước khi sửa phạm vi được sao lưu ở `DATN - Phase 1\thesis-before-eveng-20261218.zip`. Bản đọc và nguồn mới nằm trong `thesis-latex`. Các tệp tạo tự động như `.aux`, `.toc`, `.log` và `.bbl` không phải tài liệu kết quả. Dùng lệnh trong README để biên dịch lại khi sửa.
