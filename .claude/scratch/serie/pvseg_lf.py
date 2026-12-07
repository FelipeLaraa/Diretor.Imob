# plano do preview: (fonte, ini, fim, tipo)
SEGS = [
("E",0.55,5.05,"sala"),("E",5.2,7.9,"sala"),
("E",7.95,13.2,"decA"),("E",13.25,19.0,"blue"),
("E",19.05,20.05,"mesa"),("J",0.0,4.25,"mesa"),
("J",14.0,16.7,"dec1"),("J",20.1,22.65,"dec2"),("J",22.75,25.95,"dec3"),("J",28.8,31.05,"dec4"),
("E",30.5,32.9,"varanda"),("E",32.95,42.0,"metro"),
("E",42.1,44.12,"tvar"),("E",44.15,46.25,"tbel"),("E",46.3,48.75,"tsala"),
("E",48.8,53.5,"white"),("J",48.75,50.55,"vendas"),
("E",53.55,55.85,"varanda2"),("E",55.9,59.1,"varanda2"),
]
def starts():
    o=[];c=0.0
    for s in SEGS: o.append(c); c+=s[2]-s[1]
    return o,c
