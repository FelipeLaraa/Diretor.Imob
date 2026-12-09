a = open("anchors.json").read()
tpl = open("ov/scene_tpl.html").read().replace("/*ANCH*/null", a)
open("ov/ov.html", "w").write(tpl)
print("built")
