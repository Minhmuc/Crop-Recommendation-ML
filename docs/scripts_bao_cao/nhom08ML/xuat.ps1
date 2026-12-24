param([string]$File,[string]$OutDoc,[string]$OutPdf)
$ErrorActionPreference='Stop'
if (Get-Process WINWORD -ErrorAction SilentlyContinue) { 'Word dang mo, dung lai'; exit 2 }
$w=New-Object -ComObject Word.Application; $w.Visible=$false; $w.DisplayAlerts=0
try {
  $d=$w.Documents.Open($File,$false,$false,$false)
  'separator: '+$w.International(17)
  'so bang muc luc: '+$d.TablesOfContents.Count+' + '+$d.TablesOfFigures.Count
  foreach($t in $d.TablesOfContents){ $t.Update() }; foreach($t in $d.TablesOfFigures){ $t.Update() }
  $d.Repaginate(); foreach($t in $d.TablesOfContents){ $t.UpdatePageNumbers() }; foreach($t in $d.TablesOfFigures){ $t.UpdatePageNumbers() }
  $d.SaveAs2($OutDoc,16)
  $d.ExportAsFixedFormat($OutPdf,17,$false,0,0,1,1,0,$true,$true,1)
  'pages: '+$d.ComputeStatistics(2)
  $d.Close($false)
} finally { $w.Quit(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($w) }
