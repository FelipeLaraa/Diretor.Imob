S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie)
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/1a723cbe-ebc3-424b-b7a0-a3ba797431b4/scratchpad
A=/mnt/c/Users/Felipe/Downloads/Matheus/serie; K=/tmp/kv; mkdir -p $K
g(){ ffmpeg -y -v error -ss $2 -i "$1" -frames:v 1 $K/$3.png; }
for n in 1 2 3 4; do g $SP/kv/m$n.mp4 1 m$n; done
g $A/01-fim-de-semana-custa-uma-entrada.mp4 3 a01
g $A/02-4-roles-ou-1-parcela.mp4 3 a02
g $A/03-ja-gasto-cabe-800.mp4 3 a03
g $A/04-conta-delivery-ano.mp4 3 a04
g $A/07-dinheiro-parado-perde-valor.mp4 3 a07
g $A/08-pago-aluguel-cabe-800.mp4 3 a08
tr -d "\r" < "$S/kitnovo.py" > /tmp/kitnovo.py
rm -f /tmp/kn*.png; ~/.face-blur/bin/python -I /tmp/kitnovo.py "$S/fonts" $K $K || exit 1
cp /tmp/kn*.png $SP/
