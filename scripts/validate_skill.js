#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
