#!/bin/sh
# Makes the long background sounds and the big hits from the game's own effects. Free. Run from this folder.
make() { out=$1; shift; ffmpeg -y -v error "$@" -ar 48000 -ac 2 -c:a pcm_s16le $out; }
L="alimiter=limit=0.2:attack=2:release=60:level=false"
# breeze: the calm air of the open hall. storm: the hurricane once the sky turns.
make breeze.wav -f lavfi -i "anoisesrc=c=pink:r=48000:a=0.4:d=26:seed=3" -af "bandpass=f=700:width_type=h:w=700,tremolo=f=0.13:d=0.5,volume=0.8,alimiter=limit=0.3:level=false"
make storm.wav -f lavfi -i "anoisesrc=c=pink:r=48000:a=0.5:d=24:seed=7" -af "bandpass=f=420:width_type=h:w=560,tremolo=f=0.23:d=0.6,volume=1.8,alimiter=limit=0.35:level=false"
# core: the Prime Core's deep, steady hum. draw: the same hum climbing for 13 seconds as he takes its power.
make core.wav -stream_loop -1 -i SunbeamLoop.wav -af "asetrate=44100*0.4,aresample=48000,lowpass=f=700,volume=1.0" -t 26
make draw.wav -f lavfi -i "aevalsrc='(0.05+0.17*pow(t/13,2))*(sin(2*PI*(55*t+2.1*t*t))+0.5*sin(2*PI*(110.4*t+4.2*t*t))+0.25*sin(2*PI*(165*t+6.3*t*t)))|(0.05+0.17*pow(t/13,2))*(sin(2*PI*(55.3*t+2.1*t*t))+0.5*sin(2*PI*(110*t+4.2*t*t))+0.25*sin(2*PI*(165.6*t+6.3*t*t)))':d=13:s=48000" -af "tremolo=f=5:d=0.25,lowpass=f=1200,afade=t=in:d=0.8"
# touch: his palm on the crystal. skybreak: lightning hits the spire. ascend: he rises.
make touch.wav -i PurifyChime.wav -i PlasmaCharge.wav -filter_complex "[0]asetrate=44100*0.5,aresample=48000,lowpass=f=3000,volume=2dB[a];[1]asetrate=44100*0.7,aresample=48000,volume=0dB[b];[a][b]amix=2:normalize=0,$L"
make skybreak.wav -i LightningCrack.wav -i ThunderRumble.wav -filter_complex "[0]volume=6dB[a];[1]volume=6dB,adelay=120:all=1[b];[a][b]amix=2:normalize=0,$L"
make ascend.wav -i LightningCrack.wav -i ThunderRumble.wav -i BossRoar.wav -i PlatingCrack.wav -filter_complex "[0]volume=8dB[a];[1]volume=8dB,adelay=100:all=1[b];[2]asetrate=44100*0.8,aresample=48000,volume=2dB,adelay=350:all=1[c];[3]volume=2dB,adelay=260:all=1[d];[a][b][c][d]amix=4:normalize=0,$L"
# score: the game's songs with their drum peaks held down, so the build can keep the quiet parts quiet.
make score_before.wav -i sovereign_judgment_base_loop.wav -af "$L"
for part in base_intro base_loop danger_loop; do make score_$part.wav -i shattered_crown_$part.wav -af "$L"; done
