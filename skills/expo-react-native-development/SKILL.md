---
name: expo-react-native-development
description: Build and iterate on Expo / React Native apps — data layer architecture, animations, navigation, and common pitfalls. Use when developing, debugging, or extending any Expo or React Native project.
---

# Expo / React Native Development

## Patterns That Work

### Data Layer Architecture
- Keep card/game/large datasets in separate `src/data/` files — one concern per file
- Use a barrel `index.ts` or explicit imports from the App component
- For 50+ item datasets, write a helper function `M()` that constructs items with consistent structure — compresses data entry dramatically
- Export a `ALL_<TYPE>` aggregate array plus lookup functions (`getById`, `getByName`, `getByKeyword`)

### Writing Large TypeScript Files
The `write_file` tool has a character limit that causes silent truncation. For files >30KB:
- Use `execute_code` (Python) to write the file content via `open().write()`
- Build the content as a list of strings, then `'\n'.join()` 
- This is the ONLY reliable way to write large data files in a single pass
- Always verify the written file size after creation

### Writing Files with Complex String Content
When file content contains apostrophes, quotes, or special characters (e.g., I Ching hexagram data with judgments):
- **NEVER** use Python triple-quoted strings (`"""..."""`) to build the content — they can't contain unescaped single quotes that also appear in the string structure
- **NEVER** use f-string interpolation with curly braces inside the content
- **ALWAYS** encode the content as base64 first, decode in Python, then write:
  ```python
  import base64
  content = "..."  # your file content, verified safe
  encoded = base64.b64encode(content.encode()).decode()
  # Then in execute_code:
  decoded = base64.b64decode(encoded).decode()
  with open(path, 'w') as f:
      f.write(decoded)
  ```
- For content with many apostrophes (like judgments with `Lord's`, `person's`, etc.): escape them as `\\'` or replace with safe alternatives (`the Lords`, `persons`)

### String Escaping in execute_code Python Strings
Python f-strings and `.format()` BOTH interpret `{}` as placeholders. File content with JSX/TSX curly braces WILL be consumed:
- Use `%s` with tuples: `"template %s end" % (value,)`
- Or use plain string concatenation: `"prefix" + variable + "suffix"`
- When the file content itself contains Python curly braces (JSX props, template literals), the ONLY reliable method is base64 encoding

### Rich Text Content in Data Models
When cards/items need plain English meanings:
- Write 2-3 sentence meanings, NOT keyword lists
- Use second person ("You're standing at the edge...") not third person
- Layer: Layer 1 = always shown (plain English), Layer 2 = correspondences, Layer 3 = operative/practitioner
- Store as `meaningUp` / `meaningReversed` fields for tarot, or `upright` / `reversed` for compatibility

### Animations
- Use `Animated.Value` with `useRef` (not useState) for animation drivers
- `rotateY` gives 3D flip effect — use `interpolate` with `['180deg', '0deg']` for front/back
- Easing: `Easing.bezier(0.4, 0.0, 0.2, 1)` for natural-feeling flips
- Always set `useNativeDriver: true` for transform animations
- Card flip pattern: start face-down, first tap triggers flip + sets `showFront`, subsequent taps expand content

### Navigation Structure
- Use a simple `screen` state enum rather than React Navigation for apps with <6 screens
- `'home' | 'reading' | 'history' | 'settings' | 'onboarding' | 'profile'`
- Tab bar: `['home', 'profile', 'history', 'settings']`

### Cross-File Type Audit Pattern

When auditing a React Native/TypeScript codebase for type bugs (not type errors — the bundler may compile fine with runtime bugs):

1. **Start with screens** — each screen imports from utils. Read every screen file.
2. **Trace function calls** — for each function call in a screen, check the util's actual export signature. Common mismatches:
   - Calling `f(a, b, c)` when `f` takes `(x, y)` — extra args silently ignored in JS
   - Passing an object `{key: val}` when function expects separate args `(key, val)`
   - Accessing `obj.prop` when the type has `obj.nested.prop`
