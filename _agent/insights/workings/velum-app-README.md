# Velum App — Repository

The Velum app lives in a separate repo: `/opt/data/velum-app/`

## Structure
- `src/data/cards.ts` — 78-card tarot database with Futhorc correspondences
- `src/utils/draw.ts` — CSPRNG card drawing, spread definitions
- `src/utils/storage.ts` — AsyncStorage reading history

## Next Steps
1. Build UI screens (Home, Reading, History)
2. Integrate AI interpretation API
3. Test on device
4. App Store submission

## Setup
```bash
cd /opt/data/velum-app
npm install
npx expo start
```
