#!/usr/bin/env python3
"""Python runner and input validator for hpe-corporate-training-b2b-proposal."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