3. **Check property names** — `TarotCard.upright` vs `TarotCard.meaning`, `DrawnCard.reversed` vs `DrawnCard.orientation`. These compile fine but crash or show `undefined` at runtime.
4. **Check async/sync** — `const result = asyncFunction()` is a Promise, not the result. In JSX, `isConfigured()` where `isConfigured` is async returns a Promise (truthy!) not a boolean. Use `useState` + `useEffect` pattern.
5. **Verify import paths** — circular re-exports (`A exports from B, B exports from A`) work but are fragile. Check that the import source actually has the export.

**Typical bug rate:** In a 20-screen app with 15 utils, expect 8-15 cross-file type bugs that the bundler won't catch.

### Storage
- Use `@react-native-async-storage/async-storage` for local persistence
- Keep a `STORAGE_KEY` constant and a `save<Item>` / `get<Item>` / `clear` pattern
- Limit stored items (e.g., `.slice(0, 100)`) to avoid storage bloat

### Planetary Hours / Timing Systems
- Real-time widgets need `useEffect` with `setInterval` for periodic updates (every 60s for planetary hours)
- Chaldean order: Saturn → Jupiter → Mars → Sun → Venus → Mercury → Moon
- Day rulers: Sun=0, Moon=1, Mars=2, Mercury=3, Jupiter=4, Venus=5, Saturn=6
- Use color coding: each planet gets a distinct color for UI indicators

## Common Pitfalls

### ScrollView props
- `contentStyle` is NOT a valid React Native ScrollView prop
- ALWAYS use `contentContainerStyle` for padding/layout of scrollable content
- This applies to ALL ScrollView instances

### Duplicate style keys
- StyleSheet.create objects cannot have duplicate property names
- Adding new styles at the end may conflict with existing ones — always check for duplicates
- Use `npx tsc --noEmit` to verify after styling changes

### TypeScript strictness
- Object literals with duplicate keys: error TS1117
- Missing optional fields in interfaces: use `?` suffix on optional props
- When expanding an interface, use a staged approach: add field, update creation sites, update usage sites

### ⚠️ DateTimePicker Does NOT Work on Web

`@react-native-community/datetimepicker` is native-only. On web builds it renders nothing or crashes.

**Use custom scroll-wheel pickers instead:**
- Create `src/components/DatePickerModal.tsx` with `DatePickerModal`, `TimePickerModal`, and `PickerColumn` components
- `PickerColumn`: ScrollView with `snapToInterval={36}`, `decelerationRate="fast"`, `onMomentumScrollEnd` to detect selected index
- Date format: store as `YYYY-MM-DD`, display as `DD/MM/YYYY`
- Time format: store as `HH:MM`, display as-is
- See `references/web-datetime-picker.md` for full implementation

### Geocoding Dropdown Pattern

For location search inputs, use debounced Nominatim search:
- `searchLocations(place: string): Promise<LocationResult[]>` — calls Nominatim with `limit=5`, returns `{display_name, lat, lon}[]`
- 400ms debounce on keystroke, minimum 2 chars
- Render dropdown with `numberOfLines={2}` for long addresses
- Nominatim requires `User-Agent` header

### Expo web build
- Run `npx expo export --platform web --output-dir dist` to verify
- Bundle size for data-heavy apps: expect 400-600KB with rich text content
- The `expo/AppEntry.ts` entry point must exist and import the main `App` component
- **Metro bundler fails on huge single-line files** — Files written as single lines (600+ chars) cause Metro parser errors ("Expected }" at column 600+). Always write components with normal line breaks. The babel minifier compiles them for production.
- **For mobile testing on any device with browser**: Use web mode with explicit port - see `references/expo-mobile-testing.md` for reliable patterns

### Expo version compatibility
- Expo 53 uses React 18.3.1 and React Native 0.77.0
- `@react-native-async-storage/async-storage` 2.2.0
- `expo-crypto` ~14.1.0 for CSPRNG
- `expo-haptics` ~14.1.0 (web: no-op)

