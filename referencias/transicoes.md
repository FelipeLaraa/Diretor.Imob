# Biblioteca de transições (estudo Eyecandy, 2026-11-11)

Estudado quadro a quadro: 9 clipes (3 por categoria) de eyecannndy.com/technique. É só estudo do mecanismo; **nenhum trecho dos clipes entra em vídeo nosso**.
Folhas de contato analisadas: crash 1–3, match 1–3, speed 1–3 (clipes a 20–25 fps).

## 1. Crash cut (crash zoom que corta)
**O que observei**
- Plano parado por ~1s.
- Zoom violento em um **objeto-alvo**: escala ~1→4× em **4 a 5 frames (0,2s)**, com blur de movimento.
- **Corte no pico do zoom.**
- O plano novo começa colado num objeto e **continua o movimento**, recuando e revelando o lugar.
- O objeto é a ponte entre os dois planos: o olho segue o objeto e não percebe o corte.
- Variante "punch-in" (clipe musical): corte seco com salto de escala de 1,0 para 1,3 no tempo da batida, 1–2 frames de tremida. Usado de 2 a 3 vezes seguidas.

**Receita nossa (ffmpeg)**
- Saída: `zoompan` ou `scale` com expressão ease-in de 1→3× em 6 frames (30 fps), mais blur de rastro com `tmix=frames=3`.
- Entrada do plano B: começa em 2,5× e desacelera até 1× em 8–10 frames (ease-out).
- Som: whoosh começando 3 frames antes do corte.
- Punch-in: no corte da frase-chave, `scale=1.15` + `crop` por 1 frame com deslocamento de ±8px.

**Onde usar:** gancho → primeira cena, por exemplo zoom na janela do rosto e corte pro decorado. Erro 1 → Erro 2 → Erro 3 com punch-in em cada "erro número...". No máximo 3 por vídeo.

## 2. Match cut (forma ou textura que continua)
**O que observei**
- **Forma no mesmo lugar da tela:** rosto → emoji → bola de tênis (sempre um círculo, mesma posição e tamanho). Corte quando a forma está idêntica; o plano B mantém o círculo onde estava.
- **Textura e cor:** a árvore toma o quadro inteiro (verde) e o corte vai pra outro verde, folhagem de perto. Funciona como uma cortina natural.
- O corte acontece **com a forma parada no centro do olhar**, nunca na borda.

**Receita nossa**
- **Esfera → janela redonda / luminária / roda do metrô:** alinhar centro e diâmetro (overlay na mesma coordenada), crossfade de 2–3 frames.
- **Moldura do Story → rosto em tela cheia:** o retângulo arredondado do Story cresce até ocupar a tela (escala + rotação −4°→0° em 10 frames). É match de forma, e é a assinatura do formato D.
- **Cortina:** parede, porta ou o corpo do corretor passando perto da câmera cobre o quadro, corta, e o plano B começa coberto. Vira instrução de gravação (etapa 2: "passe bem perto do celular ao entrar").

**Onde usar:** Story → CTA (rosto), fachada → portaria, mapa → metrô.

## 3. Speed ramp (velocidade variável sem cortar)
**O que observei**
- **Rampa dentro do mesmo plano**, sem corte (diferença entre frames baixa): normal → rápido → normal.
- Na versão dramática, a câmera lenta vem com **rastro de movimento** (eco dos frames anteriores) e termina num estouro de blur, que serve de saída para o próximo plano.
- O momento lento cai no **detalhe que importa**.

**Receita nossa**
- `setpts` por trechos: 1× → 3× (corredor, caminho, portaria) → 0,5× (varanda, vista, detalhe) e `minterpolate` ou `tmix` pra suavizar o lento.
- Limite: câmera lenta boa precisa de gravação em **60 fps**. Pedir no kit de gravação (etapa 2).
- Rastro: `tmix=frames=4:weights='1 0.6 0.35 0.2'` no trecho lento (usar pouco, pode ficar com cara de clipe).

**Onde usar:** tour do decorado e chegada no prédio. Acelera o que é caminho, desacelera o que é desejo (varanda, vista).

## Regras que saem disso
1. **Transição precisa de ponte:** objeto, forma ou movimento que continua. Sem ponte, é só efeito.
2. **Rápido de verdade:** 4–6 frames. Mais que 10 frames vira "transição de PowerPoint".
3. **Som junto:** whoosh no crash, nada (ou um tique) no match.
4. **Máximo 3 transições de impacto por Reel.** O resto é corte seco.
5. O que depende de câmera (cortina, 60 fps, passar perto da lente) vira pedido no kit de gravação. Sugerir ao Felipe; a Hanna só executa com o ok dele.

## Status (26/11)
- **Aprovado pelo Felipe:** só o match Story → rosto (formato D, entrada do CTA).
- **Testado e não aprovado:** punch-in nos erros, crash zoom. Não usar sem novo ok.
