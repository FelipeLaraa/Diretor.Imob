# Brief: Reel "bala no tubo" → Parque das Perdizes (Matheus) · Nicole, 07/12/2026

O texto foi aprovado pelo Felipe. A voz é IA por enquanto; depois o Matheus pode gravar e o áudio é trocado.

## Entradas (todas em <job>/in/)
- `nagami.mp4`: animação 3D do NAGAMI. 1080×1920, 24 fps, 15,23 s, áudio mudo.
  Planos:
  - 0–2 s: boca do tubo
  - 2–4 s: homem mirando dentro do tubo
  - 4–6 s: vista de cima, tubo em círculo
  - 6–7 s: homem de costas
  - 7–8 s: caído
  - 8–9 s: tubo
  - 9–15,2 s: close da bala de cobre raspando
- `perdizes.mp4`: bruto do Matheus, 576×1024, 30 fps, 35,5 s.
  - 0–4,5 s: selfie (NÃO usar).
  - A partir de 5 s: tour do decorado com a voz dele ("cozinha… varanda gourmet… varanda sala… sala de estar… primeiro banheiro… primeiro quarto… quarto com suíte… planejado bem bonito").
- Kit de marca: `~/Downloads/editonny/marcas/parque-das-perdizes/kit.md`
  - Cores: navy #1a374d, verde #446434, laranja #e0703a.
  - Fontes: Oswald 700 + Barlow Condensed.

## Estrutura (~35–38 s, 1080×1920, 30 fps, crf17, −14 LUFS)
1. **Gancho 3D (0 → ~15 s).** O `nagami.mp4` com voz IA por cima.
   - Voz: edge-tts `pt-BR-AntonioNeural --rate=+25%`. Receita igual a `~/Downloads/editonny/2026-11-26-matheus-serie/work10v5/` (tts.sh / trim.py).
   - Texto, uma linha por frase:
     - "Se você atirar uma bala dentro de um tubo curvo apontando pra você,"
     - "a maioria das pessoas acha que ela faria um círculo perfeito"
     - "e te acertaria."
     - "Mas não é isso que acontece."
     - "Na verdade, a bala bateria com tudo na lateral do cano…"
     - "e ia parar direto no decorado do Parque das Perdizes."
   - Encaixe da fala nos planos:
     - "círculo perfeito" na vista de cima (4–6 s)
     - "te acertaria" na queda (6–8 s)
     - "lateral do cano" no close da bala
   - **Corte seco pro decorado na palavra "decorado".** "…do Parque das Perdizes" já toca sobre o decorado. Se a voz passar de 15,2 s, alongue o close da bala (segurar ou desacelerar, mínimo 0,75x). Não corte a fala.
   - SFX: whoosh na troca de plano, tique/impacto na queda, raspado metálico no close, whoosh forte no corte pro decorado. Um por efeito, sempre abaixo da voz.
2. **Decorado (~15 → ~33 s).** O `perdizes.mp4` a partir de 5 s, com o áudio do Matheus, enxugado pra ~18 s.
   - Mantém: cozinha, varanda gourmet, sala, quarto, suíte. Corta tempo morto.
   - Fonte 576×1024 → escala pra 1080×1920 (lanczos + unsharp leve).
   - Etiqueta do cômodo no topo (Barlow Condensed, pílula navy/verde do kit) quando ele fala o nome.
3. **CTA (~33 → ~37 s).** Último plano bonito do decorado segurado.
   - Card "COMENTA **PERDIZES**", Oswald 700, PERDIZES em laranja #e0703a, terço de cima/meio.
   - Voz IA (mesma receita): "Comenta PERDIZES que eu te mando as condições."
   - Pop no card.

## Legenda
Palavra a palavra, padrão travado do `editonny-oficio` (y≈1420, terço de baixo), no vídeo inteiro: voz IA + fala do Matheus. Rode o Whisper no áudio final pra sincronizar.

## Regras
- Sem avisos de conformidade na tela. Sem blur. Sem texto de dado que não foi falado.
- Grade de 9: card/etiqueta no topo, legenda embaixo.

## Entrega
- `<job>/final.mp4` + `contact.jpg` (1 quadro por segundo) + `handoff/3-editor.md`.
- Não publique e não copie pro Drive: quem entrega é a Nicole.
