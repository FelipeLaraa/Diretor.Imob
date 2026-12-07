#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
E="$HOME/.local/share/editonny/engine"
for h in pack_transcripts waveform_cut assemble_cut render_cut verify_cut align_words voice_levels grade quality_gate; do
  echo "########## $h ##########"
  uv run --directory "$E" python "helpers/$h.py" --help 2>&1 | head -45
  echo ""
done
echo "########## build.py (projeto) ##########"
python3 "$HOME/Downloads/editonny/2026-11-04-my-video/project/v001/project/build.py" --help 2>&1 | head -40
