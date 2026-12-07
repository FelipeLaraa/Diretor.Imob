#!/bin/bash
E="$HOME/.local/share/editonny/engine"
echo "########## animation-catalog.md ##########"
cat "$E/references/animation-catalog.md" 2>/dev/null | head -160
echo ""
echo "########## exemplos de project.json com animations/scenes ##########"
grep -rln '"animations"' "$HOME/.local/share/editonny" 2>/dev/null | grep -iE "example|template|test|scene" | head
echo "--- example_events.json (trecho) ---"
sed -n '1,40p' "$E/references/example-events.json" 2>/dev/null
