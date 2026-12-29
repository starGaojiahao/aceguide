<#
.SYNOPSIS
  从 Wikimedia Commons 开放图库为 AceGuide 50 个旅游场景批量采集合规实拍参考图。
  支持多级关键词回退、去重、横屏摄影评分与重试，记录开源署名至 assets/images/credits.json。
#>
param(
  [switch]$Force
)

$ErrorActionPreference = "Stop"
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

$Root = Split-Path -Parent $PSScriptRoot
$ScenesPath = Join-Path $Root "data\scenes.json"
$OutDir = Join-Path $Root "assets\images\scenes"
$CreditsPath = Join-Path $Root "assets\images\credits.json"

New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

$scenes = Get-Content -Path $ScenesPath -Raw -Encoding UTF8 | ConvertFrom-Json
$credits = @{}
$usedTitles = New-Object System.Collections.Generic.HashSet[string]

if (Test-Path $CreditsPath) {
  try {
    $existing = Get-Content -Path $CreditsPath -Raw -Encoding UTF8 | ConvertFrom-Json
    foreach ($p in $existing.PSObject.Properties) {
      $credits[$p.Name] = $p.Value
      if ($p.Value.title) { [void]$usedTitles.Add([string]$p.Value.title) }
    }
  } catch {}
}

$headers = @{
  "User-Agent" = "AceGuideTravelApp/1.0 (https://github.com/aceguide-app; educational travel camera guide)"
}

$excludeRegex = "(?i)\b(map|diagram|logo|icon|flag|chart|stamp|poster|book|plan|drawing|painting|sketch|emblem|seal|screenshot|vector|graph|scan|postcard|engraving|illustration|collage|grave|cemetery|ticket|plaque)\b"

function Search-CommonsPhoto([string]$query) {
  if (-not $query -or $query.Trim().Length -lt 2) { return $null }
  $q = [uri]::EscapeDataString($query.Trim())
  $apiUrl = "https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrsearch=$q&gsrnamespace=6&gsrlimit=15&prop=imageinfo&iiprop=url|size|mime|extmetadata&iiurlwidth=960&format=json"
  try {
    $resp = Invoke-RestMethod -Uri $apiUrl -Headers $headers -TimeoutSec 20
  } catch {
    return $null
  }
  if (-not $resp.query -or -not $resp.query.pages) {
    return $null
  }

  $candidates = @()
  foreach ($prop in $resp.query.pages.PSObject.Properties) {
    $page = $prop.Value
    if (-not $page.imageinfo -or $page.imageinfo.Count -eq 0) { continue }
    $info = $page.imageinfo[0]
    $title = [string]$page.title
    if ($usedTitles.Contains($title)) { continue }

    $mime = [string]$info.mime
    $w = [int]$info.width
    $h = [int]$info.height
    $thumbUrl = [string]$info.thumburl
    $origUrl = [string]$info.url
    if (-not $thumbUrl) { $thumbUrl = $origUrl }

    if ($mime -ne "image/jpeg") { continue }
    if ($title -match $excludeRegex) { continue }
    if ($w -lt 640 -or $h -lt 360) { continue }

    $ratio = $w / [double]$h
    $score = 0
    if ($ratio -ge 1.3 -and $ratio -le 1.95) { $score += 60 }
    elseif ($ratio -ge 1.05 -and $ratio -le 2.3) { $score += 25 }
    else { $score -= 30 }

    if ($w -ge 1600) { $score += 20 }
    elseif ($w -ge 1000) { $score += 10 }

    # 奖励 Wikimedia Commons 精选/优质摄影作品
    $meta = $info.extmetadata
    $author = ""
    $license = "Wikimedia Commons"
    if ($meta) {
      if ($meta.Assessments -and $meta.Assessments.value) {
        if ($meta.Assessments.value -match "featured|quality|valued") { $score += 35 }
      }
      if ($meta.Artist -and $meta.Artist.value) {
        $author = ($meta.Artist.value -replace "<[^>]+>", "").Trim()
        if ($author.Length -gt 80) { $author = $author.Substring(0, 80) }
      }
      if ($meta.LicenseShortName -and $meta.LicenseShortName.value) {
        $license = [string]$meta.LicenseShortName.value
      }
    }

    $candidates += [PSCustomObject]@{
      Score = $score
      Title = $title
      ThumbUrl = $thumbUrl
      OrigUrl = $origUrl
      DescUrl = [string]$info.descriptionurl
      Author = $author
      License = $license
      Width = $w
      Height = $h
    }
  }

  if ($candidates.Count -eq 0) { return $null }
  return ($candidates | Sort-Object -Property Score -Descending | Select-Object -First 1)
}

