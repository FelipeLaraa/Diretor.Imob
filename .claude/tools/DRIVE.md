# Trilho pelo Drive — v1 (proposta, 08/12/2026)

Objetivo: o bruto entra e o final sai pela pasta **IA DE EDIÇÃO** do Google Drive, não pelo
`Downloads` do PC. Assim o trilho roda igual no PC (WSL) e numa sessão na nuvem.

## Fluxo

```
Felipe/corretor solta o bruto            Nicole (/editar)                      Felipe
IA DE EDIÇÃO/<EMP>/  ou <EMP>/BRUTOS/ ─► drive.py listar ─► drive.py puxar ─► trilho editonny (etapas 1–9)
                                                                                   │
IA DE EDIÇÃO/<EMP> - ENTREGA <data>/ ◄─────────── drive.py entregar ◄─ revisor PASS
                                                    (link vai na ficha final; G4 continua do Felipe)
```

| Passo | Comando | Prova |
|---|---|---|
| Ver o que chegou | `drive.py listar [--emp X]` | lista emp, arquivo, MB, id |
| Puxar pro job | `drive.py puxar <job> --emp X [--arquivo N]` | `<job>/bruto/<N>` + `<job>/drive.json` (md5 conferido) |
| Entregar | `drive.py entregar <job> final.mp4 capa.png --emp X` | arquivo na pasta de entrega + links em `<job>/drive.json` |
| Conferir acesso | `drive.py doctor` | "token válido, raiz IA DE EDIÇÃO" |

Regras embutidas no código (testadas em `tests/test_drive.py`):
- Nome de pasta casa sem acento/caixa/espaço (`ATMOSFERA JAGUARÉ ` = `atmosfera jaguare`).
- Puxa só vídeo; nunca puxa o mesmo bruto 2x (`_drive/puxados.json`); md5 errado = apaga e falha.
- Entrega **nunca sobrescreve**: mesmo arquivo = pula; arquivo mudou = sobe como `final-HHMM.mp4`.
- Não apaga nada no Drive. Não compartilha nada. Subir no Drive **não é publicar** (G4 segue com o Felipe).

## Suposições (v1 — conferir com o Felipe)

1. **Layout:** bruto solto em `IA DE EDIÇÃO/<EMP>/` (ou `<EMP>/BRUTOS/`); entrega em
   `IA DE EDIÇÃO/<EMP> - ENTREGA <AAAA-MM-DD>/` — copiado do padrão `FLOYD - ENTREGA 2026-11-12`.
   Hoje o Drive mistura (MATHEUS tem subpastas por série). Subpasta de trabalho não é varrida.
2. **Acesso:** OAuth da conta do Felipe, escopo `drive` inteiro (o `drive.file` não enxerga brutos
   que ele mesmo subiu). Service account foi descartada: não tem cota pra gravar no Meu Drive.
3. **Credencial:** precisa de um "OAuth client" (app para computador) no Google Cloud do Felipe,
   criado 1x. `drive.py login` gera `~/.config/diretor-imob/drive-oauth.json` (fora do git).
   Na nuvem, o mesmo JSON vira a variável secreta `DRIVE_OAUTH_JSON` do ambiente.
4. **Sem rclone:** só Python padrão — o download do rclone é bloqueado na nuvem e o WSL já tem Python.
5. **Escopo da v1 = transporte.** Transcrição (Whisper) e render ainda rodam no editonny do PC.
   Rodar o motor inteiro na nuvem é a próxima etapa (precisa empacotar o editonny + GPU/CPU).

## Setup (Nicole conduz, Felipe só clica)

1. Google Cloud Console → projeto novo → ativar **Google Drive API** → tela de consentimento
   (uso interno/teste, adicionar o próprio e-mail) → Credenciais → **ID do cliente OAuth → App para computador**.
2. No WSL: `python3 .claude/tools/drive.py login --client-id ... --client-secret ...` → abre o link,
   Felipe autoriza → `drive.py doctor`.
3. Nuvem: colar o conteúdo do `drive-oauth.json` como segredo `DRIVE_OAUTH_JSON` no ambiente.
