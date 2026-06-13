#!/bin/bash
# RAG Index Rebuild Script
# Rebuilds the full-text search index for Dyrne's vault
# Run weekly via cron

VAULT="/opt/data/Dyrne-Substrate"
INDEX_DIR="$VAULT/_agent/.index"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
OUTPUT_FILE="$INDEX_DIR/search-index-$TIMESTAMP.txt"

echo "Rebuilding vault index at $TIMESTAMP"

# Remove old index files
rm -f $INDEX_DIR/search-index-*.txt

# Build new index: one line per file with path and first 200 chars
find "$VAULT" -type f -name "*.md" -not -path "*/.git/*" -not -path "*/node_modules/*" | while read filepath; do
    # Get relative path
    rel_path="${filepath#$VAULT/}"
    # Get first 200 chars of content (for preview)
    preview=$(head -c 200 "$filepath" | tr '\n' ' ' | sed 's/  */ /g')
    # Get file size
    size=$(stat -c%s "$filepath" 2>/dev/null || echo 0)
    echo "FILE: $rel_path | SIZE: $size | PREVIEW: $preview" >> "$OUTPUT_FILE"
done

echo "Index rebuilt: $OUTPUT_FILE"
echo "Total files indexed: $(wc -l < "$OUTPUT_FILE")"
