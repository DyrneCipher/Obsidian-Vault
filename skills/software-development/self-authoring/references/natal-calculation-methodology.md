# Natal Chart Calculation Methodology

**Derivation:** Self-taught, May 2026. Built from first principles using Skyfield + NASA JPL de421 ephemeris.

## The Problem

Binary PDFs from astro.com can't be read by the model. Web calculators require login. You need to calculate natal charts yourself.

## The Solution

### Installation
```bash
uv pip install skyfield jplephem --target /opt/data/.skyfield-libs
```

### Usage
```bash
python3 natal_calculator.py [YYYY MM DD HH MM] [lat] [lon] [utc_offset]
```

### Verification

Verified Dyrne's chart against independently-generated chart (Brandon's data, March 2026):
All planets within 25 arcminutes. Calculator is verified working.

## Key Lessons

1. **Install ephemeris ONCE.** de421.bsp is ~17MB, covers 1900-2050.
2. **Topocentric > Geocentric.** Always calculate from observer's position on Earth's surface.
3. **Save the calculator as a reusable script.** Don't recalculate from scratch each time.
4. **The Moon moves ~13°/day.** Small time differences shift it significantly. Exact birth time matters most for Moon sign.
5. **Date format ambiguity:** 03·26·2026 = March 26 in US format, not May 26. Always clarify.
