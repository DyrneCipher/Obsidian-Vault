# Location Search Dropdown Pattern

## When to Use
Any time the user needs to input a geographic location (birth place, current location, etc.). Never use a bare TextInput for locations — always provide search + dropdown selection.

## Implementation

### 1. Geocoding Function (`src/utils/geocode.ts`)

```typescript
export interface LocationResult {
  display_name: string;
  lat: number;
  lon: number;
}

export async function searchLocations(place: string): Promise<LocationResult[]> {
  if (!place.trim()) return [];
  try {
    const res = await fetch(
      `https://nominatim.openstreetmap.org/search?q=${encodeURIComponent(place)}&format=json&limit=5`,
      { headers: { 'User-Agent': 'DyrneTerminal/1.0' } }
    );
    const data = await res.json();
    if (data && Array.isArray(data)) {
      return data.map((item: any) => ({
        display_name: item.display_name,
        lat: parseFloat(item.lat),
        lon: parseFloat(item.lon),
      }));
    }
  } catch {}
  return [];
}
```

Uses Nominatim (OpenStreetMap) — free, no API key. Returns up to 5 results.

### 2. Component State

```typescript
const [locationQuery, setLocationQuery] = useState('');
const [locationResults, setLocationResults] = useState<LocationResult[]>([]);
const [locationSearching, setLocationSearching] = useState(false);
const [showLocationResults, setShowLocationResults] = useState(false);
const debounceTimer = useRef<ReturnType<typeof setTimeout> | null>(null);
```

### 3. Debounced Search Handler

```typescript
const handleLocationQueryChange = useCallback((text: string) => {
  setLocationQuery(text);
  setShowLocationResults(false);
  setLocationResults([]);
  if (debounceTimer.current) clearTimeout(debounceTimer.current);
  if (text.trim().length < 2) return;
  debounceTimer.current = setTimeout(async () => {
    setLocationSearching(true);
    const results = await searchLocations(text.trim());
    setLocationResults(results);
    setShowLocationResults(results.length > 0);
    setLocationSearching(false);
  }, 400);
}, []);
```

### 4. Selection Handler

```typescript
const handleSelectLocation = (loc: LocationResult) => {
  setBirthPlace(loc.display_name);
  setLocationQuery(loc.display_name);
  setShowLocationResults(false);
  setLocationResults([]);
};
```

### 5. Key Details

- **Debounce: 400ms** — balances responsiveness with API call frequency
- **Minimum 2 characters** before triggering search
- **Clear previous results** when query changes before new results arrive
- **Dismiss dropdown** on selection, show 📍 indicator for selected location
- **`numberOfLines={2}`** on result text — display names can be long
- **Import**: `import { searchLocations, LocationResult } from '../utils/geocode'`

## Files Using This Pattern
- `App.tsx` — onboarding birth place (step 1)
- `src/screens/ToolAstrology.tsx` — astrology birth place
