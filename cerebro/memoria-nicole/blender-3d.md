---
name: blender-3d
description: Blender 4.5.17 LTS instalado no WSL (04/12) pra cenas 3D realistas; Cycles na GTX 1650 via CUDA
metadata:
  node_type: memory
  type: project
  originSessionId: b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6
  modified: 2026-12-07T17:03:03.066Z
---

Felipe decidiu em 2026-12-04 ir de 3D "pelo melhor caminho" e usar bastante: Blender 4.5.17 LTS em `~/.local/opt/blender-4.5.17-linux-x64`, atalho `~/.local/bin/blender` (headless: `blender -b --python script.py`). Cycles com `compute_device_type='CUDA'` vê a GTX 1650 (OptiX não). Primeiro job: recriar igual a animação "bala no tubo curvo" (ref em G:\Meu Drive\IA DE EDIÇÃO\MATHEUS\IDEIAS CÔMICAS) que corta pro decorado do Parque das Perdizes.

Gente realista (07/12, Felipe autorizou): extensão MPFB (MakeHuman) instalada via `blender --online-mode -b -c extension install -s -e mpfb`; assets CC0 oficiais (makehuman_system_assets_cc0.zip, 280 MB) extraídos em `~/.config/blender/4.5/extensions/.user/blender_org/mpfb/data` (zip em `~/Downloads/editonny/vendor/makehuman/`). Script modelo: `HumanService.create_human(macro_detail_dict)` → `add_builtin_rig(bm,'default')` → `set_character_skin(.mhmat)` → `add_mhclo_asset` (olhos, sobrancelha, cílios, dentes, cabelo short02, roupa male_casualsuit02, shoes04). Teste salvo em `vendor/makehuman/human_test.blend`. **Felipe aprovou esse modelo de homem em 07/12** — é o padrão de pessoa 3D (só ajustar roupa/cabelo por textura por peça). Import: `bl_ext.blender_org.mpfb.services.humanservice`.

**Why:** Felipe quer se acostumar com 3D; Three.js ficaria abaixo do realismo da referência.
**How to apply:** cena 3D nova = Blender por script (não Three.js); teste de capacidade primeiro, depois vira referência. Liga com [[fx-nivel-v2-padrao]].
