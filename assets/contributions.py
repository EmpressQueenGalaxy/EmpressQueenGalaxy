import urllib.request,json,os,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from generate import cat
root=Path(__file__).resolve().parents[1]
query='query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{weeks{contributionDays{contributionCount weekday date}}}}}}'
req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':query,'variables':{'login':'EmpressQueenGalaxy'}}).encode(),headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json','User-Agent':'cat-quest'})
with urllib.request.urlopen(req) as response: data=json.load(response)
if data.get('errors'): raise RuntimeError('No fue posible consultar contribuciones públicas')
weeks=data['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
if not weeks:raise RuntimeError('Calendario vacío')
w=36+len(weeks)*12;h=148;frames=[]
for f,x in enumerate(range(w-1,-36,-8)):
    im=Image.new('RGB',(w,h),'#ffd2a2');d=ImageDraw.Draw(im)
    d.text((12,9),'HUELLITAS DE CODIGO',font=ImageFont.load_default(),fill='#3b3140')
    for i,week in enumerate(weeks):
        for day in week['contributionDays']:
            n=day['contributionCount'];color=['#e9b7a0','#d6989d','#ab748f','#80536e','#503b58'][0 if n==0 else 1 if n<=2 else 2 if n<=5 else 3 if n<=9 else 4]
            a=18+i*12;b=28+day['weekday']*12
            d.rectangle((a,b,a+9,b+9),fill=color)
    cat(d,x,111,step=f%2,scale=1,face_right=False)
    frames.append(im)
frames[0].save(root/'assets/contributions-walk-forward.gif',save_all=True,append_images=frames[1:],duration=110,loop=0)
readme=root/'README.md';s=readme.read_text()
start='<!-- CONTRIBUTIONS:BEGIN -->';end='<!-- CONTRIBUTIONS:END -->'
s=s.split(start)[0]+start+'\n![Gatito recorriendo contribuciones públicas](assets/contributions-walk-forward.gif)\n'+end+s.split(end)[1]
readme.write_text(s)
