cd ~/Downloads/editonny/2026-11-27-levvi
cp LEVVI-final.mp4 w/final_trilha_blueskies.mp4
L=~/.local/share/editonny/visuals/library/music/groove/groove-make-funk.mp3
ffmpeg -nostdin -y -v error -ss 1 -i $L -t 21 -af "loudnorm=I=-35:TP=-9:LRA=7,volume='if(lt(t,16.9),1,min(2.8,1+(t-16.9)*3))':eval=frame,afade=t=in:d=0.3,afade=t=out:st=19.4:d=0.6" -ar 48000 -ac 1 -t 20 w/m_n2.wav
ffmpeg -nostdin -y -v error -i w/v_n.wav -i w/m_n2.wav -i w/sfx.wav -filter_complex "
[0:a]asplit=2[v1][v2];
[1:a][v2]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=450:makeup=1[md];
[v1][md][2:a]amix=inputs=3:normalize=0:duration=longest,atrim=0:20,asetpts=PTS-STARTPTS[o]" -map "[o]" -ar 48000 w/mix_pre2.wav
M=$(ffmpeg -nostdin -hide_banner -i w/mix_pre2.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$M" | grep "\"$1\"" | sed 's/[^0-9.-]//g'; }
ffmpeg -nostdin -y -v error -i w/mix_pre2.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,alimiter=limit=0.83:level=false" -ar 48000 w/final_a2.wav
ffmpeg -nostdin -y -v error -i w/final_trilha_blueskies.mp4 -i w/final_a2.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -t 20 -movflags +faststart w/new.mp4
ffmpeg -nostdin -hide_banner -nostats -i w/new.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):"
