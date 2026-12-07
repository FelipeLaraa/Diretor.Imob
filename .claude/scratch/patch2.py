import re
h=open('atm.html',encoding='utf-8').read().replace('\r','')
a=h.index(' <!-- AVATAR 2D -->'); b=h.index('</div>\n<script>')
h=h[:a]+''' <!-- AVATAR FOTO -->
 <div id="av" style="position:absolute;left:-10px;top:1370px;width:480px;height:550px;transform-origin:50% 100%">
  <img id="avi" src="assets/avatar.png" style="position:absolute;left:0;bottom:0;width:480px;filter:drop-shadow(0 0 3px #fff) drop-shadow(0 0 3px #fff) drop-shadow(0 0 2px #fff) drop-shadow(0 10px 24px rgba(0,0,0,.5))"/>
 </div>
'''+h[b:]
a=h.index('  // ---- avatar ----'); b=h.index('  window.__timelines')
h=h[:a]+'''  // ---- avatar (foto) ----
  const AMP = "__AMP__";
  tl.from("#av", { y: 620, duration: 0.5, ease: "back.out(1.6)" }, 0.0);
  const av = $("avi"), st = { t: 0 };
  tl.to(st, { t: 60, duration: 60, ease: "none", onUpdate: () => {
    const i = Math.min(AMP.length - 1, Math.floor(st.t * 30)), a = +AMP[i] || 0;
    av.style.transform = `translateY(${-a * 1.6 + Math.sin(st.t * 1.7) * 3}px) rotate(${Math.sin(st.t * 2.1) * 1.2 + a * 0.25}deg) scale(${1 + a * 0.004})`;
    av.style.transformOrigin = "50% 100%";
  } }, 0);
  const lean = (a, z) => { tl.to("#av", { rotation: 6, x: 30, duration: 0.3, ease: "back.out(2)" }, a); tl.to("#av", { rotation: 0, x: 0, duration: 0.35 }, z); };
  lean(5.0, 6.4); lean(13.75, 16.9); lean(20.9, 22.9); lean(37.25, 40.9); lean(55.1, 57.5);
  const wow = (t) => tl.fromTo("#av", { scale: 1 }, { scale: 1.1, duration: 0.15, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, t);
  [0.85, 15.2, 26.9, 35.5, 49.95].forEach(wow);

'''+h[b:]
h=h.replace('right:36px;top:1856px;','right:36px;top:1810px;width:520px;')
open('atm_foto.html','w',encoding='utf-8').write(h); print('ok')
