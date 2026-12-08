
import json,re
a=open("anchors.json").read()
old=open("../work06/ov/ov.html").read()
lib=old[old.index("<script>")+8:old.index("// white model:")]
head=open("ov/head.html").read()
sc=open("ov/scene.js").read().replace("/*ANCH*/null",a)
open("ov/ov.html","w").write(head+"<script>\n"+lib+"\n"+sc+"\n</script></body></html>")
print("built")
