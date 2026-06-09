# Swiss Ephemeris Licensing — What We Learned

## Problem
Swiss Ephemeris is the gold standard for astrological calculations but has licensing issues for commercial apps.

## License Landscape
- **sweph (npm)**: GPL-2.0 (unpaid) / AGPL-3.0 (v2.10.1+) — NOT safe for commercial proprietary apps
- **sweph-wasm**: AGPL-3.0 — same problem
- **@fusionstrings/swiss-eph**: WASM build, still AGPL
- **Astro.com commercial license**: ~$300-500 one-time, allows proprietary use
- **astronomy-engine (npm)**: MIT — safe, but only has Sun/Moon, no planets

## Our Solution
Pure TypeScript Keplerian orbit calculations. No external dependencies, fully MIT-safe.

### Accuracy
- Sun: ~0.01° (more than sufficient)
- Moon: ~0.5° (sufficient for astrology)
- Planets: ~1-2° (sufficient for astrology app)

### Implementation
See `/opt/data/dyrne-terminal-clean/src/lib/natal-chart.ts` for the working implementation.

### When to Consider Swiss Ephemeris
If Brandon is willing to buy the commercial license (~$300-500), we can swap in the WASM build for higher precision. The API shape is the same — just swap the calculation engine.

## Rules for Future Dependencies
1. Always check `npm info <pkg> license` before installing
2. Prefer MIT/Apache-2.0/BSD/ISC
3. AGPL/GPL/SSPL require explicit approval
4. When in doubt, build it yourself in TypeScript
