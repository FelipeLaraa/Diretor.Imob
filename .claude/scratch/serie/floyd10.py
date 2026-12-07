import sys, os
from PIL import Image, ImageDraw, ImageFont
FD, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT + "/folhas", exist_ok=True)
CTAS = ["Me chama no direct que eu te passo o seu cenário.", "Me chama no direct que eu faço a sua simulação.", "Me chama no direct e vem conhecer pessoalmente.", "Quer ver se cabe no seu bolso? Me chama no direct.", "Manda um oi no direct que eu te explico tudo."]
# (slug, protagonista, angulo, gancho, [frases do meio], onde do meio, [a confirmar])
R = [
 ("01-pagamento", "Condição de pagamento", "de frente, sentado à mesa da sala",
  "Com 800 reais você dá entrada no seu apê.",
  ["Depois são 35 parcelas de 100 reais.", "Sem parcela anual e sem parcela de chaves.",
   "E até 100% financiado, conforme a sua renda e a simulação na Caixa."], "NA SALA, SENTADO", []),
 ("02-cozinha", "Cozinha", "dentro da cozinha, bancada aparecendo",
  "Olha o espaço dessa cozinha.",
  ["Ela é integrada com a sala.", "Cabe bancada: dá pra cozinhar conversando com a família.",
   "Café da manhã com todo mundo junto."], "NA COZINHA", ["cozinha integrada e espaço pra bancada"]),
 ("03-quarto-casal", "Quarto de casal", "na porta do quarto, de lado, cama no fundo",
  "Esse aqui é o quarto de vocês.",
  ["Cabe cama de casal e guarda-roupa.", "E ainda sobra um segundo quarto.", "Isso tudo com 35 parcelas de 100 reais."],
  "NO QUARTO DE CASAL", ["cabe cama de casal e guarda-roupa"]),
 ("04-segundo-quarto", "2º quarto: closet ou escritório", "no meio do 2º quarto, de frente",
  "Esse quarto pode ser o que você quiser.",
  ["Escritório pra trabalhar de casa.", "Um closet só seu.", "Ou o quarto do seu filho."],
  "NO 2º QUARTO", []),
 ("05-sala", "Sala integrada", "no canto da sala, plano aberto (celular mais alto)",
  "Aqui é onde a família se encontra.",
  ["A sala é integrada com a cozinha.", "Cabe sofá e mesa pra todo mundo.", "Sem parcela anual e sem parcela de chaves."],
  "NA SALA", ["cabe sofá e mesa"]),
 ("06-banheiro", "Banheiro", "na porta do banheiro, mostrando o box",
  "Ninguém mostra o banheiro. Eu mostro.",
  ["[fale o que você vê: box, bancada, acabamento]", "Detalhe que faz diferença no dia a dia."],
  "NO BANHEIRO", ["o que o banheiro tem (o corretor fala o que vê)"]),
 ("07-localizacao", "Localização e metrô", "perto da janela, de frente",
  "Sabe onde fica esse apê?",
  ["Do lado do Parque Villa-Lobos.", "Perto da Estação Villa-Lobos.",
   "E com acesso à Marginal Pinheiros, sentido norte e sul."], "NA JANELA", []),
 ("08-lazer", "Lazer do condomínio", "de frente, na sala, gesto pra fora",
  "Você não precisa sair de casa pra se divertir.",
  ["[fale o que o condomínio tem: piscina, churrasqueira...]", "Fim de semana resolvido sem gastar com passeio."],
  "NA SALA", ["itens de lazer do condomínio (o corretor fala)"]),
 ("09-troca-nao-soma", "Troca, não soma", "de frente, sentado no sofá",
  "Quanto você paga de aluguel hoje?",
  ["A parcela não soma com o aluguel: ela troca o aluguel.", "Morando, ela fica em torno de 2.100 reais.",
   "Pra quem tem renda de 7 mil, com 2 ou 3 pessoas."], "NO SOFÁ", []),
 ("10-primeiro-imovel", "Primeiro imóvel / família", "de frente, na porta de entrada",
  "Seu primeiro apê pode começar com 800 reais.",
  ["Dois quartos pra família crescer.", "E até 100% financiado, conforme a sua renda e a simulação na Caixa."],
  "NA ENTRADA", []),
]
TEC = ["Celular em pé, 4K 60fps (iPhone de preferência)", "Todas as luzes do decorado acesas",
       "Andando: devagar, celular firme nas 2 mãos, Modo Ação ligado",
       "Parado 2 segundos antes de falar e 2 depois", "Microfone de lapela, se tiver",
       "Errou? Não para. Respira e repete a frase", "Manda o arquivo ORIGINAL pelo Drive, nunca pelo WhatsApp"]
