<#
.SYNOPSIS
PowerShell runner for standalone skill repository hpe-study-abroad-consulting-license.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/hpe-study-abroad-consulting-license'
)

$ErrorActionPreference = 'Stop'
$SkillId = '362'
$SkillSlug = 'hpe-study-abroad-consulting-license'
$RepoUrl = 'https://github.com/vbc-official/hpe-study-abroad-consulting-license.git'

$RequiredInputs = @(
    @{ Field = 'Giấy chứng nhận ĐKKD'; Detail = 'Doanh nghiệp được thành lập hợp pháp có mã ngành 8560 (Dịch vụ hỗ trợ giáo dục - chi tiết tư vấn du học).' },
    @{ Field = 'Hồ sơ nhân viên trực tiếp tư vấn'; Detail = 'Bằng tốt nghiệp đại học trở lên, Chứng chỉ ngoại ngữ (tối thiểu bậc 4 theo Khung năng lực 6 bậc hoặc tương đương) và Chứng chỉ bồi dưỡng nghiệp vụ tư vấn du học.' },
    @{ Field = 'Trụ sở & Trang thiết bị văn phòng'; Detail = 'Hợp đồng thuê văn phòng ổn định, trang bị máy tính, internet, khu vực tiếp phụ huynh/học sinh và lưu trữ hồ sơ.' },
    @{ Field = 'Đề án hoạt động tư vấn du học'; Detail = 'Mô tả thị trường mục tiêu, quy trình tư vấn - xử lý hồ sơ, đối tác trường nước ngoài và phương án tài chính.' }
)
$Checklist = @(
    'Đề án hoạt động dịch vụ tư vấn du học chi tiết và chuẩn mẫu Sở GD&ĐT.',
    'Bộ hồ sơ nhân sự tư vấn đã kiểm tra đối chiếu 3 loại văn bằng/chứng chỉ hợp lệ.',
    'Văn bản đề nghị cấp Giấy chứng nhận hoạt động dịch vụ tư vấn du học theo Nghị định 125/2024/NĐ-CP.',
    'Mẫu Hợp đồng dịch vụ tư vấn du học minh bạch (quy định rõ mốc thanh toán và điều khoản hoàn phí).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thủ tục xin Giấy chứng nhận hoạt động dịch vụ tư vấn du học'
            Category = 'Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
