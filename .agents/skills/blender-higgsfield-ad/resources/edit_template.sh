#!/bin/bash
cd /Users/gwn/blender/nam_sunscreen_ad_v3
ffmpeg -loglevel error -y -loop 1 -t 2.2 -i endcard.png -vf "format=yuv420p,fps=24" -c:v libx264 -crf 16 clips/endcard.mp4
ins=""; fc=""
for i in 0 1 2 3 4 5; do n=$((i+1)); ins="$ins -i clips/shot$n.mp4"; fc="${fc}[${i}:v]trim=start=0.4:duration=2.2,setpts=PTS-STARTPTS,scale=1920:1080,fps=24,format=yuv420p[v${i}];"; done
fc="${fc}[v0][v1][v2][v3][v4][v5]concat=n=6:v=1:a=0[main]"
ffmpeg -loglevel error -y $ins -filter_complex "$fc" -map "[main]" -c:v libx264 -crf 16 -pix_fmt yuv420p scratch/main.mp4
ffmpeg -loglevel error -y -i scratch/main.mp4 -i clips/endcard.mp4 -filter_complex "[0:v][1:v]xfade=transition=fade:duration=0.4:offset=12.8,format=yuv420p[v]" -map "[v]" -c:v libx264 -crf 15 -pix_fmt yuv420p nam_sunscreen_ad_v3_final.mp4
ffprobe -v error -show_entries format=duration:stream=width,height -of csv=p=0 nam_sunscreen_ad_v3_final.mp4
ffmpeg -loglevel error -y -ss 14.3 -i nam_sunscreen_ad_v3_final.mp4 -frames:v 1 -vf scale=640:-1 scratch/last.png
