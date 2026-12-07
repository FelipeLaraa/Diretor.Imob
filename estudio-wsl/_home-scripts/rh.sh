export PATH="$HOME/.local/bin:$PATH"
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare
F=/mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel2-Tour.mp4
ls -la $F; cmp $F $J/r2/final/Floyd-Reel2-Tour.mp4 && echo same
ffprobe -v error -show_entries stream=codec_name,duration,width,height -of csv=p=0 $F </dev/null
ffmpeg -hide_banner -i $F -af ebur128=peak=true -f null - 2>&1 </dev/null | grep -E "^ +I:|Peak:" | tail -2
rm -rf $J/r2/t $J/r2/final/voice.wav $J/r2/final/m_only.wav
cat >> $J/handoff/3-editor.md <<'EOT'

## Reel 2 v2 · Tour (editora de execucao, 12/11) — conserta o HOLD do revisor
- Arquivo (regravado): /mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel2-Tour.mp4 · 15,5 s · 4,7 MB (crf28) · -14,4 LUFS · pico -2,4 dBFS · v1 guardada em r2/final/Floyd-Reel2-Tour_v1.mp4
- Contact sheet: r2/contact-grande.jpg (8x4, 2 fps) e r2/contact.jpg. Scripts: scratch/floyd/r2v2_cut.sh, r2v2_scene.py, r2v2_build.sh, r2v2_final.sh (v1 intacta em r2*.sh/r2scene.py).
- [1] Cortado todo o stand (13,5-16,3 + 9400): maquete, "LAZER COMPLETO" e flash saíram. Fontes agora SO IMG_9389 + IMG_9398 (CTA). 9399/9400/9401 em lugar nenhum.
- [2] CTA = rosto em tela cheia + voz do Floyd (9398 12,85-15,75; "Me chame aqui que eu vou te passar o seu cenario"), legenda Oswald refeita do Whisper (4 chunks, y 1420, chame e cenario em ouro), card igual ao Reel 1 (ME CHAMA / NO DIRECT / que eu te passo o seu cenario) + whoosh + ding. Voz com passa-alta 90 Hz, compressor 3:1, realce 3 kHz. +12 frames de respiro (último quadro, sem voz, 0,4 s). Trilha com ducking (sidechaincompress, chave = voz) sob a voz.
- [3] Carimbo do gancho: PROPOSTA COM / R$ 800 / DE ENTRADA. Não há mais outro "R$ 800" no Reel (o final antigo saiu).
- [4] Banheiro cortado (era 4,3-5,3 do v1): fica 1,3 s. Tudo depois sobe 1,2 s; rótulos e SFX re-ancorados.
- [5] Janelas azul neon: huesaturation b+c, saturation -1, intensity 0, strength 10, lightness 1 em todo o 9389. Cortina branca (conferido em frame cheio e no contact). Atenção: não achei o "tratamento dos estáticos" em nenhum script; o filtro é meu, mesma ideia (so azul/ciano).
- [6] Pino Jaguaré em y>=200: grande y 210 no gancho, canto x40 y200 no resto. Para caber, rótulos de cômodo desceram de y230 para y290 e o carimbo/"ENTRA COMIGO" desceram (carimbo y372, entra comigo y700). Gancho "ENTRA COMIGO" com a porta mantido.
- Montagem: porta 1,3x 0-3,0 · banheiro 3,0-4,3 · cozinha+lavanderia 4,3-7,3 · sala 7,3-12,2 · CTA 12,2-15,5. 465 frames, 7 SFX (1 por efeito; whoosh/ding do CTA a -22/-20 dB, abaixo da voz).
- Defeitos achados e consertados: (a) `adelay` + `apad` no ffmpeg gerou mp4 em que a voz tocava no início e o render do HyperFrames perdeu a voz; trocado por concat de anullsrc + voz + anullsrc. (b) loudnorm de 1 e 2 passadas caiu em modo "dynamic" (LRA 12,6 > alvo) e subiu a trilha +11 dB, deixando voz e trilha quase iguais; troquei por ganho linear medido (ebur128) + alimiter 0,7. (c) pico do AAC estourava o limiter 0,84/0,8 (-1,0 / -0,5 dBFS); limiter 0,7 deixou -2,4 dBFS.
- Conferido como público (contact 2 fps): topo 1 card por vez; pino fora da faixa do cabeçalho; sem nome/logo/maquete de empreendimento; cortina branca; rosto cheio no CTA com a boca mexendo junto da voz; legenda sem erro; sem aviso na tela; CTA entra junto do "Me chame".
- Pendência de olho: ultimo meio-segundo do banheiro (src 5,0-5,3) tem leve borrão de movimento de câmera da fonte; se incomodar, cortar pra 33 frames.
- Tempos reais: Whisper do trecho 28 s · cut ffmpeg 27-46 s (2x) · compose+lint ~10 s · render HyperFrames 2 min 17 + 1 min 38 (2 renders) · final+mix <1 min (rodei 6x ate acertar o nível).
- Armadilha nova (anotada em armadilhas.md): ver abaixo.
EOT
cat >> "/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos/.claude/skills/editonny-oficio/armadilhas.md" <<'EOT'

## Mix de Reel com voz só no fim (Floyd R2 v2, 12/11)
- `adelay` + `apad` no filtro de áudio do cut.mp4 saiu errado (voz no início, render do HyperFrames sem voz). Para voz que entra tarde: `anullsrc` + voz + `anullsrc` com `concat=n=3:v=0:a=1`, e confira com `silencedetect` no cut.mp4 e no v.mp4 que a voz está onde deve.
- `loudnorm` (1 ou 2 passadas) numa mistura com trilha longa e voz curta (LRA > 11) cai em modo "dynamic" e levanta a trilha a ~voz. Use ganho linear: meça I com `ebur128`, `volume=(-14-I)dB`, `alimiter=limit=0.7` (o AAC ainda estoura ~1 dB sobre o limiter). Meça voz e trilha em janelas de 0,6 s com ebur128 para ver a diferença real.
- Ducking: `sidechaincompress=threshold=0.015:ratio=10:attack=15:release=400`, chave = áudio do cut.mp4 (só a voz), antes de misturar com o áudio do render.
- Não use `/tmp` com nomes curtos (a.sh, e.sh...) quando há outros editores no mesmo WSL/Git Bash: o /tmp é compartilhado e eu quase sobrescrevi o script de outro. Use o scratchpad.
EOT
