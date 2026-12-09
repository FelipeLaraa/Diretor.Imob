# 3-editor-bala3d-v2 (teste Blender, refeito conforme brief-v2 da Nicole)

Entrega: /home/felipe/Downloads/editonny/2026-12-04-matheus-bala-3d/
- bala3d.mp4 (1080x1920, 30 fps, 20,3 s, 609 quadros, sem audio, crf17, 13,7 MB), contact.jpg (1 quadro/s)
- cena2.py (bpy, 1 arquivo: `blender -b --python cena2.py -- still P | render A B`), frames/ (PNG 810x1440), post/ (plano 8 com borrao), stills/ (checagem 14 planos x ref), v1/ (cena.py, shots.py, mp4, handoff, frames da v1)

Receita: Cycles CUDA (GTX 1650), 810x1440, 56 amostras + OIDN, upscale lanczos 1080x1920, vinheta leve (ffmpeg). Sem motion blur do Blender; plano 8 (whip) com 3 sub-quadros mediados no ffmpeg.
Tempo: 10-12 s/quadro (planos 1-13) e 23-27 s/quadro (plano 14, vidro). Render total 2h38 + re-render de 252 quadros (planos 2/4/5, 7 e 10) 44 min = ~3h22, acima das 2,5 h previstas (precisei corrigir 3 planos depois do 1o render).
Conferencia: 14 stills (1 por plano) comparados com a ref no mesmo tempo antes do render (stills/c*.png), corrigidos ate o mais proximo possivel; depois contact.jpg conferido.

Feito (os 4 erros graves): (1) escala: camera colada, assunto grande; (2) mundo azul royal escuro com piso de grade emissiva, bruma no horizonte, vinheta; (3) bala maciça de cobre, ponta ogival pra cima, base reta, verniz; (4) tubo de vidro fume (bordas pretas grossas, grade azul atras) com forro interno de aco riscado no plano 14. Pistola = Colt 1911 modelada (serrilha, cao, mira, guarda-mato, placas, carregador). Homem = Xbot vestido (suéter cinza listrado, jeans, sapato, pele, cabelo/rosto), queda em poses-chave.

Abaixo da ref (honesto, plano a plano):
1 (0-0,4): mao e antebraco cartoon (dedos tipo salsicha), clarao so uma estrela amarela sem bloom; gun mais alta/menor que a ref.
2/4 (0,4-4,3; 4,7-5,3): 1911 no canto sup. esquerdo aparece como bloco preto visto por tras (nao le tao bem como pistola); boca do tubo escura, bala pouco visivel; tubo mais "C" aberto que a ref.
3 (4,3-4,7): mao ok mas pele de plastico; arma menor que a ref.
5 (5,3-7,0): push-in ok na boca; sem a pistola no canto.
6 (7,0-7,3): rosto do Xbot cartoonizado (olhos/nariz soltos); tubo atras e fino, ok.
7 (7,3-8,4): homem por tras de 3/4, mas e manequim (cintura/ombros de Xbot), J do tubo menos legivel que na ref.
8 (8,4-8,9): so grade com whip borrado, sem a leitura de "chicote" da ref; reflexo branco do piso.
9 (8,9-10,85): arco e homem na borda ok; sem mao/arma legiveis; clarao 10,5 fraco.
10 (10,85-11,95): corpo e de manequim (nao e um homem realista), tubo/ponta perto da cabeca mal aparece.
11 (12,0-13,0): queda por poses simples, pose parece boneco; mancha escura no peito ok; reflexo branco no piso em alguns quadros.
12 (13,0-14,0): 1911 + mao boas em forma, mas mao cartoon; tubo em arco menor que o da ref.
13 (14,0-14,3): tubo de vidro fume ok, mas clarao/estrela residual e bala pouco legivel.
14 (14,3-20,3): melhor plano: tubo fume escuro, forro riscado, bala de cobre ponta pra cima, faiscas 17,5-18,2, para ~19,2. Abaixo da ref: forro mais chapado/escuro (ref tem centro prateado mais claro), bala mais lisa (menos reflexo forte e sem rim brilhante na base), grade ao fundo menos visivel.
Geral: Xbot continua cara de manequim (v3 com modelo humano realista); cor um pouco mais clara/cyan no mp4 que no still (eq saturation 1,05 + yuv420).

Armadilhas novas: (1) ARM.matrix_world fica velho depois de mexer na rotacao se nao houver view_layer.update(); calculei a matriz de repouso do follow com Matrix.LocRotScale. (2) Piso glossy com luz de area vira "retangulo branco" gigante: usar roughness alto e luz menor. (3) Energia de area light calibrada p/ metal estoura difuso (pele branca): luz a ~30 W*s^2. (4) pose do Xbot e T-pose real (reset dos bones) - o que aparece depois do import e a anim 'agree'. (5) foreground do wsl.exe vai pro background apos 180 s: usar run_in_background e esperar notificacao; paralelo de tool calls com sleep nao soma tempo.
