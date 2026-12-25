#!/bin/bash
# Folds each stacked explosion into one sound with its peak held down, so the movie can reach the game's loudness. Free.
cd "$(dirname "$0")"
F="aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo"
L="alimiter=level_in=1:limit=0.35:attack=2:release=120:level=false,volume=0.98"
ffmpeg -y -v error -i MortarBurst.wav -i FireballImpact.wav -i TimberBreak.wav -i ThunderRumble.wav -filter_complex \
 "[0]$F,volume=6dB[a];[1]$F,volume=6dB,adelay=25:all=1[b];[2]$F,volume=2dB,adelay=225:all=1[c];[3]$F,volume=2dB,adelay=275:all=1[d];[a][b][c][d]amix=4:normalize=0,$L" blast_deck.wav
ffmpeg -y -v error -i FireballImpact.wav -i MortarBurst.wav -filter_complex \
 "[0]$F,volume=5dB[a];[1]$F,volume=0dB,adelay=100:all=1[b];[a][b]amix=2:normalize=0,$L" blast_core.wav
