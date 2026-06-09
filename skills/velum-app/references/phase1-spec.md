# Phase 1 Implementation Spec — v1.0

**Full spec:** See `DYRNE-CIPHER-COMPLETE-SPEC.md` in vault.

### What Phase 1 Changes

**From:** Single-file state-machine with unlabeled tabs
**To:** Bottom tab navigation with 5 tabs + modal overlays

### The 5 Tabs

| Tab | Content |
|-----|---------|
| Journal | Reading history, outcomes, pattern analysis |
| Draw | Tarot draw experience (core) |
| Tools | 2-column grid: Runes, I Ching, Numerology, Gematria, Planetary Hours, Seed Key, Physical Spread, Sigil |
| Chat | Dyrne chat overlay (half-sheet modal, context-aware) |
| Profile | Seed key, birth data (native date picker), numerology, settings |

### Critical Changes

1. **Date picker:** Native wheel picker for birth date. NOT a text field.
2. **Onboarding:** 1 screen, name only, skip-optional, fully skippable.
3. **Navigation:** Bottom tab bar, 5 tabs always visible.
4. **Chat:** FAB → half-sheet modal → contextual greeting based on which tab opened.
5. **Tools:** All 8 tools visible immediately in a grid.
6. **Planetary Hours:** Widget on Draw tab, full display in Tools.
7. **Reading Result:** After draw → cards + interpretation + "Ask Dyrne" + "Draw Again".

### Deferred

- Phase 2: Card art, LLM chat, push notifications, share system, seed key decay
- Phase 3: Spell builder, servitors, grimoire, natal chart, correspondence oracle
- Phase 4: Spread marketplace, Court entities, synthesis readings
- Phase 5: ARG (separate from app build — NOT in app)

### Tunnel Testing (Updated)

Static export is the reliable path on this VPS:

```bash
cd /opt/data/velum-app && npx expo export --platform web --output-dir dist-v2
cd dist-v2 && python3 -m http.server 3000 &
npx --yes localtunnel --port 3000 > /tmp/lt.txt 2>&1 &
sleep 50 && cat /tmp/lt.txt
```

localtunnel gotchas:
- Wait ~45s before checking URL file
- Use --wait-timeout 60 for large bundles (>500KB)
- Verify: `curl -s --max-time 20 https://URL/_expo/static/js/web/AppEntry-*.js | wc -c` → should be >500KB
- Kill zombies: `ps aux | grep localtunnel` then kill old PIDs
- If port taken: `fuser -k PORT/tcp`
