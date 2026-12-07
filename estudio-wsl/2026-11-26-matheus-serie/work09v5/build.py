import json
a = open("anchors.json").read()
old = open("../work09/ov/ov.html").read()
lib = old[old.index("<script>")+8:old.index("const PTS=")]
css = old[:old.index("</style>")]
extra = open("ov/extra.css").read()
body = open("ov/body.html").read()
sc = open("ov/scene.js").read().replace("/*ANCH*/null", a)
open("ov/ov.html", "w").write(css + extra + "</style></head><body>\n" + body + "<script>\n" + lib + "\n" + sc + "\n</script></body></html>")
print("built")
