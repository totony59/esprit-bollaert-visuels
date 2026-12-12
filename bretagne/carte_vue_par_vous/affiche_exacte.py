# Affiche « La Bretagne vue par vous » sur fond cartographique EXACT (limites officielles des départements)
import sys,json,csv,io
sys.path.insert(0,'bretagne/jeu_carte'); from geo import l93, anneaux
from PIL import Image,ImageDraw,ImageFont
CSV,OUT=sys.argv[1],sys.argv[2]; BANNER=sys.argv[3] if len(sys.argv)>3 else None
S=2;W,H=1080*S,1350*S
SEA=(38,86,140);LAND=(250,243,226);NEIGH=(210,216,222);INK=(20,40,80)
img=Image.new('RGB',(W,H),SEA);d=ImageDraw.Draw(img)
P='bretagne/polices/InterDisplay-';F=lambda w,s:ImageFont.truetype(P+w+'.otf',int(s*S))
X0,X1,Y0,Y1=86000,416000,6640000,6895000
mx,my,mw=0,250*S,W; sc=mw/(X1-X0)
def px(x,y): return (mx+(x-X0)*sc, my+(Y1-y)*sc)
g=json.load(open('bretagne/jeu_carte/departements.geojson'))
cent={}
for f in g['features']:
    br=f['properties']['code'] in ('22','29','35','44','56')
    for poly in anneaux(f['geometry']):
        pts=[px(*l93(p[0],p[1])) for p in poly[0]]
        d.polygon(pts,fill=LAND if br else NEIGH)
for f in g['features']:
    br=f['properties']['code'] in ('22','29','35','44','56')
    for poly in anneaux(f['geometry']):
        pts=[px(*l93(p[0],p[1])) for p in poly[0]]
        d.line(pts+[pts[0]],fill=(120,130,150) if br else (185,190,198),width=(3 if br else 2)*S,joint='curve')
NOMS={'Finistère':(47.95,-3.85),'Côtes-d\'Armor':(48.36,-2.95),'Morbihan':(47.85,-2.80),'Ille-et-Vilaine':(48.05,-1.62),'Loire-Atlantique':(47.42,-1.75)}
fn=F('Bold',30)
for n,(la,lo) in NOMS.items():
    x,y=px(*l93(lo,la)); d.text((x,y),n,font=fn,fill=(150,140,120),anchor='mm')
COL={'Phares':(30,50,140),'Plages et criques':(230,170,30),'Villages':(120,40,110),'Ports':(30,120,200),'Balades et nature':(40,140,70),'Coups de cœur insolites':(210,50,50)}
rows=list(csv.DictReader(io.open(CSV,encoding='utf-8')))
cnt={}
for r in rows:
    c=COL.get(r['Calque'],(0,0,0)); cnt[r['Calque']]=cnt.get(r['Calque'],0)+1
    x,y=px(*l93(float(r['Longitude']),float(r['Latitude']))); R=8*S
    d.ellipse([x-R-3*S,y-R-3*S,x+R+3*S,y+R+3*S],fill='white'); d.ellipse([x-R,y-R,x+R,y+R],fill=c)
# bandeau titre
d.rectangle([0,0,W,250*S],fill=(20,20,22))
d.text((W//2,82*S),'LA BRETAGNE',font=F('ExtraBold',78),fill='white',anchor='mm')
d.text((W//2,168*S),'vue par vous',font=F('ExtraBold',64),fill=(240,196,110),anchor='mm')
d.text((W//2,224*S),f'{len(rows)} lieux choisis par nos abonnés',font=F('Medium',28),fill=(220,220,225),anchor='mm')
# légende
ly=H-190*S; d.rounded_rectangle([40*S,ly,W-40*S,ly+110*S],radius=16*S,fill=(255,255,255))
items=[('Phares','Phares'),('Plages et criques','Plages'),('Villages','Villages'),('Ports','Ports'),('Balades et nature','Balades'),('Coups de cœur insolites','Insolites')]
fl=F('Bold',24)
for i,(k,lab) in enumerate(items):
    cx=40*S+(W-80*S)*(i%3)/3+40*S; cy=ly+32*S+(i//3)*46*S
    d.ellipse([cx-11*S,cy-11*S,cx+11*S,cy+11*S],fill=COL[k]); d.text((cx+22*S,cy),f'{lab} ({cnt.get(k,0)})',font=fl,fill=INK,anchor='lm')
if BANNER:
    d.rounded_rectangle([W-430*S,270*S,W-30*S,350*S],radius=14*S,fill=(200,30,40)); d.text((W-230*S,310*S),BANNER,font=F('ExtraBold',34),fill='white',anchor='mm')
d.rectangle([0,H-70*S,W,H],fill=(20,20,22)); d.text((W//2,H-35*S),'CAP SUR LA BRETAGNE',font=F('ExtraBold',30),fill='white',anchor='mm')
img.resize((1080,1350),Image.LANCZOS).save(OUT)
