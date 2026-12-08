#!/bin/bash
cd ~/Downloads/editonny/2026-11-26-matheus-serie/work12v5
ffmpeg -hide_banner -i out12.mp4 -af ebur128=peak=true -f null - < /dev/null 2>&1 | grep -A12 Summary
