# Nhu xuat.ps1 nhung chay duoc khi nguoi dung dang mo Word: chi dung va chi dong phien Word do script tu tao.
param([string]$File,[string]$OutDoc,[string]$OutPdf)
$ErrorActionPreference='Stop'
$cu=@(Get-Process WINWORD -ErrorAction SilentlyContinue | ForEach-Object { $_.Id })
$w=New-Object -ComObject Word.Application
$moi=@(Get-Process WINWORD | Where-Object { $cu -notcontains $_.Id })
if ($moi.Count -ne 1 -or $w.Documents.Count -ne 0) { 'Khong tao duoc phien Word rieng, dung lai'; [void][Runtime.InteropServices.Marshal]::ReleaseComObject($w); exit 2 }
$w.Visible=$false; $w.DisplayAlerts=0
try {
  $d=$w.Documents.Open($File,$false,$false,$false)
  foreach($t in $d.TablesOfContents){ $t.Update() }; foreach($t in $d.TablesOfFigures){ $t.Update() }
  $d.Repaginate(); foreach($t in $d.TablesOfContents){ $t.UpdatePageNumbers() }; foreach($t in $d.TablesOfFigures){ $t.UpdatePageNumbers() }
  $d.SaveAs2($OutDoc,16)
  $d.ExportAsFixedFormat($OutPdf,17,$false,0,0,1,1,0,$true,$true,1)
  'pages: '+$d.ComputeStatistics(2)
  $d.Close($false)
} finally { $w.Quit(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($w) }
