import pathlib, urllib.request
p=pathlib.Path('android/app/src/main/assets/index.html')
p.parent.mkdir(parents=True,exist_ok=True)
url='https://fight-club-online-fqgw.onrender.com/'
req=urllib.request.Request(url,headers={'User-Agent':'FightClub-APK-Builder'})
data=urllib.request.urlopen(req,timeout=180).read()
html=data.decode('utf-8')
needle='    const d=m.payload||{};'
insert='''    const d=m.payload||{};
    if(d.type==="health" && net.role==="guest" && G){
      const hpP=Math.max(0,Math.min(G.p.max,Number(d.p)||0));
      const hpE=Math.max(0,Math.min(G.e.max,Number(d.e)||0));
      G.p.hp=G.p.hpG=hpP; G.e.hp=G.e.hpG=hpE;
    }'''
if needle not in html: raise SystemExit('Não encontrei o ponto de recepção de mensagens para sincronizar a vida.')
if 'd.type==="health" && net.role==="guest"' not in html: html=html.replace(needle,insert,1)
needle2='netSend({type:\'input\',keys:{l:keys.l,r:keys.r,b:keys.b},actions:[]})'
insert2='''if(net.role==="host" && Date.now()-(net.lastHealthAt||0)>=100){net.lastHealthAt=Date.now();netSend({type:"health",p:G.p.hp,e:G.e.hp})}
netSend({type:'input',keys:{l:keys.l,r:keys.r,b:keys.b},actions:[]})'''
if needle2 not in html: raise SystemExit('Não encontrei o envio de comandos para sincronizar a vida.')
if 'net.lastHealthAt||0' not in html: html=html.replace(needle2,insert2,1)
needle3='new WebSocket(proto+"//"+location.host)'
if needle3 in html:
    html=html.replace(needle3,'new WebSocket("wss://fight-club-online-fqgw.onrender.com")',1)
elif 'new WebSocket("wss://fight-club-online-fqgw.onrender.com")' not in html:
    raise SystemExit('Não encontrei o endereço WebSocket para o APK local.')
p.write_text(html,encoding='utf-8')
print('Jogo integrado:',len(data),'bytes; sincronização de vida aplicada.')
