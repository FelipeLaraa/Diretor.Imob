import json
a = open("anchors.json").read()
head = open("ov/head.html").read()
sc = open("ov/scene.js").read().replace("/*ANCH*/null", a)
open("ov/ov.html", "w").write(head + sc)
print("built")
