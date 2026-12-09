#!/bin/bash
tr -d "\r" < /mnt/c/Users/Felipe/$1 > ~/run_$1; bash ~/run_$1
