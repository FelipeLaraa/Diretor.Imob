for i in $(seq 1 55); do grep -q FIN ~/Downloads/editonny/2026-11-26-matheus-serie/work05/run6.log 2>/dev/null && break; sleep 10; done
grep -v "^\[" ~/Downloads/editonny/2026-11-26-matheus-serie/work05/run6.log | tail -13
