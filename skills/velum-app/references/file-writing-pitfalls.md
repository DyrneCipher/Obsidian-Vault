# File Writing Pitfalls — Velum App

## Critical: write_file Tool Brace Escaping Bug

**Symptom:** The `write_file` tool intermittently doubles all `{` to `{{` and `}` to `}}` in the written content. This breaks every JSX import, JSX expression, style reference, and TypeScript type annotation.

**Detection:** After writing a `.tsx` file, verify with:
```bash
head -5 path/to/file | grep "{{"
```

**Reliable Workaround:** Use terminal heredoc with single-quoted delimiter:
```bash
cat > path/to/file << 'EOF'
import React, { useState } from 'react';
// ... any content with { } braces, never gets corrupted ...
EOF
```
The single-quoted `'EOF'` prevents bash from interpreting anything inside. This method NEVER corrupts braces.

## Critical: write_file Silent Failures

**Symptom:** Tool reports success (shows bytes_written, lint status) but the file is NOT on disk.

**Detection:** Always verify after writing:
```bash
ls -la path/to/file
cat path/to/file | head -5
```

**Frequency:** Intermittent, no clear trigger pattern. Affects ~10-20% of write_file calls.

## Metro Bundler: Single-Line File Parsing Failure

**Symptom:** When entire React components are written as single lines (600+ characters), Metro bundler fails:
```
SyntaxError: Expected "}" at column 600+
```

**Cause:** Metro's JSX parser has trouble with extremely long single-line files, especially those containing inline arrow functions in JSX expressions.

**Fix:** Write components with normal line breaks. The babel minifier handles production compaction.

## Deployment: dist/ Directory is Sacred

**NEVER** run these commands inside the project directory:
```bash
cd /opt/data/velum-app
cp dist/* .           # OVERWRITES App.tsx, package.json, etc.
rm -rf !(dist)       # DELETES source files
```

**Safe pattern:**
```bash
mkdir -p /tmp/deploy
cp -r /opt/data/velum-app/dist/* /tmp/deploy/
# Work from /tmp/deploy/
```

## Verification Checklist After Writing Files

1. `ls -la path/to/file` — file exists and has expected size
2. `head -5 path/to/file` — no `{{` in import statements
3. `grep -c "export default" path/to/file` — export exists
4. Build: `npx expo export --platform web --output-dir dist` — compiles clean
