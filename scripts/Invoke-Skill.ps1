<#
.SYNOPSIS
PowerShell runner for standalone skill repository hpe-corporate-training-b2b-proposal.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/hpe-corporate-training-b2b-proposal'
)

$ErrorActionPreference = 'Stop'
$SkillId = '368'
$SkillSlug = 'hpe-corporate-training-b2b-proposal'
$RepoUrl = 'https://github.com/vbc-official/hpe-corporate-training-b2b-proposal.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin doanh nghiệp khách hàng'; Detail = 'Ngành nghề kinh doanh, quy mô nhân sự, bối cảnh thách thức hiện tại và mục tiêu kinh doanh năm.' },
    @{ Field = 'Chân dung học viên mục tiêu'; Detail = 'Chức danh, cấp bậc (nhân viên, quản lý cấp trung, lãnh đạo), số lượng học viên và trình độ hiện tại.' },
    @{ Field = 'Vấn đề hiệu suất cần giải quyết'; Detail = 'Khoảng trống năng lực (Skill Gap) hoặc KPI công việc đang bị sụt giảm mà doanh nghiệp kỳ vọng đào tạo sẽ cải thiện.' },
    @{ Field = 'Ngân sách & Thời lượng dự kiến'; Detail = 'Số ngày/buổi đào tạo, hình thức (Offline tại công ty/resort hay Online) và khung ngân sách dự kiến của HR.' }
)
$Checklist = @(
    'Bộ câu hỏi Phỏng vấn TNA (Discovery Call Questions) dành cho HR và Trưởng bộ phận.',
    'Bản Đề xuất đào tạo doanh nghiệp (B2B Proposal) hoàn chỉnh cấu trúc 6 phần kèm 2 gói báo giá.',
    'Mẫu Kế hoạch hành động sau đào tạo (30-Day Action Plan) gắn với chỉ số Kirkpatrick Level 3.',
    'Mẫu Báo cáo tổng kết sau đào tạo (Post-training Report) bàn giao cho Ban Giám đốc khách hàng.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Xây dựng Đề xuất đào tạo doanh nghiệp (In-house Training) theo TNA'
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
