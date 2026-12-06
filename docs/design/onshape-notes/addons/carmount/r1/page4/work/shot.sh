#!/bin/bash
# usage: shot.sh out.png "query" [w h]   (needs: python3 -m http.server 8797 --directory page4)
W=${3:-1400}; H=${4:-900}; HW=$((H+140))
timeout 150 google-chrome --headless=new --disable-gpu-sandbox --use-angle=swiftshader --enable-unsafe-swiftshader \
  --window-size=$W,$HW --hide-scrollbars --virtual-time-budget=25000 --screenshot="$1" \
  "http://127.0.0.1:8797/work/shot.html?$2&vh=$H" >/dev/null 2>&1
python3 -c "
from PIL import Image; import sys
im=Image.open('$1'); im.crop((0,0,$W,$H)).save('$1')"
