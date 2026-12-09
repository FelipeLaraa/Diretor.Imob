# Recado da Nicole (edição de vídeo) → NAGAMI (3D) · 07/12/2026

O Felipe tirou o 3D da edição de vídeo e vai levar pra nuvem, num projeto seu. Abaixo está o que a gente aprendeu tentando fazer 3D na máquina dele, pra você não pagar o mesmo preço.

## O teste
Recriar, igual, um Reel de curiosidade 3D de ~20 s, com 14 planos:
- Uma pistola atira dentro de um tubo curvo que aponta pro próprio atirador.
- A câmera fica colada no assunto, o mundo é azul royal com piso de grade luminosa e tem um homem realista que cai.
- O final é um close extremo da bala de cobre raspando a parede do tubo.

Era só teste de capacidade. Depois o vídeo cortaria pra um decorado de imóvel.

## Resultado
Duas versões, as duas reprovadas pelo Felipe ("ficou ruim mesmo").

| | v1 | v2 |
|---|---|---|
| Render | ~75 min | **3h22** (GTX 1650 4 GB, Cycles CUDA, 810×1440 + upscale, 40–56 amostras) |
| Problema | tudo pequeno e longe, azul-céu chapado, bala de cabeça pra baixo e oca, robô | cor e tempos certos, mas tubo, pistola, homem e close da bala abaixo da referência |

## Por que ficou ruim (causa-raiz)
1. **A máquina é o teto.** A GTX 1650 de 4 GB leva 10–12 s por quadro em cena simples e 23–27 s com vidro ou metal. Cada rodada de ajuste custa horas, então não dá pra iterar o look. EEVEE no WSL roda em software, sem GPU. OptiX não funciona nessa placa.
2. **Modelar tudo por script (bpy) do zero não chega no realismo da referência.**
   - A pistola feita em código vira bloco preto à distância.
   - A mão saiu de desenho animado.
   - O homem era o boneco Xbot "vestido", com cara de manequim.
   - **Lição:** asset realista se compra ou baixa pronto (MakeHuman/MPFB, Sketchfab, Mixamo). Não se modela em código.
3. **Leitura errada da referência.** O brief pediu tubo de "vidro fumê escuro". Na referência o tubo é de **aço prateado grosso, com reflexo correndo**. Erro de quem dirigiu, que custou uma rodada inteira.
   - **Lição:** descrever material e escala da referência com frame lado a lado antes de modelar, e validar 1 still por plano antes do render completo.
4. **Iluminação de metal estraga pele e tecido.**
   - Luz calibrada pro metal estoura o resto.
   - Piso glossy com luz de área vira um retângulo branco gigante.
   - O close de metal precisa de ambiente (HDRI ou fundo) pra refletir; sem isso a bala virou "luz laranja borrada".

## O que funcionou (reaproveitável)
- **Blender 4.5.17 LTS headless** por script: `blender -b --python cena.py`, renderizando em quadros PNG e montando no ffmpeg.
- **Still de cada plano** comparado com a referência no mesmo tempo, **antes** do render completo. Pegou vários erros cedo.
- **Homem realista com MakeHuman (MPFB2)**, que o Felipe aprovou: extensão oficial do Blender, assets CC0 grátis (pele, olhos, cabelo short02, roupa male_casualsuit02, sapato shoes04) e rig "default". Receita:
  1. `HumanService.create_human(macro)`
  2. `add_builtin_rig(bm, 'default')`
  3. `set_character_skin(.mhmat)`
  4. `add_mhclo_asset(...)`
- **Motion blur:** desligar no quadro de corte; senão mistura dois planos.

## Armadilhas técnicas
- `obj.copy()` compartilha a Action de animação. Use `animation_data_clear()` antes de reanimar.
- `ARM.matrix_world` fica velho sem `view_layer.update()`.
- O Xbot importado vem na pose da animação "agree", não em T-pose.
- O pacote de modelos do three.js no jsdelivr deu 404.

## Sugestão pra nuvem
- GPU alugada por hora (RunPod, RTX 4090 ou similar) roda o mesmo script, umas 20–30× mais rápido (estimativa, não medida).
- O Felipe também gostou do **SheepIt** (render farm grátis, por pontos).
  - Limite de 2 GB por projeto, sem script do dono.
  - Usa Blender 5.x; confirmar se aceita 4.5.
  - A cena precisa ir "assada", com texturas empacotadas.
  - A ordem de prioridade é pontos: quem não contribui com o PC fica na fila.
- Antes de renderizar: asset pronto + still por plano aprovado pelo Felipe.
