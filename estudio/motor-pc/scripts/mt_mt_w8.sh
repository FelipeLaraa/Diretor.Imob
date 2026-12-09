for i in $(seq 1 55); do grep -q FIN ~/Downloads/editonny/2026-11-26-matheus-serie/work08/run1.log 2>/dev/null && break; sleep 10; done
grep -v "^\[" ~/Downloads/editonny/2026-11-26-matheus-serie/work08/run1.log | tail -13
