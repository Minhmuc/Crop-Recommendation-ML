# dựng docx, cập nhật mục lục bằng Word, xuất PDF, kiểm (chạy tại thư mục dự án)
export PYTHONUTF8=1; PY="C:/Users/Minhmuc/AppData/Local/Python/pythoncore-3.15-64/python.exe"; W=backups/lan_10_sua_c23; D="$(cygpath -wa $W)"
"$PY" $W/sua.py "C:/Users/Minhmuc/AppData/Local/Temp/claude/s/604342264734/scratchpad" || exit 1
timeout 100 powershell -NoProfile -ExecutionPolicy Bypass -File $W/xuat.ps1 -File "$D\\ml_a.docx" -OutDoc "$D\\ml_b.docx" -OutPdf "$D\\ml_b.pdf" && "$PY" $W/kiem_pdf.py ml_b $1
