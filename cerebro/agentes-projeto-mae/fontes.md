# Fontes de estudo

Onde moram os materiais que a gente estuda pra construir os agentes. Arquivo
versionado no git — some do scratchpad da sessão, mas o endereço fica aqui e
qualquer sessão futura reabre a mesma versão.

> Princípio: a fonte é descartável depois que vira regra. O objetivo é
> destilar regra testável pro agente, não arquivar o original. Isto aqui é só
> o mapa enquanto a destilação não aconteceu.

## agency-agents (msitarzewski)

- **Repo:** https://github.com/msitarzewski/agency-agents
- **Commit fixado:** `4e3ac3ca6604c75113f52c695dbddcc7af928b46`
- **Licença:** do repo original — manter atribuição, não é conteúdo nosso.

**Como reabrir em qualquer sessão** (raw da versão fixada):

```
https://raw.githubusercontent.com/msitarzewski/agency-agents/4e3ac3ca6604c75113f52c695dbddcc7af928b46/<caminho>
```

Exemplo: `design/design-persona-walkthrough.md`.

### Fila de leitura completa (rende regra)

| Ordem | Caminho | Sentido | Status |
|-------|---------|---------|--------|
| 1 | `engineering/engineering-knowledge-graph-engineer.md` | meta/memória | opcional |
| 1 | `marketing/marketing-china-market-localization-strategist.md` | viral + atualizada | ✅ lido, regras 32–33 |
| 2 | `design/design-persona-walkthrough.md` | inteligente | ✅ lido → skill `walkthrough-persona` (julgamento já estava nas regras 7–11) |
| 3 | `design/design-ui-finish-gate-reviewer.md` | crítica | ✅ lido → skill `revisao-ui` + regra 34 (julgamento já nas regras 1–6) |

### Consulta sob demanda (não rende regra, é referência)

| Caminho | Pra quê |
|---------|---------|
| `marketing/marketing-short-video-editing-coach.md` | ✅ lido inteiro → julgamento destilado na skill `direcao-video`; o ofício (software, LUT, export) é do plugin editonny |
| `marketing/marketing-x-twitter-intelligence-analyst.md` | método de radar (sobrepõe o China) |

## editonny (soumatheusgomes) — INSTALAR, não destilar

A mão de vídeo da Nicole. É um **plugin do Claude Code** pronto; a gente não
reconstrói nem destila, instala.

- **Repo:** https://github.com/soumatheusgomes/editonny
- **Plugin:** `.claude-plugin/` · `editonny` v1.1.0 · MIT · Matheus Gomes
- **Faz:** edição de vídeo local por conversa — corte, legenda (Whisper, SRT/VTT),
  áudio (−14 LUFS, ruído, música, SFX), reenquadre, rastreio de rosto, 145 cenas.
- **Roda:** local, na máquina do Felipe (**Windows**), não neste container
  cloud. Footage não sai do computador. ⚠️ O editonny é validado em macOS Apple
  Silicon; Windows é **não-verificado pelo autor** (links de diretório podem
  pedir Developer Mode). Caminho mais limpo: **WSL2**. Vetar o setup no Windows
  antes de confiar; se travar, a direção (`direcao-video`) vale pra editar em
  qualquer editor (ex.: CapCut, que roda no Windows).
- **Divisão:** editonny = ofício (as mãos). A skill **`direcao-video`** (nossa) =
  julgamento (a diretora que decide gancho/ritmo/legenda e preenche o card dele).
- **Ética alinhada:** card de confirmação antes de todo job, sem enhancement
  silencioso, amostra antes do final, não fabrica número/depoimento — bate com
  as regras 30–31 da Nicole. SKILL.md lido inteiro em 2026-10-19.

**Vet Windows (2026-10-20, por leitura de `pyproject.toml`, `uv.lock`,
`references/setup.md`, `transcribe.py`):** multiplataforma por design — deps
gated (`mlx-whisper` só em darwin+arm64; `faster-whisper` no resto), o `uv.lock`
já traz wheel `win_amd64` do ctranslate2, e `transcribe.py` escolhe Faster
Whisper fora do Apple Silicon. OCR de legenda cai pro Tesseract (Apple Vision é
mac-only). **Validado só em macOS pelo autor**, não no Windows. **Veredito: GO,
via WSL2** — evita a fricção de symlink (o instalador linka o engine; no Windows
nativo pede Developer Mode/admin) e de PATH do FFmpeg/Tesseract. Pré-req (WSL2):
Python 3.10–3.13 + uv, FFmpeg/ffprobe, Node 22.13+/24+, Tesseract + idioma `eng`.
Downloads de 1ª vez: modelo Faster Whisper + navegador do HyperFrames (~GB). Sem
API key; footage não sai do PC. Perda vs Mac: sem MLX/GPU Apple (Faster Whisper
na CPU, mais lento em vídeo longo; ok pra curto).

## Lidos até "Critical Rules" (varredura inicial)

Engineering (6): video-streaming, voice-ai-integration, universal-document-compiler,
mobile-app-builder, knowledge-graph-engineer, frontend-developer.
→ **Fora do escopo da Nicole (design/marketing/vídeo) — não viram skill.** Legenda
(voice-ai) já é coberta pelo editonny. knowledge-graph fica só como referência
meta, se um dia a gente estruturar a memória dela.
Design (10): brand-guardian, image-prompt-engineer, inclusive-visuals-specialist,
persona-walkthrough, ui-designer, ui-finish-gate-reviewer, ux-architect,
ux-researcher, visual-storyteller, whimsy-injector.
Marketing (37): pasta inteira.
