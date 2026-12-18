#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "368",
  "slug": "hpe-corporate-training-b2b-proposal",
  "title": "Xây dựng Đề xuất đào tạo doanh nghiệp (In-house Training) theo TNA",
  "description": "Thực hiện quy trình Phân tích nhu cầu đào tạo (TNA - Training Needs Analysis) cho khách hàng doanh nghiệp B2B và soạn thảo Đề xuất đào tạo (Training Proposal) gắn liền với mục tiêu kinh doanh và đo lường ROI.",
  "category": "Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Thông tin doanh nghiệp khách hàng",
      "detail": "Ngành nghề kinh doanh, quy mô nhân sự, bối cảnh thách thức hiện tại và mục tiêu kinh doanh năm."
    },
    {
      "field": "Chân dung học viên mục tiêu",
      "detail": "Chức danh, cấp bậc (nhân viên, quản lý cấp trung, lãnh đạo), số lượng học viên và trình độ hiện tại."
    },
    {
      "field": "Vấn đề hiệu suất cần giải quyết",
      "detail": "Khoảng trống năng lực (Skill Gap) hoặc KPI công việc đang bị sụt giảm mà doanh nghiệp kỳ vọng đào tạo sẽ cải thiện."
    },
    {
      "field": "Ngân sách & Thời lượng dự kiến",
      "detail": "Số ngày/buổi đào tạo, hình thức (Offline tại công ty/resort hay Online) và khung ngân sách dự kiến của HR."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Thực hiện Phỏng vấn & Khảo sát Phân tích nhu cầu (TNA)",
      "actions": [
        "Tổ chức cuộc họp Discovery Call (30-45 phút) với Trưởng bộ phận chuyên môn và HR/L&D để tìm ra nguyên nhân gốc: vấn đề đến từ thiếu kỹ năng (Skill), thiếu động lực (Will) hay do quy trình/công cụ?",
        "Gửi bảng khảo sát nhanh (Pre-training Survey) hoặc xem mẫu tình huống công việc thực tế của doanh nghiệp để lấy dữ liệu may đo bài tập."
      ]
    },
    {
      "stepTitle": "Thiết kế Giải pháp đào tạo may đo (Tailor-made Program)",
      "actions": [
        "Chuyển hóa các điểm nghẽn từ TNA thành mục tiêu đào tạo cụ thể và lựa chọn nội dung cốt lõi (loại bỏ lý thuyết hàn lâm không liên quan đến công việc của học viên).",
        "Thiết kế tối thiểu 50% thời lượng là Case study, Role-play sử dụng chính sản phẩm, quy trình và dữ liệu thực tế của doanh nghiệp khách hàng."
      ]
    },
    {
      "stepTitle": "Xây dựng Lộ trình 3 giai đoạn (Before - During - After Training)",
      "actions": [
        "Giai đoạn Trước đào tạo: Khảo sát kỳ vọng, đọc tài liệu chuẩn bị (Pre-work) để đồng bộ nền tảng.",
        "Giai đoạn Trong & Sau đào tạo: Thực hành tại lớp + Kế hoạch hành động cá nhân (Action Plan 30 ngày) + Buổi Coaching/Follow-up sau 3-4 tuần để đo chuyển hóa hành vi."
      ]
    },
    {
      "stepTitle": "Soạn thảo Đề xuất đào tạo (B2B Training Proposal) & Báo giá",
      "actions": [
        "Cấu trúc Proposal chuyên nghiệp gồm 6 phần: Tóm tắt bối cảnh & TNA; Mục tiêu & Chuẩn đầu ra; Đề cương chi tiết từng học phần; Phương pháp & Cam kết may đo; Hồ sơ giảng viên (Bio); Báo giá phân tách hạng mục & Điều khoản.",
        "Đề xuất 2 gói lựa chọn (ví dụ: Gói Tiêu chuẩn chỉ gồm giảng dạy vs Gói Toàn diện gồm TNA sâu + Giảng dạy + Follow-up Coaching sau khóa) để khách hàng dễ chọn."
      ]
    },
    {
      "stepTitle": "Trình bày Proposal, Chốt hợp đồng và Nghiệm thu báo cáo",
      "actions": [
        "Thuyết trình Proposal trực tiếp với người ra quyết định (HRD/CEO), nhấn mạnh vào kết quả chuyển hóa hành vi và cách đo lường sau khóa học.",
        "Sau khi kết thúc khóa học, gửi Báo cáo tổng kết đào tạo (Post-training Report) gồm điểm đánh giá, điểm mạnh/yếu của đội ngũ và khuyến nghị tiếp theo cho HR."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc 70-20-10 trong đào tạo doanh nghiệp: Đào tạo trên lớp (10%) chỉ tạo ra thay đổi khi kết hợp với Coaching/Phản hồi (20%) và Áp dụng vào công việc thực tế có theo dõi (70%).",
    "Công thức ROI đào tạo (Phillips): ROI (%) = [(Lợi ích quy đổi thành tiền từ đào tạo - Tổng chi phí đào tạo) / Tổng chi phí đào tạo] x 100%.",
    "Quy tắc báo giá B2B: Luôn tách bạch rõ Phí giảng dạy/Thiết kế chương trình (Cố định theo lớp) và Chi phí hậu cần/đi lại/tài liệu in ấn (Biến đổi theo đầu người hoặc địa điểm)."
  ],
  "pitfalls": [
    "Gửi một file đề cương mẫu (Brochure) có sẵn cho mọi doanh nghiệp mà không phỏng vấn TNA, khiến HR đánh giá thiếu chuyên nghiệp và chỉ so sánh giá.",
    "Nhận đào tạo các vấn đề thực chất do chính sách lương thưởng hoặc quy trình lỗi chứ không phải do thiếu kỹ năng, dẫn đến sau khóa học kết quả kinh doanh không đổi.",
    "Bỏ mặc khách hàng ngay sau ngày bế giảng mà không có buổi Follow-up hay Báo cáo tổng kết, làm mất cơ hội tái ký hợp đồng năm sau."
  ],
  "checklist": [
    "Bộ câu hỏi Phỏng vấn TNA (Discovery Call Questions) dành cho HR và Trưởng bộ phận.",
    "Bản Đề xuất đào tạo doanh nghiệp (B2B Proposal) hoàn chỉnh cấu trúc 6 phần kèm 2 gói báo giá.",
    "Mẫu Kế hoạch hành động sau đào tạo (30-Day Action Plan) gắn với chỉ số Kirkpatrick Level 3.",
    "Mẫu Báo cáo tổng kết sau đào tạo (Post-training Report) bàn giao cho Ban Giám đốc khách hàng."
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
