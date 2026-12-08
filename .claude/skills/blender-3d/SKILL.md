---
name: blender-3d
description: Regras e receitas para render 3D realista no Blender (cenas, personagens, produtos). Lições do teste do Reel do tubo (dez/2026). Usada pela NAGAMI.
---

# Skill: blender-3d

## Regras de ouro (aprendidas na prática)
1. **Asset realista vem pronto, não é modelado em código.** Pistola, mão e homem feitos por script ficaram com cara de bloco ou de manequim.
   Fontes: MakeHuman/MPFB2 (CC0), Sketchfab (ver licença), Mixamo (animação), Poly Haven (CC0).
2. **Still por plano antes de render longo.** Renderizar 1 quadro por plano, pôr lado a lado com a referência no mesmo tempo e o Felipe aprovar. Só depois o render completo.
3. **Ler material e escala no quadro da referência**, não no texto do brief. (Erro real: o brief dizia "vidro fumê", mas a referência era aço prateado grosso, e isso custou uma rodada.)
4. **Luz por material:** metal pede HDRI para refletir. Sem ele, o metal vira mancha. Luz de metal estoura pele e tecido. Piso brilhante com luz de área vira retângulo branco.
5. **Motion blur desligado no quadro de corte**, senão mistura dois planos.

## Receita que funciona
- Blender 4.5 LTS sem interface: `blender -b --python cena.py`. Gera PNG e o ffmpeg monta o vídeo.
- Homem realista aprovado (MPFB2): `HumanService.create_human(macro)` → `add_builtin_rig(bm,'default')` → `set_character_skin(.mhmat)` → `add_mhclo_asset(...)`.
  Assets usados: pele young_caucasian_male, cabelo short02, roupa male_casualsuit02, sapato shoes04.

## Armadilhas do bpy
- `obj.copy()` compartilha a Action. Use `animation_data_clear()` antes de reanimar.
- `ARM.matrix_world` fica velho sem `view_layer.update()`.
- O Xbot importado vem na pose "agree", não em T-pose.

## Onde renderizar
| Onde | Tempo | Observação |
|---|---|---|
| PC do Felipe (GTX 1650 4 GB, Cycles CUDA) | 10 a 27 s por quadro; Reel de 20 s levou 3h22 | Não dá para iterar o visual. EEVEE no WSL roda sem GPU. OptiX não funciona. |
| GPU alugada (RunPod RTX 4090) | estimado 20 a 30x mais rápido, não medido | Paga por hora e roda o mesmo script. |
| SheepIt (render farm grátis) | fila por pontos | Limite de 2 GB, não aceita script, usa Blender 5.x (confirmar o 4.5), texturas empacotadas. |
| Nuvem sem GPU (sessão Claude) | lento | Serve para still de teste e para conversão (.blend → .glb). |

Fonte: recado da Nicole (07/12/2026), cópia no PC do Felipe em `TUDO DE IA/recados/2026-12-07-nicole-para-nagami-3d.md`.
