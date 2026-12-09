for i in $(seq 1 55); do grep -q FIN ~/Downloads/editonny/2026-11-26-matheus-serie/work05/run3.log 2>/dev/null && break; sleep 10; done
tail -16 ~/Downloads/editonny/2026-11-26-matheus-serie/work05/run3.log
