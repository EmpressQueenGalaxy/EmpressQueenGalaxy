from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
OUT=Path(__file__).parent
im=Image.new('RGB',(720,171),'#ffd2a2')
d=ImageDraw.Draw(im)
def rect(x,y,w,h,color):
    d.rectangle((x,y,x+w-1,y+h-1),fill=color)
def text(x,y,t,size,color='#403345',bold=False,anchor='mm'):
    font=ImageFont.truetype('DejaVuSansMono-Bold.ttf' if bold else 'DejaVuSansMono.ttf',size)
    d.text((x,y),t,font=font,fill=color,anchor=anchor)
BG='#ffd2a2'; ink='#3a3040'; shadow='#b77e85'; line='#825f70'
for i in range(0,720,24):
    rect(i,0,10,8,'#d99588');rect(i,163,10,8,'#d99588')
text(159,24,'LENGUAJES',14,ink,True);text(507,24,'HERRAMIENTAS',14,ink,True)
rect(15,38,290,2,shadow);rect(317,38,388,2,shadow)
patterns={
'C++':(["..BBBBB..",".BBBBBBB.","BBBBBBBBB","BBBWWWBBB","BBWBBBBBB","BBWBBWBWB","BBWBBBBBB","BBBWWWBBB",".BBBBBBB.","..BBBBB.."],{'B':'#507baa','W':'#f7ead5'}),
'Scala':([".RRRRRR..","RRRRRRRR.","RRRRRRRR.","..RRRRRR.","RRRRRRRR.","RRRRRRRR.","..RRRRRR.","RRRRRRRR.","RRRRRRRR.","........."],{'R':'#d75d62'}),
'Kotlin':(["OOOOOPPPP","OOOOPPPP.","OOOPPPP..","OOPPPP...","OPPPP....","PPPP.....","PPPPP....","PPPPPP...","PPPPPPP..","PPPPPPPP."],{'O':'#e99b69','P':'#9979ba'}),
'Android':([".G.....G.","..G...G..",".GGGGGGG.","GGGGGGGGG","GGWGGGWGG","GGGGGGGGG",".........","GGGGGGGGG","GGGGGGGGG",".GGGGGGG."],{'G':'#79a884','W':'#f9ead1'}),
'Git':(["....O....","...OOO...","..OOOOO..",".OOOOOOO.","OOOWOOOOO",".OOWOWOO.","..OWOOO..","...WOO...","....O...."],{'O':'#d77b62','W':'#fae6cc'}),
'Godot':([".B.BBB.B.","BBBBBBBBB","BBBBBBBBB","BBWBBB WBB".replace(' ',''),"BBWBBB WBB".replace(' ',''),"BBBBBBBBB","BWWWWWWWB","BWBWBWBWB",".BBBBBBB."],{'B':'#699fbd','W':'#fce6ce'}),
'Figma':([".RRROOO..","RRRROOOO.","RRRROOOO.",".RRROOO..",".PPPCCC..","PPPPCCCC.","PPPPCCCC.",".PPPCCC..",".GGG.....","GGGG.....","GGGG.....",".GGG....."],{'R':'#db7068','O':'#f0a77e','P':'#9a78bf','C':'#699fbd','G':'#86b592'})
}
names=['C++','Scala','Kotlin','Android','Git','Godot','Figma']
for i,name in enumerate(names):
    x=15+i*99+(6 if i>=3 else 0)
    rect(x+3,48,91,106,shadow);rect(x,45,91,106,line);rect(x+3,48,85,100,'#f6dfbe')
    # Pixel slot corners and inner panel
    rect(x+3,48,7,3,'#f5b98f');rect(x+81,48,7,3,'#f5b98f')
    rect(x+9,56,73,62,'#e9b59f');rect(x+12,59,67,56,'#f5c9a5')
    rows,colors=patterns[name];scale=4
    w=max(map(len,rows))*scale; h=len(rows)*scale
    xx=x+(91-w)//2;yy=87-h//2
    for j,row in enumerate(rows):
        for k,ch in enumerate(row):
            if ch in colors:rect(xx+k*scale,yy+j*scale,scale,scale,colors[ch])
    text(x+45,132,name,14,ink,True)
im.save(OUT/'skill-inventory.png')
slugs=['cpp','scala','kotlin','android','git','godot','figma']
for i,slug in enumerate(slugs):
    x=15+i*99+(6 if i>=3 else 0)
    im.crop((x,45,x+95,154)).save(OUT/f'skill-{slug}.png')

