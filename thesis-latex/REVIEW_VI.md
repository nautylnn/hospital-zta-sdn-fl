# Hướng dẫn rà soát báo cáo Giai đoạn 1

Mở [báo cáo](main.pdf) để xem toàn văn hoặc [tập hình](figure-atlas.pdf) để đối chiếu nhanh sơ đồ. Bản rà soát có 108 trang A4, 18 hình màu, 47 bảng và 40 tài liệu tham khảo. Các trang dưới đây tính từ bìa PDF. Khi biên dịch lại, hãy ưu tiên số mục trong mục lục.

## Những chỗ nhóm cần xác nhận trước khi nộp

1. Bìa dùng SPECIALIZED PROJECT / COMPUTER ENGINEERING PROJECT và ngành Computer Science and Engineering (phản ánh định hướng liên ngành). Bìa và trang Cam đoan đã đồng bộ ngày bảo vệ chính thức `04/01/2027`. Mã hội đồng đang để dòng chấm chờ điền. Tên học phần riêng và chữ ký cần kiểm tra lại trước khi in.
2. Ba thành viên giữ nguyên vai trò trên bìa (Trường — Leader/Integration, Hào — AI Lead, Toàn — Network Lead), đọc cam đoan trang 2 và ghi chú AI trong Lời cảm ơn. Bản dựng Giai đoạn 1 chỉ giữ Abstract tiếng Anh và bỏ phiếu nhiệm vụ / Tóm tắt tiếng Việt theo yêu cầu nhóm.
3. Mục 1.5 nêu đóng góp học thuật và thực tiễn. Bảng B.1 ghi phần việc theo thứ tự sinh viên trên bìa. Từng thành viên xác nhận phần mình phụ trách và bổ sung đường dẫn đến phiên bản đã bàn giao nếu có.
4. Đối chiếu Bảng 6.1 với đề cương Giai đoạn 1. Bảng 4.1 giải thích lựa chọn EVE-NG thay Mininet theo nhu cầu của mô hình. Không suy ra kết quả đo hiệu năng giữa hai nền tảng từ bảng này.

## Đọc theo câu hỏi

| Trang PDF | Vị trí | Điều cần kiểm tra |
|---|---|---|
| 13–17 | Chương 1 | Vì sao một máy được xem dữ liệu vẫn cần quyền in riêng và cách hạn chế kết nối khi có cảnh báo |
| 18–33 | Chương 2 | Cơ sở cho quyết định theo từng tài nguyên, ánh xạ máy trạm đến cổng mạng và cập nhật mô hình |
| 34–43 | Chương 3 | Phân biệt thí nghiệm tập trung với giao diện FL đề xuất cho nghiên cứu tiếp theo |
| 44–61 | Chương 4 | Hình 4.1 và Bảng 4.4 phân biệt kiến trúc dự kiến với hành vi đọc được từ mã |
| 62–75 | Chương 5 | Bảng 5.2–5.4 về AI tập trung, 5.5–5.6 về kiểm thử truy cập và chuyển tiếp, 5.7 về ước tính dung lượng |
| 76–78 | Chương 6 | Kết luận, giới hạn hiện tại và hướng mở rộng dữ liệu |
| 79–81 | Tài liệu tham khảo | Đối chiếu 16 bài tạp chí, 23 bài hội nghị và 1 sách chuyên khảo theo IEEE. Minh chứng nội bộ nằm ở Bảng B.2 |
| 82–108 | Phụ lục A–F | Kiểm kê đặc trưng, tái lập, kế hoạch nghiệm thu, mở rộng dữ liệu và thử nghiệm bổ sung |

## Phân biệt các kết quả

Kết quả AI chính thức của Giai đoạn 1 lấy từ Phase1_AI_Report.md. Hai mô hình của PoC tích hợp không được dùng để đánh giá Giai đoạn 1. Nhóm sẽ triển khai và đánh giá FL trong Giai đoạn 2. Macro-F1 và Accuracy là hai chỉ số khác nhau.

Đọc [hướng dẫn kiểm chứng](evidence/REVIEW_EVIDENCE_VI.md) trước khi bổ sung kết quả. Mọi thay đổi về ngưỡng, cách chia dữ liệu hoặc điều kiện đo cần được phản ánh ở Abstract, Chương 3, Chương 5 và kết luận.
