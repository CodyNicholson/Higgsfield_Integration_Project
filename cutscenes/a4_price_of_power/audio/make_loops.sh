#!/bin/sh
# Makes the long background sounds from the game's own loops. Free. Run from this folder.
# chamber: the Gale's engines and her failing Lift-Core, which swells and sags. harness: the hum on Cassian's chest.
# chime: a cracked, slowed-down piece of ice, for new cracks in the core.
ffmpeg -y -v error -stream_loop -1 -i EngineLoop.wav -stream_loop -1 -i SunbeamLoop.wav -filter_complex "[0]lowpass=f=220,volume=1.3[a];[1]asetrate=44100*0.45,aresample=48000,lowpass=f=900,tremolo=f=0.35:d=0.6,volume=0.8[b];[a][b]amix=2:normalize=0,volume=0.6,alimiter=limit=0.4:level=false" -t 46 -ar 48000 -c:a pcm_s16le chamber.wav
ffmpeg -y -v error -stream_loop -1 -i SunbeamLoop.wav -af "asetrate=44100*0.6,aresample=48000,lowpass=f=1400" -t 24 -c:a pcm_s16le harness.wav
ffmpeg -y -v error -i IceShatter.wav -af "asetrate=44100*0.62,aresample=48000,lowpass=f=5200" -c:a pcm_s16le chime.wav
# surge, fury and clash: the big hits, each made of several effects with the sharp peaks held down, so the build can keep the quiet parts quiet.
hit() { out=$1; shift; ffmpeg -y -v error "$@" -ar 48000 -c:a pcm_s16le $out; }
L="alimiter=limit=0.2:attack=2:release=60:level=false"
hit surge.wav -i LightningCrack.wav -i ThunderRumble.wav -i BossRoar.wav -filter_complex "[0]volume=6dB[a];[1]volume=6dB,adelay=150:all=1[b];[2]volume=3dB,adelay=450:all=1[c];[a][b][c]amix=3:normalize=0,$L"
hit fury.wav -i ThunderRumble.wav -i LightningCrack.wav -filter_complex "[0]volume=6dB[a];[1]volume=2dB,adelay=200:all=1[b];[a][b]amix=2:normalize=0,$L"
hit clash.wav -i BladeClash.wav -i LightningCrack.wav -i ThunderRumble.wav -filter_complex "[0]volume=8dB[a];[1]volume=3dB,adelay=50:all=1[b];[2]volume=2dB,adelay=100:all=1[c];[a][b][c]amix=3:normalize=0,$L"
# score: "Cassian's Ascension" with its drum peaks held down, for the same reason.
for part in base_intro base_loop danger_loop; do ffmpeg -y -v error -i cassians_ascension_$part.wav -af "alimiter=limit=0.2:attack=2:release=60:level=false" -c:a pcm_s16le score_$part.wav; done
