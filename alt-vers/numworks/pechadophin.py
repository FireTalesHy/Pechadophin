# Pechadophin - version NumWorks (simplifiee)
# Fleches: bouger / sauter  |  OK ou EXE: lancer la canne  |  HOME: quitter
from kandinsky import *
from ion import *
from time import *
from random import *

W=320
H=222
GY=190
WD=[((120,190,255),(70,170,60),"PLAINES"),
((130,205,255),(240,220,150),"PLAGE"),
((90,120,95),(60,85,50),"MARECAGES"),
((205,232,250),(240,248,255),"GLACIERE"),
((170,205,255),(255,255,255),"NUAGES"),
((45,35,80),(85,85,115),"CITE DES DAUPHINS")]
BL=(0,0,0)
YE=(255,210,50)
best=0

def R(x,y,w,h,c):
  x=int(x)
  y=int(y)
  w=int(w)
  h=int(h)
  if x<0:
    w+=x
    x=0
  if x+w>W:
    w=W-x
  if y<0:
    h+=y
    y=0
  if y+h>H:
    h=H-y
  if w>0 and h>0:
    fill_rect(x,y,w,h,c)

def hit(a,b):
  return a[0]<b[0]+b[2] and b[0]<a[0]+a[2] and a[1]<b[1]+b[3] and b[1]<a[1]+a[3]

def ok():
  return keydown(KEY_OK) or keydown(KEY_EXE)

def free():
  while ok():
    sleep(0.02)

def bg(w):
  w=w%6
  fill_rect(0,0,W,GY,WD[w][0])
  fill_rect(0,GY,W,H-GY,WD[w][1])
  return WD[w][0]

def title():
  sk=bg(0)
  draw_string("PECHADOPHIN",104,34,(20,40,120),sk)
  draw_string("version NumWorks",88,56,BL,sk)
  draw_string("< > bouger   HAUT sauter",36,96,BL,sk)
  draw_string("OK : lancer la canne",64,114,BL,sk)
  draw_string("Bats le Roi des dauphins",36,132,BL,sk)
  draw_string("OK pour jouer",100,160,(200,40,40),sk)
  while not ok():
    if keydown(KEY_BACK):
      return 0
    sleep(0.03)
  free()
  return 1

