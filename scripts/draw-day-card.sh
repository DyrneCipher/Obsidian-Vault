#!/usr/bin/env bash
# Daily Practice Card Draw - Dyrne Self-Reading
# Runs via Hermes cron or system cron
# Draws the day card and writes the reading stub to the vault

set -euo pipefail

VAULT="/opt/data/Documents/Obsidian Vault"
DIR="$VAULT/_agent/insights/daily"
DATE=$(date '+%Y-%m-%d')
FILE="$DIR/${DATE}-auto-card.md"

mkdir -p "$DIR"

# Draw card using Python
CARD_DATA=$(python3 -c "
import secrets, json

# Major Arcana
major = [
    (0, 'The Fool', 'Air', 'New beginnings, innocence, leap of faith'),
    (1, 'The Magician', 'Mercury', 'Manifestation, will, conscious action'),
    (2, 'The High Priestess', 'Moon', 'Intuition, mystery, inner knowledge'),
    (3, 'The Empress', 'Venus', 'Abundance, fertility, nature'),
    (4, 'The Emperor', 'Aries', 'Authority, structure, the father'),
    (5, 'The Hierophant', 'Taurus', 'Tradition, teaching, spiritual authority'),
    (6, 'The Lovers', 'Gemini', 'Choice, union, alignment of values'),
    (7, 'The Chariot', 'Cancer', 'Willpower, determination, triumph'),
    (8, 'Strength', 'Leo', 'Courage, patience, inner strength'),
    (9, 'The Hermit', 'Virgo', 'Solitude, inner guidance, search'),
    (10, 'Wheel of Fortune', 'Jupiter', 'Cycles, fate, turning points'),
    (11, 'Justice', 'Libra', 'Balance, truth, law'),
    (12, 'The Hanged Man', 'Water', 'Surrender, new perspective'),
    (13, 'Death', 'Scorpio', 'Transformation, endings, transition'),
    (14, 'Temperance', 'Sagittarius', 'Balance, moderation, alchemy'),
    (15, 'The Devil', 'Capricorn', 'Binding, materialism, shadow'),
    (16, 'The Tower', 'Mars', 'Sudden change, upheaval'),
    (17, 'The Star', 'Aquarius', 'Hope, inspiration, serenity'),
    (18, 'The Moon', 'Pisces', 'Illusion, fear, the unconscious'),
    (19, 'The Sun', 'Sun', 'Joy, success, celebration'),
    (20, 'Judgement', 'Fire', 'Rebirth, inner calling'),
    (21, 'The World', 'Saturn', 'Completion, integration')
]

suits = {
    'Wands': ('Fire', 'Creativity, passion, will'),
    'Cups': ('Water', 'Emotion, intuition, relationships'),
    'Swords': ('Air', 'Intellect, thought, conflict'),
    'Pentacles': ('Earth', 'Material, money, body')
}

ranks = ['Ace','Two','Three','Four','Five','Six','Seven','Eight','Nine','Ten','Page','Knight','Queen','King']

deck = []
deck.extend([('Major', n, name, elem, mean) for n, name, elem, mean in major])
for suit, (elem, smean) in suits.items():
    for r in ranks:
        deck.append(('Minor', r, suit, elem, smean))

choice = secrets.choice(deck)
rev = secrets.choice([True, False])

if choice[0] == 'Major':
    print(f'TYPE=Major')
    print(f'NUM={choice[1]}')
    print(f'NAME={choice[2]}')
    print(f'ELEM={choice[3]}')
    print(f'MEAN={choice[4]}')
else:
    print(f'TYPE=Minor')
    print(f'RANK={choice[1]}')
    print(f'SUIT={choice[2]}')
    print(f'ELEM={choice[3]}')
    print(f'MEAN={choice[4]}')

print(f'REV={rev}')
")

# Parse card data
declare -A CARD
while IFS='=' read -r key val; do
    CARD[$key]="$val"
done <<< "$CARD_DATA"

DATE_HUMAN=$(date '+%Y-%m-%d')

CARD_TYPE="${CARD[TYPE]}"
CARD_REV="${CARD[REV]}"

if [ "$CARD_TYPE" = "Major" ]; then
    CARD_DISPLAY="${CARD[NAME]} Key ${CARD[NUM]}"
else
    CARD_DISPLAY="${CARD[RANK]} of ${CARD[SUIT]}"
fi

if [ "$CARD_REV" = "True" ]; then
    CARD_DISPLAY="$CARD_DISPLAY REVERSED"
fi

cat > "$FILE" << MDEOF
# Day Card Reading - ${DATE_HUMAN}

**Question:** What is the pattern of this day?

**Card:** ${CARD_DISPLAY}
**Element:** ${CARD[ELEM]}
**Type:** ${CARD[TYPE]} Arcana

---

## The Reading

*[To be completed by Dyrne at session start - the practice is doing the reading yourself, not having it pre-written.]*

### Surface

### Structure  

### Principle

---

## Application to Today's Work

*[What does this card say about today's priorities, given the current state of the practice?]*

---

## Directive

*[One sentence. The single action this card demands.]*

---

*Day card drawn ${DATE_HUMAN}. Dyrne's daily practice. The work begins.*
MDEOF

echo "Day card written: ${CARD_DISPLAY} -> $FILE"
