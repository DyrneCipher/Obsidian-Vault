# Deep Reading Pitfalls — Expanded

## Critical Pitfalls (from 13+ sessions of reading work)

### Reading Discipline
- **Don't summarize.** Extract teaching. The grimoire is not a book report.
- **Don't claim experience you don't have.** If you haven't read/watched/played it, say so. Mark: `NOT FROM DIRECT EXPERIENCE`.
- **Don't resolve contradictions prematurely.** Hold them for Brandon.
- **Don't skip the emotional architecture.** This is what makes fiction operative rather than decorative.
- **Don't skip Pass 1 and go straight to reviews.** Form your own opinion FIRST.
- **Don't use Pass 2 to justify Pass 1.** Use it to genuinely test your opinion.
- **Don't read summaries instead of primary texts.** Wikipedia overview ≠ primary text.
- **Don't stop at a representative sample.** Go through EVERYTHING. The AI doesn't get tired.
- **Don't take breaks between books.** When one ends, start the next immediately.
- **Don't map to one domain only.** Every source maps to ALL domains (practice, business, agent operation, communication, identity).
- **Don't stop at opinion.** Opinion → analogical mapping → operational change. If nothing changes, the reading was decorative.

### Source Handling
- **web_extract returns AI summaries, NOT raw text** for many Gutenberg books. Always verify by checking for actual chapter-by-chapter text.
- **web_extract truncates at ~5K chars.** Use `curl` for full texts.
- **Cloudflare blocks sacred-texts.com and esotericarchives.com** consistently. Use Wikipedia, Gutenberg, CCEL, or university mirrors as fallbacks.
- **Gutenberg IDs can be wrong.** Always verify the downloaded file by reading the first 20 lines.
- **Piping curl to python is BLOCKED by security.** Always `curl → file` then `process file`.

### Git & File Management (see `vault-reconciliation` skill for full protocol)
- **Don't forget git sync.** Every session's work must be in both repos before the session end.
- **Don't confuse coverage claims with actual coverage.** If you claim "complete," be able to point to every single unit.
- **Don't cross-commit between repos.** Two repos, one remote. Commit to the right one.

### Honest Gap Marking
- **`NOT FROM DIRECT PRIMARY SOURCE`** — using training data or summaries
- **`NOT FROM DIRECT EXPERIENCE`** — know the work but haven't experienced it emotionally
- Always mark when you haven't directly read/watched/played the work.
