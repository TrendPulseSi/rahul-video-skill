#!/bin/bash
# bash render.sh out.mp4: mixes the sound, renders in two halves, joins them.
set -e
python3 music.py
G=$(ffmpeg -hide_banner -nostats -i mix_raw.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | grep -oE "\-[0-9.]+")
ffmpeg -y -loglevel error -i mix_raw.wav -af "volume=$(python3 -c "print(-13.8-($G))")dB,alimiter=limit=0.8:attack=2:release=60:level=false" -ar 48000 mix.wav
N=$(python3 -c "import json;print(round(json.load(open('project.json'))['target']*30))"); H=$((N/2))
node film.mjs run 0 $H a.mp4 & A=$!; node film.mjs run $H $N b.mp4 & B=$!; wait $A; wait $B
printf "file 'a.mp4'\nfile 'b.mp4'\n" > parts.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i parts.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart "$1"
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,nb_frames -of compact "$1"
