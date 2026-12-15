# usage: mix6.sh name vo.wav  -> name.mix.wav (VO dominant, SFX under, HP 70 Hz, loudnorm -14)
n=$1; v=$2
ffmpeg -y -v error -i $v -i $n.sfx.wav -filter_complex "[0:a]aresample=48000,volume=1.0[v];[1:a]aresample=48000,volume=0.22[s];[v][s]amix=inputs=2:duration=longest:normalize=0,highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]" -map "[o]" -ac 2 -ar 48000 $n.mix.wav
ffmpeg -v error -i $n.mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
