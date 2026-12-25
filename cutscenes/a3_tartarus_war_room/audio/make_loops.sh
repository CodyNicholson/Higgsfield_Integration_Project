#!/bin/sh
# Makes the two long background sounds from the game's own loops. Free. Run from this folder.
# room_tone: Tartarus Aloft's engines, heard through the floor. core_hum: the harness and the Lift-Core.
ffmpeg -y -v error -stream_loop -1 -i EngineLoop.wav -t 63 -af "lowpass=f=260,volume=1.4" -ar 48000 -c:a pcm_s16le room_tone.wav
ffmpeg -y -v error -stream_loop -1 -i SunbeamLoop.wav -t 20 -af "asetrate=44100*0.6,aresample=48000,lowpass=f=1400" -t 14 -c:a pcm_s16le core_hum.wav
