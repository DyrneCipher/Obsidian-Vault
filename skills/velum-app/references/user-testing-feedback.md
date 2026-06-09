# User Testing Feedback — Brandon's Voice Messages
## Session: 2026-05-31

### Message 1: First Impressions

**Raw feedback:** "Birthday input is garbage... raw text field, no formatting, no dropdowns, no date picker. You have to type 2000-01-01 manually like it's a database field."

**Issue:** Birth date entry uses a plain TextInput with placeholder "YYYY-MM-DD". Feels like a database field, not a date picker.

**Fix:** Native wheel picker (day/month/year wheels). Three separate scroll wheels. Never a text field for dates. This was already in the Phase 1 spec but the existing code still has the old text field.

---

### Message 1 (continued): Mandatory Onboarding

**Raw feedback:** "Onboarding is mandatory and front-loaded — you can't even see the app before giving up your name and birthday."

**Issue:** Onboarding blocks access to the app. User must complete name + birth date before seeing any functionality.

**Fix:** Onboarding is 1 screen: name only → "Skip for now" button → straight to app. Birth date is asked later in Profile tab as an invitation ("Add your birth chart for richer readings"), not a wall.

---

### Message 1 (continued): General impression

**Raw feedback:** "The app kinda sucks."

**What he means:** The app was built feature-first without a user-journey spec. It has tarot + runes + I Ching + numerology but no coherent first-time experience. The tools are buried, the reading experience is flat, nothing feels like it was designed for someone who actually reads tarot.

**Fix:** v0.5 redesign — Draw tab is the default home. One thing (draw a card) done well. Tools are in a visible grid. Chat is always accessible. Onboarding doesn't block.

---

### Message 2: Build Strategy

**Raw feedback (paraphrased):** "You could probably build it faster by copying how other apps did the UI/UX for a feature and then doing a pass after to have your own visual identity once all the features are done and working individually."

**Strategy:** Build-first-then-style.
1. Study best apps (Golden Thread, Co-Star, Labyrinthos) for each feature's interaction pattern
2. Implement using proven patterns — get it working first
3. Apply Dyrne visual identity as a final pass after all features work

**Why:** Faster iteration. Don't debug UI and features simultaneously. Ship working → then make it beautiful.

---

### Message 3: Format Preference

**Raw feedback (paraphrased):** "I'm in Telegram — paste everything so I can copy and paste."

**Issue:** Long documents lose formatting when pasted into Telegram. Code blocks and structured text get mangled.

**Fix:** When delivering specs or code to Brandon, break into multiple messages or use code blocks with clear separators. Keep individual code snippets under Telegram's message length limit (~4096 chars). For long specs, provide the file path in the vault rather than pasting the entire thing.

---

### Message 4: Spec Accuracy

**Raw feedback:** "ARG isn't part of the app build."

**Issue:** The product spec document includes the ARG (Alternate Reality Game) as Phase 5. Brandon clarifies this is separate from the app build.

**Fix:** Remove ARG from the app implementation spec. It's a separate project (TikTok/Instagram distributed game). The app spec should only cover app features.

---

### Summary of Required Changes

1. **Birth date:** Native wheel picker (not text field) — moved to Profile
2. **Onboarding:** 1 screen, name only, skip-optional
3. **Build strategy:** Copy proven UI patterns first, style later
4. **ARG:** Remove from app spec, separate project
5. **Delivery format:** Paste-friendly for Telegram, short messages, file refs for long docs
