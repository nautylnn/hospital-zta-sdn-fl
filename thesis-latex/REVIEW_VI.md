# Hướng dẫn rà soát báo cáo Giai đoạn 1

Mở [báo cáo](main.pdf) để xem toàn văn hoặc [tập hình](figure-atlas.pdf) để đối chiếu nhanh sơ đồ. Bản rà soát có 126 trang A4, 25 hình, 63 bảng và 54 tài liệu tham khảo. Các trang dưới đây tính từ bìa PDF. Khi biên dịch lại, hãy ưu tiên số mục trong mục lục.

## Những chỗ nhóm cần xác nhận trước khi nộp

1. Bìa dùng SPECIALIZED PROJECT và ngành Computer Science and Engineering. Mẫu tiếng Anh ghi tháng/năm nên bìa dùng 01/2027. Ngày dự kiến bảo vệ 04/01/2027 được ghi chú trong [metadata.tex](metadata.tex). Tên học phần riêng và mã hội đồng đang để trống. Kiểm tra tên đề tài dịch sang tiếng Anh, học vị giảng viên, họ tên và MSSV trước khi chốt.
2. Ba thành viên đọc ba câu cam đoan ở trang 2, đối chiếu nguồn mã và nguồn số liệu, sau đó tự ghi ngày và ký khi đồng ý. Xem cả phần ghi nhận hỗ trợ trong lời cảm ơn. Bản dựng Giai đoạn 1 chỉ có Abstract tiếng Anh và bỏ phiếu nhiệm vụ.
3. Mục 1.5 mô tả phần chung và đầu việc của Trường, Hào, Toàn. Từng thành viên xác nhận phần mình phụ trách và bổ sung đường dẫn đến phiên bản đã bàn giao nếu có.
4. Đối chiếu Bảng 6.1 với đề cương Giai đoạn 1. Bảng 4.1 giải thích lựa chọn EVE-NG thay Mininet theo nhu cầu của mô hình. Không suy ra kết quả đo hiệu năng giữa hai nền tảng từ bảng này.

## Đọc theo câu hỏi

| Trang PDF | Vị trí | Điều cần kiểm tra |
|---|---|---|
| 14–19 | Chương 1 | Vì sao một máy được xem dữ liệu vẫn cần quyền in riêng và cách hạn chế kết nối khi có cảnh báo |
| 20–35 | Chương 2 | Cơ sở cho quyết định theo từng tài nguyên, ánh xạ máy trạm đến cổng mạng và cập nhật mô hình |
| 36–47 | Chương 3 | Dữ liệu, cách chọn đặc trưng, mô hình cục bộ và tổng hợp. Tách thí nghiệm ba bộ dữ liệu với thử nghiệm TON theo nhóm |
| 48–65 | Chương 4 | Hình 4.1 và Bảng 4.4 phân biệt kiến trúc dự kiến với hành vi đọc được từ mã |
| 66–82 | Chương 5 | Bảng 5.2–5.6 về AI, Bảng 5.7–5.10 về kiểm thử, lượng dữ liệu ước tính và thời gian chấm điểm |
| 83–85 | Chương 6 | Kết luận, giới hạn hiện tại và hướng mở rộng dữ liệu |
| 86–89 | Tài liệu tham khảo | Đối chiếu nguồn công khai và phiên bản tài liệu nội bộ |
| 90–126 | Phụ lục A–F | Kiểm kê đặc trưng, tái lập, kế hoạch nghiệm thu, mở rộng dữ liệu và thử nghiệm bổ sung |

## Phân biệt các kết quả

Tại cùng 21.011 mẫu kiểm thử TON, mô hình tập trung bỏ sót 321 mẫu DDoS và báo nhầm 127 mẫu. FedAvg bỏ sót 432 mẫu và báo nhầm 97 mẫu. Khi thuyết trình, nêu cả 111 lần bỏ sót tăng thêm cùng 30 lần báo nhầm giảm đi. Thử nghiệm ba tiến trình trên cùng máy chưa đo được ảnh hưởng mạng giữa ba cơ sở độc lập.

Đọc [hướng dẫn kiểm chứng](evidence/REVIEW_EVIDENCE_VI.md) trước khi bổ sung kết quả. Mọi thay đổi về ngưỡng, cách chia dữ liệu hoặc điều kiện đo cần được phản ánh ở Abstract, Chương 3, Chương 5 và kết luận.
