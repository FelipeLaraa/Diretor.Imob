#!/usr/bin/env bash
# setup-nuvem.sh — prepara uma máquina Linux (sessão na nuvem do Claude) pra Nicole rodar a esteira inteira:
# motor editonny (mesma versão do PC), ffmpeg, OCR, Node + HyperFrames, Whisper large-v3-turbo, edge-tts,
# fontes, kits de marca e SFX. Idempotente: rodar de novo só confere e completa o que falta.
#
# Uso (na raiz do repo):   bash .claude/tools/setup-nuvem.sh
# Só conferir, sem instalar: bash .claude/tools/setup-nuvem.sh --conferir
#
# Não apaga nada do usuário, não mexe em mídia, não publica nada.
set -u
CONFERIR=0; [ "${1:-}" = "--conferir" ] && CONFERIR=1
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
EDY_REPO="https://github.com/soumatheusgomes/editonny"
EDY_COMMIT="49714f2fba6eafb76b903376e1fe9f50b685506a"   # main de 21/10/2026 = versão 1.1.0 (a mesma do PC)
EDY="$HOME/.local/share/editonny"
JOBS="$HOME/Downloads/editonny"
FALTOU=()
ok()    { printf '  \033[32mOK\033[0m    %s\n' "$*"; }
falta() { printf '  \033[31mFALTA\033[0m %s\n' "$*"; FALTOU+=("$*"); }
passo() { printf '\n== %s\n' "$*"; }
tem()   { command -v "$1" >/dev/null 2>&1; }
SUDO=""; [ "$(id -u)" != 0 ] && tem sudo && SUDO="sudo"
export PATH="$HOME/.local/bin:$HOME/.local/node/bin:$PATH"

passo "1. Ferramentas do sistema (ffmpeg, OCR, git, fontes)"
if ! tem ffmpeg || ! tem tesseract || ! tem fc-cache || ! tem git || ! tem curl || ! tem xz; then
  if [ $CONFERIR = 0 ] && tem apt-get; then
    $SUDO apt-get update -qq && $SUDO env DEBIAN_FRONTEND=noninteractive apt-get install -y -qq \
      ffmpeg tesseract-ocr tesseract-ocr-por tesseract-ocr-eng fontconfig git curl xz-utils python3-pip >/dev/null
  fi
fi
for b in ffmpeg ffprobe tesseract fc-cache git curl; do tem $b && ok "$b" || falta "$b (apt-get install)"; done
tem ffmpeg && ffmpeg -hide_banner -filters 2>/dev/null | grep -q " ebur128 " && ok "ffmpeg com ebur128/loudnorm" || falta "ffmpeg sem ebur128"
tem ffmpeg && ffmpeg -hide_banner -filters 2>/dev/null | grep -q " ass " && ok "ffmpeg com legenda ASS (libass)" || falta "ffmpeg sem libass"

passo "2. Python 3.10–3.13 via uv"
if ! tem uv && [ $CONFERIR = 0 ]; then
  # binário oficial do GitHub (astral-sh/uv), com checagem de sha256; não depende de pip
  arch=$(uname -m); ut="uv-$arch-unknown-linux-gnu.tar.gz"; base="https://github.com/astral-sh/uv/releases/latest/download"
  tmp=$(mktemp -d)
  if curl -fsSL "$base/$ut" -o "$tmp/$ut" && curl -fsSL "$base/$ut.sha256" -o "$tmp/sum" \
     && [ "$(sha256sum "$tmp/$ut" | cut -d' ' -f1)" = "$(cut -d' ' -f1 "$tmp/sum")" ]; then
    mkdir -p "$HOME/.local/bin" && tar -xzf "$tmp/$ut" -C "$tmp" && cp "$tmp"/uv-*/uv "$tmp"/uv-*/uvx "$HOME/.local/bin/"
  fi
  rm -rf "$tmp"
fi
tem uv && ok "uv $(uv --version | cut -d' ' -f2)" || falta "uv (github.com/astral-sh/uv bloqueado?)"

passo "3. Node 22.13+ (HyperFrames)"
nodev() { node -v 2>/dev/null | sed 's/^v//'; }
node_ok() { v=$(nodev); [ -n "$v" ] && [ "$(printf '%s\n22.13.0\n' "$v" | sort -V | head -1)" = "22.13.0" ]; }
if ! node_ok && [ $CONFERIR = 0 ]; then
  arch=$(uname -m); case $arch in x86_64) na=x64;; aarch64) na=arm64;; *) na=$arch;; esac
  base="https://nodejs.org/dist/latest-v22.x"
  tgz=$(curl -fsSL "$base/SHASUMS256.txt" | grep -oE "node-v[0-9.]+-linux-$na\.tar\.xz" | head -1)
  if [ -n "$tgz" ]; then
    tmp=$(mktemp -d); curl -fsSL "$base/$tgz" -o "$tmp/$tgz" && curl -fsSL "$base/SHASUMS256.txt" | grep " $tgz\$" | (cd "$tmp" && sha256sum -c --quiet -) \
      && rm -rf "$HOME/.local/node" && mkdir -p "$HOME/.local/node" && tar -xJf "$tmp/$tgz" -C "$HOME/.local/node" --strip-components=1
    rm -rf "$tmp"
  fi
fi
node_ok && ok "node $(nodev) + npx" || falta "Node 22.13+ (nodejs.org bloqueado?)"

passo "4. Motor editonny 1.1.0 (público, MIT — github.com/soumatheusgomes/editonny)"
SRC="$HOME/.cache/editonny-src"
if [ ! -f "$EDY/scripts/editonny.py" ] && [ $CONFERIR = 0 ]; then
  if [ ! -d "$SRC/.git" ]; then git clone -q --filter=blob:none "$EDY_REPO" "$SRC"; fi
  git -C "$SRC" fetch -q origin "$EDY_COMMIT" 2>/dev/null; git -C "$SRC" checkout -q "$EDY_COMMIT"
  ( cd "$SRC" && python3 install.py --target claude )
