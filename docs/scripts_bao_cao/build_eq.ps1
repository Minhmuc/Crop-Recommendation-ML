param([string]$src, [string]$pdf)
$w = New-Object -ComObject Word.Application
$w.Visible = $false; $w.DisplayAlerts = 0
try {
  $d = $w.Documents.Open($src)
  $n = 0
  foreach ($p in @($d.Paragraphs)) {
    $t = $p.Range.Text
    $i = $t.IndexOf([string][char]0x00A7 + 'EQ' + [char]0x00A7)
    if ($i -lt 0) { continue }
    $r = $p.Range
    $f = $r.Duplicate
    $f.Find.Execute([string][char]0x00A7 + 'EQ' + [char]0x00A7) | Out-Null
    $f.Text = ''
    $start = $f.Start
    # nội dung công thức kéo tới trước tab cuối
    $pt = $p.Range.Text
    $last = $pt.LastIndexOf("`t")
    $er = $d.Range($start, $p.Range.Start + $last)
    $m = $er.OMaths.Add($er)
    $m.OMaths.Item(1).BuildUp()
    $n++
  }
  "built $n"
  $d.TablesOfContents | ForEach-Object { $_.UpdatePageNumbers() }
  $d.TablesOfFigures | ForEach-Object { $_.UpdatePageNumbers() }
  $d.Save()
  $d.ExportAsFixedFormat($pdf, 17)
  "pages " + $d.ComputeStatistics(2)
  $d.Close()
} finally { $w.Quit() }
