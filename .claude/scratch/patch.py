p='atm.html';h=open(p,encoding='utf-8').read()
S='<svg width="140" height="120" viewBox="0 0 140 120" style="display:block;margin:0 auto">'
ic={'🏊':S+'<g fill="none" stroke="#3ec3f0" stroke-width="10" stroke-linecap="round"><path d="M10 70 q15 -15 30 0 t30 0 t30 0 t30 0"/><path d="M10 100 q15 -15 30 0 t30 0 t30 0 t30 0"/></g><circle cx="95" cy="30" r="14" fill="#ffc23a"/></svg>',
 '🏋️':S+'<g fill="#3ec3f0"><rect x="20" y="30" width="22" height="60" rx="6"/><rect x="98" y="30" width="22" height="60" rx="6"/><rect x="4" y="42" width="16" height="36" rx="5"/><rect x="120" y="42" width="16" height="36" rx="5"/></g><rect x="42" y="54" width="56" height="12" fill="#ffc23a"/></svg>',
 '🐶':S+'<g fill="#3ec3f0"><ellipse cx="70" cy="82" rx="30" ry="24"/><circle cx="32" cy="48" r="13"/><circle cx="56" cy="26" r="13"/><circle cx="84" cy="26" r="13"/><circle cx="108" cy="48" r="13"/></g></svg>',
 '🧸':S+'<g fill="#3ec3f0"><rect x="10" y="60" width="50" height="50" rx="8"/><rect x="80" y="60" width="50" height="50" rx="8" fill="#ffc23a"/><rect x="45" y="8" width="50" height="50" rx="8"/></g></svg>'}
for k,v in ic.items(): h=h.replace('<div class="ic">'+k+'</div>','<div class="ic">'+v+'</div>')
h=h.replace('opacity: 0, duration: 1.3, ease: "power2.in" }, 10.6','opacity: 0, duration: 1.3, ease: "power2.in", immediateRender: false }, 10.6')
h=h.replace('c.style.top = "430px";','c.style.top = "430px"; c.style.opacity = "0";')
open(p,'w',encoding='utf-8').write(h)
print(h.count('<svg width="140"'), h.count('immediateRender'))
