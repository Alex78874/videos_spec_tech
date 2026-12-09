i=0
tr -d '\r' < briefs/ids.txt | awk '{print $2}' | xargs -n6 | while read -r g; do
 i=$((i+1)); n=$(printf %02d $i); in=""; k=0; f=""; v=""
 for u in $g; do d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 build/r/$u.mp4 | tr -d '\r')
  in="$in -i build/r/$u.mp4"; f="$f[$k:v]trim=start=0.9,setpts=PTS-STARTPTS,fps=$(awk "BEGIN{print 8/($d-1.4)}"),scale=240:-1,pad=244:139:2:2:gray,tile=8x1[v$k];"; v="$v[v$k]"; k=$((k+1)); done
 [ $k -gt 1 ] && st="${v}vstack=inputs=$k" || st="${v}null"
 ffmpeg -nostdin -v error -y $in -filter_complex "$f$st" -frames:v 1 build/m$n.png; done; ls build/m*.png | wc -l
