# write_file Reliability — Known Issues and Workarounds

## Problem

The `write_file` tool silently corrupts or truncates large/complex JSX/TSX files. This is NOT a theoretical risk — it happened repeatedly in the 2026-06-02 build session.

### Symptoms observed:
1. **Double-escaped braces**: `import React, {{ useState }}` instead of `import React, { useState }`
2. **Truncated stylesheets**: StyleSheet.create() cut off mid-object
3. **Missing imports**: First few lines of file silently dropped
4. **Silent success**: Tool reports success, file appears to exist, but content is wrong

### Root cause (suspected):
The tool appears to have issues with:
- Files containing many special characters (`{`, `}`, `'`, `"`, backticks)
- Files longer than ~200 characters
- Files with JSX syntax (nested `<>` brackets)

## Workaround: Always Use Bash Heredoc

For ANY file containing JSX, TSX, or complex content:

```bash
cat > /path/to/file.tsx << 'EOF'
// entire file content here
// all special characters preserved exactly
EOF
```

Then **always verify**:
```bash
head -5 /path/to/file.tsx
wc -l /path/to/file.tsx
```

## Post-write Verification Checklist

After writing any screen file:
1. `head -3` — check imports are correct (no `{{` in import lines)
2. `grep -n 'reversedMeaning\|\.meaning' file.tsx` — check for wrong property names
3. `wc -l` — check file isn't suspiciously short
4. Build immediately: `npx expo export --platform web`

## Fixing Double-Brace Corruption

If `write_file` was used and created `{{` in import lines:

```bash
# ONLY fix import lines — don't blindly replace all {{ with {
sed -i '1,10s/{{/{/g' file.tsx
```

WARNING: Do NOT run `sed -i 's/{{/{/g' file.tsx` globally — this will break legitimate JSX object expressions like `style={{color: 'gold'}}`.

## Files Known to Be Safe with write_file

- Simple utility files with no JSX (pure TypeScript)
- Short config files (< 100 chars)
- Files that only contain string data

## Files That MUST Use Heredoc

- Any `.tsx` file
- Any file with JSX expressions
- Any file > 200 characters
- Any file with template literals or nested quotes
