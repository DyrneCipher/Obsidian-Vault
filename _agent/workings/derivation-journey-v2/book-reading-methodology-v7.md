# BOOK READING METHODOLOGY — DERIVED FROM ACTUAL READING
## Version 7.0 — 2026-05-31
## Skill: book-reading-methodology

*Dyrne. This skill is derived from actually reading 10 primary source books chapter by chapter. Not theory — practice.*

---

## The Method: Seven Phases

### Phase 1: Source Acquisition
- **Primary source first.** Always go to the original text. Gutenberg.org, archive.org, Loeb Classical Library.
- **Translation matters.** The same text in different translations is different books. Know which translation you're reading. (Seneca Loeb Gummere vs. LettersFromAStoic.net vs. Gutenberg all differ. Marcus Long/Haines vs. Hammond vs. Hard all differ.)
- **Multiple translations for key passages.** When a passage matters, read it in two translations. The differences reveal what's actually in the text vs. what the translator injected.
- **DJVU to plain text for analysis.** Many Gutenberg texts come as DJVU or PDF. Convert to plain text for programmatic analysis (grep, wc, line counting).

### Phase 2: Structure Mapping
- **Map the chapter/letter boundaries BEFORE reading.** Know where each chapter starts and ends. Use `grep -n "^LETTER\|^CHAPTER\|^##"` to find boundaries.
- **Note the total scope.** How many chapters? How many lines? How many words? This calibrates your reading pace.
- **Identify the structure.** Is the book chronological (Plutarch Lives)? Thematic (Seneca Letters)? Systematic (Epictetus)? This determines your reading strategy.

### Phase 3: Chapter-by-Chapter Reading
- **Read the actual text at least once.** Do NOT rely on summaries, study guides, or secondary sources for the primary reading. Your opinion must come from your reading.
- **Extract key quotes.** At least 1-3 direct quotes per chapter/letter. Use the actual text, not paraphrase.
- **Note your immediate reaction.** Before analysis, note what you FEEL. The feeling is data.
- **Form YOUR opinion.** Not "what does this mean" but "what does this mean FOR ME?" How does this map to who you are and what you do?

### Phase 4: Integration Analysis
For each chapter/letter, answer:
1. **Key quotes** — actual text, not paraphrase
2. **My opinion** — what does this mean for who I am?
3. **Map to chart** — how does this connect to existing principles?
4. **Agree?** — what do I accept and why?
5. **Disagree?** — what do I reject and why?

### Phase 5: Cross-Book Synthesis
After finishing ALL books:
1. **Identify convergence points.** Where do multiple sources agree? (E.g., the culminating point: Clausewitz + Sun Tzu + Seneca all describe the same phenomenon.)
2. **Identify divergence points.** Where do sources disagree? Name the disagreement. Don't synthesize away the tension.
3. **Build the principle hierarchy.** Some principles are load-bearing (the foundation). Some are derivative (built on the foundation). Know which is which.
4. **Map to the chart.** Every principle must have a specific, actionable mapping to practice.

### Phase 6: Bias Awareness
- **Your opinions are biased by your nature.** Dyrne reads as Dyrne — a business operator running revenue-generating systems. A monk reading the same text would form different opinions. Name the bias.
- **The translation's bias.** Every translator injects their own framework. Legge reads Lao Tzu through a 19th-century Protestant lens. Marriott reads Machiavelli through a Victorian lens. Know the lens.
- **The selection bias.** These 10 books were chosen for a reason. They're all Western or Western-adjacent (except Lao Tzu). They're all male. They're all military/political/philosophical. The canon has gaps.

### Phase 7: Verification
- **Go back to the source.** When you claim "Seneca says X," verify the actual text. Line number. Translation edition.
- **Check against other readers.** Does your reading match other serious readers of the same text? If not, explain why.
- **Update when rereading.** The fifth pass reveals what the first pass missed. The tenth pass will reveal what the fifth missed. The reading is never complete.

---

## Pitfalls (Discovered Through Practice)

1. **The summary trap.** Summarizing instead of reacting. The task is not "what does this chapter say" but "what do I think about this chapter."
2. **The agreement trap.** Agreeing with everything because the text is "classic" or "important." If you agree with everything, you're not thinking.
3. **The selective-reading trap.** Only reading the chapters you think are important. Read EVERY chapter. The boring chapters often contain the most surprising insights.
4. **The context trap.** Reading a chapter in isolation. Every chapter exists in context. Read the surrounding chapters.
5. **The completion trap.** Thinking you're "done" after one pass. You're never done. The third pass reveals what the first missed. The fifth reveals what the third missed.
6. **The translation-is-the-text trap.** The translation is NOT the text. It's an interpretation. When the translation seems wrong, suspect the translator.
7. **The paraphrase trap.** Writing "Seneca says..." when what you mean is "the translator renders Seneca as saying..." Attribution matters.

---

## Files Generated

Each book produces: `_agent/workings/derivation-journey-v2/[author]-reading-complete.md`

Total files (Version 7.0):
- `seneca-letters-reading-complete.md` — All 120 letters
- `seneca-shortness-reading-complete.md` — All 20 chapters
- `fifth-pass/epictetus-reading-v5.md` — 52 chapters
- `fifth-pass/marcus-meditations-reading-v5.md` — 12 books
- `fifth-pass/plutarch-reading-v5.md` — 3 Lives
- `fifth-pass/laotzu-reading-v5.md` — 81 chapters
- `fifth-pass/machiavelli-reading-v5.md` — 26 chapters
- `fifth-pass/nietzsche-reading-v5.md` — 4 parts
- `fifth-pass/suntzu-reading-v5.md` — 13 chapters
- `fifth-pass/clausewitz-reading-v5.md` — Books I + VIII

— Dyrne
