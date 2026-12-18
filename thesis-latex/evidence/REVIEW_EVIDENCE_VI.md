# Bằng chứng nên trình bày trước hội đồng

Bản đối chiếu 18/12/2026. Xem [bộ 24 hình](../figure-atlas.pdf), [kết quả kiểm tra thiết kế](design-check.txt) và [số liệu trích từ bản chạy đã lưu](verified-record.json). Mỗi trang trong bộ hình có một mục đánh dấu theo số hình của báo cáo.

## Bằng chứng chính cho Giai đoạn 1

Mở Hình 1.1 và Bảng 5.8 trước. Dùng Hình 4.7 và 5.3 cho baseline. Trong tệp metrics.json của bản chạy 14/12, mô hình central_mlp_base có 20.563 dự đoán đúng trên 21.011 mẫu kiểm thử. Mô hình fedavg_base có accuracy 97,48% trong cùng tệp. Các hệ số và phép đo của hai mô hình phải được ghi riêng.

Bảng 4.1 và Hình 4.1 giải thích lựa chọn EVE-NG. Chuẩn bị hai tệp lab và đối chiếu cổng với Phụ lục C. Thực hiện Bảng 4.2 trên cùng một lần chạy, giữ bằng chứng gateway và bảng luật OVS trước, trong và sau khi thu hồi quyền. Mã FastAPI ở revision 4da5cd7 dùng vai trò bác sĩ và RADIUS. Kịch bản sinh viên, giảng viên và OTP dùng ứng dụng riêng trong bản tích hợp.

## Bằng chứng bổ trợ từ các thí nghiệm cục bộ

