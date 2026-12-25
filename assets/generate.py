from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math
out=Path(__file__).parent
def cat(draw,x,y,step=0,blink=False,scale=2):
    def r(a,b,w,h,color):
        draw.rectangle((x+a*scale,y+b*scale,x+(a+w)*scale-1,y+(b+h)*scale-1),fill=color)
    B='#151622';D='#292b3e';P='#df9189'
    r(27,10,5,16,B);r(31,5+step,5,13,B);r(31,1+step,4,6,B)
    r(9,13,23,15,B);r(13,13,15,4,D);r(10,21,19,4,D)
    r(10,26,6,8-step,B);r(20,26,5,7+step,B);r(27,25,5,9-step,B)
    r(0,5,22,19,B);r(2,3,18,5,B);r(0,0,6,9,B);r(16,0,6,9,B);r(2,3,3,5,P);r(17,3,3,5,P);r(2,9,18,3,D)
    if blink:r(4,13,5,2,'#fff1e4');r(14,13,5,2,'#fff1e4')
    else:
        r(4,11,6,7,'#fff1e4');r(14,11,6,7,'#fff1e4');r(7,12,3,5,B);r(17,12,3,5,B)
    r(10,18,3,2,P);r(9,21,5,1,D)
def make():
    im=Image.new('RGB',(720,200),'#ffd2a2');d=ImageDraw.Draw(im)
    for x in range(0,720,24):d.rectangle((x,0,x+10,10),fill='#d99588');d.rectangle((x,189,x+10,199),fill='#d99588')
    cat(d,32,36,scale=4);cat(d,565,60,scale=3)
    f=ImageFont.truetype('DejaVuSansMono-Bold.ttf',38);g=ImageFont.truetype('DejaVuSansMono.ttf',17)
    d.text((190,56),'CAT QUEST',font=f,fill='#373040');d.text((190,112),'EmpressQueenGalaxy',font=g,fill='#895b6d');d.text((190,139),'CODE • CREATE • MEOW',font=g,fill='#895b6d')
    im.save(out/'banner.png')
    frames=[]
    for i in range(18):
        img=Image.new('RGB',(200,100),'#ffd2a2');a=ImageDraw.Draw(img);a.rectangle((12,84,188,88),fill='#da9887');cat(a,18+6*i,16,i%2,blink=i==12,scale=2)
        frames.append(img)
    frames[0].save(out/'cat.gif',save_all=True,append_images=frames[1:],duration=100,loop=0)
if __name__=='__main__':make()
