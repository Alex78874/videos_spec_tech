cd "$(dirname "$0")/.."
for n in ${@:-1 2 3 4 5 6 7 8 9}; do f=$(ls videos/L${n}_*); ffmpeg -v error -y -i "$f" -vf "fps=1/1.5,scale=480:-1,tile=4x8" -frames:v 1 build/c$n.png; echo "$f $(ffprobe -v error -show_entries format=duration -of csv=p=0 $f)"; done
