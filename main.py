#!/usr/bin/env python3
"""Tiny flour-dusted kitchen robot proudly holds up a hilariously lopsided sourdough loaf."""
import os, struct, zlib, math

W = 1024; H = 1024
fb = bytearray(W * H * 3)

CHAR=(34,34,42); WALL=(250,232,198); WALLD=(226,198,158); VIGN=(238,214,176)
WAINS=(146,172,150); OAK=(198,150,92); OAKD=(148,106,64); FLOOR=(212,168,116)
WHITE=(253,251,247); BOT=(242,246,252); BOTS=(206,218,234)
CRUST=(196,122,52); CRUSTD=(126,70,28); CRUSTL=(248,206,140)
AMBER=(255,174,70); PINK=(248,154,148); SKY=(64,92,142); WOOD=(150,102,64)
BURLAP=(216,196,156); CREAM=(240,226,196); COPPER=(188,122,78)
STEEL=(146,160,178); TEAL=(150,180,178); GLOW=(255,242,206)

def rect(x0,y0,x1,y1,c):
    x0=max(0,int(x0)); x1=min(W,int(x1)); y0=max(0,int(y0)); y1=min(H,int(y1))
    if x1<=x0 or y1<=y0: return
    row=bytes(c)*(x1-x0); n=len(row)
    for y in range(y0,y1):
        i=(y*W+x0)*3; fb[i:i+n]=row

def ellipse(cx,cy,rx,ry,c):
    if rx<=0 or ry<=0: return
    y0=max(0,int(cy-ry)); y1=min(H,int(cy+ry)+1)
    for y in range(y0,y1):
        t=1.0-((y-cy)/ry)**2
        if t<=0: continue
        dx=rx*math.sqrt(t)
        a=max(0,int(cx-dx)); b=min(W,int(cx+dx)+1)
        if b>a:
            row=bytes(c)*(b-a); i=(y*W+a)*3; fb[i:i+len(row)]=row

def ell(cx,cy,rx,ry,c,ow=12):
    ellipse(cx,cy,rx+ow,ry+ow,CHAR); ellipse(cx,cy,rx,ry,c)

def poly(pts,c):
    n=len(pts); ys=[p[1] for p in pts]
    y0=max(0,int(min(ys))); y1=min(H,int(max(ys))+1)
    for y in range(y0,y1):
        xs=[]
        for i in range(n):
            x1,y1_=pts[i]; x2,y2_=pts[(i+1)%n]
            if (y1_<=y<y2_) or (y2_<=y<y1_):
                xs.append(x1+(y-y1_)*(x2-x1)/(y2_-y1_))
        xs.sort()
        for k in range(0,len(xs)-1,2):
            a=max(0,int(xs[k])); b=min(W,int(xs[k+1])+1)
            if b>a:
                row=bytes(c)*(b-a); i=(y*W+a)*3; fb[i:i+len(row)]=row

def line(x0,y0,x1,y1,w,c):
    dx=x1-x0; dy=y1-y0; L=math.hypot(dx,dy)
    if L<1e-6: return
    r=w*0.5; ux=dx/L; uy=dy/L; r2=r*r
    xa=max(0,int(min(x0,x1)-r-1)); xb=min(W,int(max(x0,x1)+r+2))
    ya=max(0,int(min(y0,y1)-r-1)); yb=min(H,int(max(y0,y1)+r+2))
    for y in range(ya,yb):
        for x in range(xa,xb):
            vx=x-x0; vy=y-y0
            t=vx*ux+vy*uy
            t=0.0 if t<0 else (L if t>L else t)
            ex=vx-ux*t; ey=vy-uy*t
            if ex*ex+ey*ey<=r2:
                i=(y*W+x)*3; fb[i]=c[0]; fb[i+1]=c[1]; fb[i+2]=c[2]

def stroke(pts,w,c):
    for i in range(len(pts)-1):
        line(pts[i][0],pts[i][1],pts[i+1][0],pts[i+1][1],w,c)

# ---------- room ----------
rect(0,0,W,H,WALLD)
ellipse(500,600,470,500,WALL)
ellipse(500,470,300,320,GLOW)
rect(80,78,352,340,WOOD); rect(98,96,334,322,SKY)
rect(206,96,224,322,WOOD); rect(98,200,334,218,WOOD); rect(64,330,366,352,WOOD)
rect(668,148,1000,170,OAK); rect(668,170,680,196,OAKD); rect(936,170,948,196,OAKD)
rect(852,48,986,140,CHAR); rect(858,54,980,134,(196,208,196)); rect(880,84,958,116,(150,176,172))
ell(716,112,30,38,TEAL,9); rect(690,66,742,82,CHAR); rect(696,74,736,86,(120,150,150))
ell(788,120,25,32,(208,166,114),9); rect(768,82,808,94,CHAR); rect(774,88,802,98,(160,120,80))
line(944,170,944,212,10,CHAR); ell(944,256,44,44,COPPER,10); ellipse(944,256,20,20,(160,100,64))
rect(0,622,W,718,WAINS); rect(0,614,W,630,OAKD)
rect(0,718,W,900,OAK); rect(0,718,W,748,OAKD)
rect(0,900,W,H,FLOOR); rect(0,900,W,914,(178,138,96))
ellipse(360,880,80,12,WHITE); ellipse(700,868,64,10,WHITE)
ellipse(226,834,72,30,CREAM); ellipse(226,834,56,20,(250,244,228)); ellipse(306,860,58,12,WHITE)
poly([(832,800),(966,788),(984,890),(848,898)],BURLAP)
stroke([(832,800),(966,788),(984,890),(848,898),(832,800)],10,CHAR)
poly([(840,780),(960,772),(966,804),(838,810)],CREAM)
stroke([(840,780),(960,772),(966,804),(838,810),(840,780)],9,CHAR)
ellipse(904,766,40,20,WHITE); ellipse(866,752,24,14,WHITE)

