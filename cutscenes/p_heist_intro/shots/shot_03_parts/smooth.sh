# Shot 3: the clip only draws a new picture every third frame. Keeps that for the hard landing, and fills the frames between after it.
# bash smooth.sh <frames from fix.py> <empty work folder> <out.mp4>
A=$1; T=$2; mkdir -p $T/in $T/mid $T/out; n=0
for k in 0 $(seq 2 3 119); do cp $A/$(printf %03d $k).png $T/in/$(printf %03d $n).png; n=$((n+1)); done
ffmpeg -v error -y -framerate 8 -i $T/in/%03d.png -vf "minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none" -start_number 0 $T/mid/%03d.png
for k in $(seq 0 120); do if [ $k -lt 23 ] || [ $k -gt 116 ]; then cp $A/$(printf %03d $k).png $T/out/$(printf %03d $k).png; else cp $T/mid/$(printf %03d $((k+1))).png $T/out/$(printf %03d $k).png; fi; done
ffmpeg -v error -y -framerate 24 -i $T/out/%03d.png -c:v libx264 -crf 12 -preset medium -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 $3
