J=~/Downloads/editonny/2026-11-09-erros
ls $J; ls $J/handoff 2>/dev/null; find $J -maxdepth 4 -name "*.mp4" -printf "%TY-%Tm-%Td %TH:%TM %s %p\n" | sort | tail -15
find $J -maxdepth 4 \( -name "*.html" -o -name "*.md" -o -name "*.sh" \) -newermt "2026-11-10" | head -20
