# Referência Floyd R2 — Tour, Completo e Black Friday (18–23/11/2026)

O trabalho que o cliente aprovou e que rendeu o pedido de 10 corretores. Fonte: as falas do Felipe nas sessões de 18/11, 19/11 e 23/11/2026. As datas estão entre parênteses.

**Vídeos de referência (Drive):** `IA DE EDIÇÃO/Diretor. Imob/Acervo do Ian/editados/`
- `Floyd-R2-BlackFriday-editado.mp4` · `Floyd-R2-Tour-Musica-editado.mp4` · `Floyd-R2-Completo-editado.mp4`

O caminho antigo, `FLOYD - ENTREGA 2026-11-12`, não existe mais.

## O modelo aprovado (23/11): "frases 3D atrás do corretor + legenda + trilha"
Na tela só existem 3 coisas:
1. **Letreiro (motion letter):** frase de impacto curta, colada no corretor, com profundidade, por trás dele (recorte do corretor por cima).
2. **Legenda palavra a palavra** embaixo.
3. **Trilha com cara de oferta.**

## Regras que saíram dele
- **Sem card e sem imagem colada na cena (18/11).** Nada de caixa, gráfico ou foto solta. Só frase de impacto.
  - Exceção: quando o corretor **aponta pra algo** ("olha esse meu cliente aqui"), entra a foto do que ele aponta (19/11).
- **A legibilidade vence a regra do "atrás" (18/11):**
  - se a frase atrás do corretor ficar impossível de ler, ela sai de trás;
  - o letreiro não pode ficar **na cara** do corretor: vai pra trás, até a altura do ombro (19/11).
- **Letreiro fluido, sem tremedeira (19/11).** Cada letra sobe 46 px saindo de um blur de 10 px:
  - entrada: expo.out em 0,7 s, com stagger de 0,03;
  - aproximação lenta: z 50, sine;
  - saída: sobe com blur.
  - Nunca chacoalho, slam ou giro 3D: "parece que está brigando com o recorte".
  - Borda do recorte: `tmix=frames=3,gblur=sigma=1.2` no alpha.
  - Script de referência: `.claude/scratch/fr2.py` (scene + stage_final).
- **Palavra que enfraquece sai do letreiro (18/11).** Ex.: tiramos o "possíveis" dos 3 vídeos.
- **Trilha (18–19/11):**
  - Todo vídeo tem trilha, alta o bastante pra dar vontade de assistir (mas a voz manda).
  - Felipe escolhe entre 3 opções **com cara de oferta**.
  - Fonte preferida: coleção Pixabay do Felipe, https://pixabay.com/pt/collections/imovel-34753697/.
  - Escolhas: **Black Friday = "Vinyl Funk"**; **Tour e Completo = "Promo Down Under"**.
  - Não criar pastas de música no PC; opção fica no temp ou no chat.
- **Qualidade (19/11):**
  - Trabalhar em cima do que o corretor mandou (4K HDR → converter só o necessário).
  - Entregar no fps do bruto (**60 fps**), crf 17, sufixo `-60fps`.
  - Perda de qualidade nas camadas = HOLD.
- **Placas e avisos na parede do decorado não atrapalham (19/11).** Não descartar trecho por isso.
- **Revisor antes do Felipe (19/11):** os 3 passaram pelo revisor, que conferiu quadro a quadro os trechos de queda de qualidade.

## Black Friday: gancho emendado (18/11)
O 3º vídeo nasceu emendando os **primeiros 9–11 s do Black Friday** com o começo do Tour, seguindo até o fim.
- Ideia testada: trocar uma fala com a voz clonada do corretor ("pagando" → "te ajudando a realizar a conquista do seu imóvel").
- Clonar a voz de um corretor só com a autorização dele.

## Onde isso já está no padrão
- Quadro de decisões: formato Tour, "referência Floyd R2".
- `modelos/modelo-video-corretor.md`: formato TOUR.
- Memória da Nicole no repo: `cerebro/memoria-nicole/letreiro-fluido-sem-tremor.md` e `manter-fps-do-bruto.md`.
- Glossário do Felipe: "card" = qualquer animação; letreiro = texto grande solto, sem caixa (`cerebro/memoria-nicole/vocabulario-felipe.md`).

## Contradição aberta (mostrar ao Felipe, não decidir sozinha)
- **O que diz o Tour fechado em 01/12** (`modelo-video-corretor.md`): headline kinética **no topo**, e o Tour fica "sem recorte de pessoa".
- **O que diz o modelo aprovado do Floyd (23/11):** frases **atrás do corretor**, o que exige recorte.
- **O que fazer até ele responder:** seguir o Tour de 01/12, que é a decisão mais nova, e perguntar se o "atrás do corretor" vale como variante.