function Find-BestPhoto($sc) {
  $queries = @()
  if ($sc.image.fallbackQuery) { $queries += [string]$sc.image.fallbackQuery }
  if ($sc.image.searchQuery) { $queries += [string]$sc.image.searchQuery }

  # 追加精简前 3 词与前 2 词兜底（Commons 默认 AND 匹配，短词更容易搜到精选大片）
  $baseWords = (([string]$sc.image.fallbackQuery) -split "\s+") | Where-Object { $_.Length -gt 1 }
  if ($baseWords.Count -ge 3) { $queries += ($baseWords[0..2] -join " ") }
  if ($baseWords.Count -ge 2) { $queries += ($baseWords[0..1] -join " ") }

  $seenQ = New-Object System.Collections.Generic.HashSet[string]
  foreach ($q in $queries) {
    $norm = $q.Trim().ToLower()
    if (-not $norm -or $seenQ.Contains($norm)) { continue }
    [void]$seenQ.Add($norm)
    $found = Search-CommonsPhoto $q
    if ($found) { return $found }
    Start-Sleep -Milliseconds 150
  }
  return $null
}

$okCount = 0
$skipCount = 0
$failList = @()

for ($i = 0; $i -lt $scenes.Count; $i++) {
  $sc = $scenes[$i]
  $sid = $sc.id
  $targetPath = Join-Path $Root ($sc.image.localPath -replace "/", "\")

  if ((-not $Force) -and (Test-Path $targetPath) -and ((Get-Item $targetPath).Length -gt 8192)) {
    $skipCount++
    continue
  }

  Write-Host ("[{0:D2}/{1}] {2} ({3})" -f ($i + 1), $scenes.Count, $sid, $sc.title)
  $best = Find-BestPhoto $sc

  if (-not $best) {
    Write-Warning "  -> 未找到合适图片: $sid"
    $failList += $sid
    continue
  }

  $downloaded = $false
  for ($attempt = 1; $attempt -le 2; $attempt++) {
    try {
      $dlUrl = if ($attempt -eq 1) { $best.ThumbUrl } else { $best.OrigUrl }
      Invoke-WebRequest -Uri $dlUrl -OutFile $targetPath -Headers $headers -TimeoutSec 25 -UseBasicParsing
      if ((Get-Item $targetPath).Length -gt 8192) {
        $downloaded = $true
        break
      }
    } catch {
      if ($attempt -eq 1) { Start-Sleep -Milliseconds 1200 }
    }
  }

  if ($downloaded) {
    [void]$usedTitles.Add($best.Title)
    $credits[$sid] = @{
      title = $best.Title
      author = $best.Author
      license = $best.License
      sourceUrl = $best.DescUrl
    }
    $okCount++
    Write-Host ("  -> OK: {0} [{1}] ({2}x{3})" -f $best.Title, $best.License, $best.Width, $best.Height)
  } else {
    Write-Warning "  -> 下载失败: $sid"
    if (Test-Path $targetPath) { Remove-Item $targetPath -Force }
    $failList += $sid
  }

  Start-Sleep -Milliseconds 400
}

$credits | ConvertTo-Json -Depth 4 | Set-Content -Path $CreditsPath -Encoding UTF8

Write-Host "========================================"
Write-Host ("采集完成: 新下载 {0} 张, 跳过已有 {1} 张, 失败 {2} 张" -f $okCount, $skipCount, $failList.Count)
if ($failList.Count -gt 0) {
  Write-Host ("失败列表: " + ($failList -join ", "))
}
