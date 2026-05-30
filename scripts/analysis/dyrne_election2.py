# -*- coding: utf-8 -*-
import swisseph as swe
from datetime import datetime, timedelta, timezone
LAT,LON=51.5074,-0.1278
BST=timezone(timedelta(hours=1))
SIGNS=["Aries","Taurus","Gemini","Cancer","Leo","Virgo","Libra","Scorpio","Sagittarius","Capricorn","Aquarius","Pisces"]
RUL={"Aries":"Mars","Taurus":"Venus","Gemini":"Mercury","Cancer":"Moon","Leo":"Sun","Virgo":"Mercury","Libra":"Venus","Scorpio":"Mars","Sagittarius":"Jupiter","Capricorn":"Saturn","Aquarius":"Saturn","Pisces":"Jupiter"}
PL={"Sun":swe.SUN,"Moon":swe.MOON,"Mercury":swe.MERCURY,"Venus":swe.VENUS,"Mars":swe.MARS,"Jupiter":swe.JUPITER,"Saturn":swe.SATURN,"Uranus":swe.URANUS,"Neptune":swe.NEPTUNE,"Pluto":swe.PLUTO}
def jd(dt):
    u=dt.astimezone(timezone.utc); return swe.julday(u.year,u.month,u.day,u.hour+u.minute/60+u.second/3600)
def L(b,j): return swe.calc_ut(j,b)[0][0]
def sgn(d): return SIGNS[int(d//30)], d%30
def fmt(d): s,deg=sgn(d); return f"{deg:5.2f} {s}"
def whole_house(asc, plon):
    a=int(asc//30); p=int(plon//30); return ((p-a)%12)+1

# exact VoC start (last Virgo aspect = sextile Jupiter) and Libra ingress
def moon(j): return L(swe.MOON,j)
# ingress Libra
lo=datetime(2026,5,25,15,0,tzinfo=BST); hi=datetime(2026,5,25,16,0,tzinfo=BST)
for _ in range(40):
    mid=lo+(hi-lo)/2
    if moon(jd(mid))//30 < 6: lo=mid
    else: hi=mid
ingress=lo
print(f"Moon enters LIBRA: {ingress:%H:%M:%S} BST")
# VoC start: last exact sextile to Jupiter (22.86 Cancer) at 22.86 Virgo
def sep(a,b):
    d=abs((a-b)%360); return min(d,360-d)
lo=datetime(2026,5,25,1,0,tzinfo=BST); hi=datetime(2026,5,25,3,0,tzinfo=BST)
for _ in range(40):
    mid=lo+(hi-lo)/2
    s=sep(moon(jd(mid)),L(swe.JUPITER,jd(mid)))
    if s>60: lo=mid
    else: hi=mid
print(f"Moon's last Virgo aspect (sextile Jupiter) ~ {lo:%H:%M} BST  => VOID until {ingress:%H:%M}")

# Mercury culmination (MC conj Mercury)
def mc_at(j):
    c,a=swe.houses(j,LAT,LON,b'P'); return a[1]
lo=datetime(2026,5,25,12,0,tzinfo=BST); hi=datetime(2026,5,25,15,0,tzinfo=BST)
for _ in range(40):
    mid=lo+(hi-lo)/2
    if mc_at(jd(mid)) < L(swe.MERCURY,jd(mid)): lo=mid
    else: hi=mid
print(f"Mercury CULMINATES (MC conj Mercury): {lo:%H:%M} BST  (MC {fmt(mc_at(jd(lo)))})")

# sunrise/sunset for planetary hours
def rs(flag):
    res=swe.rise_trans(jd(datetime(2026,5,25,0,0,tzinfo=BST)), swe.SUN, flag, (LON,LAT,0))
    jdt=res[1][0]
    y,m,d,h=swe.revjul(jdt); 
    from datetime import datetime as DT
    hh=int(h); mm=int((h-hh)*60); 
    return DT(y,m,d,hh,mm,tzinfo=timezone.utc).astimezone(BST)
sr=rs(swe.CALC_RISE|swe.BIT_DISC_CENTER); ss=rs(swe.CALC_SET|swe.BIT_DISC_CENTER)
print(f"\nSunrise {sr:%H:%M} BST  Sunset {ss:%H:%M} BST")
# Monday hour ruler sequence starts with Moon at sunrise
seq=["Moon","Saturn","Jupiter","Mars","Sun","Venus","Mercury"]
order=["Sun","Venus","Mercury","Moon","Saturn","Jupiter","Mars"]  # chaldean
# build planetary hours
daylen=(ss-sr); hourlen=daylen/12
print("Day planetary hours (Monday, ruler Moon at sunrise):")
ci=order.index("Moon")
for i in range(12):
    h0=sr+hourlen*i; h1=sr+hourlen*(i+1); ruler=order[(ci+i)%7]
    star=" <<" if ruler in ("Mercury","Jupiter","Venus") else ""
    print(f"  H{i+1:2d} {h0:%H:%M}-{h1:%H:%M}  {ruler}{star}")
# night hours
nl=(sr+timedelta(days=1)-ss) if False else None
print("\n=== CANDIDATE CHARTS (after void, Moon in Libra) ===")
for tstr in ["15:36","16:00","16:30","17:00","18:00","19:00","20:00","21:00","22:00"]:
    h,m=map(int,tstr.split(":"))
    t=datetime(2026,5,25,h,m,tzinfo=BST); j=jd(t)
    c,a=swe.houses(j,LAT,LON,b'P'); asc=a[0]; mc=a[1]
    ar=RUL[SIGNS[int(asc//30)]]
    arpos=L(PL[ar],j); arh=whole_house(asc,arpos)
    # angles: planets within 5° of ASC/DSC/MC/IC
    angles={"ASC":asc,"IC":(mc+180)%360,"DSC":(asc+180)%360,"MC":mc}
    onang=[]
    for n,b in PL.items():
        pl=L(b,j)
        for an,av in angles.items():
            if sep(pl,av)<6: onang.append(f"{n}@{an}")
    print(f"\n{tstr} BST  ASC {fmt(asc)}  MC {fmt(mc)}")
    print(f"   Asc-ruler {ar} {fmt(arpos)} (house {arh})")
    print(f"   Moon house {whole_house(asc,L(swe.MOON,j))}, Mercury house {whole_house(asc,L(swe.MERCURY,j))}, Jupiter house {whole_house(asc,L(swe.JUPITER,j))}, Venus house {whole_house(asc,L(swe.VENUS,j))}")
    print(f"   on angles: {', '.join(onang) if onang else '-'}")
