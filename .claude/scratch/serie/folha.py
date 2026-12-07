import sys
from PIL import Image, ImageDraw, ImageFont
FD = sys.argv[1]; OUT = "/mnt/c/Users/Felipe/Downloads/Atmosfera-Folha-de-Gravacao"
W, H = 1475, 2086  # A4 (reduzido no fim)
im = Image.new("RGB", (W, H), (248, 244, 234)); d = ImageDraw.Draw(im)
B = lambda s: ImageFont.truetype(FD + "/BarlowCondensed-ExtraBold.ttf", s)
R = lambda s: ImageFont.truetype(FD + "/BarlowCondensed-Bold.ttf", s)
NAVY, RED, AMB, GREY, BLUE = (13, 23, 36), (229, 72, 77), (255, 194, 58), (110, 110, 118), (29, 111, 214)
def wrap(t, f, mw):
    o, c = [], ""
    for w in t.split():
        n = (c + " " + w).strip()
        if d.textlength(n, font=f) > mw and c: o.append(c); c = w
        else: c = n
    return o + [c]
y = 50
d.text((60, y), "COMO GRAVAR SEU VÍDEO", font=B(84), fill=NAVY); y += 95
d.text((60, y), "3 etapas · uns 15 minutos · você só fala, a edição é com a gente", font=R(40), fill=GREY); y += 75
def etapa(n, title, how, col):
    global y
    d.rounded_rectangle((60, y, W - 60, y + 86), 18, fill=col)
    d.ellipse((78, y + 10, 144, y + 76), fill=(255, 255, 255)); d.text((111, y + 43), str(n), font=B(52), fill=col, anchor="mm")
    d.text((165, y + 12), title, font=B(56), fill=(255, 255, 255)); d.text((W - 80, y + 26), how, font=R(38), fill=(255, 255, 255), anchor="ra"); y += 104
def frase(num, where, txt):
    global y
    f = R(40); lines = wrap(txt, f, W - 290)
    d.text((80, y), num, font=B(46), fill=RED)
    if where: d.text((140, y + 2), where, font=B(36), fill=BLUE); y += 44
    for l in lines: d.text((140, y), l, font=f, fill=NAVY); y += 46
    y += 16
etapa(1, "DENTRO DO APÊ", "celular no tripé", RED)
frase("1", "NA SALA, EM PÉ", "Se você comete esses três erros, vai pagar aluguel pra sempre. E o segundo pode te custar até o triplo de juros.")
frase("7", "NA VARANDA, EM PÉ", "Qual desses erros te dá mais medo? Comenta ATMOSFERA, que eu faço a sua simulação, de graça.")
y += 6; etapa(2, "LÁ FORA", "sem falar nada", BLUE)
d.text((140, y), "Grave à vontade, 1 a 2 minutos. A gente escolhe o melhor pedaço.", font=R(42), fill=BLUE); y += 58
for t in ["Chegando no prédio e a fachada", "A portaria", "A chave abrindo a porta do apê"]:
    d.rectangle((86, y + 10, 116, y + 40), outline=NAVY, width=4); d.text((140, y), t, font=R(42), fill=NAVY); y += 56
y += 22; etapa(3, "PARADO", "celular em pé, olhando pra ele", (200, 140, 20))
frase("2", "", "Erro número um: esperar juntar a entrada inteira do seu primeiro apartamento. Na planta, você pode parcelar a entrada durante a obra. Ou seja, não precisa esperar anos juntando dinheiro.")
frase("3", "", "Erro número dois: aceitar o primeiro juro que o banco oferece. No financiamento comum, a taxa chega perto de doze por cento ao ano. Já nos programas da Caixa, pra quem ganha até seis salários, o juro pode chegar a um terço disso. E isso muda tudo na parcela.")
frase("4", "", "Erro número três: comprar longe de tudo. Aqui no Atmosfera é o contrário: a UNIP fica a três minutos, a USP a cinco e o Parque Villa-Lobos a nove.")
frase("5", "", "E o apê? Tem varanda de frente pro verde, dois quartos e condomínio com piscina e academia. Tudo isso feito pela Cury.")
frase("6", "", "E as vendas abriram agora em novembro.")
y += 8; d.line((60, y, W - 60, y), fill=GREY, width=2); y += 22
d.text((60, y), "ANTES DE GRAVAR", font=B(46), fill=NAVY); y += 58
for t in ["Celular em pé (vertical)", "Microfone na camisa", "Gravar de dia, luzes acesas", "Errou? Não para. Respira e repete a frase"]:
    d.rectangle((66, y + 10, 96, y + 40), outline=NAVY, width=4); d.text((115, y), t, font=R(42), fill=NAVY); y += 54
print("altura usada", y, "de", H)
im = im.resize((1240, 1754), Image.LANCZOS); im.save(OUT + ".png"); im.save(OUT + ".pdf", resolution=150)
