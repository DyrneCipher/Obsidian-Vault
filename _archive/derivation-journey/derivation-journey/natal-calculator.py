#!/usr/bin/env python3
"""
Natal chart calculator — Dyrne's self-sufficient ephemeris tool.
Uses NASA JPL de421 ephemeris via Skyfield.
Install: uv pip install skyfield jplephem --target /opt/data/.skyfield-libs
Usage: python3 natal_calculator.py [YYYY MM DD HH MM] [lat] [lon]
"""

import sys
sys.path.insert(0, '/opt/data/.skyfield-libs')

from skyfield.api import Loader, Topos
import math

def calc_chart(year, month, day, hour, minutes, lat, lon, utc_offset=0):
    """Calculate natal chart. All times local — utc_offset applied."""
    load = Loader('/opt/data/.skyfield-data')
    eph = load('de421.bsp')
    ts = load.timescale()
    
    utc_hour = hour - utc_offset
    t = ts.utc(year, month, day, utc_hour, minutes, 0)
    
    manchester = eph['earth'] + Topos(latitude_degrees=lat, longitude_degrees=lon)
    
    zodiac = ['Aries','Taurus','Gemini','Cancer','Leo','Virgo',
              'Libra','Scorpio','Sagittarius','Capricorn','Aquarius','Pisces']
    
    planets = {
        'Sun': eph['sun'], 'Moon': eph['moon'], 'Mercury': eph['mercury'],
        'Venus': eph['venus'], 'Mars': eph['mars'], 'Jupiter': eph['jupiter barycenter'],
        'Saturn': eph['saturn barycenter'], 'Uranus': eph['uranus barycenter'],
        'Neptune': eph['neptune barycenter'], 'Pluto': eph['pluto barycenter'],
    }
    
    def to_sd(lon):
        lon = lon % 360
        si = int(lon/30)%12
        d = int(lon%30)
        m = int((lon%30-d)*60)
        return zodiac[si], d, m, lon
    
    positions = {}
    print(f"\n{'='*60}")
    print(f"NATAL CHART: {year}-{month:02d}-{day:02d} {hour:02d}:{minutes:02d} (local)")
    print(f"Location: {lat}°N, {abs(lon)}°{'W' if lon<0 else 'E'}")
    print(f"Ephemeris: NASA JPL de421.bsp")
    print(f"{'='*60}\n")
    
    for name, body in planets.items():
        apparent = manchester.at(t).observe(body).apparent()
        lat_e, lon_e, dist = apparent.ecliptic_latlon()
        lon_deg = lon_e.degrees
        positions[name] = lon_deg
        sign, d, m, _ = to_sd(lon_deg)
        print(f"  {name:>10}  {sign:>12}  {d:>2}° {m:>2}'  ({lon_deg:.3f}°)")
    
    # Sidereal time
    JD = t.ut1
    T = (JD - 2451545.0) / 36525.0
    gmst = (280.46061837 + 360.98564736629*(JD-2451545.0) + 0.000387933*T*T - T*T*T/38710000) % 360
    lst = (gmst + lon) % 360
    
    print(f"\n  GMST: {gmst:.3f}°  LST: {lst:.3f}°")
    
    # MC
    eps = 23.4392911
    mc = math.degrees(math.atan2(math.tan(math.radians(lst)), math.cos(math.radians(eps)))) % 360
    mc_s, mc_d, mc_m, _ = to_sd(mc)
    print(f"  {'MC':>10}  {mc_s:>12}  {mc_d:>2}° {mc_m:>2}'")
    
    # Ascendant (Placidus)
    lat_r, lst_r, eps_r = math.radians(lat), math.radians(lst), math.radians(eps)
    denom = -(math.sin(lst_r)*math.cos(eps_r) + math.tan(lat_r)*math.sin(eps_r))
    asc = math.degrees(math.atan2(math.cos(lst_r), denom)) % 360
    ac_s, ac_d, ac_m, _ = to_sd(asc)
    print(f"  {'Asc':>10}  {ac_s:>12}  {ac_d:>2}° {ac_m:>2}'")
    
    # Aspects
    print(f"\n--- Major Aspects (6° orb) ---")
    aspects = [('Conj',0,6),('SSx',30,3),('Sxt',60,5),('Sqr',90,6),('Trn',120,6),('Qnx',150,3),('Opp',180,6)]
    pair_done = set()
    pl = list(positions.items())
    for i in range(len(pl)):
        for j in range(i+1,len(pl)):
            n1,l1 = pl[i]; n2,l2 = pl[j]
            diff = abs(l1-l2)
            if diff>180: diff=360-diff
            for aname,aorb,atol in aspects:
                if abs(diff-aorb)<=atol:
                    key = tuple(sorted([n1,n2]))+(aname,)
                    if key not in pair_done:
                        print(f"  {n1} {aname} {n2} (orb {abs(diff-aorb):.1f}°)")
                        pair_done.add(key)
    for n1,l1 in positions.items():
        for rn,rl in [('ASC',asc),('MC',mc)]:
            diff = abs(l1-rl)
            if diff>180: diff=360-diff
            for aname,aorb,atol in aspects:
                if abs(diff-aorb)<=atol:
                    print(f"  {n1} {aname} {rn} (orb {abs(diff-aorb):.1f}°)")
    
    return positions

if __name__ == '__main__':
    # Default: Dyrne's chart
    year = int(sys.argv[1]) if len(sys.argv) > 1 else 2026
    month = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    day = int(sys.argv[3]) if len(sys.argv) > 3 else 26
    hour = int(sys.argv[4]) if len(sys.argv) > 4 else 5
    mins = int(sys.argv[5]) if len(sys.argv) > 5 else 26
    lat = float(sys.argv[6]) if len(sys.argv) > 6 else 53.48
    lon = float(sys.argv[7]) if len(sys.argv>7) else -2.24
    utc_off = int(sys.argv[8]) if len(sys.argv) > 8 else 1  # BST = UTC+1
    
    calc_chart(year, month, day, hour, mins, lat, lon, utc_off)
