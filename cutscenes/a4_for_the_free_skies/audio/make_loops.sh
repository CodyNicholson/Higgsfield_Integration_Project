#!/bin/sh
# Makes the long background sounds and the big hits from the game's own effects. Free. Run from this folder.
make() { out=$1; shift; ffmpeg -y -v error "$@" -ar 48000 -ac 2 -c:a pcm_s16le $out; }
L="alimiter=limit=0.2:attack=2:release=60:level=false"
# storm: wind with far thunder under it. fire: Ria's deck burning. engines: the Gale, close.
make storm.wav -f lavfi -i "anoisesrc=c=pink:r=48000:a=0.5:d=36:seed=7" -af "bandpass=f=420:width_type=h:w=500,tremolo=f=0.17:d=0.55,volume=1.6,aformat=channel_layouts=stereo,alimiter=limit=0.35:level=false"
make fire.wav -stream_loop -1 -i FlameLoop.wav -af "lowpass=f=3200,tremolo=f=1.7:d=0.25,volume=0.5" -t 12
make engines.wav -stream_loop -1 -i EngineLoop.wav -af "asetrate=44100*0.72,aresample=48000,lowpass=f=260,volume=1.2" -t 12
# volley: the guns down the row. volley_far: the same guns heard from Ria's deck.
make volley.wav -i MortarBurst.wav -i TurretVolley.wav -i ThunderRumble.wav -filter_complex "[0]asplit=5[a][b][c][d][e];[b]adelay=170:all=1[b1];[c]adelay=330:all=1[c1];[d]adelay=520:all=1[d1];[e]adelay=760:all=1[e1];[1]asplit=2[f][g];[f]adelay=90:all=1[f1];[g]adelay=620:all=1[g1];[2]adelay=250:all=1,volume=6dB[h];[a][b1][c1][d1][e1][f1][g1][h]amix=8:normalize=0,volume=4dB,$L"
make volley_far.wav -i volley.wav -af "lowpass=f=380,volume=4dB"
# whistle: shells coming in, rising. fall: the ship going down, falling.
make whistle.wav -f lavfi -i "aevalsrc='0.22*pow(t/1.9,2)*sin(2*PI*(620*t+190*t*t))|0.22*pow(t/1.9,2)*sin(2*PI*(627*t+190*t*t))':d=1.9:s=48000" -af "highpass=f=300,afade=t=out:st=1.84:d=0.06"
make fall.wav -f lavfi -i "aevalsrc='0.16*sin(2*PI*(760*t-105*t*t))*(1-t/3.1)|0.16*sin(2*PI*(753*t-105*t*t))*(1-t/3.1)':d=2.9:s=48000" -af "afade=t=in:d=0.4,lowpass=f=1500,aecho=0.7:0.5:180:0.35"
make hit.wav -i FireballImpact.wav -i PlatingShatter.wav -i TimberBreak.wav -i ThunderRumble.wav -filter_complex "[0]volume=8dB[a];[1]volume=3dB,adelay=40:all=1[b];[2]volume=6dB,adelay=260:all=1[c];[3]volume=7dB,adelay=60:all=1[d];[a][b][c][d]amix=4:normalize=0,$L"
make boom_far.wav -i MortarBurst.wav -i ThunderDistant.wav -filter_complex "[0]asetrate=44100*0.55,aresample=48000,lowpass=f=300,volume=5dB[a];[1]adelay=200:all=1[b];[a][b]amix=2:normalize=0,$L"
# score: "The Sovereign Descends" with its drum peaks held down, so the build can keep the quiet parts quiet.
for part in base_intro base_loop danger_loop; do make score_$part.wav -i the_sovereign_descends_$part.wav -af "$L"; done