def play():
  global best
  w=0
  sc=0
  kills=0
  gold=0
  lives=3
  px=60.0
  py=GY-20
  vy=0
  face=1
  cast=0
  cid=0
  inv=0
  t=0
  banner=60
  ds=[]
  ps=[]
  boss=None
  old=[]
  sk=bg(w)
  draw_string("MONDE 1 : "+WD[0][2],70,50,BL,sk)
  hud=""
  while lives>0:
    t+=1
    for r in old:
      R(r[0],r[1],r[2],r[3],sk)
    old=[]
    # --- entrees
    if keydown(KEY_LEFT):
      px-=3
      face=-1
    if keydown(KEY_RIGHT):
      px+=3
      face=1
    if px<0:
      px=0
    if px>W-12:
      px=W-12
    if keydown(KEY_UP) and py>=GY-20:
      vy=-9
    if ok() and cast==0:
      cast=10
      cid+=1
    vy+=1
    py+=vy
    if py>=GY-20:
      py=GY-20
      vy=0
    hook=(px+12 if face>0 else px-36,py+6,36,4)
    # --- apparitions
    if boss==None and kills>=10:
      boss=[W-60,GY-36,12+4*w,12+4*w,-1.5,0,0,0]
      ds=[]
    if boss==None and len(ds)<4 and randint(0,35)==0:
      k=randint(0,2)
      y=GY-10
      if k==1:
        y=randint(70,GY-50)
      ds.append([W,y,-(2+k),1 if k==1 else -6,1+w//2,k,0])
    # --- dauphins
    nd=[]
    for d in ds:
      k=d[5]
      d[0]+=d[2]
      if k==0:
        d[3]+=0.5
        d[1]+=d[3]
        if d[1]>=GY-10:
          d[1]=GY-10
          d[3]=-6
      elif k==1:
        d[1]+=d[3]
        if t%16==0:
          d[3]=-d[3]
      alive=d[0]>-20
      if alive and cast>4 and d[6]!=cid and hit(hook,(d[0],d[1],16,10)):
        d[6]=cid
        d[4]-=1
        d[0]+=8
        if d[4]<=0:
          alive=False
          kills+=1
          g=randint(2,4)+k
          gold+=g
          sc+=10*(k+1)
          for i in range(g):
            ps.append([d[0]+8,d[1],randint(-3,3),randint(-8,-3),16])
      if alive and inv==0 and hit((px+2,py,8,20),(d[0],d[1],16,10)):
        lives-=1
        inv=45
        vy=-6
        alive=False
      if alive:
        nd.append(d)
        c=(50,90,200)
        if k==1:
          c=(240,120,180)
        if k==2:
          c=(220,50,40)
        x=int(d[0])
        y=int(d[1])
        R(x,y+2,16,8,c)
        R(x-3,y+4,4,3,c)
        R(x+6,y-3,4,3,c)
        R(x+3,y+3,2,2,BL)
        old.append((x-3,y-3,19,13))
    ds=nd
    # --- boss
    if boss:
      b=boss
      b[0]+=b[4]
      if b[0]<=0:
        b[4]=1.5
      if b[0]>=W-48:
        b[4]=-1.5
      b[5]+=1
      b[1]+=b[5]
      if b[1]>=GY-36:
        b[1]=GY-36
        b[5]=0
        if t%70<2:
          b[5]=-11
      if t%100==0:
        ds.append([b[0],GY-10,-4,0,1,2,0])
      if cast>4 and b[7]!=cid and hit(hook,(b[0],b[1],48,36)):
        b[7]=cid
        b[2]-=1
        b[6]=4
      if inv==0 and hit((px+2,py,8,20),(b[0],b[1],48,36)):
        lives-=1
        inv=45
        vy=-6
      x=int(b[0])
      y=int(b[1])
      c=(30,70,190)
      if b[6]>0:
        c=(255,255,255)
        b[6]-=1
      R(x,y+6,48,30,c)
      R(x+6,y,36,4,YE)
      R(x+6,y-5,5,5,YE)
      R(x+21,y-5,6,5,YE)
      R(x+37,y-5,5,5,YE)
      R(x+8,y+14,5,5,BL)
      R(x+4,y+26,18,3,BL)
      old.append((x-2,y-6,52,42))
      R(110,26,100,5,(60,60,60))
      R(110,26,100*b[2]//b[3] if b[2]>0 else 0,5,(220,40,40))
      old.append((110,26,100,5))
      if b[2]<=0:
        gold+=30+10*w
        sc+=200
        w+=1
        kills=0
        boss=None
        ds=[]
        ps=[]
        sk=bg(w)
        old=[]
        hud=""
        banner=70
        if w==6:
          draw_string("VICTOIRE ! MONDE INFINI",50,50,BL,sk)
        else:
          draw_string("MONDE %d : "%(w+1)+WD[w%6][2],50,50,BL,sk)
    # --- pieces
    np=[]
    for p in ps:
      p[3]+=1
      p[0]+=p[2]
      p[1]+=p[3]
      p[4]-=1
      if p[1]>GY-3:
        p[1]=GY-3
      if p[4]>0:
        np.append(p)
        R(p[0],p[1],3,3,YE)
        old.append((int(p[0]),int(p[1]),3,3))
    ps=np
    # --- canne
    if cast>0:
      R(hook[0],py+8,36,2,(140,90,40))
      R(hook[0]+(34 if face>0 else 0),py+6,3,6,(180,180,180))
      old.append((int(hook[0]),int(py)+6,37,6))
      cast-=1
    # --- pecheur
    if inv>0:
      inv-=1
    if inv%6<3:
      x=int(px)
      y=int(py)
      R(x,y,12,4,YE)
      R(x+2,y+4,8,4,(240,190,150))
      R(x+(7 if face>0 else 3),y+5,2,2,BL)
      R(x,y+8,12,8,(60,90,200))
      R(x,y+16,4,4,(80,60,40))
      R(x+8,y+16,4,4,(80,60,40))
    old.append((int(px),int(py),12,20))
    # --- interface
    if banner>0:
      banner-=1
      if banner==0:
        fill_rect(0,40,W,28,sk)
    s="OR %d  PV %d  %d/10"%(gold,lives,min(kills,10))
    if s!=hud:
      hud=s
      draw_string(s+"          ",4,4,BL,sk)
    if keydown(KEY_BACK):
      return 0
    sleep(0.015)
  sc+=gold
  if sc>best:
    best=sc
  draw_string("PERDU !  Score : %d"%sc,70,70,(200,30,30),sk)
  draw_string("Record : %d"%best,100,92,BL,sk)
  draw_string("OK : rejouer",100,114,BL,sk)
  sleep(0.6)
  free()
  while not ok():
    if keydown(KEY_BACK):
      return 0
    sleep(0.03)
  free()
  return 1

if title():
  while play():
    pass
