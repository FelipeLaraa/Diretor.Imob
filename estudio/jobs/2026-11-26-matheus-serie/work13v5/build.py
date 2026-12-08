import json
a = open("anchors.json").read()
old = open("../work07v5/ov/ov.html").read()
lib = old[old.index("<script>")+8:old.index("// ===== scene 07 v5")]
head = open("ov/head_css.html").read() + open("ov/body.html").read()
sc = open("ov/scene.js").read().replace("/*ANCH*/null", a)
open("ov/ov.html", "w").write(head + "<script>\n" + lib + "\n" + sc + "\n</script></body></html>")
print("built")