for i, (slug, prot, ang, gan, meio, onde, conf) in enumerate(R, 1):
    CTA = CTAS[(i - 1) % 5]
    md = [f"# Roteiro {i:02d} · {prot} (série Floyd, decorado Jaguaré)", "",
          "Status: RASCUNHO do Ian, aguardando ok do Felipe. Pulverizável: nunca citar nome, logo, placa ou fachada do empreendimento.", "",
          f"- **Protagonista:** {prot}", f"- **Ângulo:** {ang}", "",
          "| # | Onde | Fala | Vira |", "|---|---|---|---|",
          f"| 1 | na sala, de frente, parado | {gan} | gancho: rosto + frase 3D atrás |"]
    for k, f in enumerate(meio, 2): md.append(f"| {k} | {onde.lower()} | {f} | meio |")
    md.append(f"| {len(meio)+2} | de frente, parado | {CTA} | CTA: rosto + frase 3D atrás |")
    md += ["", "Etapa 2 (sem falar): andar devagar pelo cômodo do protagonista, Modo Ação, 30 a 60 s."]
    if conf: md += ["", "**A confirmar no decorado (fato vem da fala do corretor):** " + "; ".join(conf)]
    open(f"{OUT}/corretor-{slug}.md", "w").write("\n".join(md) + "\n")
    W, H = 1475, 2086
    im = Image.new("RGB", (W, H), (248, 244, 234)); d = ImageDraw.Draw(im)
    B = lambda s: ImageFont.truetype(FD + "/BarlowCondensed-ExtraBold.ttf", s)
    Rf = lambda s: ImageFont.truetype(FD + "/BarlowCondensed-Bold.ttf", s)
    NAVY, RED, GREY, BLUE, GOLD = (13, 34, 56), (229, 72, 77), (110, 110, 118), (47, 111, 168), (200, 140, 20)
    def wrap(t, f, mw):
        o, c = [], ""
        for w in t.split():
            n = (c + " " + w).strip()
            if d.textlength(n, font=f) > mw and c: o.append(c); c = w
            else: c = n
        return o + [c]
    im.paste((255, 255, 255), (0, 0, W, H))
    INK, MUT, LINE, GOLD = (13, 34, 56), (120, 128, 138), (222, 226, 231), (242, 179, 61)
    O = lambda s: ImageFont.truetype(FD + "/Oswald-Bold.ttf", s) if os.path.exists(FD + "/Oswald-Bold.ttf") else B(s)
    M = 110
    d.rectangle((0, 0, W, 300), fill=INK)
    d.text((M, 88), "ROTEIRO DE GRAVAÇÃO", font=Rf(34), fill=(170, 182, 196))
    d.text((M, 128), prot.upper(), font=O(96), fill=(255, 255, 255))
    d.text((W - M, 92), f"{i:02d}/10", font=O(56), fill=GOLD, anchor="ra")
    y = 370
    def sec(n, title, how):
        global y
        d.text((M, y), f"{n:02d}", font=O(40), fill=GOLD)
        d.text((M + 80, y + 4), title.upper(), font=B(40), fill=INK)
        d.text((W - M, y + 10), how, font=Rf(32), fill=MUT, anchor="ra"); y += 62
        d.line((M, y, W - M, y), fill=LINE, width=2); y += 30
    def frase(label, txt):
        global y
        f = Rf(46); lines = wrap(txt, f, W - 2 * M - 200)
        d.text((M + 80, y + 8), label, font=Rf(28), fill=MUT)
        y0 = y
        for l in lines: d.text((M + 260, y), l, font=f, fill=INK); y += 56
        d.line((M + 236, y0 + 6, M + 236, y - 6), fill=GOLD if label == "abertura" else LINE, width=4)
        y += 22
    sec(1, "De frente, parado", "celular no tripé")
    frase("abertura", gan)
    frase("fechamento", CTA)
    y += 30
    lugar = onde.replace("NA ", "pela ").replace("NO ", "pelo ").replace(", SENTADO", "").lower()
    if slug[3:] in ("pagamento", "troca-nao-soma", "primeiro-imovel", "localizacao", "lazer"): lugar = "pelo decorado inteiro"
    sec(2, "Andando, sem falar", "30 a 60 segundos")
    frase("imagem", f"Caminhe devagar {lugar}.")
    y += 30
    sec(3, "Parado, explicando", ang)
    for k, f in enumerate(meio, 1): frase(f"fala {k}", f)
    y = max(y + 40, H - 520)
    d.rectangle((0, y, W, H), fill=(244, 246, 248)); y += 50
    d.text((M, y), "ANTES DE GRAVAR", font=B(36), fill=INK); y += 64
    col = (W - 2 * M) // 2
    for j, t in enumerate(TEC):
        x = M + (j % 2) * col; yy = y + (j // 2) * 78
        d.ellipse((x, yy + 14, x + 12, yy + 26), fill=INK)
        for li, l in enumerate(wrap(t, Rf(32), col - 50)): d.text((x + 30, yy + li * 36), l, font=Rf(32), fill=INK)
    print(slug, "altura", y, "de", H)
    im = im.resize((1240, 1754), Image.LANCZOS)
    im.save(f"{OUT}/folhas/folha-{slug}.png"); im.save(f"{OUT}/folhas/folha-{slug}.pdf", resolution=150)
