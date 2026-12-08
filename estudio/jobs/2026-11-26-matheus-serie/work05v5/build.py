import json
a=open("anchors.json").read()
open("ov/ov.html","w").write(open("ov/ov.tpl.html").read().replace("/*ANCH*/null",a))
print("built")
