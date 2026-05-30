# -*- coding: utf-8 -*-
import swisseph as swe
from datetime import datetime, timedelta, timezone
LAT,LON=51.5074,-0.1278
BST=timezone(timedelta(hours=1))
SIGNS=["Aries","Taurus","Gemini","Cancer","Leo","Virgo","Libra","Scorpio","Sagittarius","Capricorn","Aquarius","Pisces"]
GLY={"Aries":"♈","Taurus":"♉","Gemini":"♊","Cancer":"♋","Leo":"♌","Virgo":"♍","Libra":"♎","Scorpio":"♏","Sagittarius":"♐","Capricorn":"♑","Aquarius":"♒","Pisces":"♓"}
RUL={"Aries":"Mars","Taurus":"Venus","Gemini":"Mercury","Cancer":"Moon","Leo":"Sun","Virgo":"Mercury","Libra":"Venus","Scorpio":"Mars","Sagittarius":"Jupiter","Capricorn":"Saturn","Aquarius":"Saturn","Pisces":"Jupiter"}
DIGN={"Mercury":{"dom":["Gemini","Virgo"],"exalt":"Virgo"},"Venus":{"dom":["Taurus","Libra"],"exalt":"Pisces"},"Jupiter":{"dom":["Sagittarius","Pisces"],"exalt":"Cancer"},"Mars":{"dom":["Aries","Scorpio"],"exalt":"Capricorn","det":["Taurus","Libra"]},"Saturn":{"dom":["Capricorn","Aquarius"],"exalt":"Libra","fall":"Aries"},"Sun":{"dom":["Leo"],"exalt":"Aries"},"Moon":{"dom":["Cancer"],"exalt":"Taurus"}}
PL={"Sun":swe.SUN,"Moon":swe.MOON,"Mercury":swe.MERCURY,"Venus":swe.VENUS,"Mars":swe.MARS,"Jupiter":swe.JUPITER,"Saturn":swe.SATURN,"Uranus":swe.URANUS,"Neptune":swe.NEPTUNE,"Pluto":swe.PLUTO}
def jd(dt):
    u=dt.astimezone(timezone.utc); return swe.julday(u.year,u.month,u.day,u.hour+u.minute/60+u.second/3600)
def L(b,j): return swe.calc_ut(j,b)[0][0]
def spd(b,j): return swe.calc_ut(j,b)[0][3]
def sgn(d): return SIGNS[int(d//30)], d%30
def fmt(d):
    s,deg=sgn(d); dd=int(deg); mm=int((deg-dd)*60); return f"{dd:2d}°{mm:02d}' {s} {GLY[s]}"
def wh(asc,p): return ((int(p//30)-int(asc//30))%12)+1
def mc_at(j): return swe.houses(j,LAT,LON,b'P')[1][1]
# exact MC conj Jupiter
lo=datetime(2026,5,25,16,0,tzinfo=BST); hi=datetime(2026,5,25,16,50,tzinfo=BST)
for _ in range(50):
    mid=lo+(hi-lo)/2
    if mc_at(jd(mid))<L(swe.JUPITER,jd(mid)): lo=mid
    else: hi=mid
T=lo.replace(second=0,microsecond=0)
print(f"=== RECOMMENDED BIRTH: {T:%Y-%m-%d %H:%M} BST  (exalted Jupiter on the MC) ===")
print(f"    = {T.astimezone(timezone.utc):%H:%M} UTC, London 51.51N 0.13W (her body's region)\n")
j=jd(T); c,a=swe.houses(j,LAT,LON,b'P'); asc=a[0]; mc=a[1]
def dig(n,d):
    s=sgn(d)[0]; D=DIGN.get(n,{})
    if s in D.get("dom",[]): return " [domicile]"
    if s==D.get("exalt"): return " [EXALTED]"
    if s in D.get("det",[]): return " [detriment]"
    if s==D.get("fall"): return " [fall]"
    return ""
print(f"  Ascendant : {fmt(asc)}   (ruler {RUL[sgn(asc)[0]]})")
print(f"  Midheaven : {fmt(mc)}\n")
for n,b in PL.items():
    d=L(b,j); rx=" Rx" if spd(b,j)<0 else ""
    print(f"  {n:8s}{fmt(d)}{rx}  house {wh(asc,d):2d}{dig(n,d)}")
def sep(x,y):
    z=abs((x-y)%360); return min(z,360-z)
print("\n  Angularity / key features:")
ang={"ASC":asc,"MC":mc,"DSC":(asc+180)%360,"IC":(mc+180)%360}
for n,b in PL.items():
    d=L(b,j)
    for an,av in ang.items():
        s=sep(d,av)
        if s<6: print(f"    {n} conjunct {an} (orb {s:.1f}°)")