fi
if [ -f "$EDY/scripts/editonny.py" ]; then ok "editonny $(cat "$EDY/VERSION" 2>/dev/null) em $EDY"; else falta "editonny (git clone $EDY_REPO bloqueado?)"; fi
if [ -d "$EDY/engine" ] && [ ! -d "$EDY/engine/.venv" ] && [ $CONFERIR = 0 ]; then uv sync --locked --directory "$EDY/engine" -q; fi
[ -x "$EDY/engine/.venv/bin/python" ] && ok "ambiente Python do motor (engine/.venv)" || falta "engine/.venv (uv sync --locked --directory $EDY/engine)"
PY="$EDY/engine/.venv/bin/python"

passo "5. HyperFrames (cenas V2) + navegador"
PIN=$(grep -oE 'hyperframes@[0-9.]+' "$EDY/engine/project-template/package.json" 2>/dev/null | head -1)
if [ -n "$PIN" ] && node_ok; then
  [ $CONFERIR = 0 ] && npx --yes "$PIN" browser ensure >/dev/null 2>&1
  npx --yes "$PIN" doctor --json >/dev/null 2>&1 && ok "$PIN" || falta "$PIN (npx $PIN browser ensure)"
else falta "HyperFrames (precisa do motor e do Node)"; fi

passo "6. Whisper large-v3-turbo (legenda palavra a palavra)"
if [ -x "$PY" ]; then
  if [ $CONFERIR = 0 ]; then "$PY" -c 'from faster_whisper import WhisperModel; WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")' >/dev/null 2>&1; fi
  HF_HUB_OFFLINE=1 "$PY" -c 'from faster_whisper import WhisperModel; WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")' >/dev/null 2>&1 \
    && ok "modelo large-v3-turbo em cache" || falta "modelo Whisper (huggingface.co bloqueado?)"
else falta "Whisper (precisa do motor)"; fi

passo "7. Voz IA (edge-tts Antonio +25%)"
if ! tem edge-tts && [ $CONFERIR = 0 ] && tem uv; then uv tool install -q edge-tts >/dev/null 2>&1; fi
if tem edge-tts; then
  t=$(mktemp --suffix=.mp3)
  timeout 30 edge-tts --voice pt-BR-AntonioNeural --rate=+25% --text "Teste." --write-media "$t" >/dev/null 2>&1 && [ -s "$t" ] \
    && ok "edge-tts gerou voz (serviço da Microsoft alcançável)" || falta "edge-tts instalado mas sem acesso ao serviço de voz (rede da nuvem?)"
  rm -f "$t"
else falta "edge-tts (uv tool install edge-tts)"; fi

passo "8. Fontes do padrão (Anton, Oswald, Barlow Condensed)"
mkdir -p "$HOME/.fonts"; cp -n "$REPO"/assets/fonts/*.ttf "$HOME/.fonts/" 2>/dev/null; tem fc-cache && fc-cache -f >/dev/null 2>&1
for f in Anton Oswald "Barlow Condensed"; do fc-list 2>/dev/null | grep -qi "$f" && ok "$f" || falta "fonte $f"; done

passo "9. Pastas de trabalho, kits de marca e SFX"
mkdir -p "$JOBS"
[ -e "$JOBS/marcas" ] || ln -s "$REPO/marcas" "$JOBS/marcas"
ok "jobs em $JOBS · kits: $JOBS/marcas -> $(readlink -f "$JOBS/marcas")"
mkdir -p "$JOBS/sfx"
for s in fast-whoosh tick pop coin cash dull-thud notification-ding; do
  [ -e "$JOBS/sfx/$s.wav" ] && continue
  f=$(find "$EDY/engine/assets/sfx" "$EDY/visuals/library/effects" -name "$s.wav" 2>/dev/null | head -1)
  [ -n "$f" ] && ln -s "$f" "$JOBS/sfx/$s.wav"
done
n=$(ls "$JOBS/sfx" 2>/dev/null | wc -l); [ "$n" -ge 7 ] && ok "7 SFX do padrão em $JOBS/sfx" || falta "SFX ($n de 7; precisa do motor)"
# compatibilidade com os scripts dos jobs feitos no PC
mkdir -p "$JOBS/2026-11-16-matheus-corretor/assets"; [ -e "$JOBS/2026-11-16-matheus-corretor/assets/sfx" ] || ln -s "$JOBS/sfx" "$JOBS/2026-11-16-matheus-corretor/assets/sfx"
[ -f "$EDY/visuals/library/music/calm/calm-windows-down.mp3" ] && ok "trilha Windows Down (CC0)" || falta "trilha Windows Down (biblioteca do motor)"

passo "10. Drive (bruto entra e final sai pela pasta IA DE EDIÇÃO)"
if python3 "$REPO/.claude/tools/drive.py" doctor >/dev/null 2>&1; then ok "drive.py com token válido"
else falta "Drive sem credencial: segredo DRIVE_OAUTH_JSON no ambiente (passo a passo em .claude/tools/DRIVE.md)"; fi

passo "11. Diagnóstico do motor"
[ -f "$EDY/scripts/editonny.py" ] && python3 "$EDY/scripts/editonny.py" doctor 2>&1 | tail -15

echo
if [ ${#FALTOU[@]} -eq 0 ]; then echo "PRONTO: a esteira da Nicole está completa nesta máquina."; exit 0
else echo "INCOMPLETO (${#FALTOU[@]}):"; printf '  - %s\n' "${FALTOU[@]}"; exit 1; fi
