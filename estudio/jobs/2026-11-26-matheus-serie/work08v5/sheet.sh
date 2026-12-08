#!/bin/bash
cd ~/Downloads/editonny/2026-11-26-matheus-serie/work08v5/test
ls t_*.png | sort -t_ -k2 -n | sed "s|^|file '$PWD/|;s|$|'|" > /tmp/l8.txt
ffmpeg -y -v error -r 1 -f concat -safe 0 -i /tmp/l8.txt -vf "scale=405:720,tile=${1}x2" -frames:v 1 ../$2 < /dev/null
