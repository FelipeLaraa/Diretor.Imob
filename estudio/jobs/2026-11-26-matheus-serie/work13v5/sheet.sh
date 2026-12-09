#!/bin/bash
cd ~/Downloads/editonny/2026-11-26-matheus-serie/work13v5/test
ls t_*.png | sort -t_ -k2 -n | sed "s|^|file '$PWD/|;s|$|'|" > /tmp/l13.txt
ffmpeg -y -v error -r 1 -f concat -safe 0 -i /tmp/l13.txt -vf "scale=360:640,tile=${1}x${2}" -frames:v 1 ../$3 < /dev/null
