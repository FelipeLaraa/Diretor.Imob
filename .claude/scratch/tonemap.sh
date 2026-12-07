#!/bin/bash
V="/mnt/c/Users/Felipe/Downloads/IMG_1494.MOV"
OUT="$HOME/editonny-jobs/cury-tenor/IMG_1494_sdr.mp4"
FR="$HOME/editonny-jobs/cury-tenor/frame_sdr.png"
mkdir -p "$HOME/editonny-jobs/cury-tenor"
echo "=== TONEMAP HDR->SDR ==="
ffmpeg -y -i "$V" -vf "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -movflags +faststart "$OUT" 2>&1 | tail -5
echo "ffmpeg exit: ${PIPESTATUS[0]}"
echo "=== SPECS SDR ==="
ffprobe -v error -show_entries format=duration -show_entries stream=codec_type,codec_name,width,height,color_transfer,color_primaries -of default=noprint_wrappers=1 "$OUT" 2>&1
echo "=== FRAME @8s ==="
ffmpeg -y -ss 8 -i "$OUT" -frames:v 1 "$FR" 2>&1 | tail -2
ls -la "$OUT" "$FR" 2>&1
