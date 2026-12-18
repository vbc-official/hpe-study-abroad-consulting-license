#!/usr/bin/env python3
"""Python runner and input validator for hpe-study-abroad-consulting-license."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "362",
  "slug": "hpe-study-abroad-consulting-license",
  "title": "Thủ tục xin Giấy chứng nhận hoạt động dịch vụ tư vấn du học",
  "description": "Hướng dẫn chuẩn bị hồ sơ và điều kiện nhân sự, cơ sở vật chất để xin cấp Giấy chứng nhận đăng ký kinh doanh dịch vụ tư vấn du học tại Sở Giáo dục và Đào tạo.",
  "category": "Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Giấy chứng nhận ĐKKD",
      "detail": "Doanh nghiệp được thành lập hợp pháp có mã ngành 8560 (Dịch vụ hỗ trợ giáo dục - chi tiết tư vấn du học)."
    },
    {
      "field": "Hồ sơ nhân viên trực tiếp tư vấn",
      "detail": "Bằng tốt nghiệp đại học trở lên, Chứng chỉ ngoại ngữ (tối thiểu bậc 4 theo Khung năng lực 6 bậc hoặc tương đương) và Chứng chỉ bồi dưỡng nghiệp vụ tư vấn du học."
    },
    {
      "field": "Trụ sở & Trang thiết bị văn phòng",
      "detail": "Hợp đồng thuê văn phòng ổn định, trang bị máy tính, internet, khu vực tiếp phụ huynh/học sinh và lưu trữ hồ sơ."
    },
    {
      "field": "Đề án hoạt động tư vấn du học",
      "detail": "Mô tả thị trường mục tiêu, quy trình tư vấn - xử lý hồ sơ, đối tác trường nước ngoài và phương án tài chính."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Chuẩn hóa điều kiện nhân sự tư vấn viên chủ chốt",
      "actions": [
        "Đảm bảo nhân viên trực tiếp tư vấn có đủ 3 giấy tờ: Bằng đại học + Chứng chỉ ngoại ngữ bậc 4 trở lên (ví dụ IELTS >= 5.5/6.0 tùy quy đổi, JLPT N2, TOPIK 4...) + Chứng chỉ bồi dưỡng nghiệp vụ tư vấn du học.",
        "Ký hợp đồng lao động chính thức và đóng bảo hiểm xã hội theo quy định cho nhân sự đứng tên hồ sơ xin phép."
      ]
    },
    {
      "stepTitle": "Xây dựng Đề án hoạt động dịch vụ tư vấn du học",
      "actions": [
        "Biên soạn Đề án nêu rõ phạm vi hoạt động (thông tin trường học, hướng dẫn hồ sơ nhập học, hỗ trợ visa, định hướng trước khi bay), cơ cấu nhân sự và quy trình kiểm soát chất lượng.",
        "Chuẩn bị mẫu Hợp đồng dịch vụ tư vấn du học song ngữ/tiếng Việt quy định rõ lộ trình thanh toán và điều khoản hoàn phí nếu không đạt kết quả."
      ]
    },
    {
      "stepTitle": "Hoàn thiện bộ hồ sơ nộp Sở Giáo dục và Đào tạo",
      "actions": [
        "Tổng hợp Văn bản đề nghị cấp Giấy chứng nhận hoạt động dịch vụ tư vấn du học, bản sao ĐKKD, Đề án hoạt động và danh sách trích ngang kèm bản sao chứng thực bằng cấp của đội ngũ tư vấn viên.",
        "Nộp hồ sơ trực tuyến/trực tiếp tại Sở GD&ĐT tỉnh/thành phố nơi đặt trụ sở chính."
      ]
    },
    {
      "stepTitle": "Tiếp đoàn thẩm định thực tế tại văn phòng",
      "actions": [
        "Bố trí văn phòng đúng địa chỉ đăng ký, có biển hiệu công ty rõ ràng, tài liệu giới thiệu trường học quốc tế và hệ thống lưu trữ hồ sơ học viên.",
        "Đảm bảo nhân sự tư vấn đứng tên có mặt để trao đổi nghiệp vụ với đoàn kiểm tra của Sở GD&ĐT."
      ]
    },
    {
      "stepTitle": "Vận hành tuân thủ và báo cáo định kỳ",
      "actions": [
        "Chỉ ký kết hợp đồng và thu phí tư vấn sau khi có Giấy chứng nhận hoạt động; công khai giấy phép tại văn phòng và website.",
        "Thực hiện chế độ báo cáo số lượng du học sinh đã đưa đi định kỳ hàng năm cho Sở GD&ĐT và lưu trữ hồ sơ học viên theo quy định."
      ]
    }
  ],
  "rules": [
    "Công thức nhân sự tư vấn đạt chuẩn = Bằng Đại học + Ngoại ngữ >= Bậc 4 (Khung 6 bậc VN) + Chứng chỉ bồi dưỡng nghiệp vụ tư vấn du học.",
    "Lưu ý quan trọng: Nếu mở thêm chi nhánh tư vấn du học ở tỉnh/thành khác -> Phải làm thủ tục xin cấp Giấy chứng nhận hoạt động cho chi nhánh tại Sở GD&ĐT nơi đặt chi nhánh.",
    "Tuyệt đối không kết hợp tư vấn du học để môi giới xuất khẩu lao động trái phép hoặc làm giả hồ sơ chứng minh tài chính."
  ],
  "pitfalls": [
    "Nhân viên tư vấn có chứng chỉ ngoại ngữ hết hạn (như IELTS quá 2 năm) hoặc chưa kịp thi lấy Chứng chỉ bồi dưỡng nghiệp vụ tư vấn du học.",
    "Địa chỉ trụ sở là văn phòng ảo không có chỗ ngồi làm việc thực tế hoặc không có biển hiệu khiến đoàn thẩm định Sở GD&ĐT đánh trượt.",
    "Hợp đồng tư vấn du học mập mờ về chính sách hoàn phí khi rớt visa, dẫn đến tranh chấp kiện tụng với phụ huynh."
  ],
  "checklist": [
    "Đề án hoạt động dịch vụ tư vấn du học chi tiết và chuẩn mẫu Sở GD&ĐT.",
    "Bộ hồ sơ nhân sự tư vấn đã kiểm tra đối chiếu 3 loại văn bằng/chứng chỉ hợp lệ.",
    "Văn bản đề nghị cấp Giấy chứng nhận hoạt động dịch vụ tư vấn du học theo Nghị định 125/2024/NĐ-CP.",
    "Mẫu Hợp đồng dịch vụ tư vấn du học minh bạch (quy định rõ mốc thanh toán và điều khoản hoàn phí)."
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
