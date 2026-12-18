#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="368"
SKILL_SLUG="hpe-corporate-training-b2b-proposal"
REPO_URL="https://github.com/vbc-official/hpe-corporate-training-b2b-proposal.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin doanh nghiệp khách hàng" "Ngành nghề kinh doanh, quy mô nhân sự, bối cảnh thách thức hiện tại và mục tiêu kinh doanh năm."
  printf '  - %s: %s\n' "Chân dung học viên mục tiêu" "Chức danh, cấp bậc (nhân viên, quản lý cấp trung, lãnh đạo), số lượng học viên và trình độ hiện tại."
  printf '  - %s: %s\n' "Vấn đề hiệu suất cần giải quyết" "Khoảng trống năng lực (Skill Gap) hoặc KPI công việc đang bị sụt giảm mà doanh nghiệp kỳ vọng đào tạo sẽ cải thiện."
  printf '  - %s: %s\n' "Ngân sách & Thời lượng dự kiến" "Số ngày/buổi đào tạo, hình thức (Offline tại công ty/resort hay Online) và khung ngân sách dự kiến của HR."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bộ câu hỏi Phỏng vấn TNA (Discovery Call Questions) dành cho HR và Trưởng bộ phận."
  printf '%s\n' "2. [ ] Bản Đề xuất đào tạo doanh nghiệp (B2B Proposal) hoàn chỉnh cấu trúc 6 phần kèm 2 gói báo giá."
  printf '%s\n' "3. [ ] Mẫu Kế hoạch hành động sau đào tạo (30-Day Action Plan) gắn với chỉ số Kirkpatrick Level 3."
  printf '%s\n' "4. [ ] Mẫu Báo cáo tổng kết sau đào tạo (Post-training Report) bàn giao cho Ban Giám đốc khách hàng."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
