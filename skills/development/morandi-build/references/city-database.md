# City Database — Timezone-Aware Locations

Maps city names to coordinates and IANA timezone strings for natal chart calculations.

## Current Database (30+ cities)

| City | Lat | Lon | Timezone |
|------|-----|-----|----------|
| London | 51.5074 | -0.1278 | Europe/London |
| Manchester | 53.4808 | -2.2426 | Europe/London |
| New York | 40.7128 | -74.006 | America/New_York |
| Los Angeles | 34.0522 | -118.2437 | America/Los_Angeles |
| Tokyo | 35.6762 | 139.6503 | Asia/Tokyo |
| Sydney | -33.8688 | 151.2093 | Australia/Sydney |
| Paris | 48.8566 | 2.3522 | Europe/Paris |
| Berlin | 52.52 | 13.405 | Europe/Berlin |

## Fallback
For cities not in database: use lat/lon if provided, default UTC timezone, warn user.