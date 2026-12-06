#!/usr/bin/env bash
# Start / stop / check the loopback CORS server by PID file (one per lane; replaces the 12 per-lane serve/ + srvNN.py copies).
# usage: loopback.sh start <serve dir> [port]   -> starts python3 loopback.py, PID in <serve dir>/.loopback.pid, log .loopback.log
#        loopback.sh stop  <serve dir>          -> kills that PID only (never pkill: other lanes may run their own server)
#        loopback.sh status <serve dir>
set -u
H=$(cd "$(dirname "$0")" && pwd); CMD=${1:-}; DIR=${2:-}; PORT=${3:-4432}
[ -n "$CMD" ] && [ -n "$DIR" ] || { echo "usage: $0 start|stop|status <serve dir> [port]"; exit 2; }
mkdir -p "$DIR"; DIR=$(cd "$DIR" && pwd); PIDF="$DIR/.loopback.pid"
alive() { [ -f "$PIDF" ] && kill -0 "$(cat "$PIDF")" 2>/dev/null; }
case "$CMD" in
  start)
    if alive; then echo "already running pid $(cat "$PIDF") ($(cat "$DIR/.loopback.port" 2>/dev/null))"; exit 0; fi
    if curl -s -o /dev/null -w '%{http_code}' -X OPTIONS "http://127.0.0.1:$PORT/f/x" 2>/dev/null | grep -q 204; then
      echo "port $PORT already serves another loopback (another lane?): pick another port"; exit 1; fi
    nohup python3 "$H/loopback.py" "$DIR" "$PORT" > "$DIR/.loopback.log" 2>&1 &
    echo $! > "$PIDF"; echo "$PORT" > "$DIR/.loopback.port"; ok=
    for i in $(seq 20); do
      curl -s -o /dev/null -w '%{http_code}' -X OPTIONS "http://127.0.0.1:$PORT/f/x" | grep -q 204 && { ok=1; break; }
      alive || break; sleep 0.25
    done
    sleep 0.3; alive || ok=
    if [ -n "$ok" ]; then
      echo "loopback up: pid $(cat "$PIDF") port $PORT dir $DIR"
    else echo "loopback FAILED (port $PORT busy?):"; cat "$DIR/.loopback.log"; exit 1; fi ;;
  stop)
    if alive; then kill "$(cat "$PIDF")" && echo "stopped pid $(cat "$PIDF")"; else echo "not running"; fi; rm -f "$PIDF" ;;
  status)
    if alive; then echo "running pid $(cat "$PIDF") port $(cat "$DIR/.loopback.port")"; else echo "not running"; exit 1; fi ;;
  *) echo "unknown command $CMD"; exit 2 ;;
esac
