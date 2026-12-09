# Kit de marca — Atmosfera Jaguaré II (Cury)
Fonte: Book Atmosfera II.pdf (28 pág.) · extraído 2026-11-10 · rascunho do Diretor de Arte, aguarda Nicole

- **Logo:** `logo_p1_300dpi.png` (capa, vetorial recortado). Wordmark prata "ATMOSFERA / JAGUARÉ II" dentro de esfera azul. Funciona só em fundo escuro. Falta versão sem fundo (recortar a esfera ou pedir o vetor ao cliente).
- **Cores:** primária navy `#002030` (fundo de quase toda página) · apoio azul-petróleo `#0080a0` (esfera, faixas) · ação **ouro `#f6a217`** (bolinha das plantas/setas, tirado do vetor; `#ffdd00` é o amarelo secundário).
- **Fontes:** título Clother / Brandon Grotesque; apoio Space Grotesk Light, Figtree. Brandon, Clother e Graphie são comerciais → substitutos Google: **Figtree** (Brandon), **Sora** (Clother). Space Grotesk e Figtree são livres.
- **Tom:** "atmosfera" literal — esfera, céu, azul profundo, ar de bolha. Lazer de condomínio com luz clara.
- **Decisão (Felipe, 2026-11-10): ação = OURO `#f6a217`** neste empreendimento, no lugar do laranja `#e85d1a` do dinâmico. Marinho do dinâmico vira o navy `#002030` da marca. Legenda Anton segue igual.

## Formato aprovado — vídeo de corretor Atmosfera (Felipe, 2026-11-10)
**STORY + ESFERA.** Rosto em tela cheia no gancho e no CTA; meio = tour do decorado + corretor no celular estilo Story (scratch/serie/jcompst.py FACE="140 340 600" + scratch/story.py, sem texto "corretor", barrinhas 6px).
Esfera do logo (capa do book) em 3 pontos, montada no ffmpeg (scratch/sphere.sh, camadas PNG 24fps em 2026-11-10-erros-esfera/):
1. **Porta** — ~0,5s antes do corte rosto→decorado: cresce sobre o rosto, atravessa o ATMOSFERA, revela o tour (1,1s).
2. **Metrô** — do início da fala "tudo perto/aqui" até o fim da linha: mini esfera r54 no ponto ATMOSFERA (x120 y470), **contorno ouro #f6a217 fixo 5px** + pulso (camada mini2/).
3. **Fim** — ~0,9s finais, depois do "comenta ATMOSFERA": esfera fecha, fundo navy, cartão final.
Regra: imagem real (decorado/cômodo) sempre vence; esfera só onde não há foto.
