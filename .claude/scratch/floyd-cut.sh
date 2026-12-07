
J=~/Downloads/editonny/2026-11-12-floyd-jaguare; cd $J; mkdir -p r1/edit r2/edit r3/edit
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"

ffprobe -v error -show_entries stream=width,height,r_frame_rate,codec_type -of csv=p=0 sdr/IMG_9398.mp4
# Reel 1 cut: A 9398 0.30-12.70 | B 9395 6.55-15.70 | C 9398 12.85-15.75
F="[0:v]trim=0.30:12.70,setpts=PTS-STARTPTS,scale=1080:1920,fps=30[v1];[0:a]atrim=0.30:12.70,asetpts=PTS-STARTPTS[a1];
[1:v]trim=6.55:15.70,setpts=PTS-STARTPTS,scale=1080:1920,fps=30[v2];[1:a]atrim=6.55:15.70,asetpts=PTS-STARTPTS[a2];
[0:v]trim=12.85:15.75,setpts=PTS-STARTPTS,scale=1080:1920,fps=30[v3];[0:a]atrim=12.85:15.75,asetpts=PTS-STARTPTS[a3];
[v1][a1][v2][a2][v3][a3]concat=n=3:v=1:a=1[v][a]"

echo "r1 fala: $(ffprobe -v error -show_entries format=duration -of csv=p=0 r1/edit/fala.mp4)s  (A 0-12.40 | B 12.40-21.55 | C 21.55-24.45)"
# Reel 3 voz IA
cd $J/r3/edit
T="Paga aluguel no Jaguaré e acha que comprar é impossível? Olha o caminho, em três passos. Um: a simulação na Caixa, pela sua renda. Dois: a proposta, com oitocentos reais de entrada. Três: financiamento de até cem por cento. Tudo isso perto do Parque Villa-Lobos e da estação. Me chama no direct, que eu te passo o seu cenário."
EDGE=$HOME/.local/bin/edge-tts
echo "edge: $EDGE"
if [ -n "$EDGE" ]; then $EDGE --voice pt-BR-AntonioNeural --rate=+8% --text "$T" --write-media voz.mp3 --write-subtitles voz.vtt; else uvx edge-tts --voice pt-BR-AntonioNeural --rate=+8% --text "$T" --write-media voz.mp3 --write-subtitles voz.vtt; fi
echo "r3 voz: $(ffprobe -v error -show_entries format=duration -of csv=p=0 voz.mp3)s"
ls -la $J/sdr
