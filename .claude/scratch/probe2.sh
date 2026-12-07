#!/bin/bash
V="/mnt/c/Users/Felipe/Downloads/IMG_1494.MOV"
ls -la "$V" 2>&1 | head -1
ffprobe -v error -show_entries format=duration -show_entries stream=codec_type,codec_name,width,height,channels,sample_rate -of default=noprint_wrappers=1 "$V" 2>&1
