set -e
# usage: mt_vgen.sh 02   (lines in work02/lines.txt written below)
P=$1
O=~/Downloads/editonny/2026-11-26-matheus-serie
W=$O/work$P
mkdir -p $W/tts $O/contact $O/handoff
cd $W
if [ "$P" = "02" ]; then
cat > lines.txt <<'EOT'
Quatro rolês ou uma parcela de oitocentos?
Quatro rolês no mês custam quase isso.
Só que o rolê acaba no domingo.
A parcela vira entrada do seu apê.
E ele pode valorizar.
Comenta ROLÊ que eu te chamo.
EOT
fi
if [ "$P" = "04" ]; then
cat > lines.txt <<'EOT'
Quanto você gasta de delivery num ano?
Um pedido de cinquenta reais, três vezes por semana.
Cada sacola vira uma torre.
Quase oito mil reais por ano.
Tira um pedaço disso, e com oitocentos reais você começa a entrada do seu apê.
Comenta IFOOD que eu te chamo.
EOT
fi
if [ "$P" = "05" ]; then
cat > lines.txt <<'EOT'
O mesmo dinheiro, hoje e daqui dois anos.
Hoje: oitocentos reais por mês.
Caminho um: vai pro rolê.
E pro delivery.
Dois anos depois, sumiu.
E você continua no aluguel.
Caminho dois: os mesmos oitocentos reais vão pra entrada do seu apê.
Você adquire patrimônio.
Depois disso, o aluguel pode sumir e você pega a chave.
E fechando até o Natal, tem condições especiais.
Comenta NATAL que eu te chamo.
EOT
fi
if [ "$P" = "07" ]; then
cat > lines.txt <<'EOT'
Seu dinheiro parado tá pagando um delivery que você nem pediu.
Em um ano, a inflação só desvaloriza o seu dinheiro.
Enquanto um apartamento faz o contrário.
Você começa com oitocentos reais.
E ele pode valorizar ainda na obra.
Comenta JUROS que eu te chamo.
EOT
fi
if [ "$P" = "13" ]; then
cat > lines.txt <<'EOT'
Sabia que tem gente que sai do aluguel e ainda sobe de apê?
Isso tem nome: house flip.
Você entra na planta com oitocentos reais.
Enquanto a obra sobe, o apê pode valorizar.
Aí você vende, e usa isso pra entrar num apê maior.
Do primeiro apê pro próximo. Sem voltar pro aluguel.
Comenta FLIP que eu te mostro como.
EOT
fi
if [ "$P" = "08" ]; then
cat > lines.txt <<'EOT'
Pago aluguel. Cabe a parcela de oitocentos também?
Cabe. E tem um detalhe que pouca gente sabe.
Com oitocentos reais, você começa a entrada.
Depois disso, o aluguel pode sumir, e você pega a chave.
E fechando até o Natal, tem condições especiais.
Comenta ALUGUEL que eu te chamo.
EOT
fi
if [ "$P" = "10" ]; then
cat > lines.txt <<'EOT'
Vai mudar a venda de imóvel novo.
É a reforma tributária.
Ela muda os impostos do país. E o imóvel entra nisso.
Quem entende antes, compra melhor.
Se você pensa no primeiro apê, vale entender.
Comenta REFORMA que eu te explico.
EOT
fi
if [ "$P" = "03" ]; then
cat > lines.txt <<'EOT'
Já gasto muito todo mês. Cabe uma parcela de oitocentos reais?
Cabe. Olha pra onde o seu dinheiro já vai.
Delivery, rolê, corrida de aplicativo.
Tudo isso vira moeda, e a moeda vai pra entrada do seu apê.
Com oitocentos reais, você começa a entrada.
Comenta CABE que eu te chamo.
EOT
fi
if [ "$P" = "01" ]; then
cat > lines.txt <<'EOT'
Seu fim de semana custa uma entrada de apê.
Sexta, um barzinho: cento e cinquenta.
Sábado, rolê e delivery: quatrocentos.
Domingo, almoço fora: duzentos e cinquenta.
Segunda chega, e a conta já deu oitocentos.
E sábado que vem tem de novo.
Agora imagina esses oitocentos virando a entrada do seu apê.
Comenta FDS que eu te chamo.
EOT
fi
if [ "$P" = "06" ]; then
cat > lines.txt <<'EOT'
Você acha que precisa juntar muito pra comprar um apê?
Anos guardando, cortando tudo, esperando.
E o aluguel saindo todo mês.
Mas isso é mito.
Na planta, a entrada é parcelada.
Você começa com oitocentos reais.
E vai pagando enquanto a obra sobe.
Comenta PLANTA que eu te explico.
EOT
fi
if [ "$P" = "09" ]; then
cat > lines.txt <<'EOT'
Ouviu falar da reforma tributária?
Parece coisa de jornal, né?
Mas ela muda os impostos do país.
E imóvel novo entra nisso.
Quem compra o primeiro apê precisa ficar de olho.
Porque quem entende antes, decide melhor.
E não precisa entender sozinho.
Comenta REFORMA que eu te explico.
EOT
fi
if [ "$P" = "11" ]; then
cat > lines.txt <<'EOT'
Reforma tributária não tem nada a ver comigo.
Tem, se você quer sair do aluguel.
Ela vai mudar a venda de imóvel novo.
E o primeiro apê da maioria é imóvel novo.
Quem entende antes, escolhe com calma.
Quem deixa pra depois, decide na pressa.
E fechando até o Natal, tem condições especiais.
Comenta REFORMA que eu te chamo.
EOT
fi
if [ "$P" = "12" ]; then
cat > lines.txt <<'EOT'
Três coisas pra resolver antes do ano virar.
Se você quer dois mil e vinte e sete fora do aluguel, presta atenção.
Um: saber quanto já sai do seu bolso todo mês.
Dois: fazer a simulação do seu financiamento.
Três: aproveitar as condições especiais até o Natal.
Parece pouco, mas é isso que separa quem fica de quem muda.
E dá pra resolver as três numa conversa.
Comenta dois mil e vinte e sete que eu te ajudo.
EOT
fi
rm -f tts/*
i=1; N=$(wc -l < lines.txt)
while IFS= read -r L; do
  n=$(printf "%02d" $i)
  for try in 1 2 3 4; do ~/.local/bin/edge-tts --voice pt-BR-AntonioNeural --rate=+0% --text "$L" --write-media tts/$n.mp3 && break; sleep 2; done
  ffmpeg -y -loglevel error -i tts/$n.mp3 -ar 44100 -ac 1 -af "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,silenceremove=stop_periods=-1:stop_duration=0.16:stop_threshold=-42dB:stop_silence=0.08,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,areverse" tts/$n.wav
  i=$((i+1))
done < lines.txt
PY=~/.local/share/editonny/engine/.venv/bin/python
cat > vjoin.py <<EOT
import subprocess, json
GAP=0.04; LEAD=0.15; N=$N
durs=[float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"tts/{i:02d}.wav"]).decode()) for i in range(1,N+1)]
starts=[]; t=LEAD
for d in durs:
    starts.append(round(t,3)); t+=d+GAP
json.dump({"starts":starts,"durs":durs,"voice_end":t-GAP},open("vtimes.json","w"))
cmd=["ffmpeg","-y","-loglevel","error"]
for i in range(1,N+1): cmd+=["-i",f"tts/{i:02d}.wav"]
fc=";".join(f"[{i}:a]adelay={int(s*1000)}:all=1[a{i}]" for i,s in enumerate(starts))
fc+=";"+"".join(f"[a{i}]" for i in range(N))+f"amix=inputs={N}:normalize=0:duration=longest[o]"
cmd+=["-filter_complex",fc,"-map","[o]","-ar","44100","-ac","1","voice.wav"]
subprocess.check_call(cmd)
EOT
$PY vjoin.py
cat > wh.py <<'EOT'
import json
from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
seg,_=m.transcribe("voice.wav",language="pt",word_timestamps=True,beam_size=5)
W=[{"w":w.word.strip(),"s":round(w.start,2),"e":round(w.end,2)} for s in seg for w in s.words]
json.dump(W,open("words_voice.json","w"),ensure_ascii=False)
print(" ".join(f"{x['w']}@{x['s']}" for x in W))
EOT
$PY wh.py
cat vtimes.json
ffmpeg -hide_banner -i voice.wav -af silencedetect=n=-40dB:d=0.15 -f null - 2>&1 | grep silence_duration | sed 's/.*silence_end: \([0-9.]*\).*duration: \([0-9.]*\)/end \1 dur \2/'
