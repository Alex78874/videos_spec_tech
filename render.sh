#!/usr/bin/env bash
# ./render.sh        rend les neuf vidéos dans videos/
# ./render.sh 3 7    seulement les lots 3 et 7
cd "$(dirname "$0")/scenes"
mkdir -p ../videos ../build
for n in ${@:-1 2 3 4 5 6 7 8 9}; do
  f=$(ls lot${n}_*.py); name="L${f#lot}"; name="${name%.py}.mp4"
  PYTHONIOENCODING=utf8 ../.venv/Scripts/manimgx render "$f" "Lot$n" -o "../build/$name" > "../build/L$n.log" 2>&1
  [ -f "../build/$name" ] || { tail -20 "../build/L$n.log"; exit 1; }
  mv "../build/$name" "../videos/$name"; echo "$name"
done
