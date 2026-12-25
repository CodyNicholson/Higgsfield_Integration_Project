#!/bin/bash
# Folds the stacked anchor and sword sounds into one file each, with the peaks held down so the movie can reach the game's loudness. Also makes the wind long enough. Free.
cd "$(dirname "$0")"
F="aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo"
L="alimiter=level_in=1:limit=0.35:attack=2:release=120:level=false,volume=0.98"
ffmpeg -y -v error -i MortarBurst.wav -i TimberBreak.wav -i HookLand.wav -i ChainTaut.wav -filter_complex \
 "[0]$F,volume=5dB[a];[1]$F,volume=4dB,adelay=30:all=1[b];[2]$F,volume=4dB[c];[3]$F,volume=-4dB,adelay=260:all=1[d];[a][b][c][d]amix=4:normalize=0,$L" slam_deck.wav
ffmpeg -y -v error -i BladeClash.wav -i HookLand.wav -i RicochetPing.wav -filter_complex \
 "[0]$F,volume=6dB[a];[1]$F,volume=0dB[b];[2]$F,volume=-5dB,adelay=120:all=1[c];[a][b][c]amix=3:normalize=0,$L" clash.wav
ffmpeg -y -v error -stream_loop 5 -i wind.wav -t 36 -af "$F" wind_long.wav
