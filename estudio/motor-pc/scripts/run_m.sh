cd ~/Downloads/editonny/2026-12-08-gato-perdizes
cat > legenda-do-post.txt <<'T'
Dizem que gato sempre cai de pé. Esse escolheu onde cair: no sofá do decorado do Parque das Perdizes.

Sala, cozinha, varanda gourmet, banheiro, quarto e suíte planejada. Tudo no vídeo.

Modelos 3D (CC-BY, Sketchfab): gato "Curious Cat 3d model free" por rt699448 · sofá "Modern Sofa" por 3dimentionalben.

Comenta PERDIZES que eu te mando as condições.
T
cp v2/contact_v2.jpg contact_v2.jpg
cat >> handoff/3-editor.md <<'T'

## v2 (08/12) — consertos do HOLD do revisor
Arquivos: final_v2.mp4 (24,7 MB, 28,30 s, 30 fps, crf19 maxrate 6M, -14,0 LUFS, TP -1,1 dBFS, LRA 1,3), contact_v2.jpg, capa.png (still 0,50 s, ONDE ELE / CAI?), legenda-do-post.txt (título 1 do otimizador). v1 guardada em v1/ e work/*_v1.*.
Cortes no gato 3D (src, quadros 30 fps, cortes secos, nenhum pulo visível no contact/folhas 6 fps): 4,77-5,50 (plano aberto parado, 22q); 9,0-9,4 (andar, 12q); 11,2-11,6 (andar, 12q, extra pra fechar o vazio antes de "e ele escolhe"); 13,6-14,4 (grade vazia, 24q). Falas mapeadas pela fonte (mp() em audio.py), cada uma na mesma rotação: gira a frente 4,87 / parte de trás 6,70 / exatamente no close dos olhos / sofá 3D em "cair". HE 15,2 -> 12,87 s. Tour, CTA, trilha, legenda intactos (deslocados 2,33 s).
Voz do gancho (só TTS, -30 dB): maior vazio 0,53 -> ajustado a 0,47-0,51 após micro-ajustes de ~0,03-0,1 s nas falas 2,3; pausa antes de "No sofá" 1,7 -> 0,97 s. silencedetect -30 dB/0,3 s no mix do gancho: 0 buracos.
Duração 28,3 s (abaixo da faixa 30-40 s da voz IA; não enchi com silêncio, avisar o Felipe).
Tempo real: edição de plano/script ~4 min, 5 renders de ~32 s, capa ~2 min.
Armadilha nova: audio.py/video.py do WSL precisam do python do engine (~/.local/share/editonny/engine/.venv/bin/python), o python3 do sistema não tem numpy.
T
D=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad/gato
mkdir -p $D; cp final_v2.mp4 contact_v2.jpg capa.png legenda-do-post.txt $D/; ls -l $D
