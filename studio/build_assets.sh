#!/usr/bin/env bash
# Renders every image the profile README uses into ../profile/assets
set -e
A=../profile/assets; mkdir -p "$A"
T=$(date +%s)
anim(){ # name page w h frames fps
  node shoot.mjs frames "$2" "out/b_${1}_$T" --w "$3" --h "$4" --n "$5" 2>&1 | grep -vE "404|frame " | tail -1
  ffmpeg -y -loglevel error -framerate "$6" -i "out/b_${1}_$T/f_%04d.png" -c:v libwebp_anim -q:v 72 -compression_level 6 -loop 0 "$A/$1.webp"
  ls -la "$A/$1.webp" | awk '{print $5, $9}'
}
wall(){ # row id
  node shoot.mjs still "wall.html?row=$1" "out/b_wall_$1_$T.png" --w 1245 --h 470 2>&1 | grep -E "rror" || true
  for i in 0 1 2; do ffmpeg -y -loglevel error -i "out/b_wall_$1_$T.png" -vf "crop=415:470:$((i*415)):0" -c:v libwebp -q:v 92 "$A/$1-$i.webp"; done
  echo "wall $1 done"
}
S="strip=1&k=0.5&left=-10.9&ls=2&ld=0.9&wy=0&wz=0&cx=0&cy=1.9&cz=15&lx=0&ly=1.45&fov=24&sway=0&ah=3.5&pz=1.2&px=0&psx=1.3&psy=0.7&ka=0.62&kx=-3&benv=3.2&front=5&met=0.75"
case "${1:-all}" in
 hero|all) anim hero "stage.html?name=ABDELRAHMAN|SHAABAN&site=ABDELRAHMANSHAABAN.COM&line=I%20build%20AI%20tools%20to%20solve%20my%20own%20problems,%20then%20teach%20people%20how.&creds=Growth%20and%20AI,%20HAAVN|MSc%20Management,%20LSE|BEng%20Mechanical%20Engineering%20with%20Management,%20Manchester" 1245 560 123 15 ;;&
 strips|all)
   anim strip-hackathons "stage.html?word=HACKATHONS&clip=running&travel=-15&speed=9&loop=5.4&az=1.6&ay=1.5708&$S&line=Three,%20each%20built%20in%20a%20day." 1245 300 81 15
   anim strip-tools "stage.html?word=TOOLS&clip=idle_stand&ax=7.4&az=1.4&ay=-0.5&$S&line=Built%20for%20my%20own%20problems,%20open%20for%20anyone." 1245 300 29 15
   anim strip-worlds "stage.html?word=WORLDS&clip=backflip_jump&loop=6.6&ax=7.4&az=1.4&ay=-0.35&$S&line=Real-time%203D%20in%20a%20browser%20tab." 1245 300 99 15
   anim footer "stage.html?word=CONNECT&clip=wave_one_hand&loop=6.2&ax=1.6&az=1.4&ay=0&$S&foot=1&creds=abdelrahmanshaaban.com|linkedin.com/in/abdelrahman-shaaban1|instagram.com/shaaban__ai|shaaban721@outlook.com" 1245 300 93 15 ;;&
 walls|all) for r in hack tools1 tools2 worlds1 worlds2; do wall $r; done ;;
esac
echo BUILD_DONE