# ---------- flour clouds behind robot ----------
for cx,cy,r in ((286,430,60),(248,512,52),(330,524,46),(286,374,46),(748,556,48),(776,608,38)):
    ellipse(cx,cy,r,r,WHITE)
ellipse(500,944,272,34,(172,132,88))

# ---------- robot legs & arms ----------
line(460,838,460,898,54,CHAR); line(460,838,460,898,34,STEEL)
line(540,838,540,898,54,CHAR); line(540,838,540,898,34,STEEL)
ell(458,910,64,38,(178,190,204)); ell(542,910,64,38,(178,190,204))
for sx,sy,ex,ey,hx,hy in ((376,620,300,470,352,352),(624,620,700,470,672,360)):
    line(sx,sy,ex,ey,58,CHAR); line(ex,ey,hx,hy,58,CHAR)
    line(sx,sy,ex,ey,36,BOT); line(ex,ey,hx,hy,36,BOT)
    ell(ex,ey,18,18,STEEL,9)

# ---------- robot body ----------
ell(500,720,152,152,BOT); ellipse(534,754,64,56,BOTS)
ellipse(500,746,78,60,CHAR); ellipse(500,746,66,48,AMBER); ellipse(500,756,38,28,(255,232,176))
poly([(500,726),(514,754),(500,776),(486,754)],(255,120,60))
line(404,796,444,796,8,STEEL); line(556,796,596,796,8,STEEL)

# ---------- robot head ----------
ell(500,482,134,130,BOT); ellipse(536,526,50,44,BOTS)
for ex in (450,550):
    ellipse(ex,468,46,56,CHAR); ellipse(ex,468,35,44,(255,255,255))
    ellipse(ex+3,474,19,24,(40,44,58)); ellipse(ex-8,458,9,11,WHITE); ellipse(ex-13,490,5,6,WHITE)
line(398,410,462,384,14,CHAR); line(538,384,602,410,14,CHAR)
ellipse(398,534,22,17,PINK); ellipse(602,534,22,17,PINK)
ellipse(500,556,20,18,CHAR); ellipse(500,560,12,11,(240,128,128))
line(500,354,500,326,12,CHAR); line(500,326,538,292,12,CHAR)
ell(548,284,20,20,AMBER,9); ellipse(542,276,7,6,WHITE)

# ---------- hilariously lopsided sourdough ----------
LOAF=[(496,292,118,84),(396,330,58,46),(574,300,92,64),(634,352,82,54),(700,384,44,34)]
for cx,cy,rx,ry in LOAF: ellipse(cx,cy,rx+13,ry+13,CHAR)
for cx,cy,rx,ry in LOAF: ellipse(cx,cy,rx,ry,CRUST)
ellipse(640,374,70,18,(168,100,46))
poly([(568,268),(612,246),(666,262),(640,296),(590,300)],CRUSTD)
line(448,252,520,224,12,CRUSTD); line(520,224,596,244,12,CRUSTD)
line(466,236,544,210,9,CRUSTL)
for cx,cy,rx,ry in ((470,220,36,18),(536,206,28,15),(610,232,24,13),(402,296,20,13),(600,286,18,11)):
    ellipse(cx,cy,rx,ry,WHITE)
for x,y,r in ((726,414,10),(734,444,8),(740,472,6),(742,496,4)):
    ellipse(x,y,r,r,WHITE)
for cx,cy,r in ((352,168,38),(400,132,28),(320,206,28),(398,196,22),(690,300,26)):
    ellipse(cx,cy,r,r,WHITE)

# ---------- proud gripping mitts (over loaf) ----------
ell(348,350,38,36,BOT); ell(676,360,38,36,BOT)
for x,y in ((336,330),(362,324),(660,336),(690,340)): ellipse(x,y,13,11,WHITE)

# ---------- flour dusting ----------
DUST=[(438,384,32,18),(578,400,24,14),(500,362,18,11),(396,452,15,11),(606,446,15,11),
      (414,616,28,18),(594,632,26,16),(466,826,32,14),(548,828,24,12),
      (324,494,18,12),(678,488,18,12),(368,436,14,10),(652,430,14,10),
      (430,900,22,12),(568,904,20,11),(394,534,18,13),(606,534,18,13)]
for cx,cy,rx,ry in DUST: ellipse(cx,cy,rx,ry,WHITE)
DOTS=[(470,330,7),(532,326,6),(356,620,6),(646,656,7),(430,786,7),(602,796,6),
      (296,520,6),(704,540,6),(480,876,6),(620,876,6),(520,596,5),(450,566,5),
      (410,356,6),(602,366,6),(560,682,5),(470,712,5),(366,552,5),(654,614,5),
      (326,310,5),(722,310,5),(246,626,5),(784,700,5),(884,640,6),(160,700,5)]
for x,y,r in DOTS: ellipse(x,y,r,r,WHITE)

# ---------- PNG out ----------
def save(path):
    raw=bytearray()
    for y in range(H):
        raw.append(0); raw+=fb[y*W*3:(y+1)*W*3]
    comp=zlib.compress(bytes(raw),9)
    def chunk(t,d):
        return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    png=b'\x89PNG\r\n\x1a\n'
    png+=chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))
    png+=chunk(b'IDAT',comp)+chunk(b'IEND',b'')
    with open(path,'wb') as f: f.write(png)

try:
    os.makedirs('/output',exist_ok=True)
    save('/output/entry.png')
except OSError:
    save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'entry.png'))
