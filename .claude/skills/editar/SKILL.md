---
name: editar
description: Comando único pra editar um vídeo no estúdio (/editar). Dispara o trilho inteiro do orquestrador na ordem certa — transcritor + diretor-de-arte em paralelo, direção, corte, criativo, editor — conferindo em arquivo que cada subagente rodou. Usar SEMPRE que o Felipe pedir "edita esse vídeo", "roda o vídeo do corretor", "vídeo novo" ou chamar /editar. Argumentos: empreendimento, caminho do bruto, modo (premium | corretor).
---

# /editar — o trilho no automático

Este comando existe pra o Felipe não depender de a Nicole lembrar de chamar ninguém.
**Regra dura:** a Nicole não transcreve, não extrai kit, não renderiza e não monta. Se a etapa é de
um subagente, ela chama o subagente (ferramenta Agent). Sem a ferramenta Agent disponível: parar e avisar o Felipe.

Carregar antes de começar: `editonny-orquestrador` (quem faz o quê, portões), `editonny-comando` (fallback, eval, task ledger) e `editonny-oficio` (ofício).

## 0. Entrada

Veio de briefing do Muse (`cerebro/briefings/`)? Empreendimento, bruto e modo saem do briefing; seguir também a seção 6 do `editonny-orquestrador` (status do briefing a cada volta).


Precisa de 3 coisas: **empreendimento**, **vídeo bruto** (caminho) e **modo** (premium ou corretor = formato D
de `modelos/modelo-video-corretor.md`). Faltou alguma: perguntar tudo de uma vez, uma única vez.
Job = `AAAA-MM-DD-<empreendimento>-<modo>` em `~/Downloads/editonny/<job>/`.

**Bruto pelo Drive (padrão a partir da v1 do trilho Drive, ver `.claude/tools/DRIVE.md`):** se o Felipe
não deu caminho, rodar `python3 .claude/tools/drive.py listar --emp <emp>`; 1 bruto novo → `drive.py puxar <job> --emp <emp>`
(prova: `<job>/drive.json`). Mais de 1 → perguntar qual, junto com o resto. Caminho local dado → segue como antes.

## 1. Ficha do job (primeira resposta, sempre)

Antes de qualquer trabalho, conferir e mostrar:

| Item | Onde olhar | Estado |
|---|---|---|
| Kit de marca | `~/Downloads/editonny/marcas/<emp>/kit.md` | existe / falta → chamar diretor-de-arte |
| Roteiro da Ian | `~/Downloads/editonny/marcas/<emp>/roteiros/` | existe → copiar pra `<job>/roteiro.md` / falta → avisar e seguir |
| Bruto | caminho dado | existe / não achei → parar |
| Subagentes que vão rodar | — | lista, na ordem |

## 2. Sequência (não pular, não trocar a ordem)

1. **Em paralelo, na mesma mensagem:** `transcritor` (sempre) + `diretor-de-arte` (só se faltar kit).
   Briefing: job, caminho do bruto, modo, empreendimento, caminho do roteiro se houver.
2. **Conferir prova:** `<job>/transcricao-marcada.md`, `<job>/handoff/1-transcritor.md` e `marcas/<emp>/kit.md` existem.
3. **Direção (Nicole):** `direcao-video` + `repertorio-conversao`, lendo a transcrição e o roteiro. Grava `<job>/direcao.md`. **G1: Felipe aprova.**
4. **Corte (Nicole via editonny).**
5. **`criativo` + `otimizador` em paralelo (mesma mensagem):** criativo = ganchos + fala→efeito; otimizador = capa + título + mapa do gancho/retenção. Prova: `<job>/criativo.md` e `<job>/otimizador.md`.
6. **Tabela fala → efeito + capa/título + mockup (Nicole).** Nicole escolhe 1 título e 1 capa do otimizador. Grava `<job>/cards-aprovados.json` e `<job>/handoff/2-mockuper-cortador.md`. **G2: Felipe aprova.**
7. **`editor`:** briefing = job + handoff 2 (monta a capa escolhida). Prova: `<job>/handoff/3-editor.md`, contact sheet e o arquivo final.
8. **G3 (Nicole):** conferir a contact sheet contra o quality gate. PASS ou HOLD.
9. **`revisor` (porta de eval):** briefing = arquivos finais + persona + oferta. Prova: `<job>/handoff/4-revisor.md`. Qualquer item **[bloqueia]** → HOLD, volta pro degrau certo (ver `editonny-comando`), não entrega.
10. **Entrega:** 1 arquivo + ficha final. Subir pro Drive: `drive.py entregar <job> <final.mp4> [capa.png] --emp <emp>`
    (pasta `<EMP> - ENTREGA <data>`, nunca sobrescreve) e pôr o link na ficha. Drive não é publicar: **G4: só o Felipe publica ou envia.**

## 2b. Painel (obrigatório a cada troca de etapa)

O Felipe acompanha tudo em `painel.html` (raiz da pasta). **Toda vez que o vídeo muda de etapa ou para num portão**, rodar:
```
wsl -d Ubuntu -- bash -lc 'python3 /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/tools/painel.py set <job> --etapa N --emp "<empreendimento>" --modo <modo>'
```
- Parou esperando o Felipe: acrescentar `--espera G1` (direção), `--espera G2` (efeitos/mockup). Aprovou: rodar de novo sem `--espera`.
- Etapas: 1 transcrição · 2 direção · 3 corte · 4 efeitos e mockup · 5 recorte · 6 render base · 7 montagem · 8 conferir frames · 9 entrega.
- Entregou: `painel.py done <job> --final "<caminho do arquivo>"`.
- `--nota "texto"` pra avisar algo (ex.: HOLD e o motivo).
O subagente `editor` roda as etapas 5 a 9 de uma vez: a Nicole marca `--etapa 5` antes de chamar e `--etapa 8` quando ele devolve.
Painel desatualizado é defeito: o Felipe decide olhando pra ele.

## 3. Prova que rodou

Depois de cada chamada, a Nicole confere que o arquivo de prova existe (`ls`). Não existe: descer a
**cadeia de fallback** (`editonny-comando` regra 2) — chamar de novo **1 vez** com escopo reduzido →
saída degradada por regra → HOLD pro Felipe com o erro. Registrar no handoff em que degrau parou.
Nunca seguir "de memória" nem refazer o trabalho do subagente na mão.

## 4. Ficha final (junto com a entrega)

| Etapa | Quem rodou | Prova (arquivo) | Tempo |
|---|---|---|---|
| Kit | diretor-de-arte / já existia | `marcas/<emp>/kit.md` | |
| Transcrição | transcritor | `transcricao-marcada.md` | |
| Direção | Nicole — G1 por Felipe | `direcao.md` | |
| Efeitos + capa | criativo + otimizador + Nicole — G2 por Felipe | `criativo.md`, `otimizador.md`, `cards-aprovados.json` | |
| Edição | editor — G3 por Nicole | `handoff/3-editor.md` | |
| Eval | revisor — PASS/HOLD | `handoff/4-revisor.md` | |
| Drive | Nicole | `drive.json` (bruto puxado + links da entrega) | |

Linha sem prova = etapa que não rodou; dizer isso em vez de esconder.

## 5. Depois da entrega

- Armadilha nova → `editonny-oficio/armadilhas.md`.
- Decisão nova fechada com o Felipe → 1 linha no quadro `TUDO DE IA/CLAUDE.md`.
