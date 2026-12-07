cd ~/Downloads/editonny/2026-11-27-levvi
L=~/.local/share/editonny/visuals/library/music/upbeat/upbeat-blue-skies.mp3
T0=$(date +%s)
# ---- audio
ffmpeg -y -v error -i w/voice_cut.wav -af "loudnorm=I=-16:TP=-3:LRA=7,adelay=200|200,apad=whole_dur=20" -t 20 -ar 48000 -ac 1 w/v_n.wav
ffmpeg -y -v error -i $L -t 21 -af "loudnorm=I=-35:TP=-9:LRA=7,volume='if(lt(t,16.9),1,min(2.8,1+(t-16.9)*3))':eval=frame,afade=t=in:d=0.4,afade=t=out:st=19.4:d=0.6" -ar 48000 -ac 1 -t 20 w/m_n.wav
ffmpeg -y -v error -i w/v_n.wav -i w/m_n.wav -i w/sfx.wav -filter_complex "
[0:a]asplit=2[v1][v2];
[1:a][v2]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=450:makeup=1[md];
[v1][md][2:a]amix=inputs=3:normalize=0:duration=longest,atrim=0:20,asetpts=PTS-STARTPTS[o]" -map "[o]" -ar 48000 w/mix_pre.wav
M=$(ffmpeg -hide_banner -i w/mix_pre.wav -af loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
echo "$M" | tr -d '\n' > w/loud.json; echo $M
g(){ echo "$M" | grep "\"$1\"" | sed 's/[^0-9.-]//g'; }
ffmpeg -y -v error -i w/mix_pre.wav -af "loudnorm=I=-14:TP=-1.0:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,alimiter=limit=0.89:level=false" -ar 48000 w/final_a.wav
# ---- logo card
ffmpeg -y -v error -i w/logo720.png -vf "crop=552:548:84:366" w/logo.png
ffmpeg -y -v error -sseof -0.1 -i limpo.mp4 -frames:v 1 w/lastf.png
ffmpeg -y -v error -loop 1 -framerate 60 -t 3.4 -i w/lastf.png -loop 1 -framerate 60 -t 3.4 -i w/logo.png -filter_complex "
[0:v]scale=1080:1920,gblur=sigma=45,colorchannelmixer=rr=.13:gg=.42:bb=.2,format=yuv420p[bg];
[1:v]format=rgba,scale=w='880*(0.86+0.14*(1-pow(1-min(1,max(0,t-0.1)/0.6),3)))':h=-1:eval=frame[lg];
[bg][lg]overlay=x='(W-w)/2':y='(H-h)/2-60':eval=frame,setsar=1,fps=60,format=yuv420p[card]" -map "[card]" -c:v libx264 -crf 12 -preset fast w/card.mp4
# ---- compose
ffmpeg -y -v error -i w/stretch.mp4 -i w/card.mp4 -i w/final_a.wav -filter_complex "
[0:v][1:v]xfade=transition=fade:duration=0.5:offset=16.8,format=yuv420p,ass=w/subs.ass:fontsdir=fonts,trim=duration=20,setpts=PTS-STARTPTS[v]" -map "[v]" -map 2:a -c:v libx264 -crf 17 -preset slow -r 60 -pix_fmt yuv420p -c:a aac -b:a 192k -t 20 -movflags +faststart LEVVI-final.mp4
echo $(( $(date +%s)-T0 )) > w/comp_time.txt
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration,nb_frames -of csv=p=0 LEVVI-final.mp4
ls -la LEVVI-final.mp4
