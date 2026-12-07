K=~/Downloads/editonny/marcas/atmosfera-jaguare/kit.md
sed -i 's#ação amarelo-ouro (bolinha das plantas/setas — conferir hex no vetor)#ação **ouro `\#f6a217`** (bolinha das plantas/setas, tirado do vetor; `\#ffdd00` é o amarelo secundário)#' $K
sed -i 's#^- \*\*Conflito com o padrão travado:\*\*.*#- **Decisão (Felipe, 2026-11-10): ação = OURO `\#f6a217`** neste empreendimento, no lugar do laranja `\#e85d1a` do dinâmico. Marinho do dinâmico vira o navy `\#002030` da marca. Legenda Anton segue igual.#' $K
grep -n "ouro\|Decisão" $K
