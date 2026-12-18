#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="362"
SKILL_SLUG="hpe-study-abroad-consulting-license"
REPO_URL="https://github.com/vbc-official/hpe-study-abroad-consulting-license.git"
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
  printf '  - %s: %s\n' "Giấy chứng nhận ĐKKD" "Doanh nghiệp được thành lập hợp pháp có mã ngành 8560 (Dịch vụ hỗ trợ giáo dục - chi tiết tư vấn du học)."
  printf '  - %s: %s\n' "Hồ sơ nhân viên trực tiếp tư vấn" "Bằng tốt nghiệp đại học trở lên, Chứng chỉ ngoại ngữ (tối thiểu bậc 4 theo Khung năng lực 6 bậc hoặc tương đương) và Chứng chỉ bồi dưỡng nghiệp vụ tư vấn du học."
  printf '  - %s: %s\n' "Trụ sở & Trang thiết bị văn phòng" "Hợp đồng thuê văn phòng ổn định, trang bị máy tính, internet, khu vực tiếp phụ huynh/học sinh và lưu trữ hồ sơ."
  printf '  - %s: %s\n' "Đề án hoạt động tư vấn du học" "Mô tả thị trường mục tiêu, quy trình tư vấn - xử lý hồ sơ, đối tác trường nước ngoài và phương án tài chính."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Đề án hoạt động dịch vụ tư vấn du học chi tiết và chuẩn mẫu Sở GD&ĐT."
  printf '%s\n' "2. [ ] Bộ hồ sơ nhân sự tư vấn đã kiểm tra đối chiếu 3 loại văn bằng/chứng chỉ hợp lệ."
  printf '%s\n' "3. [ ] Văn bản đề nghị cấp Giấy chứng nhận hoạt động dịch vụ tư vấn du học theo Nghị định 125/2024/NĐ-CP."
  printf '%s\n' "4. [ ] Mẫu Hợp đồng dịch vụ tư vấn du học minh bạch (quy định rõ mốc thanh toán và điều khoản hoàn phí)."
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
