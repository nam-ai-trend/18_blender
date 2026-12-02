#!/bin/bash
cd /Users/gwn/blender/nam_sunscreen_ad_v3
STYLE="Photorealistic premium sun-care commercial, same woman as the reference portrait (young Korean woman, high ponytail, coral sports top, navy leggings), golden-hour sunlight, warm cinematic grading, natural skin with visible pores, organic natural human movement, never stiff or robotic. The NAM SUNCREEN tube matches the reference product image exactly (cream-white, gold cap, same text and logo)."
IMG="--image-references hero_ref.png --image-references product_sheet.jpg"
: > jobs.txt
run() { n=$1; p=$2; shift 2
  out=$(higgsfield generate create magi_2 --prompt "$p $STYLE" --duration 4 --aspect_ratio 16:9 --resolution 1080p --json "$@" 2>&1)
  echo "$n $out" | tr -d '\n' >> jobs.txt; echo >> jobs.txt; }
run shot1 "Low-angle tracking shot at ground level of running shoes striking a sunlit red running track, light flare, slight slow motion, shallow depth of field." $IMG
run shot2 "Use the reference video ONLY for camera path and framing; ignore the blob shape and replace it with the real woman. Side tracking medium shot of her jogging naturally, backlit hair and profile glowing, sweat glinting in sunlight, ponytail bouncing, loose relaxed arm swing." $IMG --video-references blender/shot2_track.mp4
run shot3 "Use the reference video ONLY for camera path and framing; ignore the blob shape and replace it with the real woman. She slows to a stop catching her breath, wipes her forehead with the back of her hand and squints up at the bright sun." $IMG --video-references blender/shot3_stop.mp4
run shot4 "Close-up: her hand pulls the NAM SUNCREEN tube from a small waist pouch, golden cap catching a sun glint, rack focus from her hand to the product label which becomes sharp and clearly readable." $IMG
run shot5 "Macro beauty shot: she squeezes a bead of white sunscreen onto the back of her hand and then smooths it onto her cheek with her fingertips, creamy texture visible, skin glowing, soft backlight." $IMG
run shot6 "Hero shot: close-up of her face with radiant glowing skin, a genuine bright smile with eyes crinkling, slight head tilt, holding the tube beside her face, gentle breeze in her hair, slow push-in." --start-image hero_ref.png
