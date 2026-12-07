# Instalar o editonny no Windows — guia sem terminal

Feito pra quem não mexe com programação. A ideia é simples:

> **Você faz uns cliques. A Nicole faz o resto** — ela que mexe no terminal, no
> WSL e nos comandos. Você só aprova quando ela pedir.

Você **não precisa** entender WSL, uv, FFmpeg nem nada disso. Isso é tarefa
dela. Seu trabalho é abrir a Nicole no seu PC e dar uma ordem de uma linha.

---

## Parte 1 — abrir a Nicole no seu computador (só com o mouse)

Isso é uma vez só.

1. **Baixe o app do Claude pra Windows:** acesse **claude.ai/download** no
   navegador e baixe o instalador.
2. **Instale:** abra o arquivo baixado e vá clicando em **Avançar / Instalar**
   até **Concluir** — como qualquer programa.
3. **Abra o app** e **entre com a mesma conta** que você usa aqui.
4. Se ele pedir pra **conectar o GitHub**, conecte (é como ela pega o
   `Meus-Agentes`).
5. **Abra uma conversa apontando pro projeto** `Meus-Agentes`. Se ele perguntar
   a pasta/repositório, escolhe o `felipelaraa/meus-agentes`.

Pronto — agora a Nicole está rodando **no seu PC**, com acesso de verdade à
máquina (diferente da sessão da nuvem).

---

## Parte 2 — mandar a Nicole instalar o editonny (uma frase)

6. Na conversa do app, escreve **exatamente isto**:

   > Instala o editonny no meu Windows seguindo o `fontes.md`. Vai me
   > explicando em passos simples e **pede confirmação antes de cada
   > instalação**. Eu não mexo com terminal.

7. A partir daí é só **acompanhar e aprovar**:
   - Quando aparecer uma **caixa perguntando se pode rodar um comando**, clique
     em **aprovar / permitir**.
   - Quando o **Windows pedir senha de administrador** (pra instalar o WSL), é
     normal — **autorize**.
   - Se ela disser que o PC **precisa reiniciar** (o WSL pede isso uma vez),
     reinicie e depois **abra o app de novo e diga "pode continuar"**.

---

## O que você vai ver na tela (pra não assustar)

- 🖥️ **Uma janela preta cheia de texto rolando sozinha** — é a Nicole
  trabalhando. Não precisa mexer, não quebrou nada.
- ⬇️ **Downloads grandes na primeira vez** (alguns GB: o modelo de legenda e um
  navegador interno). Pode demorar; deixa rodando.
- ✅ No fim ela diz algo como **"doctor ok"** (deu certo) ou **lista o que
  faltou** — e aí ela mesma resolve ou te pergunta.
- 🔒 Nada do seu vídeo sai do PC, e **não precisa de cartão nem de API key.**

---

## Onde deixar seus vídeos

Quando for editar, guarda o vídeo numa pasta fácil (ex.: **Downloads**). É só
dizer pra Nicole o nome do arquivo ou arrastar a pasta; ela acha.

---

## Se um dia quiser o jeito "terminal" (opcional, mais pra frente)

Quem já tem o WSL aberto pode rodar, dentro da pasta de trabalho:

```
claude remote-control
```

Dá no mesmo — mas aí precisa abrir o terminal. **Comece pelo app**; é tudo no
mouse.

---

## Depois de instalado

Pra editar: abra a Nicole no app e diga o que quer (ex.: *"corta esse vídeo em
vertical com legenda, gancho nos 3 primeiros segundos"*). **A Nicole dirige**
(gancho, ritmo, legenda, on-brand) e **o editonny executa** o corte e a
renderização. Ela mostra um resumo pra você aprovar antes de começar.
