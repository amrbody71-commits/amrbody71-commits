#!/usr/bin/env bash
# Second version of the profile art: win first, bigger captions, breadth table. Output: ../profile/assets2
set -e
A=../profile/assets; mkdir -p "$A"
T=$(date +%s)
anim(){ node shoot.mjs frames "$2" "out/c_${1}_$T" --w "$3" --h "$4" --n "$5" 2>&1 | grep -vE "404|frame |contentHeight" | tail -1
  ffmpeg -y -loglevel error -framerate "$6" -i "out/c_${1}_$T/f_%04d.png" -c:v libwebp_anim -q:v 72 -compression_level 6 -loop 0 "$A/$1.webp"; ls -la "$A/$1.webp" | awk '{print $5, $9}'; }
still(){ node shoot.mjs still "$2" "out/c_${1}_$T.png" --w "$3" --h "$4" 2>&1 | grep -E "rror" || true; ffmpeg -y -loglevel error -i "out/c_${1}_$T.png" -c:v libwebp -q:v 92 "$A/$1.webp"; }
height(){ node shoot.mjs still "$1" "out/c_probe_$T.png" --w 1245 --h 400 2>&1 | grep -oE "contentHeight [a-z0-9-]+ [0-9]+" | tail -1 | awk '{print $3}'; }
wall(){ # row id, slices
  h=$(height "wall.html?data=data/rows2.json&row=$1"); w=$((1245 / $2 * $2)); sw=$((w / $2))
  node shoot.mjs still "wall.html?data=data/rows2.json&row=$1" "out/c_wall_$1_$T.png" --w $w --h $h 2>&1 | grep -E "rror" || true
  for i in $(seq 0 $(($2 - 1))); do ffmpeg -y -loglevel error -i "out/c_wall_$1_$T.png" -vf "crop=$sw:$h:$((i*sw)):0" -c:v libwebp -q:v 92 "$A/$1-$i.webp"; done; echo "wall $1 h=$h"; }
S="strip=1&k=0.5&left=-10.9&ls=2&ld=0.9&wy=0&wz=0&cx=0&cy=1.5&cz=15&lx=0&ly=1.2&fov=18.3&sway=0&ah=3.3&pz=1.2&px=0&psx=1.3&psy=0.55&ka=0.62&kx=-3&benv=3.2&front=5&met=0.75"
case "${1:-all}" in
 hero|all) anim hero "stage.html?name=ABDELRAHMAN|SHAABAN&site=ABDELRAHMANSHAABAN.COM&line=I%20build%20AI%20tools%20to%20solve%20my%20own%20problems,%20then%20teach%20people%20how.&creds=%3Cb%3EWinner,%20AWS%20National%20MedTech%20Hackathon%202026%3C/b%3E|Growth%20and%20AI%20at%20HAAVN|MSc%20Management,%20LSE|BEng%20Mechanical%20Engineering,%20Manchester&ly=1.3&cy=2.3&cz=14.4" 1245 560 123 15 ;;&
 winner|all) h=$(height "wall.html?data=data/rows2.json&row=winner"); anim winner "wall.html?data=data/rows2.json&row=winner" 1245 $h 48 6 ;;&
 duat|all) h=$(height "wall.html?data=data/rows2.json&row=duat"); anim duat "wall.html?data=data/rows2.json&row=duat" 1245 $h 48 6 ;;&
 haavn|all) h=$(height "wall.html?data=data/rows2.json&row=haavn"); still haavn "wall.html?data=data/rows2.json&row=haavn" 1245 $h
   h=$(height "wall.html?data=data/rows2.json&row=pamoja"); still pamoja "wall.html?data=data/rows2.json&row=pamoja" 1245 $h
   still wellness-crew "cards.html" 1245 600 ;;&
 strips|all)
   still strip-hackathons "stage.html?word=HACKATHONS&clip=running&f=3&n=20&ax=8.6&az=1.4&ay=1.2&$S" 1245 250
   still strip-tools "stage.html?word=TOOLS&clip=idle_stand&f=4&n=20&ax=8.6&az=1.4&ay=-0.5&$S" 1245 250
   still strip-other "stage.html?word=OTHER&clip=wave_one_hand&f=9&n=20&ax=8.6&az=1.4&ay=-0.3&$S" 1245 250
   still strip-worlds "stage.html?word=WORLDS&clip=backflip_jump&f=9&n=20&ax=8.6&az=1.4&ay=0.5&$S" 1245 250
   anim footer "stage.html?word=CONNECT&clip=wave_one_hand&loop=6.2&ax=8.2&az=1.4&ay=-0.25&$S" 1245 250 93 15 ;;&
 walls|all) wall tools 2; wall tools2 2; wall other 2; wall worlds 3 ;;&
 table|all) h=$(height "table.html"); still built-with "table.html" 1245 $h; echo "table h=$h" ;;&
 signs|all) node shoot.mjs still signs.html "out/c_signs_$T.png" --w 1244 --h 270 2>&1 | grep -E "rror" || true
   for i in 0 1 2 3; do ffmpeg -y -loglevel error -i "out/c_signs_$T.png" -vf "crop=311:270:$((i*311)):0" -c:v libwebp -q:v 92 "$A/sign-$i.webp"; done ;;
esac
echo BUILD2_DONE
