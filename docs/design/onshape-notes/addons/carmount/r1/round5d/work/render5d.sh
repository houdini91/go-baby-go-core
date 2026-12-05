#!/bin/bash
# round 5d renders, ONE at a time (low memory). Serves this folder on :8798 while it runs.
cd "$(dirname "$0")"; OUT=../img; mkdir -p $OUT
python3 -m http.server 8798 --bind 127.0.0.1 >/dev/null 2>&1 & SRV=$!; sleep 1
LIST=(
"so_0_side|angle=0&view=side" "so_0_iso|angle=0&view=iso"
"so_10_side|angle=10&view=side" "so_10_iso|angle=10&view=iso"
"so_30_side|angle=30&view=side" "so_30_iso|angle=30&view=iso"
"so_30_exploded|angle=30&view=exploded"
)
for e in "${LIST[@]}"; do
  name=${e%%|*}; q=${e#*|}
  if [ -n "$ONLY" ] && [[ ! " $ONLY " =~ " $name " ]]; then continue; fi
  W=${W:-1400}; H=${H:-860}; HW=$((H+140))
  timeout 150 google-chrome --headless=new --disable-gpu-sandbox --use-angle=swiftshader --enable-unsafe-swiftshader \
    --window-size=$W,$HW --hide-scrollbars --virtual-time-budget=25000 --screenshot="$OUT/$name.png" \
    "http://127.0.0.1:8798/shot5d.html?scene=s&$q&fs=${FS:-15}&vh=$H" >/dev/null 2>&1
  python3 -c "
from PIL import Image
im=Image.open('$OUT/$name.png'); im.crop((0,0,$W,$H)).save('$OUT/$name.png')"
  echo "$name $(stat -c %s $OUT/$name.png)"
done
kill $SRV
