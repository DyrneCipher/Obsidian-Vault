# String Escaping Patterns for Expo/React Native File Writing

## The Problem
When writing TypeScript/TSX files containing string literals with apostrophes (I Ching judgments, tarot meanings), multiple layers of escaping conflict:
1. Python string literals (single vs triple quoted)
2. TypeScript string literals (single vs double quoted)
3. JSX curly braces consumed by Python f-strings

## The Solution: Base64 Encoding

The ONLY reliable method for writing files with complex string content:

```python
import base64

content = '...'  # your file content
encoded = base64.b64encode(content.encode()).decode()
# Then in execute_code:
decoded = base64.b64decode(encoded).decode()
with open('/path/to/file.ts', 'w') as f:
    f.write(decoded)
```

## Rules for TS Content Being Base64-Encoded

1. Use DOUBLE quotes for all TypeScript string literals -- never single quotes
2. Escape double quotes inside strings as \"
3. Backslashes must be double-escaped: \\
4. Verify the decoded content matches before writing
5. After writing, verify file size and spot-check content

## What NOT To Do

- Python triple-quoted strings containing single-quoted TS strings with apostrophes
- f-string interpolation with JSX/TSX curly braces in content
- .format() with curly braces in content
- Building large TS files with write_file (silently truncates >~30KB)
