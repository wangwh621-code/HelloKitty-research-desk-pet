from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parent.parent
TARGET=ROOT/'assets'/'generated'
STATES=('idle','hover','dragging','working','bored','permission','completed','failed','closing')
LABELS={'slides':'PPT','literature':'PDF','writing':'DOC','data':'DATA','experiment':'LAB',
        'code':'CODE','figures':'FIG','submission':'REV','planning':'PLAN','break':'CAFE'}
ICONS={'idle':'','hover':'HI','dragging':'MOVE','working':'...','bored':'Z','permission':'?',
       'completed':'OK','failed':'!','closing':'BYE',**LABELS}

def record(name):
    folder=TARGET/'frames'/name
    folder.mkdir(parents=True,exist_ok=True)
    for index,offset in enumerate((0,-3,-7,-3)):
        im=Image.new('RGBA',(320,320))
        draw=ImageDraw.Draw(im)
        x,y=160,145+offset
        ink='#584e68'
        draw.rounded_rectangle((x-75,y-65,x+75,y+52),30,fill='#fff1de',outline=ink,width=5)
        draw.rounded_rectangle((x-53,y+46,x+53,y+94),16,fill='#e6d6f5',outline=ink,width=5)
        draw.line((x,y-62,x,y-79),fill=ink,width=5)
        draw.ellipse((x-8,y-91,x+8,y-75),fill='#f5aebb',outline=ink,width=3)
        for eye in (x-26,x+26):
            if index==2 and name in {'idle','bored'}:
                draw.line((eye-5,y-14,eye+5,y-14),fill=ink,width=4)
            else:
                draw.ellipse((eye-5,y-21,eye+5,y-8),fill=ink)
        if ICONS[name]:
            draw.text((x,y+69),ICONS[name],anchor='mm',font=ImageFont.load_default(19),fill=ink)
        im.save(folder/f'{index:03}.png')
    return {'frames':[f'frames/{name}/{i:03}.png' for i in range(4)],'durationsMs':[340,120,200,120],
            'loop':name not in {'completed','failed','closing'}}

if __name__=='__main__':
    manifest={'name':'Research Desk Pet','sourceOnly':True,'canvas':[320,320],
              'states':{name:record(name) for name in STATES},
              'taskThemes':{name:record(name) for name in LABELS}}
    (TARGET/'asset-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
