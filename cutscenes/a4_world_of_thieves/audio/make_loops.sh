#!/bin/sh
# Makes the long background sounds and the hits from the game's own effects. Free. Run from this folder.
make() { out=$1; shift; ffmpeg -y -v error "$@" -ar 48000 -ac 2 -c:a pcm_s16le $out; }
L="alimiter=limit=0.2:attack=2:release=60:level=false"
# chamber: the Gale's engines and her failing Lift-Core, as in The Price of Power. harness: the hum on Cassian's chest, now stuttering as it dies.
make chamber.wav -stream_loop -1 -i EngineLoop.wav -stream_loop -1 -i SunbeamLoop.wav -filter_complex "[0]lowpass=f=220,volume=1.3[a];[1]asetrate=44100*0.45,aresample=48000,lowpass=f=900,tremolo=f=0.35:d=0.6,volume=0.8[b];[a][b]amix=2:normalize=0,volume=0.6,alimiter=limit=0.4:level=false" -t 62
make harness.wav -stream_loop -1 -i SunbeamLoop.wav -af "asetrate=44100*0.52,aresample=48000,lowpass=f=1200,tremolo=f=5.3:d=0.55,tremolo=f=0.6:d=0.7" -t 30
# chime: a cracked, slowed-down piece of ice, for new cracks in the core. wind: open sky, for the shot of every layer.
make chime.wav -i IceShatter.wav -af "asetrate=44100*0.62,aresample=48000,lowpass=f=5200"
make wind.wav -f lavfi -i "anoisesrc=c=pink:r=48000:a=0.5:d=10:seed=11" -af "bandpass=f=520:width_type=h:w=600,tremolo=f=0.2:d=0.5,volume=1.4,aformat=channel_layouts=stereo,alimiter=limit=0.35:level=false"
# swords: two blades dropped on an iron deck. fades: the last of the current dying away. drop: the ship starting to fall.
make swords.wav -i BladeClash.wav -i BladeClash.wav -filter_complex "[0]asetrate=44100*0.8,aresample=48000,volume=2dB[a];[1]asetrate=44100*0.68,aresample=48000,adelay=420:all=1,volume=-3dB[b];[a][b]amix=2:normalize=0,$L"
make fades.wav -i LightningCrack.wav -i ThunderRumble.wav -filter_complex "[0]volume=4dB[a];[1]adelay=120:all=1,volume=5dB[b];[a][b]amix=2:normalize=0,$L"
make drop.wav -i ThunderRumble.wav -i HullCreak.wav -i chime.wav -filter_complex "[0]volume=8dB[a];[1]asetrate=44100*0.7,aresample=48000,volume=7dB,adelay=200:all=1[b];[2]volume=2dB[c];[a][b][c]amix=3:normalize=0,$L"
# score: "The Sovereign Descends" with its drum peaks held down, so the build can keep the quiet parts quiet.
for part in base_intro base_loop; do make score_$part.wav -i the_sovereign_descends_$part.wav -af "$L"; done
