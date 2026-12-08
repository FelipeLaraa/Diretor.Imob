#!/bin/bash
# usage: run.sh script.sh [args]
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
s=$1; shift
tr -d '\r' < $SP/$s > ~/mt_$s
bash ~/mt_$s "$@"
