# Xây dựng Đề xuất đào tạo doanh nghiệp (In-house Training) theo TNA

> **Nhóm chuyên môn:** Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục | **Kho độc lập:** `vbc-official/hpe-corporate-training-b2b-proposal` | **Giấy phép:** MIT

Thực hiện quy trình Phân tích nhu cầu đào tạo (TNA - Training Needs Analysis) cho khách hàng doanh nghiệp B2B và soạn thảo Đề xuất đào tạo (Training Proposal) gắn liền với mục tiêu kinh doanh và đo lường ROI.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Xây dựng Đề xuất đào tạo doanh nghiệp (In-house Training) theo TNA** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Đơn vị đào tạo, giảng viên tự do hoặc trung tâm kỹ năng nhận được yêu cầu báo giá đào tạo nội bộ (In-house Training) từ phòng HR/L&D doanh nghiệp.
- Cần chuyển từ việc gửi báo giá chung chung sang Proposal chuyên nghiệp được thiết kế riêng (Tailor-made) để tăng tỷ lệ chốt hợp đồng B2B.
- Cần thiết kế khung đo lường hiệu quả sau đào tạo (Kirkpatrick Level 1-4) theo yêu cầu của Ban Giám đốc khách hàng.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `hpe-corporate-training-b2b-proposal` để thực hiện: Xây dựng Đề xuất đào tạo doanh nghiệp (In-house Training) theo TNA."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Xây dựng Đề xuất đào tạo doanh nghiệp (In-house Training) theo TNA."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Xây dựng Đề xuất đào tạo doanh nghiệp (In-house Training) theo TNA."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Mô hình Phân tích nhu cầu đào tạo 3 cấp độ (TNA: Organizational - Task/Role - Individual Analysis).
- Mô hình đánh giá đào tạo 4 cấp độ của Kirkpatrick (Reaction - Learning - Behavior - Results) và Phillips ROI Methodology.
- Thông lệ đấu thầu và cung ứng dịch vụ đào tạo B2B tại Việt Nam (Hợp đồng dịch vụ đào tạo, nghiệm thu theo KPI).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin doanh nghiệp khách hàng** | Ngành nghề kinh doanh, quy mô nhân sự, bối cảnh thách thức hiện tại và mục tiêu kinh doanh năm. |
| **Chân dung học viên mục tiêu** | Chức danh, cấp bậc (nhân viên, quản lý cấp trung, lãnh đạo), số lượng học viên và trình độ hiện tại. |
| **Vấn đề hiệu suất cần giải quyết** | Khoảng trống năng lực (Skill Gap) hoặc KPI công việc đang bị sụt giảm mà doanh nghiệp kỳ vọng đào tạo sẽ cải thiện. |
| **Ngân sách & Thời lượng dự kiến** | Số ngày/buổi đào tạo, hình thức (Offline tại công ty/resort hay Online) và khung ngân sách dự kiến của HR. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin doanh nghiệp khách hàng": "<Ngành nghề kinh doanh, quy mô nhân sự, bối cảnh >",
  "Chân dung học viên mục tiêu": "<Chức danh, cấp bậc (nhân viên, quản lý cấp trung>",
  "Vấn đề hiệu suất cần giải quyết": "<Khoảng trống năng lực (Skill Gap) hoặc KPI công >",
  "Ngân sách & Thời lượng dự kiến": "<Số ngày/buổi đào tạo, hình thức (Offline tại côn>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Thực hiện Phỏng vấn & Khảo sát Phân tích nhu cầu (TNA)
  - Tổ chức cuộc họp Discovery Call (30-45 phút) với Trưởng bộ phận chuyên môn và HR/L&D để tìm ra nguyên nhân gốc: vấn đề đến từ thiếu kỹ năng (Skill), thiếu động lực (Will) hay do quy trình/công cụ?
  - Gửi bảng khảo sát nhanh (Pre-training Survey) hoặc xem mẫu tình huống công việc thực tế của doanh nghiệp để lấy dữ liệu may đo bài tập.

### Bước 2: Thiết kế Giải pháp đào tạo may đo (Tailor-made Program)
  - Chuyển hóa các điểm nghẽn từ TNA thành mục tiêu đào tạo cụ thể và lựa chọn nội dung cốt lõi (loại bỏ lý thuyết hàn lâm không liên quan đến công việc của học viên).
  - Thiết kế tối thiểu 50% thời lượng là Case study, Role-play sử dụng chính sản phẩm, quy trình và dữ liệu thực tế của doanh nghiệp khách hàng.

