from PIL import Image, ImageDraw, ImageFilter
im=Image.open('/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6771c9ab-e62a-424c-8367-5b41f68aeb05/scratchpad/cli.jpg').crop((170,250,770,830)).resize((420,406),Image.LANCZOS)
W,H=420+28,406+28; card=Image.new('RGBA',(W,H),(255,255,255,255)); card.paste(im,(14,14))
m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rounded_rectangle((0,0,W-1,H-1),22,fill=255); card.putalpha(m)
pad=60; c=Image.new('RGBA',(W+2*pad,H+2*pad),(0,0,0,0)); sh=Image.new('RGBA',c.size,(0,0,0,0)); sh.paste((0,0,0,150),(pad+10,pad+18,pad+W+10,pad+H+18)); sh=sh.filter(ImageFilter.GaussianBlur(18))
c=Image.alpha_composite(sh,Image.new('RGBA',c.size)); c.paste(card,(pad,pad),card); c=c.rotate(-5,resample=Image.BICUBIC,expand=True); c.save('/tmp/cli_card.png'); print(c.size)