### Expo Dev Server Port Conflicts
- If the default port (8081) is already in use, Expo will prompt to use another port (e.g., 8082). In non-interactive environments (like scripts or headless sessions), you must explicitly specify a port: `npx expo start --dev-client --port 8082`.
- Always kill any existing Expo processes before starting a new dev server to avoid conflicts: `pkill -f expo; fuser -k 8081/tcp 2>/dev/null || true; fuser -k 8082/tcp 2>/dev/null || true`.
- **Proactive port management pattern** (reliable in automated environments):
  ```bash
  # Kill any existing processes on target ports
  pkill -f expo 2>/dev/null || true
  fuser -k 8081/tcp 2>/dev/null || true
  fuser -k 8082/tcp 2>/dev/null || true
  
  # Start on explicit port to avoid interactive prompts
  npx expo start --dev-client --port 8082
  ```
- When encountering devtools errors (e.g., "error while loading shared libraries: libgtk-3.so.0"), use `--no-dev` flag to bypass devtools installation: `npx expo start --dev-client --port 8082 --no-dev`
- For web testing in headless environments, use explicit port with web flag: `npx expo start --web --port 8082 --no-dev --minify`

### VPS Firewall / Tunnel Access for Mobile Testing

When the dev server runs on a VPS (not localhost), mobile testing requires either:
1. An open port on the VPS firewall
2. A tunnel service (ngrok, localtunnel, serveo, cloudflared)

**Hostinger VPS specific:** Only ports 80 and 443 are open by default. All other ports (3000, 8080, 8081, 8082, etc.) are blocked. Port 80 may have a redirect service. Port 443 may return 404.

