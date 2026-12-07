J=$HOME/Downloads/editonny/2026-11-16-matheus-corretor
cat > $J/v3/transcricao-marcada.md <<'X'
# v3 — Matheus (bruto/v3.MOV) — 28.0s, pt, SDR 720x1280

- [0.00] **Já pensou em morar do lado do Vila Lobos pagando barato?**
- [3.14] Então esse vídeo aqui é pra você.
- [5.02] **Entrada de apenas R$800**, ~~tá?~~ (pausa 6.7-7.5)
- [7.56] Você vai morar **do lado do Parque Vila Lobos**.
- [9.22] **Infraestrutura top.**
- [10.95] Onde você vai ter **quadra de beach tennis**.
- [13.06] **Academia.** (pausa 13.3-13.8)
- [13.78] Tem **duas piscinas**. (pausa 15.4-15.7)
- [15.72] ~~E~~ (silêncio 15.9-16.7) o melhor de tudo.
- [17.68] Ainda tem **uma bicicleta elétrica que faz parte do condomínio**.
- [21.54] ~~Então assim,~~ **a entrada de apenas R$800.** (repete a entrada de 5.02)
- [24.26] **Condomínio completo.**
- [25.38] E **uma das melhores localizações de São Paulo.**
X
cat > $J/v4/transcricao-marcada.md <<'X'
# v4 — Matheus (bruto/v4.MOV) — 28.2s, pt, SDR 720x1280

- [0.00] **Quer morar na Barra Funda pagando barato?**
- [1.88] Então esse vídeo é pra você ~~e fica até o final~~ (CTA de retenção, manter se quiser)
- [4.79] **Entrada de apenas 500 reais.**
- [6.77] Onde você vai comprar um apartamento **100% financiado**.
- [9.66] E **parcelas iniciais com a Caixa Econômica Federal de apenas 300 reais**, ~~é isso mesmo, tá?~~
- [15.05] O empreendimento ~~ele~~ conta com **dois quartos**, ~~tá?~~
- [17.44] São **cinco cômodos**. (pausa 18.4-18.9)
- [18.92] E o melhor de tudo, tem **vaga de garagem, academia e piscina** também, ~~tá?~~
- [23.23] Em **uma das melhores regiões de São Paulo.**
- [25.40] **Então não perca tempo e bora tirar esse sonho do aluguel.**
- [28.08] ~~Vamos lá.~~ (cola no fim do arquivo, possível lixo/alucinação)
X
cat > $J/handoff/1-transcritor-v3v4.md <<'X'
# Handoff 1 — transcritor (v3 e v4)

- **Job:** 2026-11-16-matheus-corretor
- **Modo:** corretor
- **Etapas concluídas:** 1
- **Data:** 2026-11-16

## Entregáveis
- ~/Downloads/editonny/2026-11-16-matheus-corretor/v3/transcricao-marcada.md
- ~/Downloads/editonny/2026-11-16-matheus-corretor/v3/words.json (lista de palavras com start/end/prob)
- ~/Downloads/editonny/2026-11-16-matheus-corretor/v4/transcricao-marcada.md
- ~/Downloads/editonny/2026-11-16-matheus-corretor/v4/words.json
- v3|v4/transcripts/audio.json (saída completa do Whisper), v3|v4/audio.wav

## Decisões tomadas
- Sem conversão HDR: ambos HEVC bt709, SDR 720x1280.
- Whisper large-v3-turbo, --language auto (detectou pt), um vídeo por vez.

## Pendências / riscos
- v4 "Vamos lá." em 28.08 provável lixo no fim. v4 "Quer" 0.00 prob 0.25 (início cortado?).
- v3 e v4: números (R$800 / 500 / 300) vêm do Whisper; confirmar com o corretor. v3 diz "Parque Vila Lobos"; v4 "Barra Funda" (conferir).
- Nomes não corrigidos além do óbvio (nenhum erro de nome evidente).

## Próximo agente
- Nicole — etapa 2 (direção).
X
