#!/bin/bash
# Usage: render.sh SET PORT  -- renders SET.json via headless Chrome against a running `python3 server.py PORT`
D=$(cd "$(dirname "$0")" && pwd); SET=$1; PORT=$2
rm -f "$D/tmp/done_$SET.txt"
timeout 300 google-chrome --headless=new --no-first-run --user-data-dir=$D/tmp/chrome --use-angle=swiftshader --enable-unsafe-swiftshader \
  --virtual-time-budget=240000 --dump-dom "http://127.0.0.1:$PORT/render.html?set=$SET" > /dev/null 2>&1
[ -f "$D/tmp/done_$SET.txt" ] && echo "rendered $SET" || echo "FAILED $SET"
