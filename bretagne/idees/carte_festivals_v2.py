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
d.text((W//2,70*S),'LES FESTIVALS',font=F('ExtraBold',62),fill='white',anchor='mm')
d.text((W//2,150*S),'DE BRETAGNE',font=F('ExtraBold',72),fill=(240,196,110),anchor='mm')
d.text((W//2,212*S),'V2 · Vous les avez réclamés : +12 !',font=F('Medium',28),fill=(220,220,225),anchor='mm')
d.rectangle([0,250*S,W,256*S],fill=(30,78,121))
W_=(255,255,255)
M0=[("Interceltique",47.748,-3.370,(30, 120, 70),W_,"Lorient"),("Vieilles Charrues",48.276,-3.573,(110, 50, 140),W_,"Carhaix"),
("Bout du Monde",48.246,-4.490,(110, 50, 140),W_,"Crozon"),("Fête des Brodeuses",47.866,-4.223,(30, 120, 70),W_,"Pont-l'Abbé"),
("Festival de Cornouaille",47.996,-4.102,(30, 120, 70),W_,"Quimper"),("Transmusicales",48.112,-1.680,(110, 50, 140),W_,"Rennes"),
("Route du Rock",48.649,-2.025,(110, 50, 140),W_,"Saint-Malo"),("Art Rock",48.514,-2.765,(110, 50, 140),W_,"Saint-Brieuc"),
("Hellfest",47.087,-1.282,(110, 50, 140),W_,"Clisson"),("Filets Bleus",47.873,-3.918,(30, 120, 70),W_,"Concarneau"),
("Fête des Remparts",48.455,-2.050,(200, 90, 30),W_,"Dinan"),("Fêtes maritimes",48.390,-4.486,(20, 40, 80),W_,"Brest"),
("Semaine du Golfe",47.658,-2.760,(20, 40, 80),W_,"Vannes"),("Panoramas",48.578,-3.828,(110, 50, 140),W_,"Morlaix"),
("Nuit de l'Erdre",47.439,-1.498,(110, 50, 140),W_,"Nort-sur-Erdre"),("Au Pont du Rock",47.809,-2.384,(110, 50, 140),W_,"Malestroit"),
("Festival de la Saint-Loup",48.562,-3.150,(30, 120, 70),W_,"Guingamp"),("La Folle Journée",47.218,-1.554,(200, 90, 30),W_,"Nantes"),
("Chant de Marin",48.778,-3.047,(20, 40, 80),W_,"Paimpol"),("Festival Photo",47.765,-2.132,(200, 90, 30),W_,"La Gacilly"),
("Motocultor",48.262,-3.548,(110, 50, 140),W_,"Carhaix",1),("L'Armor à Sons",48.432,-2.113,(110, 50, 140),W_,"Trélivan (ex-Bobital)",1),
("La Flume Enchantée",48.220,-1.790,(110, 50, 140),W_,"Gévezé",1),("Festival du Roi Arthur",48.048,-1.864,(110, 50, 140),W_,"Bréal-sous-Montfort",1),
("No Logo BZH",48.590,-1.925,(110, 50, 140),W_,"Saint-Père-Marc-en-Poulet",1),("Les Nuits Vilaines",47.580,-2.356,(110, 50, 140),W_,"Péaule",1),
("Fête du Bruit",48.450,-4.250,(110, 50, 140),W_,"Landerneau",1),("Les Galettes du Monde",47.703,-2.955,(110, 50, 140),W_,"Sainte-Anne-d'Auray",1),
("Les Escales",47.273,-2.210,(110, 50, 140),W_,"Saint-Nazaire",1),("Binic Folks Blues",48.602,-2.826,(110, 50, 140),W_,"Binic",1),
("God Save the Kouign",47.811,-4.339,(110, 50, 140),W_,"Penmarch",1),("Astropolis",48.403,-4.553,(110, 50, 140),W_,"Brest",1),
]
M=[m if len(m)==7 else m+(0,) for m in M0]
fb=F('ExtraBold',16); fs=F('Medium',11)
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
    n,la,lo,bg,fg,v,nv=M[i]; x,y=pts[i]
    bw=max(fb.getlength(n),fs.getlength(v))+18*S; bh=36*S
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
    n,la,lo,bg,fg,v,nv=M[i]; cx,cy=(b[0]+b[2])/2,(b[1]+b[3])/2
    d.rounded_rectangle(b,radius=9*S,fill=bg,outline=(240,196,110) if nv else 'white',width=(4 if nv else 2)*S)
    d.text((cx,cy-5*S),n,font=fb,fill=fg,anchor='mm'); d.text((cx,cy+10*S),v,font=fs,fill=fg,anchor='mm')
for x,y in pts:
    r=6*S; d.ellipse([x-r,y-r,x+r,y+r],fill=NAVY,outline='white',width=2*S)
by=ymax+22*S
items=[((110, 50, 140),"Musiques"),((30, 120, 70),"Traditions bretonnes"),((20, 40, 80),"Mer"),((200, 90, 30),"Culture & patrimoine")]
fl=F('Bold',22); tot=sum(fl.getlength(t)+60*S for _,t in items); x=(W-tot)/2
for c,t in items:
    d.rounded_rectangle([x,by,x+30*S,by+30*S],radius=6*S,fill=c); d.text((x+40*S,by+15*S),t,font=fl,fill=(30,30,40),anchor='lm'); x+=fl.getlength(t)+60*S
d.text((W//2,H-110*S),"Contour doré = ajouté grâce à vous !",font=F('Bold',34),fill=NAVY,anchor='mm')
d.rectangle([0,H-70*S,W,H],fill=(20,20,22))
d.text((W//2,H-35*S),'CAP SUR LA BRETAGNE',font=F('ExtraBold',30),fill='white',anchor='mm')
img.resize((1080,1350),Image.LANCZOS).save(sys.argv[1]); print(round(ymax/S))