**Tunnel services that require auth (won't work without tokens):** ngrok, surge.sh, cloudflared (download may fail on restricted VPS)
**Tunnel services that may work without auth:** localtunnel (`npx localtunnel --port <port>`), serveo (`ssh -R 80:localhost:<port> serveo.net`)

**Anti-pattern:** Never enumerate tunnel services in a loop. After 2 failures, stop and ask the user for an auth token or firewall access.

**Reliable pattern for VPS mobile testing:**
```bash
# Start web server on a local port
cd /path/to/dist && python3 -m http.server 9877 --bind 0.0.0.0 &
# Start localtunnel
npx localtunnel --port 9877 &
# Wait for URL, then test with curl
sleep 8
curl -s -o /dev/null -w "%{http_code}" https://<subdomain>.loca.lt/
```

### Expo Go Tunnel: URL Not in stdout
When using `--tunnel`, the ngrok URL is **NOT reliably printed to expo's stdout**. Do NOT parse the log for it.
- Query ngrok's local API: `curl -s http://localhost:4040/api/tunnels`
- The tunnel subdomain is in `tunnels[].public_url` (e.g., `https://4pham7c-anonymous-8081.exp.direct`)
- Expo Go URL format: `exp://<subdomain>.exp.direct:443` (always port 443, NOT the dev server port)
- Requires `@expo/ngrok` package: `npm install @expo/ngrok@^4.1.0`
- See `references/expo-mobile-testing.md` for full workflow

### Ensuring dev client is installed
- Development builds require the `expo-dev-client` package. Install it with: `npx expo install expo-dev-client`.
- If you see an error about being unable to determine the default URI scheme for deep linking, it indicates the dev client is missing or not properly linked.

### expo-crypto CRASHES on Web — Mandatory Fallback
`expo-crypto` is a native module with no web implementation. Importing it directly in a cross-platform file will crash the web build with a "module not found" or "NativeModule is null" error at runtime.

**ALWAYS** use a platform-aware fallback pattern:

```typescript
async function getSecureRandomBytes(length: number): Promise<Uint8Array> {
  // Web: Web Crypto API (available in all modern browsers, CSPRNG-grade)
  if (typeof globalThis !== 'undefined' && typeof globalThis.crypto !== 'undefined' && globalThis.crypto.getRandomValues) {
    const buf = new Uint8Array(length);
    globalThis.crypto.getRandomValues(buf);
    return buf;
  }
  // Native: expo-crypto
  try {
    const Crypto = await import('expo-crypto');
    return await Crypto.getRandomBytesAsync(length);
  } catch {
    // Last resort (non-CSPRNG, but won't crash)
    const buf = new Uint8Array(length);
    for (let i = 0; i < length; i++) buf[i] = Math.random() * 256;
    return buf;
  }
}
```

**Checklist after adding randomness code:**
1. `grep -rn "expo-crypto" src/` — any direct `import * as Crypto from 'expo-crypto'` will crash on web
2. Any file doing `await import('expo-crypto')` at module top-level will crash on web
3. The dynamic `await import('expo-crypto')` inside a try/catch is safe — it only executes at runtime on native
4. `expo-haptics` is safe to import but calls are no-ops on web (no crash)

### Streaming API Responses in React Native
When capturing streaming API responses (e.g., OpenRouter SSE) in React state:
- **Do NOT rely on the state variable in the done callback** — React state updates are async, so `streamed` in the done callback captures the stale value (empty string)
- **Use a ref** to accumulate the response, then read from the ref in the done callback:
  ```typescript
  const streamedRef = useRef('');
  await sendMessageStream(
    messages,
    (chunk) => {
      streamedRef.current += chunk;
      setStreamed(streamedRef.current); // for live UI update
    },
    () => {
      const finalMsg = streamedRef.current; // reliable
      setMsgs(p => [...p, { role: 'assistant', content: finalMsg }]);
    }
  );
  ```
- The `onToken` callback fires many times — never do expensive work there
- Always provide a fallback (local response) in case the stream fails

### AsyncStorage on Web
`@react-native-async-storage/async-storage` automatically falls back to `localStorage` on web. Works fine. Limit: ~5MB storage. Data persists across reloads but not across different localhost origins.

### Settings / Preferences
- Keep toggle state local to SettingsScreen for UI-only preferences
- Lift state to App only when other screens need to read it (e.g., `allowReversed` for draw logic)
- Use `useState` for each toggle — don't over-engineer with context for simple apps

### Seed Key / Portable Identity
- Format: `VERSION-base64(JSON payload)`
- Include: version string, name, birth date, numerology, correspondence, timestamps, power number
- Use `Buffer.from(JSON.stringify(payload)).toString('base64')` for encoding
- Always provide a `parseSeedKey()` decoder that validates the version prefix

### JSX .map() Callback Closing — Critical Syntax Pitfall

When writing `.map()` callbacks that return JSX, the closing `)}` vs `}` distinction is **context-dependent** and blanket find-replace will break your code:

**Inside `.map()` — needs `)}`:**
```jsx
{items.map(item => (
  <TouchableOpacity key={item.id}>
    <Text>{item.name}</Text>
  </TouchableOpacity>
))}
```
The `)` closes the `.map()` callback, the `}` closes the JSX expression `{...}`.

**Inside `{condition && ...}` — needs only `}`:**
```jsx
{condition && (
  <TouchableOpacity onPress={handler}>
    <Text>Action</Text>
  </TouchableOpacity>
)}
```
The `}` closes the JSX expression. There is NO `)` because there's no `.map()` callback to close.

**NEVER do blanket find-replace on `)}` or `}` in JSX files.** If you need to fix closing patterns, read each line in context. A regex like `s/<\/TouchableOpacity>}/<\/TouchableOpacity>)}/g` will break every `{condition && <TouchableOpacity>}` pattern in the file.

**Preferred style for multi-line JSX in `.map()`:** Always use explicit parentheses around the returned JSX:
```jsx
{items.map((item, i) => (
  <Component key={i} prop={item.val} />
))}
```
This makes the `)}` closing visually obvious and less likely to be corrupted by edits.

### Component Structure for Tabs
- Single-screen tab component with `activeTab` state is cleaner than separate screen files for simple content
- Each tab conditionally renders based on `activeTab` value
- Use `<ScrollView contentContainerStyle={s.content}>` for scrollable tab content
