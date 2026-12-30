#!/bin/zsh
# HTML 표를 클립보드에 넣는다: clip_html.sh 파일
osascript -l JavaScript -e 'ObjC.import("AppKit"); function run(a){const p=$.NSPasteboard.generalPasteboard; p.clearContents; const d=$.NSData.dataWithContentsOfFile(a[0]); p.setDataForType(d,"public.html"); return d.length}' "$1"
