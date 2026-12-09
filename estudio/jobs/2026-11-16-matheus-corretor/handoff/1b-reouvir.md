# 1b reouvir (Whisper large-v3-turbo, beam 10, clipe com 0,5s de folga)
- v1 9.0-11.8 (clip 8.5+3.8s): Iniciado.(0.71) Matheus,(0.88) eu(1.00) tenho(1.00) uma(1.00) renda(0.97) de(1.00) R(0.72) $(1.00) 4(0.56) ,708(0.68) mil.(0.90)
- v1 13.7-17.3 (clip 13.2+4.6s): Sim,(0.52) parcelinhas(1.00) iniciais(1.00) de(1.00) apenas(1.00) R(0.69) $350(0.91) ,00,(0.65) tá?(0.96) Com(0.96) a(1.00) caixa(0.92) de(0.98) vanação.(0.26)
- v2 0.4-4.5 (clip 0.0+5.1s): Mateus,(0.63) eu(1.00) ganho(1.00) R(0.74) $4(0.92) .700(1.00) ,00,(0.72) eu(1.00) consigo(1.00) comprar(1.00) um(0.92) apartamento(1.00) sem(0.86) do(0.64) CLT?(1.00)
- v2 9.2-12.9 (clip 8.7+4.7s): coragem.(0.71) Então,(1.00) R(0.83) $15(0.66) ,00(0.91) de(1.00) entrada(1.00) você(0.80) consegue(1.00) tirar(1.00) o(1.00) seu(1.00) apartamento,(1.00) beleza?(1.00)
- v4 0.0-1.9 (clip 0.0+2.9s): É(0.58) morar(0.96) na(1.00) Barra(0.76) Funda(0.95) pagando(0.93) barato,(1.00) então(1.00) esse(1.00) vídeo(1.00) é(1.00) pra...(0.89)

## Frase exata por trecho (Whisper isolado, beam 10)
1. v1 9,0-11,8: "Matheus, eu tenho uma renda de R$4,708 mil." NAO confirma 4.700: com beam alto ouve de novo "4,708" (prob 0,56-0,68). So ouvido humano decide.
2. v1 13,7-17,3: "parcelinhas iniciais de apenas R$350,00, tá?" CONFIRMADO 350 (prob 0,91).
3. v2 0,4-4,5: "Matheus, eu ganho R$4.700, eu consigo comprar um apartamento sem do CLT?" R$4.700 confirmado (prob 1,0). Ele fala "sem do CLT" (o "ser" é engolido; "do" prob 0,64). Legenda: "sem ser do CLT" é a leitura natural.
4. v2 9,2-12,9: "então, R$15,00 de entrada você consegue tirar o seu apartamento, beleza?" Ouve "quinze" de novo (prob 0,66). NAO confirma 500: a voz não bate com o que o dono diz. Card/legenda seguem o dono; áudio fica ambíguo.
5. v4 0,0-1,9: "É morar na Barra Funda pagando barato, então esse vídeo é pra..." Abre com "É" (prob 0,58) no instante 0,0 (sem folga antes). Indício de que "Quer" está cortado/engolido no começo do arquivo; "Quer morar" não está inteiro. Conferir ouvindo os primeiros 0,3s.
