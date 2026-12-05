import sys,json,math
sys.path.insert(0,'bretagne/jeu_carte'); from geo import l93, anneaux
from PIL import Image,ImageDraw,ImageFont
S=2;W,H=1080*S,1350*S
CR=(244,239,228);NAVY=(20,40,80);INK=(25,25,30)
img=Image.new('RGB',(W,H),CR);d=ImageDraw.Draw(img)
P='bretagne/polices/InterDisplay-';F=lambda w,s:ImageFont.truetype(P+w+'.otf',int(s*S))
X0,X1,Y0,Y1=96000,406000,6646000,6889000
mx,my,mw=10*S,262*S,1060*S; sc=mw/(X1-X0); mh=(Y1-Y0)*sc
def px(x,y): return (mx+(x-X0)*sc, my+(Y1-y)*sc)
g=json.load(open('bretagne/jeu_carte/departements.geojson'))
for f in g['features']:
    br=f['properties']['code'] in ('22','29','35','44','56')
    for poly in anneaux(f['geometry']):
        pts=[px(*l93(p[0],p[1])) for p in poly[0]]
        d.polygon(pts,fill=(255,255,255) if br else (226,222,212),outline=(150,160,175) if br else (205,200,190),width=3*S if br else 2*S)
d.rectangle([0,0,W,250*S],fill=(20,20,22))
d.text((W//2,70*S),'ILS ONT FAIT BRILLER',font=F('ExtraBold',62),fill='white',anchor='mm')
d.text((W//2,150*S),'LA BRETAGNE',font=F('ExtraBold',72),fill=(240,196,110),anchor='mm')
d.text((W//2,212*S),'Nés en Bretagne · épisode 2/5 : le sport',font=F('Medium',28),fill=(220,220,225),anchor='mm')
d.rectangle([0,250*S,W,256*S],fill=(30,78,121))
W_=(255,255,255)
M=[("Bernard Hinault",48.484,-2.633,(30, 120, 70),W_,"Yffiniac · vélo"),("Louison Bobet",48.189,-2.193,(30, 120, 70),W_,"Saint-Méen-le-Grand · vélo"),
("Warren Barguil",47.805,-3.278,(30, 120, 70),W_,"Hennebont · vélo"),("Cyrille Guimard",47.178,-1.623,(30, 120, 70),W_,"Bouguenais · vélo"),
("Lucien Petit-Breton",47.541,-1.886,(30, 120, 70),W_,"Plessé · vélo"),("Yoann Gourcuff",47.745,-3.426,(30, 78, 160),W_,"Ploemeur · foot"),
("Paul Le Guen",47.996,-4.102,(30, 78, 160),W_,"Quimper · foot"),("Stéphane Guivarc'h",47.873,-3.918,(30, 78, 160),W_,"Concarneau · foot"),
("Mickaël Landreau",46.993,-1.809,(30, 78, 160),W_,"Machecoul · foot"),("Éric Tabarly",47.218,-1.554,(20, 40, 80),W_,"Nantes · voile"),
("Michel Desjoyeaux",47.873,-3.918,(20, 40, 80),W_,"Concarneau · voile"),("Thomas Coville",48.112,-1.680,(20, 40, 80),W_,"Rennes · voile"),
("Pierre-Ambroise Bosse",47.218,-1.554,(200, 90, 30),W_,"Nantes · athlétisme"),
]
fb=F('ExtraBold',20); fs=F('Medium',13)
pts=[px(*l93(lo,la)) for _,la,lo,*_ in M]
ymax=my+mh
placed=[]
def ok(b):
    x0,y0,x1,y1=b
    if x0<8*S or x1>W-8*S or y0<262*S or y1>ymax: return False
    for q in placed:
        if not (x1+6*S<q[0] or x0-6*S>q[2] or y1+6*S<q[1] or y0-6*S>q[3]): return False
    for (px_,py_) in pts:
        if x0-8*S<px_<x1+8*S and y0-8*S<py_<y1+8*S: return False
    return True
L=[]
order=sorted(range(len(M)),key=lambda i:-sum(1 for p in pts if math.dist(p,pts[i])<120*S))
for i in order:
    n,la,lo,bg,fg,v=M[i]; x,y=pts[i]
    bw=max(fb.getlength(n),fs.getlength(v))+20*S; bh=42*S
    best=None
    for r in range(35,600,8):
        for k in range(36):
            a=2*math.pi*k/36; cx=x+r*S*math.cos(a); cy=y+r*S*math.sin(a)*0.8
            b=(cx-bw/2,cy-bh/2,cx+bw/2,cy+bh/2)
            if ok(b): best=b;break
        if best: break
    assert best,M[i][0]
    placed.append(best); L.append((i,best))
for i,b in L:
    x,y=pts[i]; cx,cy=(b[0]+b[2])/2,(b[1]+b[3])/2
    d.line([x,y,cx,cy],fill=(130,140,155),width=2*S)
for i,b in L:
    n,la,lo,bg,fg,v=M[i]; cx,cy=(b[0]+b[2])/2,(b[1]+b[3])/2
    d.rounded_rectangle(b,radius=9*S,fill=bg,outline='white',width=2*S)
    d.text((cx,cy-6*S),n,font=fb,fill=fg,anchor='mm'); d.text((cx,cy+12*S),v,font=fs,fill=fg,anchor='mm')
for x,y in pts:
    r=6*S; d.ellipse([x-r,y-r,x+r,y+r],fill=NAVY,outline='white',width=2*S)
by=ymax+12*S
d.rounded_rectangle([60*S,by,W-60*S,by+80*S],radius=14*S,fill=(20,40,80))
d.text((W//2,by+24*S),"LANDIVISIAU, LA PÉPINIÈRE !",font=F('ExtraBold',22),fill=(240,196,110),anchor='mm')
d.text((W//2,by+55*S),"Armel Le Cléac'h · Jérémie Beyou (voile) · David Gaudu (vélo)",font=F('Bold',24),fill='white',anchor='mm')
d.text((W//2,H-110*S),"Qui manque ? Dites-le en commentaire !",font=F('Bold',34),fill=NAVY,anchor='mm')
d.rectangle([0,H-70*S,W,H],fill=(20,20,22))
d.text((W//2,H-35*S),'CAP SUR LA BRETAGNE',font=F('ExtraBold',30),fill='white',anchor='mm')
img.resize((1080,1350),Image.LANCZOS).save(sys.argv[1]); print(round(ymax/S))
