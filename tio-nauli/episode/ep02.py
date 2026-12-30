"""Ep 02 - The Shadow Game. Dibaca oleh animasi.py (E, hop, squash, math sudah tersedia)."""
JUDUL="The Shadow Game"
DUR=26.0
NARASI="ep02-vo.mp3"
MUSIK="musik-01.mp3"
LATAR="latar-halaman.png"
T="pose-tio-1.png";N="pose-nauli-bebek-1.png"
SPRITES={
 "kaget":(T,50,362,40,684,[],.798,""),
 "girang":(T,422,852,30,684,[(592,179,19,14,-8),(667,164,18,15,-12)],.798,"lambai"),
 "bingung":(T,918,1228,48,684,[(1025,209,18,17,10),(1100,232,20,13,10)],.798,""),
 "tawa":(N,148,412,16,706,[(260,125,17,14,12),(331,143,18,13,12)],.983,""),
 "tunjuk":(N,522,852,24,706,[(698,131,17,14,14),(767,153,18,13,12)],.983,"tunjuk"),
 "bebek":(N,982,1142,414,698,[],.722,""),
}
TEKS=[
 (0.5,1.4,'Whoa!'),
 (1.5,2.55,'Who is that?'),
 (3.72,5.3,"It's Tio's shadow!"),
 (5.45,8.95,'In the morning, it is\\Nlong, long, LONG!'),
 (9.18,10.15,'Tio hops.'),
 (10.3,11.7,'The shadow\\Nhops too!'),
 (11.88,12.75,'But later...'),
 (12.98,13.6,'Look!'),
 (13.74,15.05,"Now it's tiny!"),
 (15.22,16.2,'Where did it go?'),
 (16.4,18.2,'The sun climbed\\Nup high.'),
 (18.45,20.4,'Low sun,\\Nlong shadow.'),
 (20.75,22.45,'High sun,\\Nlittle shadow.'),
 (22.7,25.3,'See you tomorrow,\\Nlong shadow!'),
]
def sfx(add,tone):
    for a in(2.62,11.95,16.25):add(a,tone(420,900,.12,3),.16)
    for a,f in((6.55,330),(7.2,415),(7.85,494)):add(a,tone(f,f*1.35,.3,3),.15)
    for a in(9.22,10.36,10.95,22.8,23.4,24.0):add(a,tone(260,620,.22,3),.13)
    add(12.0,tone(980,300,1.6,1,.1),.10);add(20.5,tone(980,300,.95,1,.1),.10)
    for a in(13.7,21.5):
        for i,f in enumerate((1568,1976,2349)):add(a+i*.07,tone(f,f,.5,6,.1),.07)
def sunpos(day):
    a=day; return 255+130*a, 1000-440*math.sin(a*math.pi/2)
def state(t):
    # day 0 pagi .. 1 siang
    if t<18.25:day=E(11.9,13.75,t)
    else:day=E(20.45,21.5,t)
    k=1.25*(1-day)+.13*day
    if 5.35<=t<9.05:
        k=.42
        for a in(6.55,7.2,7.85):k+=.33*(1-math.exp(-max(0,t-a)*7)*math.cos(max(0,t-a)*16)) if t>a else 0
    A=[]
    fy=1850
    if t<5.35:
        A=[('kaget',540,fy,0,squash(t,[2.62]),1)]
        k=1.45+.06*math.sin(t*2.2)
        if t<2.4:cam=(540+18*math.sin(t*1.3),2390-40*E(0,2.4,t),1.72+.1*E(0,2.4,t))
        u=E(2.4,3.2,t)
        if t>=2.4:cam=(540,2350+(1840-2350)*u,1.82+(1.12-1.82)*u-.03*E(3.2,5.3,t))
    elif t<9.05:
        A=[('tawa',300,fy-40,0,0,1),('kaget',690,fy,0,0,1),('bebek',930,fy+40,hop(t,8.15,.4,60),0,1)]
        cam=(540,1775,1.0+.03*E(5.35,9,t))
    elif t<11.75:
        ev=[(9.22,.62,150),(10.36,.52,130),(10.95,.52,130)]
        j=sum(hop(t,*e) for e in ev);dj=sum(hop(t,a+.18,d*.8,h*.6) for a,d,h in ev)
        A=[('girang',480,fy,j,squash(t,[9.05]+[a+d for a,d,_ in ev if t>=a+d]),1),('bebek',850,fy+30,dj,0,1)]
        cam=(560,1780,1.1)
    elif t<16.25:
        A=[('bingung',560,fy,0,squash(t,[11.95]),1),('bebek',850,fy+30,hop(t,14.0,.35,50)+hop(t,14.4,.35,50),0,1)]
        cam=(540,1580+190*E(12.9,14.2,t),1.0+.22*E(12.9,14.6,t))
    elif t<18.25:
        A=[('tunjuk',620,fy,0,squash(t,[16.25]),1),('bebek',250,fy+30,0,0,1)]
        cam=(540,1330-240*E(16.3,17.5,t),1.0)
    else:
        w=t>22.6
        j=sum(hop(t,a,.5,h) for a,h in((22.8,120),(23.4,120),(24.0,120))) if w else 0
        jn=sum(hop(t,a+.12,.5,h) for a,h in((22.8,70),(23.4,70),(24.0,70))) if w else 0
        jd=sum(hop(t,a+.25,.4,h) for a,h in((22.8,80),(23.4,80),(24.0,80))) if w else 0
        A=[('tawa',290,fy-40,jn,0,1),('girang',680,fy,j,squash(t,[24.5]) if w else 0,1),('bebek',950,fy+40,jd,0,1)]
        cam=(540,1650-560*E(20.4,21.4,t)+520*E(22.45,23.0,t),1.0+.1*E(22.45,23.2,t))
    return day,k,A,cam
