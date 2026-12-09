# 3-editor-bala3d (teste de capacidade Blender, nao e Reel)

Entrega: /home/felipe/Downloads/editonny/2026-12-04-matheus-bala-3d/
- bala3d.mp4 (1080x1920, 30 fps, 20,3 s, 609 frames, sem audio, crf17, 6,1 MB), contact.jpg (1 quadro/s)
- cena.py + shots.py (bpy, reproduzivel: blender -b --python cena.py -- render A B), bala3d.blend, frames/ (PNG 810x1440)

Tempos: ~6-10 s/frame (Cycles CUDA GTX 1650, 40 samples + OIDN, 810x1440, motion blur 0,35). Render total ~75 min.
Medido antes: 1080x1920 = 10-27 s/frame (~2,1 h) -> reduzi p/ 810x1440 e upscale lanczos p/ 1080x1920.
EEVEE Next headless funciona no WSL (so CPU/software, 43 s numa esfera) -> nao usado; Cycles GPU foi mais rapido.
Reparo: 42 frames em cortes re-renderizados sem motion blur (borrao cruzava o corte).

Abaixo da referencia (honesto):
- 0-7 s: pistola e um "machine pistol" estilizado, nao 1911 realista; mao entra pouco visivel (cortada pelo quadro); boca do tubo sem o realismo do ref; sem grade ao fundo (so degrade azul), como no ref. Clarao do tiro = esfera+espinhos, fraco.
- 7-8 s e 13-14 s (pistola grande em primeiro plano): enquadramento menos fechado que o ref; mao/antebraco primitivos.
- 7,5-8,5 s (homem + tubo): boneco e o Xbot do pacote three (manequim sem rosto, so cores de roupa por coordenada), nao homem realista; arma do homem e so um bloco na mao; tubo "apontando pra cabeca" cumprido na geometria mas pouco legivel.
- 8,5-10,5 s (vista de cima): ok, anel sobre grade; mao no canto nao tem a leitura do ref.
- 11-12 s: queda e sangue (particulas rosa) sao esquematicos; manequim cai rigido (rotacao em torno dos pes, sem animacao de corpo).
- 12-13 s: homem deitado ok, mas arma na mao quase invisivel; borda do piso (40 m) aparece como "parede" no topo.
- 14-20,3 s: tubo em corte e bala corretos em ideia (raspa na lateral externa, desacelera e para ~19,4 s), mas interior e aco claro (ref e escuro), bala "chapada" sem a ponta bem lida, faiscas pequenas e pouco convincentes, sem desfoque de profundidade tao bonito quanto o ref.
- Geral: tubo parece liso/aluminio (escovado fraco), personagem sem rosto, sem cena de corte pra imobiliaria (fora do escopo). Corte entre planos nos tempos do ref mas camera e movimentos simplificados (pushs lentos).
Armadilhas novas: (1) ch.copy() de objeto com animacao compartilha a Action -> keyframe no clone sobrescreve o original (usar animation_data_clear). (2) Motion blur + interpolacao CONSTANT embaça o quadro de corte: re-render sem MB nos cortes. (3) wsl.exe nao repassa variaveis de ambiente -> definir no .sh.
