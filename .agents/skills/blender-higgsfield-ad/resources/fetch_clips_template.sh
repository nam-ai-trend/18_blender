#!/bin/bash
cd /Users/gwn/blender/nam_sunscreen_ad_v3
while read n id; do
  id=$(echo "$id" | grep -o '[0-9a-f]\{8\}-[0-9a-f-]\{27\}')
  [ -f clips/$n.mp4 ] && continue
  for i in 1 2 3 4 5 6 7 8; do
    higgsfield generate wait $id --timeout 25m --interval 15s >/dev/null 2>&1
    URL=$(higgsfield generate list --video --size 30 2>&1 | grep "$id" | grep -o 'https://[^ ]*')
    [ -n "$URL" ] && curl -sL -o clips/$n.mp4 "$URL" && echo "got $n" && break
    sleep 20
  done
done < jobs.txt
echo ALLDONE
