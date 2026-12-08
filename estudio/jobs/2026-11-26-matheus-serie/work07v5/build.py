import json
a = open("anchors.json").read()
old = open("../work07/ov/ov.html").read()
lib = old[old.index("<script>")+8:old.index("function mkStick2")]
head = open("ov/head.html").read()
sc = open("ov/scene.js").read().replace("/*ANCH*/null", a)
open("ov/ov.html", "w").write(head + "<script>\n" + lib + "\n" + sc + "\n</script></body></html>")
print("built")