### Bước 3: Xây dựng Lộ trình 3 giai đoạn (Before - During - After Training)
  - Giai đoạn Trước đào tạo: Khảo sát kỳ vọng, đọc tài liệu chuẩn bị (Pre-work) để đồng bộ nền tảng.
  - Giai đoạn Trong & Sau đào tạo: Thực hành tại lớp + Kế hoạch hành động cá nhân (Action Plan 30 ngày) + Buổi Coaching/Follow-up sau 3-4 tuần để đo chuyển hóa hành vi.

### Bước 4: Soạn thảo Đề xuất đào tạo (B2B Training Proposal) & Báo giá
  - Cấu trúc Proposal chuyên nghiệp gồm 6 phần: Tóm tắt bối cảnh & TNA; Mục tiêu & Chuẩn đầu ra; Đề cương chi tiết từng học phần; Phương pháp & Cam kết may đo; Hồ sơ giảng viên (Bio); Báo giá phân tách hạng mục & Điều khoản.
  - Đề xuất 2 gói lựa chọn (ví dụ: Gói Tiêu chuẩn chỉ gồm giảng dạy vs Gói Toàn diện gồm TNA sâu + Giảng dạy + Follow-up Coaching sau khóa) để khách hàng dễ chọn.

### Bước 5: Trình bày Proposal, Chốt hợp đồng và Nghiệm thu báo cáo
  - Thuyết trình Proposal trực tiếp với người ra quyết định (HRD/CEO), nhấn mạnh vào kết quả chuyển hóa hành vi và cách đo lường sau khóa học.
  - Sau khi kết thúc khóa học, gửi Báo cáo tổng kết đào tạo (Post-training Report) gồm điểm đánh giá, điểm mạnh/yếu của đội ngũ và khuyến nghị tiếp theo cho HR.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc 70-20-10 trong đào tạo doanh nghiệp: Đào tạo trên lớp (10%) chỉ tạo ra thay đổi khi kết hợp với Coaching/Phản hồi (20%) và Áp dụng vào công việc thực tế có theo dõi (70%).
- Công thức ROI đào tạo (Phillips): ROI (%) = [(Lợi ích quy đổi thành tiền từ đào tạo - Tổng chi phí đào tạo) / Tổng chi phí đào tạo] x 100%.
- Quy tắc báo giá B2B: Luôn tách bạch rõ Phí giảng dạy/Thiết kế chương trình (Cố định theo lớp) và Chi phí hậu cần/đi lại/tài liệu in ấn (Biến đổi theo đầu người hoặc địa điểm).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Gửi một file đề cương mẫu (Brochure) có sẵn cho mọi doanh nghiệp mà không phỏng vấn TNA, khiến HR đánh giá thiếu chuyên nghiệp và chỉ so sánh giá.
- [!] Nhận đào tạo các vấn đề thực chất do chính sách lương thưởng hoặc quy trình lỗi chứ không phải do thiếu kỹ năng, dẫn đến sau khóa học kết quả kinh doanh không đổi.
- [!] Bỏ mặc khách hàng ngay sau ngày bế giảng mà không có buổi Follow-up hay Báo cáo tổng kết, làm mất cơ hội tái ký hợp đồng năm sau.

### Checklist đầu ra bắt buộc
- [ ] Bộ câu hỏi Phỏng vấn TNA (Discovery Call Questions) dành cho HR và Trưởng bộ phận.
- [ ] Bản Đề xuất đào tạo doanh nghiệp (B2B Proposal) hoàn chỉnh cấu trúc 6 phần kèm 2 gói báo giá.
- [ ] Mẫu Kế hoạch hành động sau đào tạo (30-Day Action Plan) gắn với chỉ số Kirkpatrick Level 3.
- [ ] Mẫu Báo cáo tổng kết sau đào tạo (Post-training Report) bàn giao cho Ban Giám đốc khách hàng.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/hpe-corporate-training-b2b-proposal.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\hpe-corporate-training-b2b-proposal` (Windows) hoặc `~/.gemini/config/plugins/hpe-corporate-training-b2b-proposal` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/hpe-corporate-training-b2b-proposal/` vào `.agents/skills/hpe-corporate-training-b2b-proposal` hoặc `.claude/skills/hpe-corporate-training-b2b-proposal`.

### Cấu trúc tệp trong Repository
```text
hpe-corporate-training-b2b-proposal/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/hpe-corporate-training-b2b-proposal/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
