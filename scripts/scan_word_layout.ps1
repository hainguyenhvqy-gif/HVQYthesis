param(
    [Parameter(Mandatory=$true)][string]$DocxPath,
    [switch]$UpdateFields,
    [int]$MinLastLineChars = 16,
    [int]$MaxRuntWords = 2
)
<#
.SYNOPSIS
  Word COM layout checker & safe field updater for hvqythesis (.docx only, NO PDF).
  - With -UpdateFields: updates TOC, TablesOfFigures, STYLEREF, SEQ, REF, PAGE while preserving EndNote ADDIN fields (Type 81).
  - Scans EVERY multi-line (>= 2 rendered lines) main-body paragraph (StoryType = 1, excluding tables)
    regardless of total character length, and flags any paragraph ending with a short runt line
    (< MinLastLineChars chars or <= MaxRuntWords words).
  - Also checks DrawingML flowchart textboxes for unintended single-word wrap overflows.
#>
$ErrorActionPreference = "Stop"
$resolved = (Resolve-Path $DocxPath).Path
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $doc = $word.Documents.Open($resolved, $false, (-not $UpdateFields.IsPresent))
    try {
        if ($UpdateFields) {
            $upd = 0; $skipAddin = 0
            foreach ($fld in $doc.Fields) {
                if ($fld.Type -eq 81) { $skipAddin++ }
                else { $fld.Update() | Out-Null; $upd++ }
            }
            foreach ($t in $doc.TablesOfContents) { $t.Update() }
            foreach ($f in $doc.TablesOfFigures) { $f.Update() }
            $doc.Repaginate()
            foreach ($t in $doc.TablesOfContents) { $t.Update() }
            foreach ($f in $doc.TablesOfFigures) { $f.Update() }
            $doc.Save()
            Write-Output "Updated fields=$upd | Preserved EndNote ADDIN=$skipAddin | TOC=$($doc.TablesOfContents.Count) | TOF=$($doc.TablesOfFigures.Count)"
        } else {
            $doc.Repaginate()
        }

        $doc.ActiveWindow.View.Type = 3 # wdPrintView
        $pages = $doc.ActiveWindow.Panes.Item(1).Pages
        Write-Output "Scanning ALL multi-line (>=2 lines) body paragraphs: $(Split-Path $resolved -Leaf) | TotalPages=$($pages.Count)"

        $inBody = $false
        $paraLineCounts = @{}
        $lastLines = @()
        $shapeWraps = @()

        for ($pgIdx = 1; $pgIdx -le $pages.Count; $pgIdx++) {
            $pg = $pages.Item($pgIdx)
            for ($rIdx = 1; $rIdx -le $pg.Rectangles.Count; $rIdx++) {
                $rect = $pg.Rectangles.Item($rIdx)
                if ($rect.RectangleType -ne 0) { continue }
                $lines = $null
                try { $lines = $rect.Lines } catch { continue }
                if ($null -eq $lines) { continue }
                for ($lIdx = 1; $lIdx -le $lines.Count; $lIdx++) {
                    $ln = $lines.Item($lIdx)
                    $rng = $ln.Range
                    $txt = $rng.Text
                    $clean = $txt.Replace("`r", "").Replace("`a", "").Replace([char]0x00A0, " ").Trim()

                    # Separate DrawingML/shape textboxes (StoryType != 1) from main body story (StoryType == 1)
                    if ($rng.StoryType -ne 1) {
                        if ($clean -ne "" -and $txt.EndsWith("`r")) {
                            $pTxt = ""
                            try { $pTxt = $rng.Paragraphs.Item(1).Range.Text.Replace("`r", "").Replace([char]0x00A0, " ").Trim() } catch {}
                            if ($pTxt -ne "" -and $clean.Length -lt $pTxt.Length) {
                                $shapeWraps += ("  [Shape Trang {0,2}] WRAPPED='{1}' <-- BOX_LINE='{2}'" -f $pgIdx, $clean, $pTxt)
                            }
                        }
                        continue
                    }

                    if ($clean -match "^(ĐẶT VẤN ĐỀ|MỞ ĐẦU)$") { $inBody = $true; continue }
                    if ($clean -match "^TÀI LIỆU THAM KHẢO$") { $inBody = $false; continue }
                    if (-not $inBody) { continue }
                    if ($rng.Information(12)) { continue } # skip inside tables
                    $stName = ""
                    $pObj = $null
                    try {
                        $pObj = $rng.Paragraphs.Item(1)
                        $stName = $pObj.Style.NameLocal
                    } catch { continue }
                    if ($stName -notin @("Normal", "HVQY_GachDauDong")) { continue }

                    $pKey = "$($pObj.Range.Start)"
                    if (-not $paraLineCounts.ContainsKey($pKey)) { $paraLineCounts[$pKey] = 0 }
                    $paraLineCounts[$pKey]++

                    if ($txt.EndsWith("`r")) {
                        $lastLines += [PSCustomObject]@{
                            Key      = $pKey
                            Page     = $rng.Information(1)
                            Style    = $stName
                            Clean    = $clean
                            ParaText = $pObj.Range.Text.Replace("`r", "").Replace([char]0x00A0, " ").Trim()
                        }
                    }
                }
            }
        }

        $runts = 0
        foreach ($item in $lastLines) {
            $lineCnt = $paraLineCounts[$item.Key]
            if ($lineCnt -lt 2) { continue }
            if ($item.Clean -eq "") { continue }
            $words = @($item.Clean -split "\s+" | Where-Object { $_ -ne "" })
            if ($item.Clean.Length -lt $MinLastLineChars -or $words.Count -le $MaxRuntWords) {
                $runts++
                $prev = if ($item.ParaText.Length -gt 75) { $item.ParaText.Substring(0, 75) + "..." } else { $item.ParaText }
                Write-Output ("  [Trang {0,2} | {1} | {2} lines | len={3,2} | words={4}] LAST='{5}' <-- '{6}'" -f $item.Page, $item.Style, $lineCnt, $item.Clean.Length, $words.Count, $item.Clean, $prev)
            }
        }
        Write-Output "Body short/runt last lines found: $runts"
        if ($shapeWraps.Count -gt 0) {
            Write-Output "Shape unintended line-wraps found: $($shapeWraps.Count)"
            foreach ($sw in $shapeWraps) { Write-Output $sw }
        } else {
            Write-Output "Shape unintended line-wraps found: 0"
        }
    } finally {
        if ($null -ne $doc) { $doc.Close($false) }
    }
} finally {
    $word.Quit()
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
}
