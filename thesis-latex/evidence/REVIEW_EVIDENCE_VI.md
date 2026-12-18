# Đối chiếu minh chứng Giai đoạn 1

| Nhận định | Nguồn đối chiếu | Giới hạn |
|---|---|---|
| Dữ liệu và huấn luyện ở Chương 3, Bảng 5.2–5.4 | `docs-20261216T152427Z-1-001/docs/phase1_report/Phase1_AI_Report.md` và Phụ lục A | Đối chiếu cách chia, đơn vị quan sát, số lớp và cột đầu vào trước khi so sánh các bộ dữ liệu |
| Thử nghiệm TON theo nhóm ở Bảng 5.5–5.6 | `integrated-20261214`, [đối chiếu dự đoán](../analysis/recheck.json), [mẫu khó phân biệt](../analysis/ambiguity.json) | Ba tiến trình cục bộ. Số liệu đánh giá lại dự đoán không chứng minh đã huấn luyện lại |
| Quyền xem và in ở Bảng 4.4 | `hospital-zta-sdn-fl/services/security_ops/zta_gateway` tại `f83e93d` | Phiên hợp lệ của bác sĩ và điều dưỡng có thể đọc dữ liệu mẫu. Chỉ bác sĩ có quyền in. Yêu cầu HTTP tới CUPS chưa xác nhận máy đã in |
| Danh tính sinh viên và giảng viên tại Phụ lục E | [kết quả kiểm thử ứng dụng](../analysis/check_portal.json) trên mã tích hợp `be0cea1` | Tài khoản mô phỏng và hàng đợi thử nghiệm. Không chuyển số liệu này thành kết quả thực tế của vai trò bệnh viện |
| Kế hoạch luật ở Bảng 5.8 | [kiểm thử kế hoạch](../analysis/check_policy.json), [bản ghi thiết kế](design-check.txt) | Kế hoạch sinh ngoại tuyến và thao tác có người duyệt là hai loại bằng chứng riêng. Chưa có bản ghi tự động cô lập trên toàn hệ thống |
| Chi phí ở Bảng 5.9–5.10 | [hồ sơ đo](../analysis/score_profile.json) và kích thước mô hình | Lượng tham số là ước tính. Thời gian chấm một bản ghi chỉ là một phần của thời gian phản ứng |

## Gói bằng chứng cần bổ sung khi có môi trường chạy

1. Toàn lưu phiên bản topology EVE-NG, ánh xạ cổng và kết quả kết nối của máy đích lẫn máy đối chứng trước, trong và sau thời gian giới hạn. Đính kèm thông báo nhận luật của controller cùng bộ đếm trên switch.
2. Hào lưu mã phiên bản, cách chia dữ liệu, ngưỡng đã chốt, kết quả theo từng cơ sở và số byte thực truyền mỗi vòng khi chạy trên các máy riêng. Tách bản ghi huấn luyện khỏi tập đánh giá cuối.
3. Trường gắn cùng mã thử nghiệm vào các mốc quan sát, quyết định, thực thi và khôi phục. Với dịch vụ in, lưu quyết định truy cập và mã công việc do hàng đợi xác nhận. Chỉ báo cáo độ trễ sau khi đối chiếu đồng hồ và số lượt đo.
4. Dùng dữ liệu giả lập, loại bỏ thông tin nhận diện, mật khẩu và mã phiên trước khi đưa bằng chứng vào báo cáo. Với thử nghiệm chưa thực hiện, giữ ở dạng kế hoạch.

Các đường dẫn nội bộ tính từ thư mục dự án hoặc kho mã tương ứng. Gói báo cáo chỉ chứa bản tổng hợp và mã đối chiếu. Xem [hướng dẫn tái lập](../README.md).
