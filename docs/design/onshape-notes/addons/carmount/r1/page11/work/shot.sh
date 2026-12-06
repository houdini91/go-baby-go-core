#!/bin/bash
# usage: shot.sh out.png shot cfg [w h]   (needs: python3 -m http.server 8811 --directory page11/work)
W=${4:-1400}; H=${5:-860}; HW=$((H+140))
timeout 240 google-chrome --headless=new --disable-gpu-sandbox --use-angle=swiftshader --enable-unsafe-swiftshader \
  --user-data-dir=<scratchpad>/chrome-r11 \
  --window-size=$W,$HW --hide-scrollbars --virtual-time-budget=60000 --screenshot="$1" \
  "http://127.0.0.1:8811/shot.html?shot=$2&cfg=$3&vh=$H&fs=${FS:-15}&pr=${PR:-1}" >/dev/null 2>&1
python3 -c "
from PIL import Image
im=Image.open('$1'); im.crop((0,0,$W,$H)).save('$1', optimize=True)"
