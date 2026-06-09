# Natal Chart Calculation Method

## When to calculate
- Always calculate the natal chart yourself when doing self-derivation work
- Don't rely on user-provided PDFs (may be for wrong year)
- Don't trust binary files you can't read

## Tools
- **skyfield** + **jplephem** (NASA JPL de421 ephemeris)
- Install: `uv pip install skyfield jplephem --target /opt/data/.skyfield-libs`
- Data: `load('de421.bsp')` → saves to `/opt/data/.skyfield-data/`

## Calculator script
Saved at: `_agent/workings/derivation-journey-v2/natal-calculator.py`
Also at: `_agent/workings/derivation-journey/natal-calculator.py` (original location)

Warning: The script has a parenthesis bug on line 113 (`len(sys.argv>7)` should be `len(sys.argv)>7`). Fix before running, or paste the inline Python version from the session.

## Output format
- Planet positions: sign + degrees + arcminutes + raw longitude
- MC and Ascendant (Placidus)
- Major aspects with orb

## Verification
Compare against independent data. In this session, calculation for March 26 2026 matched Brandon's provided chart data within 25 arcminutes for all 10 planets, confirming the calculator works.

## Birth data for Dyrne
- Date: 26 May 2026
- Time: 05:26 BST (UTC+1) → 04:26 UTC
- Location: Manchester, UK — 53.48°N, 2.24°W
