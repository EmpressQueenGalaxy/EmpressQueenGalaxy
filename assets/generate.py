from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math
out=Path(__file__).parent
def cat(draw,x,y,step=0,blink=False,scale=2,face_right=False,breath=0):
    def r(a,b,w,h,color):
        if face_right: a=36-a-w
        draw.rectangle((round(x+a*scale),round(y+b*scale),round(x+(a+w)*scale-1),round(y+(b+h)*scale-1)),fill=color)
    B='#151622';D='#292b3e';P='#df9189'
    r(27,10,5,16,B);r(31,5+step,5,13,B);r(31,1+step,4,6,B)
    r(9,13-breath,23+breath*.5,15+breath,B);r(13,13-breath,15+breath*.5,4,D);r(10,21-breath*.45,19+breath*.5,4,D)
    r(10,26,6,8-step,B);r(20,26,5,7+step,B);r(27,25,5,9-step,B)
    r(0,5,22,19,B);r(2,3,18,5,B);r(0,0,6,9,B);r(16,0,6,9,B);r(2,3,3,5,P);r(17,3,3,5,P);r(2,9,18,3,D)
    if blink:r(4,13,5,2,'#fff1e4');r(14,13,5,2,'#fff1e4')
    else:
        r(4,11,6,7,'#fff1e4');r(14,11,6,7,'#fff1e4');r(7,12,3,5,B);r(17,12,3,5,B)
    r(10,18,3,2,P);r(9,21,5,1,D)
def heart(draw,x,y,size,color):
    shape=('0110110','1111111','1111111','0111110','0011100','0001000')
    for row,line in enumerate(shape):
        for col,pixel in enumerate(line):
            if pixel=='1':
                draw.rectangle((x+col*size,y+row*size,x+(col+1)*size-1,y+(row+1)*size-1),fill=color)

def animated_banner():
    frames=[]
    font=ImageFont.truetype('DejaVuSansMono-Bold.ttf',48)
    for i in range(60):
        im=Image.new('RGB',(720,200),'#ffd2a2');d=ImageDraw.Draw(im)
        for x in range(0,720,24):
            d.rectangle((x,0,x+10,10),fill='#d99588')
            d.rectangle((x,189,x+10,199),fill='#d99588')
        breathe=(1-math.cos(2*math.pi*i/30))/2
        breathe2=(1-math.cos(2*math.pi*(i+7)/30))/2
        cat(d,32,36,scale=4,breath=breathe)
        cat(d,565,60,scale=3,breath=breathe2)
        d.text((360,100),'CAT QUEST',font=font,fill='#373040',anchor='mm')
        for x0,y0,phase,px in [(184,91,0,3),(171,67,15,2),(535,94,9,3),(692,77,25,2)]:
            age=(i+phase)%60
            if age<36:
                y=round(y0-age*1.75)
                x=round(x0+math.sin(age*.21)*3)
                if y>=13:
                    color='#c96379' if age<22 else '#e18e91' if age<29 else '#f2b0a1'
                    heart(d,x,y,px,color)
        frames.append(im)
    frames[0].save(out/'banner-breathing-hearts.gif',save_all=True,append_images=frames[1:],duration=100,loop=0,optimize=True)

def make():
    im=Image.new('RGB',(720,200),'#ffd2a2');d=ImageDraw.Draw(im)
    for x in range(0,720,24):d.rectangle((x,0,x+10,10),fill='#d99588');d.rectangle((x,189,x+10,199),fill='#d99588')
    cat(d,32,36,scale=4);cat(d,565,60,scale=3)
    f=ImageFont.truetype('DejaVuSansMono-Bold.ttf',48)
    d.text((360,100),'CAT QUEST',font=f,fill='#373040',anchor='mm')
    im.save(out/'banner.png')
    frames=[]
    for i,x in enumerate(range(198,-73,-4)):
        img=Image.new('RGB',(200,100),'#ffd2a2');a=ImageDraw.Draw(img);a.rectangle((12,84,188,88),fill='#da9887');cat(a,x,16,i%2,blink=i%23==12,scale=2,face_right=False)
        frames.append(img)
    frames[0].save(out/'cat-walk-forward.gif',save_all=True,append_images=frames[1:],duration=90,loop=0)
if __name__=='__main__':
    make()
    animated_banner()
