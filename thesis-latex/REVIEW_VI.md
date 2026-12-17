# Hướng dẫn rà soát luận văn của nhóm

Bản tiếng Anh ngày 17/12/2026 gồm 108 trang A4 tính cả phần đầu, 6 chương, 47 mục tham khảo và 4 phụ lục. Có 20 hình và 60 bảng. Từ Chương 1 đến hết Phụ lục D là 96 trang đánh số Ả Rập. Trang 1 của Chương 1 tương ứng trang thứ 13 trong PDF hiện tại. Nếu thay phiếu nhiệm vụ bằng bản nhiều trang, số thứ tự trang trong trình đọc PDF sẽ thay đổi.

Xem thêm [bằng chứng theo từng hình](evidence/REVIEW_EVIDENCE_VI.md) và [20 hình vector](figure-atlas.pdf).

## Thứ tự đọc đề xuất

| Trang in | Trang trong PDF | Nội dung và câu hỏi cần chốt |
|---|---|---|
| 5–6 | 17–18 | Mục 1.6 ghi việc chung và việc từng người. Ba thành viên xác nhận trách nhiệm, mã sinh viên và bằng chứng gắn với từng phần. |
| 7–13 | 19–25 | ZTA. Vì sao xác thực lại thành công vẫn có thể bị từ chối in? Tách danh tính người, thiết bị, dịch vụ và quyền đối với tài nguyên. |
| 13–19 | 25–31 | SDN. Điều gì xảy ra khi A nhận cấu hình mới còn B chưa nhận? Kiểm tra phiên bản, gói tin, đường về và ảnh hưởng đến thiết bị khác. |
| 23–31 | 35–43 | Hai quy trình AI, cách chọn nhãn, đặc trưng và chia dữ liệu. Đọc cùng Phụ lục A và B. |
| 32–43 | 44–55 | Cấu hình campus, mô hình thử nghiệm thu gọn, yêu cầu in, xác minh, phê duyệt và cô lập có thời hạn. |
| 44–59 | 56–71 | Đối chiếu benchmark, FedAvg, nhóm dữ liệu lặp, chi phí cảnh báo sai và các ca bỏ sót. |
| 60–65 | 72–77 | Mục 5.11 kiểm thử ứng dụng và luật. Mục 5.12 tách thời gian chấm điểm khỏi độ trễ toàn hệ thống. |
| 69–75 | 81–87 | Hạn chế dữ liệu, nguồn ứng viên, quy trình ghép và so sánh nhiều nguồn. |
| 88–96 | 100–108 | Phụ lục C và D dùng để chuẩn bị bằng chứng EVE-NG và lần thử dữ liệu tiếp theo. |

## Trước khi nộp

- [ ] Đối chiếu với phiếu đề tài và thông báo của khoa. Bìa đang dùng Specialized Project & Computer Engineering Project và Computer Science and Engineering. Hỏi lại giảng viên về học phần, chương trình tiếng Anh, chức danh người hướng dẫn và mẫu bìa chính thức. Giữ nguyên tên tiếng Việt do nhóm trưởng cung cấp trên phiếu nháp. Xác nhận bản dịch tiếng Anh với giảng viên.
- [ ] Điền hội đồng và tháng/năm ở `metadata.tex`. Thay phiếu nháp bằng bản có chữ ký của giảng viên hướng dẫn theo hướng dẫn khoa. Đặt `signed-mission.pdf` cùng thư mục với `main.tex`. Biên dịch và xem lại mọi trang. Tránh đẩy phiếu có chữ ký lên kho công khai.
- [ ] Xác nhận họ tên, MSSV và phân công theo thực tế. Bản này ghi Trường phụ trách tích hợp và phối hợp nhóm, Hào phụ trách AI, Toàn phụ trách mạng. Phần này dựa trên mô tả điều phối, chưa phải xác nhận đóng góp có chữ ký.
- [ ] Nhóm tự đọc lại lời cam đoan, phần ghi nhận hỗ trợ AI, lời cảm ơn và quy định liêm chính học thuật trước khi ký. Không có chữ ký tự tạo.
- [ ] Đối chiếu bảng benchmark với kết quả chạy gốc. Báo cáo AI tổng hợp ghi macro-F1 bằng 0,9988 cho CICIDS2017 với CNN–BiLSTM bỏ cổng. Tài liệu Day 13 có giá trị 0,9991 của lần chạy khác. Luận văn dùng 0,9988, ghi rõ chênh lệch ở Chương 5. Cần bổ sung mã lần chạy, seed, tệp kết quả và phiên bản dữ liệu để chốt.
- [ ] Đóng băng các phiên bản dùng khi bảo vệ. Mã mạng campus trong `hospital-zta-sdn-fl` ở a870d74. Mô hình tích hợp trong `hospital-integrated` ở be0cea1 thuộc nhánh `feat/integrated-eve-review`. Phải kiểm tra lại khi hợp nhất thay đổi. Bản báo cáo này không tự hợp nhất hai kho.
- [ ] Kiểm tra số liệu đã vẽ lại từ báo cáo AI của nhóm. Bốn mục nội bộ trong danh mục tham khảo cần được nhóm lưu kèm mã nguồn và kết quả để hội đồng có thể đối chiếu. Các tài liệu ngoài gồm tiêu chuẩn, bài báo, tài liệu kỹ thuật và mô tả bộ dữ liệu.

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
3. **Hào** tách kết quả offline và đo trên luồng mới. Mô hình 6 trường đạt accuracy 97,48%, recall DDoS 91,45% và F1 lớp DDoS 94,59%. Ở ngưỡng chuyển duyệt 0,80 của mô hình 10 trường, không có mẫu UDP DDoS nào trong 1.261 mẫu được chuyển duyệt. Không diễn giải thành kết luận mọi mô hình đều không phát hiện UDP. Cả hai mô hình đều bỏ sót 212 dòng DDoS không ghi nhận phản hồi.
4. **Cả nhóm** đo một chuỗi có cùng mã sự kiện từ quan sát đến quyết định, phê duyệt, kiểm tra bảng luật, thiết bị đối chứng và phục hồi. Đo riêng thời gian của từng chặng. So sánh kết quả thực với giao thức ở Phụ lục C.
5. **Mở rộng dữ liệu** ưu tiên CIC-DDoS2019 cho UDP và CICIoT2023 cho tính đa dạng thiết bị. Dùng Bot-IoT, IoT-23, UNSW-NB15 theo đúng phạm vi nhãn. Các nguồn này chưa được ghép hay huấn luyện trong những kết quả đã báo cáo. Phụ lục D nêu cách kiểm tra đơn vị đo, ánh xạ nhãn, chia theo sự kiện và giữ riêng nguồn ngoài để đánh giá.

## Hồ sơ của bản này

Bản đầu trước khi thay thế được sao lưu ở `DATN - Phase 1\thesis-before-20261216.zip`. Bản đọc và nguồn mới nằm trong `thesis-latex`. Các tệp tạo tự động như `.aux`, `.toc`, `.log` và `.bbl` không phải tài liệu kết quả. Dùng lệnh trong README để biên dịch lại khi sửa.