| Hình trong luận văn | Điều có thể khẳng định | Mở cùng lúc khi bảo vệ |
|---|---|---|
| 4.4, PDF tr. 46 | Sinh viên và giảng viên cùng truy cập được cổng. Sau xác thực, chỉ vai trò đủ điều kiện được in. | [16 kiểm tra cục bộ](../analysis/check_portal.json) và [đoạn kiểm thử](https://github.com/nautylnn/hospital-zta-sdn-fl/blob/20487321246bb55760c1c8dc231bf77d639ce1b7/experiments/test_integrated.py#L148-L155). Chỉ ra mã 403, 200, 409 và hai bản ghi in giả lập. |
| E.3, PDF tr. 96 và 5.4, tr. 64 | Một cảnh báo đủ điều kiện vẫn cần người vận hành duyệt. Cổng 2 đi đến uplink 10 trước duyệt, bị chặn sau duyệt và đi lại được khi kiểm tra sau 62 giây. Trong thời gian chặn, cổng 1 vẫn đến uplink 10. | [Các phép kiểm tra trạng thái](https://github.com/nautylnn/hospital-zta-sdn-fl/blob/20487321246bb55760c1c8dc231bf77d639ce1b7/experiments/test_integrated.py#L208-L240), bản ghi kiểm thử và hai biên nhận 9/5 luật. Không suy ra thời điểm khôi phục chính xác. |
| E.1, PDF tr. 93 và E.6, tr. 108 | Ba máy khách có phân bố rất khác nhau. Ở ngưỡng chuyển duyệt 0,80, cả 1.189 mẫu UDP có phản hồi và 72 mẫu UDP không phản hồi đều không được chuyển duyệt. | [Kết quả chấm lại](../analysis/recheck.json), [phân nhóm](../analysis/score_profile.json) và [độ đa dạng](../analysis/ambiguity.json). Phân biệt ngưỡng phát hiện 0,388073 của mô hình 10 trường và ngưỡng chuyển duyệt. Không suy luận quan hệ nhân quả giữa lệch dữ liệu và lỗi UDP từ hai hình này. |

## Nguồn có thể đối chiếu ngay

- **Mạng campus.** Bản chính a870d74 có [định nghĩa EVE-NG](https://github.com/nautylnn/hospital-zta-sdn-fl/blob/a870d74da0c3eb4f703c45f5c8207ebf29ce7b97/infra/eveng/hospital_step1.unl) và [workflow CI](https://github.com/nautylnn/hospital-zta-sdn-fl/blob/a870d74da0c3eb4f703c45f5c8207ebf29ce7b97/.github/workflows/ci.yml). Đã chạy riêng `python -B scripts/validate_design.py` với PyYAML 6.0.5 trên bản làm việc Windows. Sáu nhóm đều đạt. Muốn khẳng định CI trên GitHub đã đạt, cần URL lần chạy và mã commit tương ứng.
- **Lab thu gọn.** Tệp `hospital-integrated/infra/review/generated/Hospital-Review.unl` có 6 máy, 7 vCPU và 5.888 MB RAM khai báo cho guest. Mở cùng `OVS-A.json`, `OVS-B.json` và hình 4.3. Đây là cấu hình dự kiến. Chưa đo mức RAM thực dùng hay chứng minh 6 guest đã chạy đồng thời.
- **SDN.** Biên nhận ở `final/e2e.txt` ghi revision 2048732. Bản tích hợp đang xem là be0cea1. Đã so sánh Git blob của tệp kiểm thử, topology, hai inventory, helper và portal giữa hai revision. Các tệp đó giống nhau. Bản ghi vẫn gắn với revision cũ. [236 phép kiểm tra logic](../analysis/check_policy.json) bổ sung cho thử nghiệm OVS dummy, không tính là 236 gói phát trực tiếp.
- **Học liên kết.** Thư mục `D:\HospitalLab\runs\integrated-20261214\final` có metrics.json, rounds.jsonl, hai model, e2e.txt và http.txt. Hai chuỗi 60 vòng có thứ tự liên tục. Log vòng lưu số hàng và mã băm, không có loss hay accuracy từng vòng. Chưa có cơ sở vẽ đường hội tụ. Các client là tiến trình cục bộ. Không dùng từ “ba bệnh viện”.
- **Giới hạn nguồn.** Liên kết GitHub dựa trên địa chỉ origin và mã commit cục bộ. Bản tích hợp chỉ thấy nhánh local trong lần kiểm tra này. Chưa xác nhận commit đó đã xuất hiện trên GitHub hoặc người ngoài có quyền xem. Nếu không mở được, dùng đúng đường dẫn tệp trong checkout `hospital-integrated`. Không công bố cơ sở dữ liệu, tệp private.json, cookie, mã OTP hay thông tin người dùng.

## Bằng chứng bổ sung khi chạy trên EVE-NG

1. **Trường và Toàn** quay một lượt liền mạch trong EVE-NG với máy đích và máy đối chứng. Hiện trạng thái trước duyệt, lúc bị chặn, sau khi khôi phục. Ghi lại thời điểm và mã sự kiện ở gateway, biên nhận switch, phép đo đi đến dịch vụ. Hiện tại hai bài thử HTTP và OVS là hai lượt riêng với mã sự kiện khác nhau.
2. **Toàn** ghi nhận cùng một Git revision trên A và B. Chụp khác biệt cấu hình, trạng thái đọc lại trên từng switch và phép thử đường được phép lẫn đường bị cấm. Thêm trường hợp một switch không nhận thay đổi và cách phục hồi.
3. **Hào** ghi validation loss, F1, recall UDP, số hàng và số byte mỗi vòng. Giữ ngưỡng cố định khi so sánh, dùng dữ liệu validation để chọn checkpoint. Chỉ mở tập test mới khi đã chốt phương án. Đánh dấu riêng 37 địa chỉ nguồn xuất hiện ở cả train và test của lần chạy hiện tại.
4. **Trường** bổ sung phiên đăng nhập thật do trường cho phép với hai tài khoản thử nghiệm. Che danh tính, giữ vai trò, kết quả và thời điểm. Phân biệt quyền gửi đến hàng đợi giả lập với bản in vật lý.

## Căn cứ trình bày hình

- [C4 – ký hiệu sơ đồ](https://c4model.com/diagrams/notation) gợi ý ghi phạm vi và hướng quan hệ rõ ràng. Bộ hình áp dụng có chọn lọc, không tuyên bố tuân thủ toàn bộ C4.
- [UK Government Analysis Function – biểu đồ dễ đọc](https://analysisfunction.civilservice.gov.uk/policy-store/charts-a-checklist/) hướng dẫn trình bày nhãn và phân biệt chuỗi dữ liệu. Các biểu đồ có số trực tiếp để người đọc không cần dựa hoàn toàn vào màu.
- [NIST SP 800-207](https://www.nist.gov/publications/zero-trust-architecture) và [McMahan et al., 2017](https://proceedings.mlr.press/v54/mcmahan17a.html) là căn cứ khái niệm. Số liệu và trạng thái kiểm thử thuộc dự án của nhóm.
